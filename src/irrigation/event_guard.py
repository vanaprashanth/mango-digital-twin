"""
Write guard and server-side validation for irrigation-event entry.

The dashboard is READ-ONLY by default. Recording an irrigation event (to the local CSV or to GitHub) is only
possible when ``MANGOTWIN_ENABLE_EVENT_ENTRY=1`` is set explicitly in a trusted local environment. The check lives
here and is called by the persistence functions themselves (``append_irrigation_event`` and
``append_irrigation_event_github``), so no UI path or alternate caller can write while it is disabled.

Everything a writer accepts is validated here, on the server side, regardless of what the UI widgets allow:
a finite and realistic amount, a real date in a sensible window, an approved method and source, safe notes, and
only permitted CSV locations. Historical rows already in the CSV are never re-validated by these rules (the
loader's own tolerant cleaning is unchanged).

This module has no third-party imports and never touches the network or the file system on import.
"""

from __future__ import annotations

import datetime as dt
import math
import os
import re
import unicodedata
from pathlib import Path
from typing import Any, Mapping, Optional

PROJECT_ROOT = Path(__file__).resolve().parents[2]

ENABLE_ENV = "MANGOTWIN_ENABLE_EVENT_ENTRY"
FORCE_READ_ONLY_ENV = "MANGOTWIN_FORCE_READ_ONLY"

# Where the local CSV may live (a direct child of this directory). Tests may point it at a temp directory.
ALLOWED_LOCAL_EVENTS_DIR = PROJECT_ROOT / "data" / "manual"

MIN_EVENT_DATE = dt.date(2025, 1, 1)      # project start; earlier dates cannot belong to this record
MAX_FUTURE_DAYS = 1                       # the farm's calendar date can be a day ahead of UTC
MIN_EVENT_MM = 0.1
MAX_EVENT_MM = 200.0                      # one application above root-zone capacity (TAW ~150 mm) is not realistic
MAX_NOTES_CHARS = 300
MAX_COMMIT_MESSAGE_CHARS = 200
APPROVED_METHODS = ("drip", "sprinkler", "flood", "manual", "other")
APPROVED_SOURCES = ("user_dashboard", "manual", "farmer")

_REPO_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,99}/[A-Za-z0-9][A-Za-z0-9_.-]{0,99}$")
_BRANCH_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]{0,99}$")
_REPO_CSV_RE = re.compile(r"^data/manual/[A-Za-z0-9][A-Za-z0-9_.-]{0,80}\.csv$")
_FORMULA_PREFIXES = ("=", "+", "-", "@")


class EventEntryDisabled(PermissionError):
    """Event entry is disabled (the deployment is read-only)."""


# --- the switch -----------------------------------------------------------------------------------------------------

def force_read_only_enabled(environ: Optional[Mapping[str, str]] = None) -> bool:
    """True when MANGOTWIN_FORCE_READ_ONLY is exactly "1" (takes precedence over MANGOTWIN_ENABLE_EVENT_ENTRY)."""
    env = os.environ if environ is None else environ
    return env.get(FORCE_READ_ONLY_ENV) == "1"


def event_entry_enabled(environ: Optional[Mapping[str, str]] = None) -> bool:
    """True only when MANGOTWIN_ENABLE_EVENT_ENTRY is exactly "1" AND MANGOTWIN_FORCE_READ_ONLY is not "1"."""
    env = os.environ if environ is None else environ
    if force_read_only_enabled(env):
        return False
    return env.get(ENABLE_ENV) == "1"


def require_event_entry_enabled(environ: Optional[Mapping[str, str]] = None) -> None:
    if not event_entry_enabled(environ):
        if force_read_only_enabled(environ):
            raise EventEntryDisabled(
                f"Irrigation-event entry is forced read-only ({FORCE_READ_ONLY_ENV}=1). "
                "Writes are disabled on this deployment."
            )
        raise EventEntryDisabled(
            f"Irrigation-event entry is disabled: this dashboard is read-only. Set {ENABLE_ENV}=1 in a trusted "
            "local environment to record events."
        )


# --- field validation ---------------------------------------------------------------------------------------------------

def validate_event_date(value: Any, today: Optional[dt.date] = None) -> dt.date:
    """A real calendar date (date, datetime, or ISO YYYY-MM-DD text) between the project start and tomorrow (UTC)."""
    if isinstance(value, dt.datetime):
        parsed = value.date()
    elif isinstance(value, dt.date):
        parsed = value
    elif isinstance(value, str):
        try:
            parsed = dt.date.fromisoformat(value.strip())
        except ValueError:
            raise ValueError("Invalid date: expected YYYY-MM-DD.") from None
    else:
        raise ValueError("Invalid date: expected a date or YYYY-MM-DD text.")
    reference = today if today is not None else dt.datetime.now(dt.timezone.utc).date()
    if parsed < MIN_EVENT_DATE:
        raise ValueError(f"Date is before {MIN_EVENT_DATE.isoformat()}; earlier events are not accepted.")
    if parsed > reference + dt.timedelta(days=MAX_FUTURE_DAYS):
        raise ValueError("Date is in the future; events can only be recorded after they happen.")
    return parsed


