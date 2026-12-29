# FAO-56 Sensitivity Analysis — Summary

> **Disclaimer:** All FAO-56 parameters in this project are assumption-based, not field-calibrated to this specific orchard or cultivar. This sensitivity analysis shows how output metrics change when those assumptions are varied — it does not identify which scenario is 'correct'. Use it to understand the uncertainty band around the baseline estimates.

---

## Overview

- **Date range analysed:** 2025-01-01 - 2026-12-24
- **Number of days:** 723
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
| Mean root-zone depletion | 100.8 mm |
| High-stress days | 404 (55.9%) |
| Medium-stress days | 56 |
| Low-stress days | 263 |

---

## Sensitivity to root depth

_Depletion fraction p and Kc multiplier held at baseline._

| Root depth (m) | TAW (mm) | RAW (mm) | Mean ETc (mm/d) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|---|
| **0.8** | 101 | 51 | 3.58 | 67.1 | 416 (57.5%) | +12.00 |
| **1.0** | 126 | 63 | 3.58 | 83.6 | 403 (55.7%) | -1.00 |
| **1.2** | 152 | 76 | 3.58 | 100.8 | 404 (55.9%) | +0.00 |
| **1.5** | 190 | 95 | 3.58 | 127.9 | 410 (56.7%) | +6.00 |

_Interpretation: larger root depth → higher TAW → soil holds more water → fewer High-stress days, but root depth is an assumption for this prototype and has not been measured at the study site._

---

## Sensitivity to depletion fraction *p*

_Root depth and Kc multiplier held at baseline._

| Depletion fraction *p* | RAW (mm) | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|
| **0.40** | 61 | 100.8 | 430 (59.5%) | +26.00 |
| **0.50** | 76 | 100.8 | 404 (55.9%) | +0.00 |
| **0.60** | 91 | 100.8 | 382 (52.8%) | -22.00 |

_Interpretation: higher p → higher RAW → stress threshold is harder to reach → fewer High-stress days.  FAO-56 Table 22 gives p ≈ 0.50 for fruit trees, but the true value for this orchard is unknown._

---

## Sensitivity to Kc multiplier

_Root depth and depletion fraction held at baseline._

| Kc multiplier | Mean ETc (mm/d) | Δ Mean ETc | Mean depletion (mm) | High-stress days | Δ High-stress days |
|---|---|---|---|---|---|
| **0.90** | 3.22 | -0.36 mm/d | 96.4 | 388 (53.7%) | -16.00 |
| **1.00** | 3.58 | +0.00 mm/d | 100.8 | 404 (55.9%) | +0.00 |
| **1.10** | 3.94 | +0.36 mm/d | 105.2 | 431 (59.6%) | +27.00 |

_Interpretation: higher Kc → higher ETc → faster depletion → more High-stress days.  A ±10% Kc uncertainty band is a rough proxy for the calibration uncertainty of the stage Kc values in this prototype._

---

## Most and least conservative scenarios

### Worst case (most High-stress days)

- Root depth: 1.5 m  |  p: 0.40  |  Kc ×1.10
- High-stress days: **455** (62.9%)
- Mean ETc: 3.94 mm/day
- Mean depletion: 133.1 mm

### Best case (fewest High-stress days)

- Root depth: 1.5 m  |  p: 0.60  |  Kc ×0.90
- High-stress days: **366** (50.6%)
- Mean ETc: 3.22 mm/day
- Mean depletion: 122.9 mm

---

## Full scenario table

