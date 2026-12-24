"""
Quant Insight #011 — README hero and social preview
===================================================
The full chart (post_011_is_oos_divergence.png) has two panels and small labels;
shrunk to a phone screen its numbers are 3-4 px tall. This script draws the same
seven IS -> OOS pairs as one dumbbell chart with large type, in two sizes:

- post_011_hero.png          1200 x 900, README hero (readable at 390 px wide)
- post_011_social_preview.png 1280 x 640, GitHub social preview card

Numbers are the same r59 values as post_011_is_oos_divergence.py.
The ratio is computed from the rounded PFs; r59 reports 0.637 ... 0.450.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

variants = [
    # (label, IS_PF, OOS_PF)
    ("A", 2.16, 1.38),
    ("B", 2.55, 1.45),
    ("C", 2.59, 1.43),
    ("D", 2.76, 1.49),
    ("E", 2.97, 1.51),
    ("F", 2.99, 1.52),
    ("G", 3.51, 1.58),
]
THRESHOLD = 0.85

BG_DARK = '#0d1117'
BG_CARD = '#161b22'
BG_BORDER = '#30363d'
TEXT_MAIN = '#f0f6fc'
TEXT_SUB = '#8b949e'
RED = '#f85149'
ACCENT = '#58a6ff'
ORANGE = '#d29922'

HERE = Path(__file__).parent


def dumbbell(ax, fs):
    """Draw IS -> OOS dumbbells. fs is the base font size in points."""
    ax.set_facecolor(BG_CARD)
    for spine in ax.spines.values():
        spine.set_edgecolor(BG_BORDER)
    y = np.arange(len(variants))[::-1]
    for yi, (label, is_pf, oos_pf) in zip(y, variants):
        ax.plot([oos_pf, is_pf], [yi, yi], color=BG_BORDER, lw=fs * 0.35, zorder=2,
                solid_capstyle='round')
        ax.scatter([is_pf], [yi], s=fs * 14, color=ACCENT, zorder=3)
        ax.scatter([oos_pf], [yi], s=fs * 14, color=ORANGE, zorder=3)
        # Offsets in points, so the gap to the dot is the same at any figure size.
        ax.annotate(f'{is_pf:.2f}', (is_pf, yi), xytext=(fs * 0.8, 0),
                    textcoords='offset points', va='center', ha='left',
                    fontsize=fs, color=ACCENT, fontweight='bold')
        ax.annotate(f'{oos_pf:.2f}', (oos_pf, yi), xytext=(-fs * 0.8, 0),
                    textcoords='offset points', va='center', ha='right',
                    fontsize=fs, color=ORANGE, fontweight='bold')
        ratio = oos_pf / is_pf
        ax.text(4.55, yi, f'{ratio:.2f}', va='center', ha='right',
                fontsize=fs, color=RED, fontweight='bold')
    ax.axvline(1.0, color=RED, ls='--', lw=1.4, alpha=0.6, zorder=1)
    ax.text(1.0, len(variants) - 0.35, 'break-even', color=RED, alpha=0.8,
            fontsize=fs * 0.8, ha='center', va='bottom')
    ax.text(4.55, len(variants) - 0.35, 'OOS/IS', color=RED, fontsize=fs * 0.8,
            ha='right', va='bottom')
    ax.set_yticks(y)
    ax.set_yticklabels([v[0] for v in variants], fontsize=fs, color=TEXT_SUB)
    ax.set_xlim(0.55, 4.6)
    ax.set_ylim(-0.6, len(variants) + 0.2)
    ax.set_xticks([1, 2, 3])
    ax.tick_params(axis='x', colors=TEXT_SUB, labelsize=fs * 0.85)
    ax.tick_params(axis='y', length=0)
    ax.set_xlabel('Profit factor', fontsize=fs * 0.85, color=TEXT_SUB)
    ax.grid(axis='x', alpha=0.15, color=BG_BORDER, zorder=0)


plt.style.use('dark_background')

# ── Hero: 1200 x 900, every label >= 15 pt so it survives a 390 px screen ──
fig = plt.figure(figsize=(8, 6), dpi=150)
fig.patch.set_facecolor(BG_DARK)
ax = fig.add_axes([0.09, 0.16, 0.88, 0.59])
dumbbell(ax, fs=15)
fig.text(0.05, 0.93, 'In-sample PF 2.16–3.51 → out-of-sample 1.38–1.58',
         fontsize=17, fontweight='bold', color=TEXT_MAIN, ha='left')
fig.text(0.05, 0.86, f'0 of 7 variants kept {THRESHOLD:.0%} of their edge',
         fontsize=16, color=RED, ha='left', fontweight='bold')
fig.text(0.05, 0.80, '●', color=ACCENT, fontsize=15, va='center')
fig.text(0.085, 0.80, 'IS 2020–22', color=TEXT_MAIN, fontsize=15, va='center')
fig.text(0.30, 0.80, '●', color=ORANGE, fontsize=15, va='center')
fig.text(0.335, 0.80, 'OOS 2023–25', color=TEXT_MAIN, fontsize=15, va='center')
fig.text(0.05, 0.02, '60 Binance USDT-M perpetuals · backtest · OOS years were not unseen in selection',
         fontsize=12, color=TEXT_SUB, ha='left')
out = HERE / 'post_011_hero.png'
fig.savefig(out, dpi=150, facecolor=BG_DARK)
plt.close(fig)
print(f'Saved: {out}')

# ── Social preview: 1280 x 640 (GitHub's recommended size) ──────────────────
fig = plt.figure(figsize=(12.8, 6.4), dpi=100)
fig.patch.set_facecolor(BG_DARK)
fig.text(0.05, 0.80, '14 lessons from validating\na crypto futures system',
         fontsize=26, fontweight='bold', color=TEXT_MAIN, ha='left', va='top',
         linespacing=1.25)
fig.text(0.05, 0.50, 'Backtest profit factors shrank\n36–55% on the later years.',
         fontsize=20, color=TEXT_SUB, ha='left', va='top', linespacing=1.35)
fig.text(0.05, 0.22, '●', color=ACCENT, fontsize=18, va='center')
fig.text(0.075, 0.22, 'in-sample', color=TEXT_MAIN, fontsize=18, va='center')
fig.text(0.205, 0.22, '●', color=ORANGE, fontsize=18, va='center')
fig.text(0.23, 0.22, 'out-of-sample', color=TEXT_MAIN, fontsize=18, va='center')
fig.text(0.05, 0.08, 'crypto-quant-insights', fontsize=16, color=TEXT_SUB,
         ha='left', family='monospace')
ax = fig.add_axes([0.57, 0.14, 0.40, 0.76])
dumbbell(ax, fs=14)
out = HERE / 'post_011_social_preview.png'
fig.savefig(out, dpi=100, facecolor=BG_DARK)
plt.close(fig)
print(f'Saved: {out}')
