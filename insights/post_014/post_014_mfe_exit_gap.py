"""
Quant Insight #014 — "The Backtest Said +$125. Live Trading Delivered -$33."
=============================================================================
Research base: r65 MFE exit gap analysis (2026-03-12)
Data: 60 USDT-M perpetuals, 6yr, momentum sleeve (4,343 trades)
Trail exit: backtest intrabar vs live bar-close execution model.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ── Data from r65 (2026-03-12) ─────────────────────────────────────────────
# Momentum sleeve (4,343 trades, 62% trail exits) re-simulated with both exit models
models = ['Backtest\n(intrabar exit)', 'Re-simulated\n(bar-close exit)']
pf_sleeve = [1.975, 1.025]

# Schematic path inside the critical 15m bar. Only the peak (+4.37%), the trail stop
# (+4.17%) and the close (-1.10%) are data; the shape between them is drawn, not recorded.
t = np.linspace(0, 1, 201)
u = np.where(t <= 0.35, t / 0.35, (t - 0.35) / 0.65)
ease = u * u * (3 - 2 * u)
price_path = np.where(t <= 0.35, 4.37 * ease, 4.37 + (-1.10 - 4.37) * ease)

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

gs = fig.add_gridspec(1, 2, wspace=0.25,
                      top=0.82, bottom=0.12, left=0.06, right=0.97)
ax1 = fig.add_subplot(gs[0, 0])   # Spike-and-reverse bar path
ax2 = fig.add_subplot(gs[0, 1])   # PF comparison

for ax in [ax1, ax2]:
    ax.set_facecolor(BG_CARD)
    ax.tick_params(colors=TEXT_MAIN, labelsize=9)
    for spine in ax.spines.values():
        spine.set_edgecolor(BG_BORDER)
    ax.title.set_color(TEXT_MAIN)
    ax.xaxis.label.set_color(TEXT_SUB)
    ax.yaxis.label.set_color(TEXT_SUB)

# ── Chart 1: Spike-and-Reverse Bar Anatomy ───────────────────────────────
ax1.plot(t, price_path, color=ACCENT, lw=2.0, zorder=4)
ax1.fill_between(t, 0, price_path, where=price_path > 0,
                 color=GREEN, alpha=0.15, zorder=2)
ax1.fill_between(t, 0, price_path, where=price_path < 0,
                 color=RED, alpha=0.20, zorder=2)

trail_stop = 4.17  # peak gain minus the 0.2% trail distance
ax1.axhline(trail_stop, color=ORANGE, ls='--', lw=1.5, alpha=0.85, zorder=3)
ax1.axhline(0, color=TEXT_SUB, ls='-', lw=0.8, alpha=0.4)

# The trail stop is hit on the way down, after the peak
trigger_t = t[(t > 0.35) & (price_path <= trail_stop)][0]
ax1.axvline(trigger_t, color=ORANGE, ls=':', lw=1.2, alpha=0.7)

# Mark peak and close
peak_t  = t[np.argmax(price_path)]
ax1.scatter([peak_t], [price_path.max()], color=GREEN, s=90, zorder=6)
ax1.scatter([t[-1]], [price_path[-1]], color=RED, s=90, zorder=6)

ax1.text(0.0, trail_stop + 0.12, 'Trail stop (+4.17%)', color=ORANGE,
         fontsize=8, va='bottom')
ax1.text(peak_t + 0.02, price_path.max() + 0.15, 'Peak +4.37%',
         color=GREEN, fontsize=8.5, fontweight='bold')
ax1.text(t[-1] - 0.02, price_path[-1] - 0.25, 'Bar close -1.10%',
         color=RED, fontsize=8.5, fontweight='bold', ha='right')

# Backtest exit label
ax1.annotate('Backtest exits here\n(intrabar, +$125)',
             xy=(trigger_t, trail_stop), xytext=(0.62, 3.2),
             fontsize=8, color=GREEN,
             arrowprops=dict(arrowstyle='->', color=GREEN, lw=1.1),
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#21262d',
                       edgecolor=GREEN, alpha=0.85))
ax1.annotate('Live exits here\n(bar close, -$33)',
             xy=(1.0, -1.10), xytext=(0.55, -2.8),
             fontsize=8, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=1.1),
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#21262d',
                       edgecolor=RED, alpha=0.85))

ax1.set_xlabel('Time within bar (normalized)', fontsize=10)
ax1.set_ylabel('Intrabar PnL (%)', fontsize=10)
ax1.set_ylim(-4.5, 5.8)
ax1.set_xlim(-0.02, 1.02)
ax1.set_title('The Spike-and-Reverse Bar\n'
              'Schematic: peak, trail stop and close are data, the path is drawn',
              fontsize=11, fontweight='bold', pad=10)
ax1.grid(alpha=0.10, color=BG_BORDER, zorder=0)

# ── Chart 2: PF Comparison Backtest vs Live ───────────────────────────────
x = np.arange(2)
bar_cols = [GREEN, RED]
bars = ax2.bar(x, pf_sleeve, 0.50, color=bar_cols, alpha=0.88,
               edgecolor=BG_BORDER, linewidth=0.8, zorder=3)

for bar, pf, label in zip(bars, pf_sleeve, models):
    ax2.text(bar.get_x() + bar.get_width()/2, pf + 0.02,
             f'PF {pf:.3f}', ha='center', va='bottom',
             fontsize=14, color=TEXT_MAIN, fontweight='bold')

ax2.axhline(1.0, color=RED, ls='--', lw=1.2, alpha=0.7)
ax2.text(1.3, 1.03, 'Break-even', color=RED, fontsize=8.5)

# Gap annotation
ax2.annotate('', xy=(1, pf_sleeve[1] + 0.2), xytext=(0.25, pf_sleeve[0]),
             arrowprops=dict(arrowstyle='->', color=ORANGE,
                             lw=2.0, connectionstyle='arc3,rad=-0.20'))
ax2.text(0.5, (pf_sleeve[0] + pf_sleeve[1])/2 + 0.12,
         '−48%',
         ha='center', fontsize=9.5, color=ORANGE, fontweight='bold',
         bbox=dict(boxstyle='round,pad=0.3', facecolor='#21262d',
                   edgecolor=ORANGE, alpha=0.85))

ax2.set_xticks(x)
ax2.set_xticklabels(models, fontsize=10)
ax2.set_ylabel('Profit Factor  (momentum sleeve)', fontsize=10)
ax2.set_ylim(0, 2.5)
ax2.set_title('Profit Factor by Exit Model\n'
              'Momentum sleeve · 4,343 trades · 62% trail exits',
              fontsize=11, fontweight='bold', pad=10)
ax2.grid(axis='y', alpha=0.12, color=BG_BORDER, zorder=0)

# ── Title & Footer ───────────────────────────────────────────────────────────
fig.text(0.50, 0.93,
         r'The Backtest Said +\$125. Live Trading Delivered -\$33. Same Signal, Same Bar.',
         ha='center', fontsize=14, fontweight='bold', color=TEXT_MAIN)
fig.text(0.50, 0.88,
         r'Structural gap: intrabar exit model vs bar-close execution  ·  '
         r'\$158/slot apart on this one trade',
         ha='center', fontsize=10, color=TEXT_SUB)

fig.text(0.50, 0.04,
         '60 USDT-M perpetuals  ·  6yr historical Binance data (backtest)  ·  '
         'momentum sleeve, 4,343 trades  ·  intrabar vs bar-close model',
         ha='center', fontsize=9, color=TEXT_SUB, style='italic')

out = Path(__file__).parent / 'post_014_mfe_exit_gap.png'
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=BG_DARK)
print(f'Saved: {out}')
