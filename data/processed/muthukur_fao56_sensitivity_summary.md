# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-12-09
- **Number of days:** 708
- **Parameter grid:** 4 root-depth × 3 depletion-fraction × 3 Kc-multiplier = **36 scenarios**

### Baseline scenario

| Parameter | Baseline value |
|---|---|
| Root depth | 1.2 m |
| Depletion fraction *p* | 0.50 |
| Kc multiplier | 1.00 |
| TAW | 151.7 mm |
| RAW | 75.8 mm |
| Mean ET0 | 4.90 mm/day |
| Mean ETc | 3.61 mm/day |
| Mean root-zone depletion | 99.6 mm |
| High-stress days | 404 (57.1%) |
| Medium-stress days | 50 |
| Low-stress days | 254 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.61 | 65.8 | 409 (57.8%) | +5.00 |
| **1.0** | 126 | 63 | 3.61 | 82.7 | 403 (56.9%) | -1.00 |
| **1.2** | 152 | 76 | 3.61 | 99.6 | 404 (57.1%) | +0.00 |
| **1.5** | 190 | 95 | 3.61 | 125.3 | 410 (57.9%) | +6.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 99.6 | 430 (60.7%) | +26.00 |
| **0.50** | 76 | 99.6 | 404 (57.1%) | +0.00 |
| **0.60** | 91 | 99.6 | 382 (54.0%) | -22.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.25 | -0.36 mm/d | 96.3 | 388 (54.8%) | -16.00 |
| **1.00** | 3.61 | +0.00 mm/d | 99.6 | 404 (57.1%) | +0.00 |
| **1.10** | 3.97 | +0.36 mm/d | 102.9 | 425 (60.0%) | +21.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.2 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **442** (62.4%)
- Mean ETc: 3.97 mm/day
- Mean depletion: 102.9 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (51.7%)
- Mean ETc: 3.25 mm/day
- Mean depletion: 121.1 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.25 | 63.9 | 408 | 57.6% | -0.36 | -35.64 | +4.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.61 | 65.8 | 418 | 59.0% | +0.00 | -33.71 | +14.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 3.97 | 68.0 | 431 | 60.9% | +0.36 | -31.58 | +27.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.25 | 63.9 | 397 | 56.1% | -0.36 | -35.64 | -7.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.61 | 65.8 | 409 | 57.8% | +0.00 | -33.71 | +5.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 3.97 | 68.0 | 419 | 59.2% | +0.36 | -31.58 | +15.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.25 | 63.9 | 383 | 54.1% | -0.36 | -35.64 | -21.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.61 | 65.8 | 396 | 55.9% | +0.00 | -33.71 | -8.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 3.97 | 68.0 | 409 | 57.8% | +0.36 | -31.58 | +5.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.25 | 79.9 | 408 | 57.6% | -0.36 | -19.63 | +4.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.61 | 82.7 | 423 | 59.8% | +0.00 | -16.85 | +19.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 3.97 | 85.5 | 440 | 62.1% | +0.36 | -14.11 | +36.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.25 | 79.9 | 393 | 55.5% | -0.36 | -19.63 | -11.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.61 | 82.7 | 403 | 56.9% | +0.00 | -16.85 | -1.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 3.97 | 85.5 | 417 | 58.9% | +0.36 | -14.11 | +13.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.25 | 79.9 | 376 | 53.1% | -0.36 | -19.63 | -28.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.61 | 82.7 | 392 | 55.4% | +0.00 | -16.85 | -12.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 3.97 | 85.5 | 402 | 56.8% | +0.36 | -14.11 | -2.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.25 | 96.3 | 410 | 57.9% | -0.36 | -3.28 | +6.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.61 | 99.6 | 430 | 60.7% | +0.00 | +0.00 | +26.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 3.97 | 102.9 | 442 | 62.4% | +0.36 | +3.39 | +38.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.25 | 96.3 | 388 | 54.8% | -0.36 | -3.28 | -16.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.61 | 99.6 | 404 | 57.1% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 3.97 | 102.9 | 425 | 60.0% | +0.36 | +3.39 | +21.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.25 | 96.3 | 370 | 52.3% | -0.36 | -3.28 | -34.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.61 | 99.6 | 382 | 54.0% | +0.00 | +0.00 | -22.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 3.97 | 102.9 | 399 | 56.4% | +0.36 | +3.39 | -5.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.25 | 121.1 | 415 | 58.6% | -0.36 | +21.54 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.61 | 125.3 | 429 | 60.6% | +0.00 | +25.77 | +25.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 3.97 | 130.1 | 439 | 62.0% | +0.36 | +30.59 | +35.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.25 | 121.1 | 394 | 55.6% | -0.36 | +21.54 | -10.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.61 | 125.3 | 410 | 57.9% | +0.00 | +25.77 | +6.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 3.97 | 130.1 | 422 | 59.6% | +0.36 | +30.59 | +18.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.25 | 121.1 | 366 | 51.7% | -0.36 | +21.54 | -38.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.61 | 125.3 | 384 | 54.2% | +0.00 | +25.77 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 3.97 | 130.1 | 402 | 56.8% | +0.36 | +30.59 | -2.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._