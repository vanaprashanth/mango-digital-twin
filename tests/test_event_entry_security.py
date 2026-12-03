"""Security regression tests for irrigation-event entry.

The dashboard is read-only by default. Writing needs MANGOTWIN_ENABLE_EVENT_ENTRY=1, which is enforced inside the
persistence functions themselves; all input is validated server-side; the GitHub token comes only from the
environment and is never exposed in results, exceptions or logs. No test here touches the real events file or the
network (GitHub calls are mocked).
"""

from __future__ import annotations

import datetime as dt
import logging
import os
import subprocess
from pathlib import Path
from unittest.mock import MagicMock, patch

import pandas as pd
import pytest
import requests

from src.irrigation import event_guard as guard
from src.irrigation import github_persistence as gh
from src.irrigation import persistence
from src.irrigation.load_irrigation_events import append_irrigation_event, load_irrigation_events, validate_new_event
from src.utils.config import PROJECT_ROOT, get_config

REPO = Path(PROJECT_ROOT)
TOKEN = "ghp_SENTINEL_TOKEN_must_never_appear_anywhere_9f3a"
GOOD_REPO, GOOD_BRANCH, GOOD_CSV = "someowner/somerepo", "master", "data/manual/muthukur_irrigation_events.csv"
TODAY = dt.date(2026, 11, 27)


@pytest.fixture(autouse=True)
def _clean_env(monkeypatch):
    for key in (guard.ENABLE_ENV, guard.FORCE_READ_ONLY_ENV, "GITHUB_TOKEN", "GITHUB_REPO", "GITHUB_BRANCH"):
        monkeypatch.delenv(key, raising=False)


@pytest.fixture
def enabled(monkeypatch, tmp_path):
    """Trusted local environment: entry enabled, local CSV directory = a temp directory."""
    monkeypatch.setenv(guard.ENABLE_ENV, "1")
    monkeypatch.setattr(guard, "ALLOWED_LOCAL_EVENTS_DIR", tmp_path)
    return tmp_path


def _resp(status, data=None):
    r = MagicMock()
    r.status_code = status
    r.json.return_value = data or {}
    return r


# --- the switch -----------------------------------------------------------------------------------------------------------

def test_event_entry_is_disabled_by_default_and_only_exactly_one_enables_it(monkeypatch):
    assert guard.event_entry_enabled() is False
    for value in ("", "0", "true", "yes", "TRUE", "on", "2", " 1", "1 ", "01", "enabled"):
        monkeypatch.setenv(guard.ENABLE_ENV, value)
        assert guard.event_entry_enabled() is False, value
    monkeypatch.setenv(guard.ENABLE_ENV, "1")
    assert guard.event_entry_enabled() is True


@pytest.mark.parametrize("enable_val,force_val,expected", [
    (None, None, False),
    ("0", None, False),
    ("0", "0", False),
    ("0", "1", False),
    (None, "1", False),
    ("1", None, True),
    ("1", "", True),
    ("1", "0", True),
    ("1", "false", True),
    ("1", "1", False),
])
def test_force_read_only_precedence_matrix(monkeypatch, enable_val, force_val, expected):
    if enable_val is not None:
        monkeypatch.setenv(guard.ENABLE_ENV, enable_val)
    if force_val is not None:
        monkeypatch.setenv(guard.FORCE_READ_ONLY_ENV, force_val)
    assert guard.event_entry_enabled() is expected


def test_force_read_only_blocks_writers_and_token_even_when_enable_is_set(enabled, monkeypatch):
    monkeypatch.setenv(guard.FORCE_READ_ONLY_ENV, "1")
    monkeypatch.setenv("GITHUB_TOKEN", TOKEN)
    target = enabled / "events.csv"
    with pytest.raises(guard.EventEntryDisabled):
        append_irrigation_event(target, "2026-11-01", 20.0, "drip", "user_dashboard", "note")
    assert not target.exists()
    with patch("src.irrigation.github_persistence.requests.get") as get, \
            patch("src.irrigation.github_persistence.requests.put") as put:
        with pytest.raises(guard.EventEntryDisabled):
            gh.append_irrigation_event_github(
                GOOD_REPO, GOOD_BRANCH, TOKEN, GOOD_CSV, {"date": "2026-11-01", "irrigation_mm": 20.0}
            )
    get.assert_not_called()
    put.assert_not_called()
    assert persistence.get_github_token() is None


