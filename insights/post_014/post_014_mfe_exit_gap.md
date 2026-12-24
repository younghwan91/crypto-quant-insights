# Quant Insight #014 — Backtest Said +$125. Live Delivered -$33. Same Signal, Same Bar.

> [!WARNING]
> **Correction (2026-12-14):** Earlier versions quoted 14.7%, 31 bp, 4.1% / $123 and PF 1.41 aggregates that are not in the source research (r65) and showed a synthetic gap histogram; both are removed. What r65 measured: re-simulating the momentum sleeve (4,343 trades, 62% trail exits) with bar-close trail exits took PF from 1.975 to 1.025. The single-trade +$125 / −$33 example stands. See the [audit note](../../docs/audit-2026-12.md).

![Chart: Backtest Said +$125. Live Delivered -$33. Same Signal, Same Bar.](post_014_mfe_exit_gap.png)

**Research base:** Trail exit execution gap analysis · momentum sleeve, 4,343 trades  
**Data:** 6yr Binance USDT-M · 60 symbols · intrabar vs bar-close execution model

---

## Key Finding

Price peaked intrabar at +4.37%, which set the trailing stop at +4.17%. The live system closed at bar close: -1.1%.

| | Backtest | Live | Gap |
|---|---|---|---|
| Price at exit | +4.17% (trail trigger) | -1.1% (bar close) | 5.27pp |
| P&L per slot (30x) | **+$125** | **-$33** | **$158** |

---

## The Mechanism

Both systems detected the **same threshold breach**. The difference:

- **Backtest**: assumes exit at the trailing stop trigger price (intrabar)
- **Live**: checks trailing stop at bar close, places market order at next price
- **In a spike-and-reverse bar**: bar close is far below the intrabar peak

This is not slippage. It's a **modeling assumption** — correct for backtest's purpose, incorrect as a live trading prediction.

---

## Measured Across 6 Years

| Metric | Value |
|--------|-------|
| Momentum-sleeve trades | 4,343 |
| Closed by the trailing stop | 2,703 (62%) |

| Exit model | PF (momentum sleeve) |
|---|---|
| Intrabar execution (backtest) | 1.975 |
| Bar-close execution (re-simulated) | **1.025** |

A 48% reduction, to roughly break-even. This is a re-simulation of the same trades, not a live record.

---

## What This Means

The gap is predictable and quantifiable. The correct response:

1. Label backtest PF with execution model: "intrabar" or "bar-close"
2. Use bar-close model for live trading predictions
3. Consider server-side ratchet orders to narrow the gap

---

## LinkedIn Post (copy-paste ready)

See `post_014_mfe_exit_gap.txt`

---

*60 USDT-M perpetuals · 6yr historical Binance data (backtest) · momentum sleeve, 4,343 trades · trail exit analysis*
