"""PFA 07, slide 20: total direct costs of IPOs, SEOs, convertible bonds and bonds, by size of the proceeds.

The slide gives no figures. The bars were measured on the image of the chart (0.03 percentage points per pixel on the
0-12 axis, which puts the measures within 0.1 of the values below) and the values are the ones the chapter quotes,
rounded to a tenth: the figure is a reconstruction and does not promise exact costs.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
import modello_quotazione as model

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-07/fig05.png")

CLASSES = ("meno di 250", "250-500", "500-1.000", "oltre 1.000")
# Total direct costs in percent of the proceeds, one value per class of proceeds, from the smallest to the largest.
SERIES = (
    ("IPO", (9.3, 6.0, 5.4, 4.3), style.BLUE),
    ("SEO", (11.4, 2.7, 2.5, 1.7), style.RED),
    ("Obbligazioni convertibili", (6.5, 1.8, 2.0, 2.1), style.GREY),
    ("Obbligazioni", (0.75, 0.2, 0.5, 0.4), style.DARK),
)

HEIGHT_RATIO = 0.62
Y_LIMIT = 12
Y_STEP = 2
Y_LABEL = "Costi diretti totali (%)"
X_LABEL = "Proventi dell'emissione (milioni di dollari)"
# Share of the distance between two groups taken by the bars of a group; the rest is the gap between groups.
GROUP_FILL = 0.8
LEGEND_COLUMNS = 2


def draw_groups(ax) -> None:
    """Draw, for each class of proceeds, one bar per type of issue side by side."""
    bar_width = GROUP_FILL / len(SERIES)
    classes = np.arange(len(CLASSES))
    for slot, (name, values, color) in enumerate(SERIES):
        offset = (slot - (len(SERIES) - 1) / 2) * bar_width
        ax.bar(classes + offset, values, width=bar_width, color=color, label=name)
    ax.set_xticks(classes)
    ax.set_xticklabels(CLASSES)
    ax.set_xlabel(X_LABEL)


def main() -> None:
    """Draw the figure and write its PNG and PDF."""
    fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
    draw_groups(ax)
    model.setup_value_axis_y(ax, Y_LIMIT, Y_STEP, Y_LABEL)
    ax.legend(loc="upper right", ncols=LEGEND_COLUMNS, fontsize=model.NOTE_SIZE)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