| Scenario | Root (m) | *p* | Kc× | Baseline? | Mean ETc | Mean Dep. | High days | % High | Δ ETc | Δ Dep. | Δ High |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 0.40 | 0.90 |  | 3.22 | 64.7 | 411 | 56.9% | -0.36 | -36.12 | +7.00 |
| 2 | 0.8 | 0.40 | 1.00 |  | 3.58 | 67.1 | 428 | 59.2% | +0.00 | -33.73 | +24.00 |
| 3 | 0.8 | 0.40 | 1.10 |  | 3.94 | 69.7 | 446 | 61.7% | +0.36 | -31.15 | +42.00 |
| 4 | 0.8 | 0.50 | 0.90 |  | 3.22 | 64.7 | 397 | 54.9% | -0.36 | -36.12 | -7.00 |
| 5 | 0.8 | 0.50 | 1.00 |  | 3.58 | 67.1 | 416 | 57.5% | +0.00 | -33.73 | +12.00 |
| 6 | 0.8 | 0.50 | 1.10 |  | 3.94 | 69.7 | 431 | 59.6% | +0.36 | -31.15 | +27.00 |
| 7 | 0.8 | 0.60 | 0.90 |  | 3.22 | 64.7 | 383 | 53.0% | -0.36 | -36.12 | -21.00 |
| 8 | 0.8 | 0.60 | 1.00 |  | 3.58 | 67.1 | 400 | 55.3% | +0.00 | -33.73 | -4.00 |
| 9 | 0.8 | 0.60 | 1.10 |  | 3.94 | 69.7 | 419 | 58.0% | +0.36 | -31.15 | +15.00 |
| 10 | 1.0 | 0.40 | 0.90 |  | 3.22 | 80.4 | 408 | 56.4% | -0.36 | -20.45 | +4.00 |
| 11 | 1.0 | 0.40 | 1.00 |  | 3.58 | 83.6 | 425 | 58.8% | +0.00 | -17.22 | +21.00 |
| 12 | 1.0 | 0.40 | 1.10 |  | 3.94 | 86.8 | 448 | 62.0% | +0.36 | -14.04 | +44.00 |
| 13 | 1.0 | 0.50 | 0.90 |  | 3.22 | 80.4 | 393 | 54.4% | -0.36 | -20.45 | -11.00 |
| 14 | 1.0 | 0.50 | 1.00 |  | 3.58 | 83.6 | 403 | 55.7% | +0.00 | -17.22 | -1.00 |
| 15 | 1.0 | 0.50 | 1.10 |  | 3.94 | 86.8 | 421 | 58.2% | +0.36 | -14.04 | +17.00 |
| 16 | 1.0 | 0.60 | 0.90 |  | 3.22 | 80.4 | 376 | 52.0% | -0.36 | -20.45 | -28.00 |
| 17 | 1.0 | 0.60 | 1.00 |  | 3.58 | 83.6 | 392 | 54.2% | +0.00 | -17.22 | -12.00 |
| 18 | 1.0 | 0.60 | 1.10 |  | 3.94 | 86.8 | 402 | 55.6% | +0.36 | -14.04 | -2.00 |
| 19 | 1.2 | 0.40 | 0.90 |  | 3.22 | 96.4 | 410 | 56.7% | -0.36 | -4.43 | +6.00 |
| 20 | 1.2 | 0.40 | 1.00 |  | 3.58 | 100.8 | 430 | 59.5% | +0.00 | +0.00 | +26.00 |
| 21 | 1.2 | 0.40 | 1.10 |  | 3.94 | 105.2 | 452 | 62.5% | +0.36 | +4.39 | +48.00 |
| 22 | 1.2 | 0.50 | 0.90 |  | 3.22 | 96.4 | 388 | 53.7% | -0.36 | -4.43 | -16.00 |
| 23 | 1.2 | 0.50 | 1.00 | ✓ | 3.58 | 100.8 | 404 | 55.9% | +0.00 | +0.00 | +0.00 |
| 24 | 1.2 | 0.50 | 1.10 |  | 3.94 | 105.2 | 431 | 59.6% | +0.36 | +4.39 | +27.00 |
| 25 | 1.2 | 0.60 | 0.90 |  | 3.22 | 96.4 | 370 | 51.2% | -0.36 | -4.43 | -34.00 |
| 26 | 1.2 | 0.60 | 1.00 |  | 3.58 | 100.8 | 382 | 52.8% | +0.00 | +0.00 | -22.00 |
| 27 | 1.2 | 0.60 | 1.10 |  | 3.94 | 105.2 | 400 | 55.3% | +0.36 | +4.39 | -4.00 |
| 28 | 1.5 | 0.40 | 0.90 |  | 3.22 | 122.9 | 415 | 57.4% | -0.36 | +22.04 | +11.00 |
| 29 | 1.5 | 0.40 | 1.00 |  | 3.58 | 127.9 | 435 | 60.2% | +0.00 | +27.01 | +31.00 |
| 30 | 1.5 | 0.40 | 1.10 |  | 3.94 | 133.1 | 455 | 62.9% | +0.36 | +32.30 | +51.00 |
| 31 | 1.5 | 0.50 | 0.90 |  | 3.22 | 122.9 | 394 | 54.5% | -0.36 | +22.04 | -10.00 |
| 32 | 1.5 | 0.50 | 1.00 |  | 3.58 | 127.9 | 410 | 56.7% | +0.00 | +27.01 | +6.00 |
| 33 | 1.5 | 0.50 | 1.10 |  | 3.94 | 133.1 | 433 | 59.9% | +0.36 | +32.30 | +29.00 |
| 34 | 1.5 | 0.60 | 0.90 |  | 3.22 | 122.9 | 366 | 50.6% | -0.36 | +22.04 | -38.00 |
| 35 | 1.5 | 0.60 | 1.00 |  | 3.58 | 127.9 | 384 | 53.1% | +0.00 | +27.01 | -20.00 |
| 36 | 1.5 | 0.60 | 1.10 |  | 3.94 | 133.1 | 408 | 56.4% | +0.36 | +32.30 | +4.00 |

---

## Limitations and next steps

- All parameters varied here are assumed, not measured at this orchard.
- The water balance is rainfed-only — no irrigation events are tracked.
- Soil texture parameters (for TAW/RAW) come from SoilGrids estimates,   not measured profiles; this is a separate source of uncertainty not   explored in this analysis.
- ET0 is the same across all scenarios (it does not depend on Kc, root   depth, or p), so ET0 sensitivity is not analysed here.
- Suggested next steps: field measurement of root depth and soil-moisture   profiles; local agronomic literature on mango Kc for the Andhra Pradesh   region; cross-validation of stress periods against visible crop stress   indicators in the field.

_Generated by src/validation/fao56_sensitivity_analysis.py._