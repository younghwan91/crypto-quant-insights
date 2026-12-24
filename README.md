<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/brand/wordmark-dark.svg">
  <img alt="crypto-quant-insights" src="docs/images/brand/wordmark-light.svg" width="353" height="52">
</picture>

# crypto-quant-insights

**Fourteen chart-backed lessons from validating a Binance USDT-M futures system, audited in December 2026: four are retracted and the other ten carry corrections.**

Methodology and validation write-ups from [quantbox](https://github.com/younghwan91/quantbox) — not a track record, and not investment advice.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

[14 lessons](#the-14-lessons) · [Quick start](#quick-start) · [Posts](#posts) · [Caveats](#caveats) · [한국어](README.ko.md)

</div>

<p align="center"><a href="insights/post_011/post_011_is_oos_divergence.md"><img alt="In-sample profit factor 2.16 to 3.51 versus out-of-sample 1.38 to 1.58 across seven variants" src="insights/post_011/post_011_hero.png" width="100%"></a></p>

<p align="center"><sub>7 candidates from a full-period sweep, re-scored on a calendar split: none kept 85% of its in-sample profit factor in the later half (post 011).</sub></p>

> [!IMPORTANT]
> **Audit, December 2026.** A later check of these posts against the research history found a 4h lookahead bug behind posts 001–004 (retracted) and also 006 and 010, a return metric that rewards trade count behind 005, 007, 008 and 012, symbols that were not aligned in calendar time behind 005, 007, 008, 009 and 012, and numbers not found in the source in several others. Each post now opens with a retraction or correction note; see [docs/audit-2026-12.md](docs/audit-2026-12.md).

## The 14 lessons

PF = profit factor, IS/OOS = in-sample/out-of-sample, MaxDD = maximum drawdown, Calmar = annual return / MaxDD, R:R = average win / average loss, N = number of trades.

- **01** · ~~A 3-year backtest hid the crashes: MaxDD 6.7% -> 13.2% once COVID, Luna and FTX were in~~ **Retracted** → [#001](insights/post_001/post_001_3yr_vs_6yr_crash_test.md)
- **02** · ~~Balanced R:R kept a 21-22pp breakeven margin; a 68.5% win rate sat only 6pp above it~~ **Retracted** → [#002](insights/post_002/post_002_wr_vs_rr.md)
- **03** · ~~The long-minus-short edge shrank every year and flipped negative (+1.84pp -> -0.24pp)~~ **Retracted** → [#003](insights/post_003/post_003_long_short_reversal.md)
- **04** · ~~20 -> 50 symbols lifted Sharpe with flat MaxDD; the 20 -> 30 step gave most of it~~ **Retracted** → [#004](insights/post_004/post_004_universe_expansion.md)
- **05** · Calmar peaked at 10 concurrent slots, but the peak was an artifact of the metric *(Corrected)* → [#005](insights/post_005/post_005_slot_count_sweet_spot.md)
- **06** · The best of 24 trailing-stop variants added 1.8% Calmar; looser ones cost up to 11% *(Corrected)* → [#006](insights/post_006/post_006_trailing_stop_already_good.md)
- **07** · Regime-adaptive parameters cut trades 28% and Calmar 5.8 -> 3.1, but that metric penalizes fewer trades *(Corrected)* → [#007](insights/post_007/post_007_dynamic_params_failed.md)
- **08** · 5 slots x 1x vs 1 slot x 5x: similar returns, MaxDD 72.9% vs 99.8% *(Corrected)* → [#008](insights/post_008/post_008_leverage_vs_slots.md)
- **09** · 10,000 bootstrap paths: 99.1% profitable and a 73.6% median MaxDD *(Corrected)* → [#009](insights/post_009/post_009_monte_carlo_humility.md)
- **10** · Partial + trail exits reach R:R >= 1 in 25 of 25 grid cells vs 10 of 25 for fixed TP/SL *(Corrected)* → [#010](insights/post_010/post_010_exit_mode_beats_tpsl.md)
- **11** · IS PF 2.16 became OOS 1.38; 0 of 7 variants passed the 0.85 OOS/IS bar *(Corrected)* → [#011](insights/post_011/post_011_is_oos_divergence.md)
- **12** · 68 of 132 configs passed PF > 1, N > 1,000 and at most one losing year; the original "only 1" headline was wrong *(Corrected)* → [#012](insights/post_012/post_012_yearly_consistency.md)
- **13** · Half-Kelly said 154.6x; we ran 30x, well below it *(Corrected)* → [#013](insights/post_013/post_013_kelly_leverage.md)
- **14** · Backtest +$125, live -$33 on one trade; bar-close trail fills took a sleeve's PF 1.975 → 1.025 *(Corrected)* → [#014](insights/post_014/post_014_mfe_exit_gap.md)

## Quick start

Redraw any chart locally from the published numbers using only `matplotlib` and `numpy`:

```bash
git clone https://github.com/younghwan91/crypto-quant-insights.git
cd crypto-quant-insights
uv run --with matplotlib --with numpy python insights/post_011/post_011_is_oos_divergence.py
```

Each `insights/post_XXX/` folder contains the `.md` write-up, `.png` chart, `.txt` LinkedIn summary, and `.py` reproduction script.

## Posts

| | Post | Finding |
|---|---|---|
| <a href="insights/post_001/post_001_3yr_vs_6yr_crash_test.md"><img src="insights/post_001/post_001_3yr_vs_6yr_crash_test.png" width="160" alt="post 001 chart"></a> | **001 · [Why Your 3-Year Crypto Backtest is Lying to You](insights/post_001/post_001_3yr_vs_6yr_crash_test.md)**<br>Crash resilience | **Retracted.** The 3-year winner's MaxDD went 6.7% → 13.2% once COVID, Luna and FTX were in the window; the 2-slot config moved +0.6pp. |
| <a href="insights/post_002/post_002_wr_vs_rr.md"><img src="insights/post_002/post_002_wr_vs_rr.png" width="160" alt="post 002 chart"></a> | **002 · [Win Rate 70% vs R:R 2:1 — Which Actually Survives?](insights/post_002/post_002_wr_vs_rr.md)**<br>Risk-reward ratio | **Retracted.** The 68.5%-WR baseline sat 6pp above its breakeven; balanced R:R (1.16–1.22) kept a 21–22pp margin across bull, chop and bear. |
| <a href="insights/post_003/post_003_long_short_reversal.md"><img src="insights/post_003/post_003_long_short_reversal.png" width="160" alt="post 003 chart"></a> | **003 · [The Long Bias That Stopped Working](insights/post_003/post_003_long_short_reversal.md)**<br>Directional edge | **Retracted.** Long-minus-short EV gap shrank every year, +1.84pp (2020-21) → −0.24pp (2025-26), over 17,165 trades. |
| <a href="insights/post_004/post_004_universe_expansion.md"><img src="insights/post_004/post_004_universe_expansion.png" width="160" alt="post 004 chart"></a> | **004 · [More Symbols, More Alpha?](insights/post_004/post_004_universe_expansion.md)**<br>Universe selection | **Retracted.** 20 → 50 symbols raised Sharpe and avg PnL per trade with MaxDD flat (+0.1pp per step); the 20 → 30 step gave most of it. |
| <a href="insights/post_005/post_005_slot_count_sweet_spot.md"><img src="insights/post_005/post_005_slot_count_sweet_spot.png" width="160" alt="post 005 chart"></a> | **005 · [The Slot Count Sweet Spot](insights/post_005/post_005_slot_count_sweet_spot.md)**<br>Position sizing | **Corrected.** Calmar peaked at 10 concurrent slots, an artifact of a metric that rewards trade count; trades/day saturate past 10. |
| <a href="insights/post_006/post_006_trailing_stop_already_good.md"><img src="insights/post_006/post_006_trailing_stop_already_good.png" width="160" alt="post 006 chart"></a> | **006 · [Your Trailing Stop Is Probably Already Good Enough](insights/post_006/post_006_trailing_stop_already_good.md)**<br>Exit mechanics | **Corrected.** 24 trailing variants: step-ups, max-hold and VWMA floors changed nothing (runners exit in 6.9 bars); a tighter ATR trail added 1.8% Calmar and looser ones cost up to 11%. |
| <a href="insights/post_007/post_007_dynamic_params_failed.md"><img src="insights/post_007/post_007_dynamic_params_failed.png" width="160" alt="post 007 chart"></a> | **007 · [I Tried Dynamic Parameters. Static Won.](insights/post_007/post_007_dynamic_params_failed.md)**<br>Parameter robustness | **Corrected.** Regime-adaptive params nudged PF up 0.03 but cut trades 28% and took Calmar 5.8 → 3.1 — not implemented. |
| <a href="insights/post_008/post_008_leverage_vs_slots.md"><img src="insights/post_008/post_008_leverage_vs_slots.png" width="160" alt="post 008 chart"></a> | **008 · [More Leverage or More Positions?](insights/post_008/post_008_leverage_vs_slots.md)**<br>Risk scaling | **Corrected.** 5 slots × 1x and 1 slot × 5x land on similar returns; MaxDD is 72.9% vs 99.8%. Not an equal-leverage comparison: 5 slots can mean 5x gross exposure. |
| <a href="insights/post_009/post_009_monte_carlo_humility.md"><img src="insights/post_009/post_009_monte_carlo_humility.png" width="160" alt="post 009 chart"></a> | **009 · [Monte Carlo Humility](insights/post_009/post_009_monte_carlo_humility.md)**<br>Drawdown estimation | **Corrected.** 10,000 bootstrap paths: 99.1% end profitable *and* the median MaxDD is 73.6%; mean outcome is 12× the median. |
| <a href="insights/post_010/post_010_exit_mode_beats_tpsl.md"><img src="insights/post_010/post_010_exit_mode_beats_tpsl.png" width="160" alt="post 010 chart"></a> | **010 · [The Exit You Never Optimize](insights/post_010/post_010_exit_mode_beats_tpsl.md)**<br>Exit strategy | **Corrected.** Fixed TP/SL: 10 of 25 grid cells reach R:R ≥ 1. Partial + trail: 25 of 25. PF barely moves (1.23–1.35 across 101 variants), and the partial-exit R:R is not comparable with the rest. |
| <a href="insights/post_011/post_011_is_oos_divergence.md"><img src="insights/post_011/post_011_hero.png" width="160" alt="post 011 chart"></a> | **011 · [Your IS PF Was 2.16. Your OOS PF Was 1.38.](insights/post_011/post_011_is_oos_divergence.md)**<br>Walk-forward realism | **Corrected.** Calendar split, 7 variants (OOS years not unseen in selection): OOS/IS ratio 0.45–0.64, 0 of 7 above the 0.85 threshold. |
| <a href="insights/post_012/post_012_yearly_consistency.md"><img src="insights/post_012/post_012_yearly_consistency.png" width="160" alt="post 012 chart"></a> | **012 · [132 Configs Tested. Only 1 Was Profitable Every Single Year.](insights/post_012/post_012_yearly_consistency.md)**<br>Cross-year consistency | **Corrected.** 68 of 132 pass PF > 1, N > 1,000 and at most one losing year; several had no losing year at all. |
| <a href="insights/post_013/post_013_kelly_leverage.md"><img src="insights/post_013/post_013_kelly_leverage.png" width="160" alt="post 013 chart"></a> | **013 · [Kelly Said 154x. We Run 30x. Here's Why.](insights/post_013/post_013_kelly_leverage.md)**<br>Position sizing | **Corrected.** WR 25.9% → 62.9% multiplied half-Kelly ~5× (30.7x → 154.6x); leverage stayed at 30x because Kelly is per-trade, not per-portfolio. |
| <a href="insights/post_014/post_014_mfe_exit_gap.md"><img src="insights/post_014/post_014_mfe_exit_gap.png" width="160" alt="post 014 chart"></a> | **014 · [Backtest Said +$125. Live Delivered -$33. Same Signal, Same Bar.](insights/post_014/post_014_mfe_exit_gap.md)**<br>Execution model | **Corrected.** Intrabar vs bar-close trail exits: re-simulating the momentum sleeve (4,343 trades) with bar-close exits took PF 1.975 → 1.025. |

## Caveats

- **Not a live track record:** These write-ups document validation experiments on historical backtests, not audited fund performance.
- **Not investment advice:** Nothing here claims that any parameter set or signal will continue working in future market regimes.
- **Archived record:** The experiments are finished and no new runs are planned; questions are answered from the posts and data already here.
- **System code lives elsewhere:** The underlying engine is [quantbox](https://github.com/younghwan91/quantbox); this repository holds the findings and chart scripts.

## More from the same author

- [quantbox](https://github.com/younghwan91/quantbox): the open-source engine these results were measured on.
- [crypto-pair-trading](https://github.com/younghwan91/crypto-pair-trading): a related crypto strategy study.
- [kiwoom-client](https://github.com/younghwan91/kiwoom-client): Python client for the Kiwoom Securities API (Korean equities).
- [fin-checkup](https://github.com/younghwan91/fin-checkup): financial-ratio traffic lights for Korean listed companies from DART filings.

## Community & author

- **Questions & discussion:** [GitHub Issues](https://github.com/younghwan91/crypto-quant-insights/issues)
- **Author:** Younghwan Chae · [GitHub @younghwan91](https://github.com/younghwan91) · [LinkedIn](https://www.linkedin.com/in/younghwan-chae/)

## License

[MIT](LICENSE) — reuse the charts and scripts; do not claim the strategy P&L as your own backtest.
