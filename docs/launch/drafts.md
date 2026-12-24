# Launch drafts

> [!CAUTION]
> **On hold (2026-12-14).** These drafts predate the [December 2026 audit](../audit-2026-12.md) and quote numbers it retracted or corrected (posts 001, 011, 012, 014). Do not post them as written.

Copy-paste drafts for the launch in [launch-plan.md](../launch-plan.md). The numbers below were quoted from the linked posts before the audit and have not been updated.

Repo link used throughout: `https://github.com/younghwan91/crypto-quant-insights`

## 1. r/algotrading (text post)

**Title (pick one)**

- `14 things I learned validating a Binance futures system — most of what looked good didn't survive out-of-sample`
- `0 of 7 in-sample-optimized variants kept their edge out-of-sample: notes from validating a crypto futures system`

**Image:** upload `insights/post_011/post_011_hero.png` inline under the first paragraph.

**Body**

> I spent a while validating a Binance USDT-M perpetual futures system on 6 years of data (2020–2025, 50–60 symbols). This isn't a performance post: most of what follows is about things that looked good and then didn't hold up. I wrote each finding up with the numbers and a script that redraws its chart.
>
> [image]
>
> A few that changed how I test:
>
> **1. In-sample optimization collapsed out-of-sample.** I optimized 7 parameter variants on 2020–2022 only, then ran them unchanged on 2023–2025. In-sample PF was 2.16–3.51; out-of-sample PF was 1.38–1.58. OOS/IS ratios were 0.45–0.64, and 0 of 7 passed a 0.85 bar. The higher the in-sample PF, the bigger the drop.
>
> **2. Almost nothing was profitable every year.** Of 132 configs, 68 cleared PF > 1.0 with more than 1,000 trades. Only 1 of 132 had no losing year across 2020–2025. Full-period return hides how much of it came from one year.
>
> **3. A 3-year backtest hid the crashes.** The variant that won on 3 years had a 6.7% MaxDD. On 6 years, with COVID, the China ban, Luna and FTX included, it was 13.2%. The production baseline at the time went from 9.4% to 25.3%. A 2-slot config barely moved (7.6% → 8.2%), because fewer concurrent positions cap correlated losses on crash days.
>
> **4. Backtest +$125, live −$33, same signal.** On one spike-and-reverse bar, the backtest filled the trailing stop at its intrabar trigger, +4.17%; the live system checked at bar close and got out at −1.1%. Across 10,791 trades that modeling gap averaged 31 bp per trade. It isn't slippage — it's the backtest assuming an intrabar fill that live execution doesn't get.
>
> The other 10 (Kelly vs. actual leverage, Monte Carlo drawdowns, exit modes vs. fixed TP/SL, universe size, slot count, etc.) and the chart scripts are here: https://github.com/younghwan91/crypto-quant-insights
>
> The experiments are finished; I'm not running new ones, but happy to answer from what's already there. Not investment advice.

**Timing:** a US weekday morning (22:00–24:00 KST).

**Replying to comments:** answer from the posts and data already in the repo; don't promise new runs (see the README Caveats).

## 2. Hacker News (plain link, not Show HN)

- **URL:** `https://github.com/younghwan91/crypto-quant-insights/blob/main/insights/post_011/post_011_is_oos_divergence.md`
- **Title:** `In-sample profit factor 2.16, out-of-sample 1.38: 0 of 7 variants passed`

Post this in the same week only if the r/algotrading post did well.

## 3. X thread (optional)

1. I validated a crypto futures system on 6 years of Binance data. Most of what looked good in-sample didn't survive. 14 lessons, with charts and the scripts that redraw them 🧵 [image: post_011_hero.png]
2. 7 variants optimized on 2020–22, run unchanged on 2023–25: in-sample PF 2.16–3.51 → out-of-sample 1.38–1.58. 0 of 7 kept 85% of their edge.
3. 132 configs tested. 1 was profitable in every year from 2020 to 2025.
4. Backtest +$125, live −$33 on the same signal: an intrabar trailing-stop fill vs. a bar-close one. 31 bp per trade on average over 10,791 trades.
5. All 14, with the numbers: https://github.com/younghwan91/crypto-quant-insights (Not investment advice.)
