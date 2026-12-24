# Quant Insight #012 — 132 Configs Tested. Only 1 Was Profitable Every Single Year.

> [!WARNING]
> **Correction (2026-12-14):** The headline is wrong. The r39 filter was PF > 1.0, N > 1,000 and at most one losing year: 68 of 132 configs passed it, and several (including the top-ranked one) had no losing year, not just one. The chart and text now use the source values; earlier versions had hard-coded returns for 2021, 2022, 2024 and 2025 and yearly drawdowns with no source. Calmar here also uses the compounding metric described in post 005's correction. The simulator also did not align symbols in calendar time (each symbol's bars were counted from its own first bar), so "2020" to "2025" are successive 365-day blocks of each symbol's own history, not calendar years. See the [audit note](../../docs/audit-2026-12.md).

![Chart: 132 Configs Tested. Only 1 Was Profitable Every Single Year.](post_012_yearly_consistency.png)

**Research base:** 132 parameter configurations · 6yr yearly screening  
**Data:** 6yr Binance USDT-M · 50 symbols · 2020-2025 · at most one losing year

---

## Key Finding

132 configurations screened with three filters: PF > 1.0, trade count > 1,000, and at most one losing year out of 6.

| Filter | Passed |
|--------|--------|
| PF > 1.0, N > 1,000, at most 1 losing year | **68 / 132** |

The top-ranked configuration, one of several with no losing year:

| Metric | Value |
|--------|-------|
| Worst year (unlimited slots) | 2023: **+50.1%** |
| Best year (unlimited slots) | 2020: **+517.9%** |
| Full-period max DD | 32.4% (10 slots) |
| 6yr Calmar | **5.8** (10 slots) |

---

## Why 2022 and 2023 Are the Key Filters

The blocks are not calendar years (see the note), so these events do not map cleanly onto them.

**2022**: Luna + FTX — sharp drawdowns testing risk controls  
**2023**: Low-momentum environment — edge had to survive without bull market tailwind

The yearly constraint limits strategies that look good because they happened to catch one exceptional year.

---

## Methodology Note

Ranking by full-period return alone ignores how concentrated those returns were.  
A 6yr Calmar of 5.8 with zero losing years is structurally different from 5.8 Calmar that required one exceptional year to hold up.

**Caveat:** 6 years includes the most exceptional bull market in crypto history (2020–2021). Zero-losing-year performance over this window doesn't guarantee consistency in future regimes.

---

## LinkedIn Post (copy-paste ready)

See `post_012_yearly_consistency.txt`

---

*50 USDT-M perpetuals · 6yr historical Binance data (backtest) · 132 configurations · at most one losing year · 2020-2025*