def test_public_dockerfile_enforces_force_read_only():
    dockerfile_text = (REPO / "Dockerfile").read_text(encoding="utf-8")
    assert "MANGOTWIN_FORCE_READ_ONLY=1" in dockerfile_text


# --- the persistence functions enforce it, not just the UI ------------------------------------------------------------------

def test_local_writer_refuses_when_disabled_and_creates_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(guard, "ALLOWED_LOCAL_EVENTS_DIR", tmp_path)
    target = tmp_path / "events.csv"
    with pytest.raises(guard.EventEntryDisabled):
        append_irrigation_event(target, "2026-11-01", 20.0, "drip", "user_dashboard", "note")
    assert list(tmp_path.iterdir()) == []


def test_disabled_check_runs_before_validation_and_before_any_side_effect(tmp_path, monkeypatch):
    monkeypatch.setattr(guard, "ALLOWED_LOCAL_EVENTS_DIR", tmp_path)
    with pytest.raises(guard.EventEntryDisabled):                       # not ValueError: the switch is checked first
        append_irrigation_event(tmp_path / "nested" / "x.csv", "garbage", float("nan"), "weird", "weird", "x" * 9999)
    assert list(tmp_path.iterdir()) == []                               # not even the parent directory was created


def test_github_writer_refuses_when_disabled_with_no_network_activity():
    with patch("src.irrigation.github_persistence.requests.get") as get, \
            patch("src.irrigation.github_persistence.requests.put") as put:
        for event in ({"date": "2026-11-01", "irrigation_mm": 20.0}, {"date": "garbage", "irrigation_mm": -5}):
            with pytest.raises(guard.EventEntryDisabled):
                gh.append_irrigation_event_github(GOOD_REPO, GOOD_BRANCH, TOKEN, GOOD_CSV, event)
    get.assert_not_called()
    put.assert_not_called()


def test_dashboard_handlers_cannot_write_when_disabled(tmp_path):
    from app.sections import irrigation_events as page
    target = tmp_path / "events.csv"
    boom = MagicMock(side_effect=AssertionError("a write function was called while event entry is disabled"))
    with patch.object(page, "append_irrigation_event", boom), \
            patch("src.irrigation.github_persistence.append_irrigation_event_github", boom):
        assert page._handle_local_save(target, dt.date(2026, 11, 1), 20.0, "drip", "n") is False
        assert page._handle_github_save(dt.date(2026, 11, 1), 20.0, "drip", "n",
                                        {"repo": GOOD_REPO, "branch": GOOD_BRANCH, "csv_path": GOOD_CSV}) is False
    boom.assert_not_called()
    assert not target.exists()


def test_the_only_writers_in_the_codebase_are_the_two_guarded_functions():
    """No other module in app/ or src/ can write the events file or call the GitHub write API."""
    offenders = []
    for base in ("app", "src"):
        for f in (REPO / base).rglob("*.py"):
            if "__pycache__" in f.parts:
                continue
            text = f.read_text(encoding="utf-8-sig", errors="ignore")
            rel = f.relative_to(REPO).as_posix()
            if "requests.put" in text or "requests.post" in text or "requests.patch" in text:
                if rel != "src/irrigation/github_persistence.py":
                    offenders.append(("http write", rel))
            if "form_submit_button" in text and rel != "app/sections/irrigation_events.py":
                offenders.append(("form", rel))
    assert offenders == []
    writer_src = (REPO / "src" / "irrigation" / "load_irrigation_events.py").read_text(encoding="utf-8")
    assert writer_src.count("require_event_entry_enabled()") == 1
    gh_src = (REPO / "src" / "irrigation" / "github_persistence.py").read_text(encoding="utf-8")
    assert gh_src.count("require_event_entry_enabled()") == 1


