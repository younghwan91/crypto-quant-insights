# Post 010 — The Exit You Never Optimize

> [!WARNING]
> **Correction (2026-12-14):** the backtest behind it used a 4h trend filter that read the final close of the 4h bar that was still forming (lookahead; fixed in quantbox on 2026-02-28), which inflated win rate and PF for every variant; the grid was never re-run after the fix. The PF panel in the chart now shows the best variant per mode from the source; earlier versions drew it from random numbers. The partial-exit rows' win rate and R:R would imply a PF near 2.4 if both were per trade, against the 1.33 reported, so their R:R is not comparable with the single-exit rows and "25 of 25" is not evidence of a better exit. The Trail-only 14/25 count is not in the source report. See the [audit note](../../docs/audit-2026-12.md).

![Chart: The Exit You Never Optimize](post_010_exit_mode_beats_tpsl.png)

## Research Source (quantbox)
`docs/backtest_results/202602/20260220_bdd85f0_alpha_search_r7_exit_grid_sweep.md`

## Key Data

### Cells achieving R:R ≥ 1.0 (out of 25 TP×SL combos each)
| Exit Mode | Cells (R:R ≥ 1.0) | Note |
|-----------|-------------------|------|
| Standard (fixed TP/SL) | 10/25 | most cells have R:R < 1.0 |
| Trail only             | 14/25 | improvement |
| Partial + Trail        | 25/25 | all cells pass |
| Partial + BE + Trail   | 25/25 | all cells pass |

### PF Stability
- PF range across all 101 variants: 1.23–1.35
- Conclusion: PF was insensitive to TP/SL tuning in this (inflated) backtest

### Best per exit mode (representative)
| Mode | R:R | WR |
|------|-----|-----|
| Standard best      | 0.56 | 70.2% |
| Trail best         | 0.75 | 63.7% |
| Partial+Trail best | 1.16 | 67.6% |
| PT+BE+Trail (r7 overall champion; best by the same score is 1.16 / 67.6%) | 1.22 | 66.7% |

## Core Insight
Switching exit mode changes the reported R:R, but the partial-exit R:R is not comparable with the other rows (see the note), and PF barely moves.

## Strategy Exposure Check
- No signal logic, no parameter values for TP/SL
- Framed as: structural exit design observation
- "partial trail" is a general exit concept, not proprietary
