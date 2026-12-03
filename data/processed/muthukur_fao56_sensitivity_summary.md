# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-11-27
- **Number of days:** 696
- **Parameter grid:** 4 root-depth × 3 depletion-fraction × 3 Kc-multiplier = **36 scenarios**

### Baseline scenario

| Parameter | Baseline value |
|---|---|
| Root depth | 1.2 m |
| Depletion fraction *p* | 0.50 |
| Kc multiplier | 1.00 |
| TAW | 151.7 mm |
| RAW | 75.8 mm |
| Mean ET0 | 4.93 mm/day |
| Mean ETc | 3.64 mm/day |
| Mean root-zone depletion | 101.1 mm |
| High-stress days | 403 (57.9%) |
| Medium-stress days | 51 |
| Low-stress days | 242 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.64 | 66.8 | 409 (58.8%) | +6.00 |
| **1.0** | 126 | 63 | 3.64 | 84.0 | 403 (57.9%) | +0.00 |
| **1.2** | 152 | 76 | 3.64 | 101.1 | 403 (57.9%) | +0.00 |
| **1.5** | 190 | 95 | 3.64 | 127.3 | 409 (58.8%) | +6.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 101.1 | 429 (61.6%) | +26.00 |
| **0.50** | 76 | 101.1 | 403 (57.9%) | +0.00 |
| **0.60** | 91 | 101.1 | 382 (54.9%) | -21.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.27 | -0.36 mm/d | 97.8 | 388 (55.8%) | -15.00 |
| **1.00** | 3.64 | +0.00 mm/d | 101.1 | 403 (57.9%) | +0.00 |
| **1.10** | 4.00 | +0.36 mm/d | 104.5 | 424 (60.9%) | +21.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.2 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **442** (63.5%)
- Mean ETc: 4.00 mm/day
- Mean depletion: 104.5 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (52.6%)
- Mean ETc: 3.27 mm/day
- Mean depletion: 123.0 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.27 | 64.9 | 408 | 58.6% | -0.36 | -36.22 | +5.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.64 | 66.8 | 418 | 60.1% | +0.00 | -34.28 | +15.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 4.00 | 69.0 | 431 | 61.9% | +0.36 | -32.13 | +28.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.27 | 64.9 | 397 | 57.0% | -0.36 | -36.22 | -6.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.64 | 66.8 | 409 | 58.8% | +0.00 | -34.28 | +6.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 4.00 | 69.0 | 419 | 60.2% | +0.36 | -32.13 | +16.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.27 | 64.9 | 383 | 55.0% | -0.36 | -36.22 | -20.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.64 | 66.8 | 396 | 56.9% | +0.00 | -34.28 | -7.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 4.00 | 69.0 | 409 | 58.8% | +0.36 | -32.13 | +6.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.27 | 81.1 | 408 | 58.6% | -0.36 | -19.94 | +5.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.64 | 84.0 | 422 | 60.6% | +0.00 | -17.13 | +19.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 4.00 | 86.7 | 439 | 63.1% | +0.36 | -14.36 | +36.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.27 | 81.1 | 393 | 56.5% | -0.36 | -19.94 | -10.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.64 | 84.0 | 403 | 57.9% | +0.00 | -17.13 | +0.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 4.00 | 86.7 | 416 | 59.8% | +0.36 | -14.36 | +13.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.27 | 81.1 | 376 | 54.0% | -0.36 | -19.94 | -27.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.64 | 84.0 | 392 | 56.3% | +0.00 | -17.13 | -11.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 4.00 | 86.7 | 402 | 57.8% | +0.36 | -14.36 | -1.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.27 | 97.8 | 410 | 58.9% | -0.36 | -3.30 | +7.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.64 | 101.1 | 429 | 61.6% | +0.00 | +0.00 | +26.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 4.00 | 104.5 | 442 | 63.5% | +0.36 | +3.40 | +39.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.27 | 97.8 | 388 | 55.8% | -0.36 | -3.30 | -15.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.64 | 101.1 | 403 | 57.9% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 4.00 | 104.5 | 424 | 60.9% | +0.36 | +3.40 | +21.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.27 | 97.8 | 370 | 53.2% | -0.36 | -3.30 | -33.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.64 | 101.1 | 382 | 54.9% | +0.00 | +0.00 | -21.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 4.00 | 104.5 | 399 | 57.3% | +0.36 | +3.40 | -4.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.27 | 123.0 | 414 | 59.5% | -0.36 | +21.91 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.64 | 127.3 | 429 | 61.6% | +0.00 | +26.19 | +26.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 4.00 | 131.9 | 439 | 63.1% | +0.36 | +30.85 | +36.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.27 | 123.0 | 393 | 56.5% | -0.36 | +21.91 | -10.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.64 | 127.3 | 409 | 58.8% | +0.00 | +26.19 | +6.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 4.00 | 131.9 | 422 | 60.6% | +0.36 | +30.85 | +19.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.27 | 123.0 | 366 | 52.6% | -0.36 | +21.91 | -37.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.64 | 127.3 | 383 | 55.0% | +0.00 | +26.19 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 4.00 | 131.9 | 401 | 57.6% | +0.36 | +30.85 | -2.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._