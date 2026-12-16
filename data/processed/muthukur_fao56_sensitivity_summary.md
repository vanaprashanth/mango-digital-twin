# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-12-11
- **Number of days:** 710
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
| Mean root-zone depletion | 101.2 mm |
| High-stress days | 404 (56.9%) |
| Medium-stress days | 50 |
| Low-stress days | 256 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.61 | 67.0 | 409 (57.6%) | +5.00 |
| **1.0** | 126 | 63 | 3.61 | 83.8 | 403 (56.8%) | -1.00 |
| **1.2** | 152 | 76 | 3.61 | 101.2 | 404 (56.9%) | +0.00 |
| **1.5** | 190 | 95 | 3.61 | 128.0 | 410 (57.8%) | +6.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 101.2 | 430 (60.6%) | +26.00 |
| **0.50** | 76 | 101.2 | 404 (56.9%) | +0.00 |
| **0.60** | 91 | 101.2 | 382 (53.8%) | -22.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.25 | -0.36 mm/d | 97.1 | 388 (54.6%) | -16.00 |
| **1.00** | 3.61 | +0.00 mm/d | 101.2 | 404 (56.9%) | +0.00 |
| **1.10** | 3.97 | +0.36 mm/d | 105.2 | 425 (59.9%) | +21.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.2 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **442** (62.2%)
- Mean ETc: 3.97 mm/day
- Mean depletion: 105.2 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (51.5%)
- Mean ETc: 3.25 mm/day
- Mean depletion: 123.3 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.25 | 64.8 | 408 | 57.5% | -0.36 | -36.38 | +4.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.61 | 67.0 | 418 | 58.9% | +0.00 | -34.16 | +14.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 3.97 | 69.4 | 433 | 61.0% | +0.36 | -31.75 | +29.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.25 | 64.8 | 397 | 55.9% | -0.36 | -36.38 | -7.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.61 | 67.0 | 409 | 57.6% | +0.00 | -34.16 | +5.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 3.97 | 69.4 | 419 | 59.0% | +0.36 | -31.75 | +15.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.25 | 64.8 | 383 | 53.9% | -0.36 | -36.38 | -21.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.61 | 67.0 | 396 | 55.8% | +0.00 | -34.16 | -8.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 3.97 | 69.4 | 409 | 57.6% | +0.36 | -31.75 | +5.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.25 | 80.8 | 408 | 57.5% | -0.36 | -20.41 | +4.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.61 | 83.8 | 423 | 59.6% | +0.00 | -17.35 | +19.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 3.97 | 86.9 | 440 | 62.0% | +0.36 | -14.33 | +36.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.25 | 80.8 | 393 | 55.4% | -0.36 | -20.41 | -11.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.61 | 83.8 | 403 | 56.8% | +0.00 | -17.35 | -1.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 3.97 | 86.9 | 417 | 58.7% | +0.36 | -14.33 | +13.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.25 | 80.8 | 376 | 53.0% | -0.36 | -20.41 | -28.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.61 | 83.8 | 392 | 55.2% | +0.00 | -17.35 | -12.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 3.97 | 86.9 | 402 | 56.6% | +0.36 | -14.33 | -2.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.25 | 97.1 | 410 | 57.8% | -0.36 | -4.11 | +6.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.61 | 101.2 | 430 | 60.6% | +0.00 | +0.00 | +26.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 3.97 | 105.2 | 442 | 62.2% | +0.36 | +4.06 | +38.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.25 | 97.1 | 388 | 54.6% | -0.36 | -4.11 | -16.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.61 | 101.2 | 404 | 56.9% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 3.97 | 105.2 | 425 | 59.9% | +0.36 | +4.06 | +21.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.25 | 97.1 | 370 | 52.1% | -0.36 | -4.11 | -34.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.61 | 101.2 | 382 | 53.8% | +0.00 | +0.00 | -22.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 3.97 | 105.2 | 399 | 56.2% | +0.36 | +4.06 | -5.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.25 | 123.3 | 415 | 58.5% | -0.36 | +22.16 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.61 | 128.0 | 429 | 60.4% | +0.00 | +26.81 | +25.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 3.97 | 133.0 | 442 | 62.2% | +0.36 | +31.78 | +38.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.25 | 123.3 | 394 | 55.5% | -0.36 | +22.16 | -10.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.61 | 128.0 | 410 | 57.8% | +0.00 | +26.81 | +6.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 3.97 | 133.0 | 422 | 59.4% | +0.36 | +31.78 | +18.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.25 | 123.3 | 366 | 51.5% | -0.36 | +22.16 | -38.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.61 | 128.0 | 384 | 54.1% | +0.00 | +26.81 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 3.97 | 133.0 | 402 | 56.6% | +0.36 | +31.78 | -2.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._