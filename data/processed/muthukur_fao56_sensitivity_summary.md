# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-12-16
- **Number of days:** 715
- **Parameter grid:** 4 root-depth × 3 depletion-fraction × 3 Kc-multiplier = **36 scenarios**

### Baseline scenario

| Parameter | Baseline value |
|---|---|
| Root depth | 1.2 m |
| Depletion fraction *p* | 0.50 |
| Kc multiplier | 1.00 |
| TAW | 151.7 mm |
| RAW | 75.8 mm |
| Mean ET0 | 4.89 mm/day |
| Mean ETc | 3.60 mm/day |
| Mean root-zone depletion | 101.0 mm |
| High-stress days | 404 (56.5%) |
| Medium-stress days | 50 |
| Low-stress days | 261 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.60 | 67.0 | 409 (57.2%) | +5.00 |
| **1.0** | 126 | 63 | 3.60 | 83.7 | 403 (56.4%) | -1.00 |
| **1.2** | 152 | 76 | 3.60 | 101.0 | 404 (56.5%) | +0.00 |
| **1.5** | 190 | 95 | 3.60 | 127.9 | 410 (57.3%) | +6.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 101.0 | 430 (60.1%) | +26.00 |
| **0.50** | 76 | 101.0 | 404 (56.5%) | +0.00 |
| **0.60** | 91 | 101.0 | 382 (53.4%) | -22.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.24 | -0.36 mm/d | 96.8 | 388 (54.3%) | -16.00 |
| **1.00** | 3.60 | +0.00 mm/d | 101.0 | 404 (56.5%) | +0.00 |
| **1.10** | 3.96 | +0.36 mm/d | 105.2 | 425 (59.4%) | +21.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.5 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **447** (62.5%)
- Mean ETc: 3.96 mm/day
- Mean depletion: 133.0 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (51.2%)
- Mean ETc: 3.24 mm/day
- Mean depletion: 123.1 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.24 | 64.7 | 408 | 57.1% | -0.36 | -36.27 | +4.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.60 | 67.0 | 420 | 58.7% | +0.00 | -33.99 | +16.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 3.96 | 69.5 | 438 | 61.3% | +0.36 | -31.52 | +34.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.24 | 64.7 | 397 | 55.5% | -0.36 | -36.27 | -7.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.60 | 67.0 | 409 | 57.2% | +0.00 | -33.99 | +5.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 3.96 | 69.5 | 423 | 59.2% | +0.36 | -31.52 | +19.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.24 | 64.7 | 383 | 53.6% | -0.36 | -36.27 | -21.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.60 | 67.0 | 396 | 55.4% | +0.00 | -33.99 | -8.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 3.96 | 69.5 | 411 | 57.5% | +0.36 | -31.52 | +7.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.24 | 80.6 | 408 | 57.1% | -0.36 | -20.42 | +4.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.60 | 83.7 | 423 | 59.2% | +0.00 | -17.30 | +19.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 3.96 | 86.8 | 440 | 61.5% | +0.36 | -14.22 | +36.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.24 | 80.6 | 393 | 55.0% | -0.36 | -20.42 | -11.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.60 | 83.7 | 403 | 56.4% | +0.00 | -17.30 | -1.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 3.96 | 86.8 | 417 | 58.3% | +0.36 | -14.22 | +13.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.24 | 80.6 | 376 | 52.6% | -0.36 | -20.42 | -28.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.60 | 83.7 | 392 | 54.8% | +0.00 | -17.30 | -12.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 3.96 | 86.8 | 402 | 56.2% | +0.36 | -14.22 | -2.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.24 | 96.8 | 410 | 57.3% | -0.36 | -4.23 | +6.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.60 | 101.0 | 430 | 60.1% | +0.00 | +0.00 | +26.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 3.96 | 105.2 | 444 | 62.1% | +0.36 | +4.18 | +40.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.24 | 96.8 | 388 | 54.3% | -0.36 | -4.23 | -16.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.60 | 101.0 | 404 | 56.5% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 3.96 | 105.2 | 425 | 59.4% | +0.36 | +4.18 | +21.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.24 | 96.8 | 370 | 51.8% | -0.36 | -4.23 | -34.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.60 | 101.0 | 382 | 53.4% | +0.00 | +0.00 | -22.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 3.96 | 105.2 | 399 | 55.8% | +0.36 | +4.18 | -5.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.24 | 123.1 | 415 | 58.0% | -0.36 | +22.11 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.60 | 127.9 | 429 | 60.0% | +0.00 | +26.88 | +25.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 3.96 | 133.0 | 447 | 62.5% | +0.36 | +31.98 | +43.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.24 | 123.1 | 394 | 55.1% | -0.36 | +22.11 | -10.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.60 | 127.9 | 410 | 57.3% | +0.00 | +26.88 | +6.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 3.96 | 133.0 | 425 | 59.4% | +0.36 | +31.98 | +21.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.24 | 123.1 | 366 | 51.2% | -0.36 | +22.11 | -38.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.60 | 127.9 | 384 | 53.7% | +0.00 | +26.88 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 3.96 | 133.0 | 402 | 56.2% | +0.36 | +31.98 | -2.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._