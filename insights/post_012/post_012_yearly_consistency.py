"""
Quant Insight #012 — 132 configurations screened year by year
==============================================================================================
Research base: r39 yearly breakdown (2026-03-02)
Data: 50 USDT-M perpetuals, 6yr, 132 configurations screened
Top-ranked config: zero losing years, worst year 2023 +50.1%; 68 of 132 passed the filter
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ── Data from r39 (2026-03-02) ─────────────────────────────────────────────
# Top-ranked configuration (VR8_56_T50_D4), Phase 2 table, unlimited slots
years = [2020, 2021, 2022, 2023, 2024, 2025]
yearly_returns = [517.9, 145.1, 344.0, 50.1, 293.3, 67.5]  # percent

# Screen: PF > 1.0, N > 1,000 and at most one losing year
funnel_labels = ['Total configs\ntested', 'Passed PF > 1.0, N > 1,000,\nat most 1 losing year']
funnel_values = [132, 68]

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

gs = fig.add_gridspec(1, 2, hspace=0.4, wspace=0.42,
                      top=0.82, bottom=0.12, left=0.07, right=0.97)
ax1 = fig.add_subplot(gs[0, 0])  # Yearly returns bar
ax2 = fig.add_subplot(gs[0, 1])  # Funnel chart

for ax in [ax1, ax2]:
    ax.set_facecolor(BG_CARD)
    ax.tick_params(colors=TEXT_MAIN, labelsize=9)
    for spine in ax.spines.values():
        spine.set_edgecolor(BG_BORDER)
    ax.title.set_color(TEXT_MAIN)
    ax.xaxis.label.set_color(TEXT_SUB)
    ax.yaxis.label.set_color(TEXT_SUB)

# ── Chart 1: Yearly Returns for the Winning Config ───────────────────────
x = np.arange(len(years))
bar_cols = [GREEN if r > 100 else (ORANGE if r > 60 else '#58a6ff') for r in yearly_returns]
bars = ax1.bar(x, yearly_returns, 0.55, color=bar_cols, alpha=0.88,
               edgecolor=BG_BORDER, linewidth=0.8, zorder=3)

for bar, ret in zip(bars, yearly_returns):
    # Return label on top
    ax1.text(bar.get_x() + bar.get_width()/2, ret + 8,
             f'+{ret:.1f}%', ha='center', va='bottom',
             fontsize=10, color=TEXT_MAIN, fontweight='bold')

# Highlight worst year
ax1.text(3, 100, 'Worst year', ha='center', fontsize=9, color=ACCENT)

ax1.axhline(0, color=RED, ls='--', lw=1.2, alpha=0.6, zorder=2)
ax1.set_xticks(x)
ax1.set_xticklabels([f'Block {i + 1}' for i in range(len(years))], fontsize=10)
ax1.set_ylabel('Annual Return  (%,  1x compound)', fontsize=10)
ax1.set_ylim(-30, 620)
ax1.set_title('Top-Ranked Configuration — Annual Returns\n'
              'No losing 365-day block (per-symbol history, not calendar years)  ·  unlimited slots',
              fontsize=11, fontweight='bold', pad=10)
ax1.grid(axis='y', alpha=0.12, color=BG_BORDER, zorder=0)
ax1.text(0, -22, 'Every bar ≥ +50%', fontsize=9, color=GREEN,
         fontstyle='italic')

# ── Chart 2: Screening Funnel ────────────────────────────────────────────
bar_widths = [0.6, 0.6]
fcolors = ['#3d444d', '#58a6ff']

for i, (fv, fw, fc, fl) in enumerate(
        zip(funnel_values, bar_widths, fcolors, funnel_labels)):
    ax2.bar(i, fv, fw, color=fc, alpha=0.88, edgecolor=BG_BORDER,
            linewidth=0.8, zorder=3)
    ax2.text(i, fv + 3, str(fv), ha='center', va='bottom',
             fontsize=18,
             color=TEXT_MAIN, fontweight='bold')
    ax2.text(i, -15, fl, ha='center', va='top',
             fontsize=9, color=TEXT_SUB, multialignment='center')

# Arrows between bars
for i in range(len(funnel_values) - 1):
    ax2.annotate('', xy=(i + 0.5, funnel_values[i + 1] / 2 + 10),
                 xytext=(i + 0.5, funnel_values[i] / 2 + 10),
                 arrowprops=dict(arrowstyle='->', color=TEXT_SUB, lw=1.5))

# Failure annotations
ax2.text(0.5, 72, f'{132-68} failed\nthe screen',
         ha='center', fontsize=8.5, color=RED, multialignment='center',
         bbox=dict(boxstyle='round,pad=0.3', facecolor='#21262d',
                   edgecolor=RED, alpha=0.8))

ax2.set_xlim(-0.6, 1.6)
ax2.set_ylim(-30, 155)
ax2.set_xticks([])
ax2.set_ylabel('Configurations', fontsize=10)
ax2.set_title('Screen — 132 Configs → 68 Passed\n'
              'Several of the 68, not just one, had no losing year',
              fontsize=11, fontweight='bold', pad=10)
ax2.grid(axis='y', alpha=0.12, color=BG_BORDER, zorder=0)

# ── Title & Footer ───────────────────────────────────────────────────────────
fig.text(0.50, 0.93,
         '132 Configs Screened. 68 Passed. The Top-Ranked One Had No Losing Year.',
         ha='center', fontsize=15, fontweight='bold', color=TEXT_MAIN)
fig.text(0.50, 0.88,
         '132 configs screened across 6yr Binance data  ·  '
         'filter: PF > 1.0, N > 1,000, at most one losing year',
         ha='center', fontsize=10, color=TEXT_SUB)

fig.text(0.50, 0.04,
         '50 USDT-M perpetuals  ·  6yr historical Binance data (backtest)  ·  '
         '132 configurations  ·  2020–2025',
         ha='center', fontsize=9, color=TEXT_SUB, style='italic')

out = Path(__file__).parent / 'post_012_yearly_consistency.png'
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=BG_DARK)
print(f'Saved: {out}')