def test_irrigation_events_page_is_read_only_by_default():
    """AppTest: with the switch unset there is no form, no input widget and no save button on the page."""
    from streamlit.testing.v1 import AppTest
    page = (
        "import streamlit as st\n"
        "from app.sections.irrigation_events import render_irrigation_events_page\n"
        "import pandas as pd\n"
        "render_irrigation_events_page(None, 'unused.csv', None)\n"
    )
    at = AppTest.from_string(page, default_timeout=60)
    at.run()
    assert not at.exception, at.exception
    text = " ".join(str(e.value) for e in list(at.info) + list(at.caption) + list(at.markdown) + list(at.warning))
    assert "Read-only" in text and "MANGOTWIN_ENABLE_EVENT_ENTRY=1" in text
    assert not list(at.button) and not list(at.number_input) and not list(at.text_area) and not list(at.selectbox)
    assert not [b for b in at.get("form_submit_button")]


def test_irrigation_events_page_shows_the_form_when_explicitly_enabled(monkeypatch):
    from streamlit.testing.v1 import AppTest
    monkeypatch.setenv(guard.ENABLE_ENV, "1")
    page = ("from app.sections.irrigation_events import render_irrigation_events_page\n"
            "render_irrigation_events_page(None, 'unused.csv', None)\n")
    at = AppTest.from_string(page, default_timeout=60)
    at.run()
    assert not at.exception, at.exception
    assert list(at.number_input) and list(at.text_area)               # form rendered; nothing is submitted here


def test_irrigation_events_page_stays_read_only_when_both_flags_are_set(monkeypatch):
    """AppTest: MANGOTWIN_FORCE_READ_ONLY=1 overrides MANGOTWIN_ENABLE_EVENT_ENTRY=1 on the public dashboard."""
    from streamlit.testing.v1 import AppTest
    monkeypatch.setenv(guard.ENABLE_ENV, "1")
    monkeypatch.setenv(guard.FORCE_READ_ONLY_ENV, "1")
    page = (
        "from app.sections.irrigation_events import render_irrigation_events_page\n"
        "render_irrigation_events_page(None, 'unused.csv', None)\n"
    )
    at = AppTest.from_string(page, default_timeout=60)
    at.run()
    assert not at.exception, at.exception
    text = " ".join(str(e.value) for e in list(at.info) + list(at.caption) + list(at.markdown) + list(at.warning))
    assert "Read-only" in text
    assert not list(at.button) and not list(at.number_input) and not list(at.text_area) and not list(at.selectbox)
    assert not [b for b in at.get("form_submit_button")]


# --- server-side validation -------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("bad", [float("nan"), float("inf"), float("-inf"), 0, 0.0, -1, 0.05, 200.01, 1e12, True, False,
                                 None, "abc", "nan", "inf", [], {}, object()])
def test_amounts_must_be_finite_and_realistic(bad):
    with pytest.raises(ValueError):
        guard.validate_event_mm(bad)


@pytest.mark.parametrize("good,expected", [(0.1, 0.1), (25, 25.0), (200, 200.0), ("25", 25.0), (12.5, 12.5)])
def test_realistic_amounts_are_accepted(good, expected):
    assert guard.validate_event_mm(good) == expected


@pytest.mark.parametrize("bad", ["1900-01-01", "2024-12-31", "2200-01-01", "2026-11-29", "2026-13-40", "not-a-date",
                                 "27/11/2026", "2026-11-27T10:00", "", None, 12345, 20261127, [], 1.5])
def test_dates_must_be_real_and_in_the_allowed_window(bad):
    with pytest.raises(ValueError):
        guard.validate_event_date(bad, today=TODAY)


def test_dates_inside_the_window_are_accepted():
    assert guard.validate_event_date("2025-01-01", today=TODAY) == dt.date(2025, 1, 1)
    assert guard.validate_event_date(TODAY, today=TODAY) == TODAY
    assert guard.validate_event_date(TODAY + dt.timedelta(days=1), today=TODAY)         # farm calendar can be a day ahead
    assert guard.validate_event_date(dt.datetime(2026, 11, 20, 23, 59), today=TODAY) == dt.date(2026, 11, 20)
    assert guard.validate_event_date(" 2026-11-20 ", today=TODAY) == dt.date(2026, 11, 20)


