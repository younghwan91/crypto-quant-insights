"""
Quant Insight #013 — "Kelly Said 154x. We Run 30x. Here's Why That's the Right Choice."
=========================================================================================
Research base: r63 Kelly audit (2026-03-11)
Data: 60 USDT-M perpetuals, 6yr
Kelly computed from backtest WR/RR at two strategy points.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ── Data from r63 Kelly audit ───────────────────────────────────────────────
# Two strategic states: initial and post-improvement
states = {
    'Initial\n(WR 25.9%, RR 3.75)': {'wr': 0.259, 'rr': 3.75, 'kelly': 30.7, 'adopted': 30},
    'Post-improvement\n(WR 62.9%, RR 1.16)': {'wr': 0.629, 'rr': 1.16, 'kelly': 154.6, 'adopted': 30},
}

# Half-Kelly leverage as WR varies, one curve per R:R (r63: L = f*/2 × slots / SL)
wr_range = np.linspace(0.20, 0.75, 200)


def half_kelly(wr, rr):
    f_star = wr - (1 - wr) / rr
    return np.maximum(f_star, 0) / 2 * 10 / 0.01


# Colors
BG_DARK    = '#0d1117'
BG_CARD    = '#161b22'
BG_BORDER  = '#30363d'
TEXT_MAIN  = '#f0f6fc'
TEXT_SUB   = '#8b949e'
GREEN      = '#3fb950'
RED        = '#f85149'
ACCENT     = '#58a6ff'
ORANGE     = '#d29922'

plt.style.use('dark_background')
fig = plt.figure(figsize=(16, 9))
fig.patch.set_facecolor(BG_DARK)

gs = fig.add_gridspec(1, 2, hspace=0.4, wspace=0.40,
                      top=0.82, bottom=0.12, left=0.07, right=0.97)
ax1 = fig.add_subplot(gs[0, 0])  # Kelly curve with WR
ax2 = fig.add_subplot(gs[0, 1])  # Bar comparison: Kelly vs Adopted leverage

for ax in [ax1, ax2]:
    ax.set_facecolor(BG_CARD)
    ax.tick_params(colors=TEXT_MAIN, labelsize=9)
    for spine in ax.spines.values():
        spine.set_edgecolor(BG_BORDER)
    ax.title.set_color(TEXT_MAIN)
    ax.xaxis.label.set_color(TEXT_SUB)
    ax.yaxis.label.set_color(TEXT_SUB)

# ── Chart 1: Kelly vs WR curve ───────────────────────────────────────────
ax1.plot(wr_range * 100, half_kelly(wr_range, 3.75), color=ORANGE, lw=2.0, zorder=4,
         label='Half-Kelly at R:R 3.75')
ax1.plot(wr_range * 100, half_kelly(wr_range, 1.16), color=ACCENT, lw=2.5, zorder=4,
         label='Half-Kelly at R:R 1.16')

ax1.scatter([25.9], [30.7], color=ORANGE, s=110, zorder=6, label='Initial: 30.7x')
ax1.scatter([62.9], [154.6], color=RED, s=130, zorder=6, label='Post-improvement: 154.6x')
ax1.axhline(30, color=GREEN, ls='--', lw=1.2, alpha=0.7, zorder=3)
ax1.text(75, 33, 'Adopted: 30x', color=GREEN, fontsize=8.5, ha='right')

ax1.set_xlabel('Win Rate (%)', fontsize=10)
ax1.set_ylabel('Half-Kelly Leverage (x)', fontsize=10)
ax1.set_xlim(20, 76)
ax1.set_ylim(-10, 220)
ax1.set_title('Kelly Leverage vs Win Rate\n'
              '(half-Kelly · 10 position slots · 1% stop-loss per trade)',
              fontsize=11, fontweight='bold', pad=10)
ax1.legend(fontsize=8, loc='upper left',
           facecolor='#21262d', edgecolor=BG_BORDER)
ax1.grid(alpha=0.12, color=BG_BORDER, zorder=0)

# Annotation: nonlinear jump
ax1.annotate('WR 25.9% → 62.9%\nR:R 3.75 → 1.16\n≈ 5× half-Kelly',
             xy=(62.9, 154.6), xytext=(61, 75),
             fontsize=9, color=TEXT_MAIN,
             arrowprops=dict(arrowstyle='->', color=TEXT_MAIN, lw=1.2),
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#21262d',
                       edgecolor=TEXT_SUB, alpha=0.85))

# ── Chart 2: Kelly vs Adopted Leverage Comparison ─────────────────────────
categories = ['Initial\n(WR 25.9%,\nRR 3.75)',
              'Post-improvement\n(WR 62.9%,\nRR 1.16)',
              'MA Cluster\n(WR 36.7%,\nRR 2.21)']
kelly_vals   = [30.7,  154.6, 20.1]
adopted_vals = [30.0,   30.0, 21.0]

x = np.arange(len(categories))
w = 0.35

bars_k = ax2.bar(x - w/2, kelly_vals, w, color=RED, alpha=0.80,
                 edgecolor=BG_BORDER, linewidth=0.8, label='Half-Kelly', zorder=3)
bars_a = ax2.bar(x + w/2, adopted_vals, w, color=GREEN, alpha=0.88,
                 edgecolor=BG_BORDER, linewidth=0.8, label='Adopted Leverage', zorder=3)

for bar, val in zip(bars_k, kelly_vals):
    ax2.text(bar.get_x() + bar.get_width()/2, val + 2,
             f'{val:.0f}x', ha='center', va='bottom',
             fontsize=10, color=RED, fontweight='bold')
for bar, val in zip(bars_a, adopted_vals):
    ax2.text(bar.get_x() + bar.get_width()/2, val + 2,
             f'{val:.0f}x', ha='center', va='bottom',
             fontsize=10, color=GREEN, fontweight='bold')

# Danger annotation for the 154x bar
ax2.annotate('All 10 slots stopped out:\n~155% of equity',
             xy=(1 - w/2, 154.6), xytext=(1.2, 168),
             fontsize=8.5, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=1.1),
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#21262d',
                       edgecolor=RED, alpha=0.85))

ax2.set_xticks(x)
ax2.set_xticklabels(categories, fontsize=8.5)
ax2.set_ylabel('Leverage (x)', fontsize=10)
ax2.set_ylim(0, 190)
ax2.set_title('Half-Kelly vs Adopted Leverage\n'
              'Post-improvement: Kelly 5x higher — still using 30x',
              fontsize=11, fontweight='bold', pad=10)
ax2.legend(fontsize=9, loc='upper center',
           facecolor='#21262d', edgecolor=BG_BORDER)
ax2.grid(axis='y', alpha=0.12, color=BG_BORDER, zorder=0)

# ── Title & Footer ───────────────────────────────────────────────────────────
fig.text(0.50, 0.93,
         'Kelly Said 154x. We Run 30x. Here\'s Why That\'s the Right Choice.',
         ha='center', fontsize=15, fontweight='bold', color=TEXT_MAIN)
fig.text(0.50, 0.88,
         'Win rate improved 25.9% → 62.9%  ·  half-Kelly rose ~5×  ·  '
         'Leverage unchanged at 30x  ·  Portfolio constraint beats per-trade math',
         ha='center', fontsize=10, color=TEXT_SUB)

fig.text(0.50, 0.04,
         '60 USDT-M perpetuals  ·  6yr historical Binance data (backtest)  ·  '
         'Kelly computed from backtest WR/RR  ·  MA: WR=36.7%, RR=2.21, Kelly=20.1x (adopted: 21x)',
         ha='center', fontsize=9, color=TEXT_SUB, style='italic')

out = Path(__file__).parent / 'post_013_kelly_leverage.png'
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=BG_DARK)
print(f'Saved: {out}')
