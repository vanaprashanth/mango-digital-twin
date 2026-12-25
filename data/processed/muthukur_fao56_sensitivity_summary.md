# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-12-20
- **Number of days:** 719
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
| High-stress days | 404 (56.2%) |
| Medium-stress days | 52 |
| Low-stress days | 263 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.59 | 67.0 | 412 (57.3%) | +8.00 |
| **1.0** | 126 | 63 | 3.59 | 83.6 | 403 (56.0%) | -1.00 |
| **1.2** | 152 | 76 | 3.59 | 100.9 | 404 (56.2%) | +0.00 |
| **1.5** | 190 | 95 | 3.59 | 127.9 | 410 (57.0%) | +6.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 100.9 | 430 (59.8%) | +26.00 |
| **0.50** | 76 | 100.9 | 404 (56.2%) | +0.00 |
| **0.60** | 91 | 100.9 | 382 (53.1%) | -22.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.23 | -0.36 mm/d | 96.6 | 388 (54.0%) | -16.00 |
| **1.00** | 3.59 | +0.00 mm/d | 100.9 | 404 (56.2%) | +0.00 |
| **1.10** | 3.95 | +0.36 mm/d | 105.2 | 427 (59.4%) | +23.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.5 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **451** (62.7%)
- Mean ETc: 3.95 mm/day
- Mean depletion: 133.0 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (50.9%)
- Mean ETc: 3.23 mm/day
- Mean depletion: 123.0 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.23 | 64.7 | 408 | 56.8% | -0.36 | -36.20 | +4.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.59 | 67.0 | 424 | 59.0% | +0.00 | -33.86 | +20.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 3.95 | 69.6 | 442 | 61.5% | +0.36 | -31.34 | +38.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.23 | 64.7 | 397 | 55.2% | -0.36 | -36.20 | -7.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.59 | 67.0 | 412 | 57.3% | +0.00 | -33.86 | +8.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 3.95 | 69.6 | 427 | 59.4% | +0.36 | -31.34 | +23.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.23 | 64.7 | 383 | 53.3% | -0.36 | -36.20 | -21.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.59 | 67.0 | 396 | 55.1% | +0.00 | -33.86 | -8.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 3.95 | 69.6 | 415 | 57.7% | +0.36 | -31.34 | +11.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.23 | 80.5 | 408 | 56.8% | -0.36 | -20.43 | +4.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.59 | 83.6 | 423 | 58.8% | +0.00 | -17.26 | +19.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 3.95 | 86.8 | 444 | 61.8% | +0.36 | -14.13 | +40.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.23 | 80.5 | 393 | 54.7% | -0.36 | -20.43 | -11.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.59 | 83.6 | 403 | 56.0% | +0.00 | -17.26 | -1.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 3.95 | 86.8 | 417 | 58.0% | +0.36 | -14.13 | +13.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.23 | 80.5 | 376 | 52.3% | -0.36 | -20.43 | -28.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.59 | 83.6 | 392 | 54.5% | +0.00 | -17.26 | -12.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 3.95 | 86.8 | 402 | 55.9% | +0.36 | -14.13 | -2.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.23 | 96.6 | 410 | 57.0% | -0.36 | -4.33 | +6.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.59 | 100.9 | 430 | 59.8% | +0.00 | +0.00 | +26.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 3.95 | 105.2 | 448 | 62.3% | +0.36 | +4.28 | +44.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.23 | 96.6 | 388 | 54.0% | -0.36 | -4.33 | -16.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.59 | 100.9 | 404 | 56.2% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 3.95 | 105.2 | 427 | 59.4% | +0.36 | +4.28 | +23.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.23 | 96.6 | 370 | 51.5% | -0.36 | -4.33 | -34.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.59 | 100.9 | 382 | 53.1% | +0.00 | +0.00 | -22.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 3.95 | 105.2 | 399 | 55.5% | +0.36 | +4.28 | -5.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.23 | 123.0 | 415 | 57.7% | -0.36 | +22.08 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.59 | 127.9 | 431 | 59.9% | +0.00 | +26.94 | +27.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 3.95 | 133.0 | 451 | 62.7% | +0.36 | +32.14 | +47.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.23 | 123.0 | 394 | 54.8% | -0.36 | +22.08 | -10.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.59 | 127.9 | 410 | 57.0% | +0.00 | +26.94 | +6.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 3.95 | 133.0 | 429 | 59.7% | +0.36 | +32.14 | +25.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.23 | 123.0 | 366 | 50.9% | -0.36 | +22.08 | -38.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.59 | 127.9 | 384 | 53.4% | +0.00 | +26.94 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 3.95 | 133.0 | 404 | 56.2% | +0.36 | +32.14 | +0.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._