# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-11-29
- **Number of days:** 698
- **Parameter grid:** 4 root-depth × 3 depletion-fraction × 3 Kc-multiplier = **36 scenarios**

### Baseline scenario

| Parameter | Baseline value |
|---|---|
| Root depth | 1.2 m |
| Depletion fraction *p* | 0.50 |
| Kc multiplier | 1.00 |
| TAW | 151.7 mm |
| RAW | 75.8 mm |
| Mean ET0 | 4.92 mm/day |
| Mean ETc | 3.63 mm/day |
| Mean root-zone depletion | 100.8 mm |
| High-stress days | 403 (57.7%) |
| Medium-stress days | 51 |
| Low-stress days | 244 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.63 | 66.6 | 409 (58.6%) | +6.00 |
| **1.0** | 126 | 63 | 3.63 | 83.7 | 403 (57.7%) | +0.00 |
| **1.2** | 152 | 76 | 3.63 | 100.8 | 403 (57.7%) | +0.00 |
| **1.5** | 190 | 95 | 3.63 | 126.9 | 409 (58.6%) | +6.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 100.8 | 429 (61.5%) | +26.00 |
| **0.50** | 76 | 100.8 | 403 (57.7%) | +0.00 |
| **0.60** | 91 | 100.8 | 382 (54.7%) | -21.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.27 | -0.36 mm/d | 97.5 | 388 (55.6%) | -15.00 |
| **1.00** | 3.63 | +0.00 mm/d | 100.8 | 403 (57.7%) | +0.00 |
| **1.10** | 3.99 | +0.36 mm/d | 104.2 | 424 (60.7%) | +21.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.2 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **442** (63.3%)
- Mean ETc: 3.99 mm/day
- Mean depletion: 104.2 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (52.4%)
- Mean ETc: 3.27 mm/day
- Mean depletion: 122.6 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.27 | 64.7 | 408 | 58.5% | -0.36 | -36.11 | +5.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.63 | 66.6 | 418 | 59.9% | +0.00 | -34.18 | +15.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 3.99 | 68.8 | 431 | 61.8% | +0.36 | -32.04 | +28.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.27 | 64.7 | 397 | 56.9% | -0.36 | -36.11 | -6.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.63 | 66.6 | 409 | 58.6% | +0.00 | -34.18 | +6.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 3.99 | 68.8 | 419 | 60.0% | +0.36 | -32.04 | +16.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.27 | 64.7 | 383 | 54.9% | -0.36 | -36.11 | -20.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.63 | 66.6 | 396 | 56.7% | +0.00 | -34.18 | -7.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 3.99 | 68.8 | 409 | 58.6% | +0.36 | -32.04 | +6.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.27 | 80.9 | 408 | 58.5% | -0.36 | -19.88 | +5.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.63 | 83.7 | 422 | 60.5% | +0.00 | -17.08 | +19.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 3.99 | 86.5 | 439 | 62.9% | +0.36 | -14.32 | +36.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.27 | 80.9 | 393 | 56.3% | -0.36 | -19.88 | -10.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.63 | 83.7 | 403 | 57.7% | +0.00 | -17.08 | +0.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 3.99 | 86.5 | 416 | 59.6% | +0.36 | -14.32 | +13.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.27 | 80.9 | 376 | 53.9% | -0.36 | -19.88 | -27.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.63 | 83.7 | 392 | 56.2% | +0.00 | -17.08 | -11.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 3.99 | 86.5 | 402 | 57.6% | +0.36 | -14.32 | -1.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.27 | 97.5 | 410 | 58.7% | -0.36 | -3.29 | +7.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.63 | 100.8 | 429 | 61.5% | +0.00 | +0.00 | +26.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 3.99 | 104.2 | 442 | 63.3% | +0.36 | +3.39 | +39.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.27 | 97.5 | 388 | 55.6% | -0.36 | -3.29 | -15.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.63 | 100.8 | 403 | 57.7% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 3.99 | 104.2 | 424 | 60.7% | +0.36 | +3.39 | +21.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.27 | 97.5 | 370 | 53.0% | -0.36 | -3.29 | -33.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.63 | 100.8 | 382 | 54.7% | +0.00 | +0.00 | -21.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 3.99 | 104.2 | 399 | 57.2% | +0.36 | +3.39 | -4.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.27 | 122.6 | 414 | 59.3% | -0.36 | +21.85 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.63 | 126.9 | 429 | 61.5% | +0.00 | +26.11 | +26.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 3.99 | 131.6 | 439 | 62.9% | +0.36 | +30.79 | +36.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.27 | 122.6 | 393 | 56.3% | -0.36 | +21.85 | -10.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.63 | 126.9 | 409 | 58.6% | +0.00 | +26.11 | +6.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 3.99 | 131.6 | 422 | 60.5% | +0.36 | +30.79 | +19.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.27 | 122.6 | 366 | 52.4% | -0.36 | +21.85 | -37.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.63 | 126.9 | 383 | 54.9% | +0.00 | +26.11 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 3.99 | 131.6 | 401 | 57.5% | +0.36 | +30.79 | -2.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._