def test_shared_validator_applies_the_new_rules():
    with pytest.raises(ValueError):
        validate_new_event("2026-11-01", float("nan"))
    with pytest.raises(ValueError):
        validate_new_event("1999-01-01", 10.0)
    date, mm = validate_new_event("2026-11-01", 30, today=TODAY)
    assert (date, mm) == (pd.Timestamp("2026-11-01"), 30.0)


def test_methods_and_sources_must_be_approved():
    assert [guard.validate_method(m) for m in ("drip", " Flood ", "", None)] == ["drip", "flood", "", ""]
    assert guard.validate_source("user_dashboard") == "user_dashboard"
    for bad in ("laser", "drip; rm -rf", "=cmd", "x" * 500):
        with pytest.raises(ValueError):
            guard.validate_method(bad)
    for bad in ("admin", "github-actions", "x" * 500):
        with pytest.raises(ValueError):
            guard.validate_source(bad)


@pytest.mark.parametrize("raw,expected", [
    ("pre-flowering top-up", "pre-flowering top-up"),
    ("line one\nline two\r\nthree", "line one line two three"),
    ("tab\tseparated\x00null\x07bell", "tab separated null bell"),
    ("‮RTL override", "RTL override"),
    ("   padded   spaces   ", "padded spaces"),
    ("=HYPERLINK(\"http://x\",\"y\")", "'=HYPERLINK(\"http://x\",\"y\")"),
    ("+cmd|' /C calc'!A0", "'+cmd|' /C calc'!A0"),
    ("-2+3", "'-2+3"),
    ("@SUM(A1)", "'@SUM(A1)"),
    ("", ""),
    (None, ""),
])
def test_notes_are_single_line_and_spreadsheet_safe(raw, expected):
    assert guard.sanitize_notes(raw) == expected


def test_note_length_and_type_limits():
    assert guard.sanitize_notes("x" * guard.MAX_NOTES_CHARS) == "x" * guard.MAX_NOTES_CHARS
    with pytest.raises(ValueError):
        guard.sanitize_notes("x" * (guard.MAX_NOTES_CHARS + 1))
    for bad in (123, ["a"], b"bytes"):
        with pytest.raises(ValueError):
            guard.sanitize_notes(bad)


def test_commit_message_must_be_one_short_line():
    assert guard.validate_commit_message(None) is None
    assert guard.validate_commit_message(" Add event ") == "Add event"
    for bad in ("two\nlines", "", "   ", "x" * 201, 5):
        with pytest.raises(ValueError):
            guard.validate_commit_message(bad)


# --- permitted paths --------------------------------------------------------------------------------------------------------------------

def test_local_csv_must_be_a_regular_csv_directly_inside_the_permitted_directory(tmp_path):
    inside = tmp_path / "events.csv"
    assert guard.check_local_csv_path(inside, allowed_dir=tmp_path) == inside
    (tmp_path / "sub").mkdir()
    for bad in (tmp_path / "events.txt", tmp_path / "sub" / "events.csv", tmp_path.parent / "elsewhere.csv",
                tmp_path / ".." / "escape.csv", tmp_path / "sub" / ".." / ".." / "x.csv", REPO / "data" / "raw" / "x.csv"):
        with pytest.raises(ValueError):
            guard.check_local_csv_path(bad, allowed_dir=tmp_path)


def test_local_csv_symlink_is_refused(tmp_path):
    real = tmp_path / "real.csv"
    real.write_text("date,irrigation_mm,method,source,notes\n")
    link = tmp_path / "link.csv"
    try:
        os.symlink(real, link)
    except (OSError, NotImplementedError):
        pytest.skip("symbolic links are not available here")
    with pytest.raises(ValueError):
        guard.check_local_csv_path(link, allowed_dir=tmp_path)


def test_path_errors_do_not_reveal_the_path(tmp_path):
    with pytest.raises(ValueError) as exc:
        guard.check_local_csv_path(tmp_path.parent / "secret_location.csv", allowed_dir=tmp_path)
    assert "secret_location" not in str(exc.value) and str(tmp_path) not in str(exc.value)


