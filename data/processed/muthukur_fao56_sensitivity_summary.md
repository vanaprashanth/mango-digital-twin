# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-12-27
- **Number of days:** 726
- **Parameter grid:** 4 root-depth × 3 depletion-fraction × 3 Kc-multiplier = **36 scenarios**

### Baseline scenario

| Parameter | Baseline value |
|---|---|
| Root depth | 1.2 m |
| Depletion fraction *p* | 0.50 |
| Kc multiplier | 1.00 |
| TAW | 151.7 mm |
| RAW | 75.8 mm |
| Mean ET0 | 4.86 mm/day |
| Mean ETc | 3.58 mm/day |
| Mean root-zone depletion | 100.9 mm |
| High-stress days | 403 (55.5%) |
| Medium-stress days | 60 |
| Low-stress days | 263 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.58 | 67.2 | 419 (57.7%) | +16.00 |
| **1.0** | 126 | 63 | 3.58 | 83.6 | 403 (55.5%) | +0.00 |
| **1.2** | 152 | 76 | 3.58 | 100.9 | 403 (55.5%) | +0.00 |
| **1.5** | 190 | 95 | 3.58 | 128.0 | 413 (56.9%) | +10.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 100.9 | 432 (59.5%) | +29.00 |
| **0.50** | 76 | 100.9 | 403 (55.5%) | +0.00 |
| **0.60** | 91 | 100.9 | 382 (52.6%) | -21.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.22 | -0.36 mm/d | 96.4 | 388 (53.4%) | -15.00 |
| **1.00** | 3.58 | +0.00 mm/d | 100.9 | 403 (55.5%) | +0.00 |
| **1.10** | 3.94 | +0.36 mm/d | 105.4 | 433 (59.6%) | +30.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.5 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **459** (63.2%)
- Mean ETc: 3.94 mm/day
- Mean depletion: 133.3 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (50.4%)
- Mean ETc: 3.22 mm/day
- Mean depletion: 122.9 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.22 | 64.7 | 414 | 57.0% | -0.36 | -36.18 | +11.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.58 | 67.2 | 431 | 59.4% | +0.00 | -33.73 | +28.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 3.94 | 69.8 | 449 | 61.9% | +0.36 | -31.11 | +46.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.22 | 64.7 | 400 | 55.1% | -0.36 | -36.18 | -3.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.58 | 67.2 | 419 | 57.7% | +0.00 | -33.73 | +16.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 3.94 | 69.8 | 434 | 59.8% | +0.36 | -31.11 | +31.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.22 | 64.7 | 383 | 52.8% | -0.36 | -36.18 | -20.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.58 | 67.2 | 403 | 55.5% | +0.00 | -33.73 | +0.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 3.94 | 69.8 | 422 | 58.1% | +0.36 | -31.11 | +19.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.22 | 80.4 | 408 | 56.2% | -0.36 | -20.56 | +5.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.58 | 83.6 | 426 | 58.7% | +0.00 | -17.29 | +23.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 3.94 | 86.9 | 450 | 62.0% | +0.36 | -14.07 | +47.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.22 | 80.4 | 393 | 54.1% | -0.36 | -20.56 | -10.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.58 | 83.6 | 403 | 55.5% | +0.00 | -17.29 | +0.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 3.94 | 86.9 | 424 | 58.4% | +0.36 | -14.07 | +21.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.22 | 80.4 | 376 | 51.8% | -0.36 | -20.56 | -27.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.58 | 83.6 | 392 | 54.0% | +0.00 | -17.29 | -11.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 3.94 | 86.9 | 405 | 55.8% | +0.36 | -14.07 | +2.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.22 | 96.4 | 410 | 56.5% | -0.36 | -4.54 | +7.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.58 | 100.9 | 432 | 59.5% | +0.00 | +0.00 | +29.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 3.94 | 105.4 | 456 | 62.8% | +0.36 | +4.48 | +53.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.22 | 96.4 | 388 | 53.4% | -0.36 | -4.54 | -15.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.58 | 100.9 | 403 | 55.5% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 3.94 | 105.4 | 433 | 59.6% | +0.36 | +4.48 | +30.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.22 | 96.4 | 370 | 51.0% | -0.36 | -4.54 | -33.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.58 | 100.9 | 382 | 52.6% | +0.00 | +0.00 | -21.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 3.94 | 105.4 | 404 | 55.6% | +0.36 | +4.48 | +1.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.22 | 122.9 | 414 | 57.0% | -0.36 | +21.99 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.58 | 128.0 | 438 | 60.3% | +0.00 | +27.05 | +35.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 3.94 | 133.3 | 459 | 63.2% | +0.36 | +32.43 | +56.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.22 | 122.9 | 394 | 54.3% | -0.36 | +21.99 | -9.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.58 | 128.0 | 413 | 56.9% | +0.00 | +27.05 | +10.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 3.94 | 133.3 | 437 | 60.2% | +0.36 | +32.43 | +34.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.22 | 122.9 | 366 | 50.4% | -0.36 | +21.99 | -37.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.58 | 128.0 | 383 | 52.8% | +0.00 | +27.05 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 3.94 | 133.3 | 410 | 56.5% | +0.36 | +32.43 | +7.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._