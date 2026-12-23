"""GDB 02, slide 17: qualitative trend of funding, 2021-2025 (2025 estimated).

The slide prints no values, no unit and no source, so the figure shows the shape of the line only.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-02/fig03.png")

YEARS = ["2021", "2022", "2023", "2024", "2025 (est)"]
# Heights of the slide's line above its baseline, as shares of the last one. They only fix the
# shape: the slide has no vertical scale, so they stand for no quantity and carry no unit.
TREND = [0.25, 0.5, 0.4, 0.75, 1.0]
HEIGHT_RATIO = 0.3
LINE_WIDTH = 2.2
FILL_ALPHA = 0.22
Y_TOP = 1.1
X_PADDING = 0.3
TICK_SIZE = 10


def draw_trend(ax):
    """Draw the line and the area under it, one point per year."""
    positions = range(len(YEARS))
    ax.plot(positions, TREND, color=style.BLUE, linewidth=LINE_WIDTH, solid_capstyle="round")
    ax.fill_between(positions, TREND, color=style.BLUE, alpha=FILL_ALPHA, linewidth=0)
    ax.set_xticks(positions, YEARS, fontsize=TICK_SIZE)


def hide_vertical_axis(ax):
    """Remove the vertical axis, ticks and spine: the figure has no scale to show."""
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="x", length=0)
    ax.set_ylim(0, Y_TOP)
    ax.set_xlim(-X_PADDING, len(YEARS) - 1 + X_PADDING)


fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
draw_trend(ax)
hide_vertical_axis(ax)
style.save(fig, OUT)
