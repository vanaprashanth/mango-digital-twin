# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-12-26
- **Number of days:** 725
- **Parameter grid:** 4 root-depth × 3 depletion-fraction × 3 Kc-multiplier = **36 scenarios**

### Baseline scenario

| Parameter | Baseline value |
|---|---|
| Root depth | 1.2 m |
| Depletion fraction *p* | 0.50 |
| Kc multiplier | 1.00 |
| TAW | 151.7 mm |
| RAW | 75.8 mm |
| Mean ET0 | 4.87 mm/day |
| Mean ETc | 3.58 mm/day |
| Mean root-zone depletion | 100.9 mm |
| High-stress days | 403 (55.6%) |
| Medium-stress days | 59 |
| Low-stress days | 263 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.58 | 67.2 | 418 (57.7%) | +15.00 |
| **1.0** | 126 | 63 | 3.58 | 83.6 | 403 (55.6%) | +0.00 |
| **1.2** | 152 | 76 | 3.58 | 100.9 | 403 (55.6%) | +0.00 |
| **1.5** | 190 | 95 | 3.58 | 128.0 | 412 (56.8%) | +9.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 100.9 | 431 (59.5%) | +28.00 |
| **0.50** | 76 | 100.9 | 403 (55.6%) | +0.00 |
| **0.60** | 91 | 100.9 | 382 (52.7%) | -21.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.22 | -0.36 mm/d | 96.4 | 388 (53.5%) | -15.00 |
| **1.00** | 3.58 | +0.00 mm/d | 100.9 | 403 (55.6%) | +0.00 |
| **1.10** | 3.94 | +0.36 mm/d | 105.4 | 432 (59.6%) | +29.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.5 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **458** (63.2%)
- Mean ETc: 3.94 mm/day
- Mean depletion: 133.3 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (50.5%)
- Mean ETc: 3.22 mm/day
- Mean depletion: 122.9 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.22 | 64.7 | 413 | 57.0% | -0.36 | -36.19 | +10.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.58 | 67.2 | 430 | 59.3% | +0.00 | -33.76 | +27.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 3.94 | 69.8 | 448 | 61.8% | +0.36 | -31.15 | +45.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.22 | 64.7 | 399 | 55.0% | -0.36 | -36.19 | -4.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.58 | 67.2 | 418 | 57.7% | +0.00 | -33.76 | +15.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 3.94 | 69.8 | 433 | 59.7% | +0.36 | -31.15 | +30.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.22 | 64.7 | 383 | 52.8% | -0.36 | -36.19 | -20.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.58 | 67.2 | 402 | 55.5% | +0.00 | -33.76 | -1.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 3.94 | 69.8 | 421 | 58.1% | +0.36 | -31.15 | +18.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.22 | 80.4 | 408 | 56.3% | -0.36 | -20.55 | +5.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.58 | 83.6 | 425 | 58.6% | +0.00 | -17.30 | +22.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 3.94 | 86.8 | 449 | 61.9% | +0.36 | -14.09 | +46.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.22 | 80.4 | 393 | 54.2% | -0.36 | -20.55 | -10.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.58 | 83.6 | 403 | 55.6% | +0.00 | -17.30 | +0.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 3.94 | 86.8 | 423 | 58.3% | +0.36 | -14.09 | +20.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.22 | 80.4 | 376 | 51.9% | -0.36 | -20.55 | -27.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.58 | 83.6 | 392 | 54.1% | +0.00 | -17.30 | -11.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 3.94 | 86.8 | 404 | 55.7% | +0.36 | -14.09 | +1.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.22 | 96.4 | 410 | 56.5% | -0.36 | -4.52 | +7.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.58 | 100.9 | 431 | 59.5% | +0.00 | +0.00 | +28.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 3.94 | 105.4 | 455 | 62.8% | +0.36 | +4.45 | +52.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.22 | 96.4 | 388 | 53.5% | -0.36 | -4.52 | -15.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.58 | 100.9 | 403 | 55.6% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 3.94 | 105.4 | 432 | 59.6% | +0.36 | +4.45 | +29.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.22 | 96.4 | 370 | 51.0% | -0.36 | -4.52 | -33.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.58 | 100.9 | 382 | 52.7% | +0.00 | +0.00 | -21.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 3.94 | 105.4 | 403 | 55.6% | +0.36 | +4.45 | +0.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.22 | 122.9 | 414 | 57.1% | -0.36 | +22.00 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.58 | 128.0 | 437 | 60.3% | +0.00 | +27.04 | +34.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 3.94 | 133.3 | 458 | 63.2% | +0.36 | +32.39 | +55.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.22 | 122.9 | 394 | 54.3% | -0.36 | +22.00 | -9.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.58 | 128.0 | 412 | 56.8% | +0.00 | +27.04 | +9.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 3.94 | 133.3 | 436 | 60.1% | +0.36 | +32.39 | +33.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.22 | 122.9 | 366 | 50.5% | -0.36 | +22.00 | -37.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.58 | 128.0 | 383 | 52.8% | +0.00 | +27.04 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 3.94 | 133.3 | 409 | 56.4% | +0.36 | +32.39 | +6.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._