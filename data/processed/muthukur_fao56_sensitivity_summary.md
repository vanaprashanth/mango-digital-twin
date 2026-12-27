# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-12-22
- **Number of days:** 721
- **Parameter grid:** 4 root-depth × 3 depletion-fraction × 3 Kc-multiplier = **36 scenarios**

### Baseline scenario

| Parameter | Baseline value |
|---|---|
| Root depth | 1.2 m |
| Depletion fraction *p* | 0.50 |
| Kc multiplier | 1.00 |
| TAW | 151.7 mm |
| RAW | 75.8 mm |
| Mean ET0 | 4.88 mm/day |
| Mean ETc | 3.59 mm/day |
| Mean root-zone depletion | 100.9 mm |
| High-stress days | 404 (56.0%) |
| Medium-stress days | 54 |
| Low-stress days | 263 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.59 | 67.1 | 414 (57.4%) | +10.00 |
| **1.0** | 126 | 63 | 3.59 | 83.6 | 403 (55.9%) | -1.00 |
| **1.2** | 152 | 76 | 3.59 | 100.9 | 404 (56.0%) | +0.00 |
| **1.5** | 190 | 95 | 3.59 | 127.8 | 410 (56.9%) | +6.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 100.9 | 430 (59.6%) | +26.00 |
| **0.50** | 76 | 100.9 | 404 (56.0%) | +0.00 |
| **0.60** | 91 | 100.9 | 382 (53.0%) | -22.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.23 | -0.36 mm/d | 96.5 | 388 (53.8%) | -16.00 |
| **1.00** | 3.59 | +0.00 mm/d | 100.9 | 404 (56.0%) | +0.00 |
| **1.10** | 3.95 | +0.36 mm/d | 105.2 | 429 (59.5%) | +25.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.5 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **453** (62.8%)
- Mean ETc: 3.95 mm/day
- Mean depletion: 133.1 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (50.8%)
- Mean ETc: 3.23 mm/day
- Mean depletion: 122.9 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.23 | 64.7 | 409 | 56.7% | -0.36 | -36.16 | +5.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.59 | 67.1 | 426 | 59.1% | +0.00 | -33.79 | +22.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 3.95 | 69.6 | 444 | 61.6% | +0.36 | -31.25 | +40.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.23 | 64.7 | 397 | 55.1% | -0.36 | -36.16 | -7.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.59 | 67.1 | 414 | 57.4% | +0.00 | -33.79 | +10.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 3.95 | 69.6 | 429 | 59.5% | +0.36 | -31.25 | +25.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.23 | 64.7 | 383 | 53.1% | -0.36 | -36.16 | -21.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.59 | 67.1 | 398 | 55.2% | +0.00 | -33.79 | -6.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 3.95 | 69.6 | 417 | 57.8% | +0.36 | -31.25 | +13.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.23 | 80.4 | 408 | 56.6% | -0.36 | -20.44 | +4.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.59 | 83.6 | 423 | 58.7% | +0.00 | -17.24 | +19.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 3.95 | 86.8 | 446 | 61.9% | +0.36 | -14.09 | +42.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.23 | 80.4 | 393 | 54.5% | -0.36 | -20.44 | -11.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.59 | 83.6 | 403 | 55.9% | +0.00 | -17.24 | -1.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 3.95 | 86.8 | 419 | 58.1% | +0.36 | -14.09 | +15.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.23 | 80.4 | 376 | 52.1% | -0.36 | -20.44 | -28.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.59 | 83.6 | 392 | 54.4% | +0.00 | -17.24 | -12.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 3.95 | 86.8 | 402 | 55.8% | +0.36 | -14.09 | -2.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.23 | 96.5 | 410 | 56.9% | -0.36 | -4.38 | +6.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.59 | 100.9 | 430 | 59.6% | +0.00 | +0.00 | +26.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 3.95 | 105.2 | 450 | 62.4% | +0.36 | +4.33 | +46.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.23 | 96.5 | 388 | 53.8% | -0.36 | -4.38 | -16.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.59 | 100.9 | 404 | 56.0% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 3.95 | 105.2 | 429 | 59.5% | +0.36 | +4.33 | +25.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.23 | 96.5 | 370 | 51.3% | -0.36 | -4.38 | -34.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.59 | 100.9 | 382 | 53.0% | +0.00 | +0.00 | -22.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 3.95 | 105.2 | 399 | 55.3% | +0.36 | +4.33 | -5.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.23 | 122.9 | 415 | 57.6% | -0.36 | +22.06 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.59 | 127.8 | 433 | 60.1% | +0.00 | +26.98 | +29.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 3.95 | 133.1 | 453 | 62.8% | +0.36 | +32.22 | +49.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.23 | 122.9 | 394 | 54.6% | -0.36 | +22.06 | -10.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.59 | 127.8 | 410 | 56.9% | +0.00 | +26.98 | +6.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 3.95 | 133.1 | 431 | 59.8% | +0.36 | +32.22 | +27.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.23 | 122.9 | 366 | 50.8% | -0.36 | +22.06 | -38.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.59 | 127.8 | 384 | 53.3% | +0.00 | +26.98 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 3.95 | 133.1 | 406 | 56.3% | +0.36 | +32.22 | +2.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._