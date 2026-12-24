"""Post 010: Exit Mode Beats TP/SL — partial+trail vs standard exit structure."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

OUT = Path(__file__).parent / "post_010_exit_mode_beats_tpsl.png"

BG    = "#0d1117"
FG    = "#e6edf3"
SUB   = "#8b949e"
GRID  = "#21262d"
BLUE  = "#58a6ff"
GREEN = "#3fb950"
RED   = "#f85149"
GOLD  = "#d29922"
ORANGE = "#d29922"

fig = plt.figure(figsize=(18, 9), facecolor=BG)
fig.text(0.5, 0.955, "The Exit You Never Optimize",
         ha="center", fontsize=22, fontweight="bold", color=FG)
fig.text(0.5, 0.940,
         "101 exit combinations  ·  5 TP × 5 SL × 4 exit modes  ·  6yr Binance USDT-M  ·  50 symbols\n"
         "Backtest inflated by a 4h lookahead bug  ·  partial-exit R:R is not comparable with the other rows",
         ha="center", va="top", fontsize=11, color=SUB)

gs = gridspec.GridSpec(1, 3, figure=fig,
                       left=0.06, right=0.97, top=0.84, bottom=0.13, wspace=0.40)

# ── Panel 1: Cells achieving R:R ≥ 1.0 by exit mode ─────────────────────
ax1 = fig.add_subplot(gs[0])
ax1.set_facecolor(BG)

modes      = ["Standard\n(Fixed TP/SL)", "Trail\nOnly", "Partial\n+Trail", "Partial\n+BE+Trail"]
cells_pass = [10, 14, 25, 25]
mode_colors = [SUB, GOLD, BLUE, BLUE]

bars = ax1.bar(np.arange(4), cells_pass, color=mode_colors, width=0.55, zorder=3)
ax1.axhline(25, color=SUB, linestyle="--", linewidth=0.9, alpha=0.5)
ax1.text(3.6, 25.5, "all 25", color=SUB, fontsize=8)
for bar, val in zip(bars, cells_pass):
    ax1.text(bar.get_x() + bar.get_width()/2, val + 0.4,
             f"{val}/25" + ("*" if val == 14 else ""), ha="center", va="bottom", fontsize=11,
             color=FG, fontweight="bold")

ax1.set_xticks(np.arange(4))
ax1.set_xticklabels(modes, fontsize=9, color=SUB)
ax1.set_ylabel("TP×SL cells with R:R ≥ 1.0  (out of 25)", color=SUB, fontsize=10)
ax1.set_ylim(0, 30)
ax1.text(0.02, 0.96, "* not in the source report", transform=ax1.transAxes, color=SUB, fontsize=9)
ax1.set_title("Cells Achieving R:R ≥ 1.0", color=FG, fontsize=13, pad=8)
ax1.tick_params(colors=SUB)
for sp in ax1.spines.values(): sp.set_edgecolor(GRID)
ax1.yaxis.set_tick_params(labelcolor=SUB)
ax1.grid(axis="y", color=GRID, linewidth=0.6, zorder=0)

# ── Panel 2: PF of the best variant per exit mode (r7) ───────────────────
ax2 = fig.add_subplot(gs[1])
ax2.set_facecolor(BG)

best_pf = [1.35, 1.34, 1.33, 1.33]   # T38_S100_Std, T38_S100_Trl, T62_S100_PT, T62_S79_PBT
ax2.axhspan(1.23, 1.35, color=BLUE, alpha=0.12, zorder=1)
ax2.scatter(np.arange(4), best_pf, c=mode_colors, s=160, zorder=4)
for i, val in enumerate(best_pf):
    ax2.text(i, val + 0.012, f"{val:.2f}", ha="center", va="bottom", fontsize=11,
             color=FG, fontweight="bold")
ax2.text(1.5, 1.29, "PF range over all 101 variants: 1.23–1.35", ha="center", va="center",
         fontsize=9.5, color=BLUE)
ax2.set_xticks(np.arange(4))
ax2.set_xticklabels(modes, fontsize=9, color=SUB)
ax2.set_xlim(-0.5, 3.5)
ax2.set_ylabel("Profit Factor", color=SUB, fontsize=10)
ax2.set_ylim(1.18, 1.42)
ax2.set_title("PF of the Best Variant\n(per exit mode)", color=FG, fontsize=12, pad=8)
ax2.tick_params(colors=SUB)
for sp in ax2.spines.values(): sp.set_edgecolor(GRID)
ax2.yaxis.set_tick_params(labelcolor=SUB)
ax2.grid(axis="y", color=GRID, linewidth=0.6, zorder=0)

# ── Panel 3: R:R vs WR for 4 best-in-class exits ─────────────────────────
ax3 = fig.add_subplot(gs[2])
ax3.set_facecolor(BG)

# Best representative per mode (from r7 data)
names  = ["Standard\nbest", "Trail\nbest", "Partial\n+Trail best", "Partial+BE+Trail\n(r7 champion)"]
rr     = [0.56, 0.75, 1.16, 1.22]
wr     = [70.2, 63.7, 67.6, 66.7]
p_col  = [SUB, GOLD, BLUE, BLUE]

sc = ax3.scatter(rr, wr, c=p_col, s=200, zorder=4)
for i, (name, r, w) in enumerate(zip(names, rr, wr)):
    offset_x = 0.03 if r < 1.0 else -0.04
    offset_y = 1.5 if i != 3 else -2.5
    ha = "left" if r < 1.0 else "right"
    ax3.text(r + offset_x, w + offset_y, name,
             fontsize=8.5, color=p_col[i], ha=ha,
             bbox=dict(boxstyle="round,pad=0.2", facecolor="#21262d",
                       edgecolor=p_col[i], alpha=0.85))

ax3.axvline(1.0, color=SUB, linestyle="--", linewidth=1.0, alpha=0.6)
ax3.text(1.01, 71.5, "R:R = 1.0", color=SUB, fontsize=8, alpha=0.8)
ax3.set_xlabel("R:R (avg win / avg loss)", color=SUB, fontsize=10)
ax3.set_ylabel("Win Rate (%)", color=SUB, fontsize=10)
ax3.set_xlim(0.40, 1.45)
ax3.set_ylim(57, 75)
ax3.set_title("Best Per Exit Mode\n(R:R vs Win Rate)", color=FG, fontsize=12, pad=8)
ax3.tick_params(colors=SUB)
for sp in ax3.spines.values(): sp.set_edgecolor(GRID)
ax3.xaxis.set_tick_params(labelcolor=SUB)
ax3.yaxis.set_tick_params(labelcolor=SUB)
ax3.grid(color=GRID, linewidth=0.6, zorder=0)

fig.savefig(OUT, dpi=150, bbox_inches="tight", facecolor=BG)
print(f"Saved: {OUT}")
