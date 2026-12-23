"""GDB 02, slide 19: composition of the liabilities of a «Typical Commercial Bank».

Shares are read from the legend of the slide: an illustrative example, with no source or date.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-02/fig05.png")

# Item and share of the liabilities in percent, clockwise from twelve o'clock as on the slide.
SLICES = [
    ("Depositi a vista", 55),
    ("Obbligazioni", 20),
    ("Raccolta interbancaria", 15),
    ("Capitale proprio", 10),
]
LEGEND_ENTRY = "{} ({}%)"
# Funding items in three shades of the one colour, equity in grey as on the slide.
FUNDING_SHADES = [1.0, 0.7, 0.45]
COLORS = [tint(style.BLUE, shade) for shade in FUNDING_SHADES] + [style.GREY]
START_ANGLE = 90
SEPARATOR_WIDTH = 1.2
SEPARATOR_COLOR = "white"
HEIGHT_RATIO = 0.42
LEGEND_ANCHOR = (0.95, 0.5)
LEGEND_SIZE = 10
LEGEND_LOCATION = "center left"


def draw_pie(ax):
    """Draw the slices clockwise from the top and return their patches."""
    shares = [share for _, share in SLICES]
    wedges, _ = ax.pie(
        shares,
        colors=COLORS,
        startangle=START_ANGLE,
        counterclock=False,
        wedgeprops={"edgecolor": SEPARATOR_COLOR, "linewidth": SEPARATOR_WIDTH},
    )
    return wedges


def draw_legend(ax, wedges):
    """Write the legend beside the pie, with each share in brackets as on the slide."""
    entries = [LEGEND_ENTRY.format(name, share) for name, share in SLICES]
    ax.legend(
        wedges,
        entries,
        loc=LEGEND_LOCATION,
        bbox_to_anchor=LEGEND_ANCHOR,
        fontsize=LEGEND_SIZE,
    )


fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
draw_legend(ax, draw_pie(ax))
style.save(fig, OUT)