def validate_event_mm(value: Any) -> float:
    """A finite amount between MIN_EVENT_MM and MAX_EVENT_MM (mm)."""
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ValueError("irrigation_mm must be a number.")
    try:
        amount = float(value)
    except (TypeError, ValueError):
        raise ValueError("irrigation_mm must be a number.") from None
    if not math.isfinite(amount):
        raise ValueError("irrigation_mm must be a finite number.")
    if not MIN_EVENT_MM <= amount <= MAX_EVENT_MM:
        raise ValueError(f"irrigation_mm must be between {MIN_EVENT_MM:g} and {MAX_EVENT_MM:g} mm.")
    return amount


def validate_method(value: Any) -> str:
    """One of APPROVED_METHODS, or empty (unspecified)."""
    text = "" if value is None else str(value).strip().lower()
    if text and text not in APPROVED_METHODS:
        raise ValueError("method must be one of: " + ", ".join(APPROVED_METHODS) + ".")
    return text


def validate_source(value: Any) -> str:
    """One of APPROVED_SOURCES, or empty."""
    text = "" if value is None else str(value).strip().lower()
    if text and text not in APPROVED_SOURCES:
        raise ValueError("source must be one of: " + ", ".join(APPROVED_SOURCES) + ".")
    return text


def sanitize_notes(value: Any) -> str:
    """Single-line text of at most MAX_NOTES_CHARS; control characters become spaces; a leading spreadsheet-formula
    character is neutralised with an apostrophe so the CSV is safe to open in a spreadsheet."""
    if value is None:
        return ""
    if not isinstance(value, str):
        raise ValueError("notes must be text.")
    cleaned = "".join(" " if unicodedata.category(ch) in ("Cc", "Cf", "Zl", "Zp") else ch for ch in value)
    cleaned = " ".join(cleaned.split())
    if len(cleaned) > MAX_NOTES_CHARS:
        raise ValueError(f"notes must be at most {MAX_NOTES_CHARS} characters.")
    if cleaned.startswith(_FORMULA_PREFIXES):
        cleaned = "'" + cleaned
    return cleaned


def validate_commit_message(value: Optional[str]) -> Optional[str]:
    if value is None:
        return None
    if not isinstance(value, str) or "\n" in value or "\r" in value or not value.strip() or len(value) > MAX_COMMIT_MESSAGE_CHARS:
        raise ValueError("commit_message must be one non-empty line of reasonable length.")
    return value.strip()


# --- permitted locations ---------------------------------------------------------------------------------------------------

def check_repo_target(repo: Any, branch: Any, csv_path: Any) -> tuple[str, str, str]:
    """GitHub target must be '<owner>/<repo>', a plain branch name, and a CSV directly under data/manual/."""
    if not isinstance(repo, str) or not _REPO_RE.match(repo) or ".." in repo:
        raise ValueError("repo must look like '<owner>/<repo>'.")
    if not isinstance(branch, str) or not _BRANCH_RE.match(branch) or ".." in branch or branch.endswith(("/", ".lock")):
        raise ValueError("branch is not a valid branch name.")
    if not isinstance(csv_path, str) or not _REPO_CSV_RE.match(csv_path) or ".." in csv_path:
        raise ValueError("csv_path must be a .csv file directly under data/manual/.")
    return repo, branch, csv_path


def check_local_csv_path(path: Any, allowed_dir: "Path | str | None" = None) -> Path:
    """The local events CSV must be a .csv file directly inside the allowed directory and not a symlink."""
    allowed = Path(os.path.realpath(allowed_dir if allowed_dir is not None else ALLOWED_LOCAL_EVENTS_DIR))
    candidate = Path(path)
    if candidate.suffix.lower() != ".csv" or candidate.is_symlink():
        raise ValueError("The events file must be a regular .csv file.")
    resolved = Path(os.path.realpath(candidate))
    if os.path.normcase(str(resolved.parent)) != os.path.normcase(str(allowed)):
        raise ValueError("The events file is not in the permitted location.")
    return candidate


# --- secrets in messages ---------------------------------------------------------------------------------------------------------

def redact(text: Any, *secrets: Optional[str]) -> str:
    """Replace every occurrence of each non-empty secret in ``text`` with '***'."""
    out = str(text)
    for secret in secrets:
        if secret:
            out = out.replace(secret, "***")
    return out