@pytest.mark.parametrize("repo,branch,path", [
    ("a/b/../../c", GOOD_BRANCH, GOOD_CSV), ("no-slash", GOOD_BRANCH, GOOD_CSV), ("owner/re po", GOOD_BRANCH, GOOD_CSV),
    ("owner/repo/extra", GOOD_BRANCH, GOOD_CSV), (GOOD_REPO, "../main", GOOD_CSV), (GOOD_REPO, "feat..x", GOOD_CSV),
    (GOOD_REPO, "bad branch", GOOD_CSV), (GOOD_REPO, "", GOOD_CSV),
    (GOOD_REPO, GOOD_BRANCH, "data/manual/../../.github/workflows/x.csv"), (GOOD_REPO, GOOD_BRANCH, "data/raw/x.csv"),
    (GOOD_REPO, GOOD_BRANCH, "/etc/passwd"), (GOOD_REPO, GOOD_BRANCH, "data/manual/sub/x.csv"),
    (GOOD_REPO, GOOD_BRANCH, "data/manual/x.txt"), (GOOD_REPO, GOOD_BRANCH, "data\\manual\\x.csv"),
    (GOOD_REPO, GOOD_BRANCH, ".github/workflows/daily-data-refresh.yml"), (None, GOOD_BRANCH, GOOD_CSV),
])
def test_github_target_must_be_the_permitted_events_csv(repo, branch, path):
    with pytest.raises(ValueError):
        guard.check_repo_target(repo, branch, path)


def test_the_configured_events_file_is_a_permitted_github_target():
    cfg = get_config()
    rel = Path(cfg.path("irrigation_events_csv")).relative_to(REPO).as_posix()
    assert guard.check_repo_target(GOOD_REPO, GOOD_BRANCH, rel)
    assert guard.check_local_csv_path(cfg.path("irrigation_events_csv")) == cfg.path("irrigation_events_csv")


def test_bad_github_target_is_rejected_without_any_network_call(enabled):
    with patch("src.irrigation.github_persistence.requests.get") as get, \
            patch("src.irrigation.github_persistence.requests.put") as put:
        for path in ("data/manual/../../.github/workflows/x.csv", "data/raw/x.csv", "/etc/passwd"):
            result = gh.append_irrigation_event_github(GOOD_REPO, GOOD_BRANCH, TOKEN, path,
                                                       {"date": "2026-11-01", "irrigation_mm": 20.0})
            assert result["success"] is False and TOKEN not in str(result)
    get.assert_not_called()
    put.assert_not_called()


# --- enabled behaviour ------------------------------------------------------------------------------------------------------------------

def test_local_writer_works_when_enabled_and_sanitises_what_it_stores(enabled):
    target = enabled / "events.csv"
    append_irrigation_event(target, "2026-11-01", 25.0, "Drip", "user_dashboard", "line\nbreak =cmd")
    df = pd.read_csv(target, dtype=str, keep_default_na=False)
    assert df.iloc[0].to_dict() == {"date": "2026-11-01", "irrigation_mm": "25.0", "method": "drip",
                                    "source": "user_dashboard", "notes": "line break =cmd"}
    append_irrigation_event(target, "2026-11-02", 10, "flood", "manual", "=1+1")
    assert pd.read_csv(target, dtype=str, keep_default_na=False).iloc[1]["notes"] == "'=1+1"


@pytest.mark.parametrize("kwargs", [
    {"date": "2026-11-01", "irrigation_mm": float("nan")}, {"date": "2026-11-01", "irrigation_mm": 1e9},
    {"date": "1900-01-01", "irrigation_mm": 10}, {"date": "2026-11-01", "irrigation_mm": 10, "method": "laser"},
    {"date": "2026-11-01", "irrigation_mm": 10, "source": "attacker"}, {"date": "2026-11-01", "irrigation_mm": 10, "notes": "x" * 400},
])
def test_invalid_input_is_rejected_by_the_writer_even_when_enabled(enabled, kwargs):
    target = enabled / "events.csv"
    with pytest.raises(ValueError):
        append_irrigation_event(target, **kwargs)
    assert not target.exists()


def test_local_writer_refuses_a_path_outside_the_permitted_directory(enabled):
    with pytest.raises(ValueError):
        append_irrigation_event(enabled.parent / "outside.csv", "2026-11-01", 10.0)
    assert not (enabled.parent / "outside.csv").exists()


