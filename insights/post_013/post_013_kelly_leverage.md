# Quant Insight #013 — Kelly Said 154x. We Run 30x. Here's Why.

> [!WARNING]
> **Correction (2026-12-14):** The source (r63) computed half-Kelly leverage: 30.7x → 154.6x are already half-Kelly (f* 6.1% → 30.9%). Earlier versions labelled them "Full Kelly", halved them again to 15x / 77x, gave f* as 0.6% and 54.6%, claimed a ~50x jump (it is ~5x, with R:R changing too) and put 770% of equity at risk (it is ~155%); the text and chart are now corrected. The conclusion, that 30x sits well below the Kelly estimate, is unchanged. See the [audit note](../../docs/audit-2026-12.md).

![Chart: Kelly Said 154x. We Run 30x. Here's Why.](post_013_kelly_leverage.png)

**Research base:** Kelly Criterion re-computation after strategy improvement  
**Data:** 6yr Binance USDT-M · 60 symbols · backtest WR/RR

---

## Key Finding

When the strategy improved, half-Kelly recommended 5x more leverage than we currently run. We didn't take it.

| | Original | After Improvement |
|---|---|---|
| Win Rate | 25.9% | 62.9% |
| R:R | 3.75 | 1.16 |
| f* | 6.1% | 30.9% |
| Half-Kelly leverage | 30.7x | **154.6x** |
| **Adopted** | **30x** | **30x (unchanged)** |

---

## Why 154x Is Mathematically Correct and Practically Wrong

Kelly computes per-trade, not portfolio-level.

At 30x with a 1% stop-loss:  
- Per-trade risk: 3% of total equity  
- 10 positions open: **30% at risk simultaneously** (before correlation)

At half-Kelly 154.6x:  
- Per-trade risk: 15.5% of total equity  
- 10 positions open: **~155% of equity at risk**, more than the account holds

The Kelly formula assumes exact stable parameters, no excess slippage, and stationary win rate. None hold perfectly in live markets.

---

## Why WR Improvement Explodes Kelly Nonlinearly

Going from 25.9% to 62.9% WR multiplied half-Kelly by ~5x even though R:R fell from 3.75 to 1.16. At a constant R:R of 1.16, a 25.9% win rate has negative Kelly: no position at all.

The WR term sits inside a subtraction in the Kelly formula. Small changes in WR near the breakeven point cause outsized leverage swings.

---

## The Right Response

When parameters improve:  
**❌ Re-lever to the new Kelly**  
**✅ Treat new Kelly as confirmation current budget is conservative → evaluate more position slots, not more leverage per slot**

---

## MA Cluster Note

MA strategy: WR=36.7%, RR=2.21, Kelly=20.1x → adopted 21x (close to half-Kelly)

---

## LinkedIn Post (copy-paste ready)

See `post_013_kelly_leverage.txt`

---

*60 USDT-M perpetuals · 6yr historical Binance data (backtest) · Kelly computed from backtest WR/RR*
