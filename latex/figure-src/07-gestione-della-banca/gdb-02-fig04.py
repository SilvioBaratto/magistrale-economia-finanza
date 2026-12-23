"""GDB 02, slide 18: average cost of funding by instrument.

Values are read from the labels printed on the slide, which gives no source, date or kind of cost.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-02/fig04.png")

# Instrument and cost in percent, from the top bar to the bottom bar as on the slide.
INSTRUMENTS = [
    ("Conti correnti", 0.7),
    ("Certificati di deposito", 3.2),
    ("Obbligazioni senior", 4.1),
    ("Obbligazioni subordinate", 6.5),
]
PERCENT_FORMAT = "{:.1f}%"
DECIMAL_POINT = "."
DECIMAL_COMMA = ","
HEIGHT_RATIO = 0.3
BAR_HEIGHT = 0.55
LABEL_PADDING = 3
TEXT_SIZE = 10
# Room to the right of the longest bar, so that its label stays inside the axes.
X_MAX = 7.6


def percent_label(value):
    """Format a percentage with one decimal and the Italian decimal comma."""
    return PERCENT_FORMAT.format(value).replace(DECIMAL_POINT, DECIMAL_COMMA)


def draw_bars(ax):
    """Draw one bar per instrument, proportional to its cost, with the value at the bar end."""
    names = [name for name, _ in INSTRUMENTS]
    values = [value for _, value in INSTRUMENTS]
    bars = ax.barh(names, values, height=BAR_HEIGHT, color=style.BLUE)
    ax.bar_label(
        bars,
        labels=[percent_label(value) for value in values],
        padding=LABEL_PADDING,
        fontsize=TEXT_SIZE,
    )
    ax.invert_yaxis()


def keep_labels_only(ax):
    """Drop the horizontal axis: the value labels on the bars carry the numbers."""
    ax.set_xlim(0, X_MAX)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=TEXT_SIZE)


fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
draw_bars(ax)
keep_labels_only(ax)
style.save(fig, OUT)