def test_github_writer_commits_a_sanitised_row_when_enabled(enabled):
    existing = "date,irrigation_mm,method,source,notes\n2026-10-01,10.0,drip,manual,old row\n"
    import base64
    get_resp = _resp(200, {"content": base64.b64encode(existing.encode()).decode(), "sha": "abc"})
    put_resp = _resp(201, {"commit": {"html_url": "https://github.com/x/y/commit/1"}})
    with patch("src.irrigation.github_persistence.requests.get", return_value=get_resp), \
            patch("src.irrigation.github_persistence.requests.put", return_value=put_resp) as put:
        result = gh.append_irrigation_event_github(GOOD_REPO, GOOD_BRANCH, TOKEN, GOOD_CSV,
                                                   {"date": "2026-11-01", "irrigation_mm": 20, "method": "drip",
                                                    "source": "user_dashboard", "notes": "@evil\nnote"})
    assert result["success"] is True and TOKEN not in str(result)
    sent = put.call_args.kwargs["json"]
    committed = base64.b64decode(sent["content"]).decode()
    assert "old row" in committed and "2026-11-01,20.0,drip,user_dashboard,'@evil note" in committed
    assert sent["branch"] == GOOD_BRANCH and sent["sha"] == "abc"
    assert TOKEN not in str(sent)                                       # the token is only ever in the request headers
    assert put.call_args.kwargs["headers"]["Authorization"] == f"Bearer {TOKEN}"


# --- credentials: environment only, never exposed ------------------------------------------------------------------------------------

def test_token_is_never_read_from_the_config_file(monkeypatch):
    cfg = {"irrigation_persistence_mode": "github_csv", "github": {"token": "cfg-token-value", "repo": GOOD_REPO}}
    monkeypatch.setenv(guard.ENABLE_ENV, "1")
    assert persistence.get_github_token(cfg) is None
    assert persistence.is_github_persistence_enabled(cfg) is False
    settings = persistence.get_github_persistence_settings(cfg)
    assert settings["token_present"] is False and settings["enabled"] is False and settings["config_token_ignored"] is True
    assert "cfg-token-value" not in str(settings)
    monkeypatch.setenv("GITHUB_TOKEN", TOKEN)
    assert persistence.get_github_token(cfg) == TOKEN                   # the environment wins, the config value is unused


def test_token_is_withheld_while_event_entry_is_disabled(monkeypatch):
    monkeypatch.setenv("GITHUB_TOKEN", TOKEN)
    assert persistence.get_github_token() is None
    monkeypatch.setenv(guard.ENABLE_ENV, "1")
    assert persistence.get_github_token() == TOKEN
    monkeypatch.setenv("GITHUB_TOKEN", "   ")
    assert persistence.get_github_token() is None


def test_settings_never_contain_the_token_and_report_entry_state(monkeypatch):
    monkeypatch.setenv("GITHUB_TOKEN", TOKEN)
    monkeypatch.setenv("GITHUB_REPO", GOOD_REPO)
    cfg = {"irrigation_persistence_mode": "github_csv"}
    settings = persistence.get_github_persistence_settings(cfg)
    assert settings["enabled"] is True and settings["entry_enabled"] is False and settings["token_present"] is True
    assert TOKEN not in str(settings) and TOKEN not in repr(settings)


def test_the_committed_config_holds_no_token():
    import re
    import yaml
    text = (REPO / "configs" / "config.yaml").read_text(encoding="utf-8")
    cfg = yaml.safe_load(text)
    assert "github" not in cfg                                          # no github: {token: ...} section exists
    assert not re.search(r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|gho_|ghs_", text)   # no token-shaped value


@pytest.mark.parametrize("failure", ["http_401", "http_500", "network", "weird_exception_with_token", "put_network",
                                     "bad_json", "weird_put_exception"])
def test_the_token_never_appears_in_results_exceptions_logs_or_output(enabled, caplog, capsys, failure):
    caplog.set_level(logging.DEBUG)
    event = {"date": "2026-11-01", "irrigation_mm": 20.0, "method": "drip", "source": "user_dashboard", "notes": "n"}
    ok_get = _resp(200, {"content": "", "sha": "s"})
    if failure == "http_401":
        get, put = patch("src.irrigation.github_persistence.requests.get", return_value=_resp(401, {"message": TOKEN})), None
    elif failure == "http_500":
        get, put = patch("src.irrigation.github_persistence.requests.get", return_value=ok_get), \
            patch("src.irrigation.github_persistence.requests.put", return_value=_resp(500, {"message": TOKEN}))
    elif failure == "network":
        get, put = patch("src.irrigation.github_persistence.requests.get",
                         side_effect=requests.exceptions.ConnectionError(f"failed for Bearer {TOKEN}")), None
    elif failure == "weird_exception_with_token":
        get, put = patch("src.irrigation.github_persistence.requests.get", side_effect=RuntimeError(f"boom {TOKEN}")), None
    elif failure == "put_network":
        get, put = patch("src.irrigation.github_persistence.requests.get", return_value=ok_get), \
            patch("src.irrigation.github_persistence.requests.put",
                  side_effect=requests.exceptions.Timeout(f"timeout Bearer {TOKEN}"))
    elif failure == "bad_json":
        bad = _resp(200)
        bad.json.side_effect = ValueError(f"bad json {TOKEN}")
        get, put = patch("src.irrigation.github_persistence.requests.get", return_value=bad), None
    else:
        get, put = patch("src.irrigation.github_persistence.requests.get", return_value=ok_get), \
            patch("src.irrigation.github_persistence.requests.put", side_effect=RuntimeError(f"boom {TOKEN}"))
    with get:
        if put is not None:
            with put:
                result = gh.append_irrigation_event_github(GOOD_REPO, GOOD_BRANCH, TOKEN, GOOD_CSV, event)
        else:
            result = gh.append_irrigation_event_github(GOOD_REPO, GOOD_BRANCH, TOKEN, GOOD_CSV, event)
    assert result["success"] is False
    out = capsys.readouterr()
    for haystack in (str(result), repr(result), caplog.text, out.out, out.err):
        assert TOKEN not in haystack


def test_validation_errors_do_not_echo_submitted_values(enabled):
    for kwargs in ({"method": TOKEN}, {"source": TOKEN}, {"notes": TOKEN * 20}):
        with pytest.raises(ValueError) as exc:
            gh.build_irrigation_event_row("2026-11-01", 20.0, **kwargs)
        assert TOKEN not in str(exc.value)
    with pytest.raises(ValueError) as exc:
        guard.validate_event_date(TOKEN)
    assert TOKEN not in str(exc.value)


def test_redact_helper():
    assert guard.redact(f"x {TOKEN} y", TOKEN, None, "") == "x *** y"
    assert guard.redact("nothing", TOKEN) == "nothing"


# --- backward compatibility and scope -------------------------------------------------------------------------------------------------------

def test_existing_historical_records_are_still_read_unchanged(tmp_path):
    """The loader is untouched: rows that would be refused as NEW events (old date, big amount, free-form method)
    are still read exactly as before."""
    p = tmp_path / "historical.csv"
    p.write_text("date,irrigation_mm,method,source,notes\n"
                 "2019-05-01,350.0,furrow,farmer,=legacy note\n2026-08-21,1.0,manual,user_dashboard,GitHub persistence test\n",
                 encoding="utf-8")
    df = load_irrigation_events(p)
    assert len(df) == 2 and df["irrigation_mm"].tolist() == [350.0, 1.0] and df.iloc[0]["method"] == "furrow"


def test_the_existing_single_event_and_the_science_code_are_untouched():
    events = load_irrigation_events(get_config().path("irrigation_events_csv"))
    assert len(events) == 1 and float(events.iloc[0]["irrigation_mm"]) == 1.0       # the artificial 1 mm event is still there
    for path in ("data/manual", "src/water_balance", "src/advisory", "src/risk", "src/ml", "src/cloud",
                 ".github", "configs/config.yaml", "Dockerfile.pipeline", "cloudbuild.pipeline.yaml",
                 "requirements.txt", "requirements-cloud.txt"):
        assert subprocess.run(["git", "-C", str(REPO), "diff", "--quiet", "HEAD", "--", path]).returncode == 0, path
