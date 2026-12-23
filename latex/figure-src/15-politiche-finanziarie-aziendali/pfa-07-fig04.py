"""PFA 07, slide 14: proceeds of IPOs (bars) and first-day return (line), 1990 to 2020.

The slide gives no figures. Bars and markers were read on the image of the chart (0.18 units per pixel on the 0-80 axis,
so a reading is good to a few tenths) and the markers of the two peak years (1999 and 2000) were set to the values the
chapter quotes, about 71% and 57%. The figure is a reconstruction. Both series share one axis, as on the slide. The
slide ends at the bar of 2020, so 2020 is the last year drawn.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
import modello_quotazione as model

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-07/fig04.png")

FIRST_YEAR = 1990
# Issue proceeds in billions of dollars, one value per year from 1990 to 2020.
PROCEEDS = (
    4.2, 15.3, 22.7, 31.2, 16.8, 27.6, 41.8, 31.5, 33.4, 64.5, 64.5, 34.1, 21.9, 8.8, 31.2, 28.0,
    30.2, 35.6, 22.5, 13.1, 29.5, 26.7, 30.8, 38.3, 42.0, 21.9, 12.4, 22.9, 33.4, 39.1, 61.6,
)
# First-day return in percent, same years.
RETURNS = (
    11.1, 11.9, 10.7, 12.5, 9.8, 21.4, 17.5, 14.2, 21.8, 71.0, 57.0, 14.3, 9.1, 11.6, 12.4, 10.7,
    12.4, 13.9, 5.8, 10.0, 9.5, 13.1, 18.0, 20.7, 15.1, 19.1, 14.7, 13.1, 18.7, 23.5, 41.7,
)
YEARS = tuple(range(FIRST_YEAR, FIRST_YEAR + len(PROCEEDS)))

HEIGHT_RATIO = 0.62
Y_LIMIT = 80
Y_STEP = 10
BAR_WIDTH = 0.7
MARKER = "D"
MARKER_SIZE = 3
LINE_WIDTH = 1.2
# The slide labels every second year, turned by 45 degrees so the numerals do not touch.
YEAR_TICK_STEP = 2
YEAR_LABEL_ROTATION = 45
PROCEEDS_LABEL = "Proventi delle IPO, miliardi di dollari"
RETURN_LABEL = "Rendimento del primo giorno, %"


def draw_series(ax) -> None:
    """Draw the proceeds as bars and the first-day return as a line with a marker for each year."""
    ax.bar(YEARS, PROCEEDS, width=BAR_WIDTH, color=model.BAR_COLOR, label=PROCEEDS_LABEL)
    ax.plot(YEARS, RETURNS, color=style.RED, marker=MARKER, markersize=MARKER_SIZE, lw=LINE_WIDTH, label=RETURN_LABEL)


def draw_year_axis(ax) -> None:
    """Label every second year on the horizontal axis."""
    ticks = list(range(FIRST_YEAR, YEARS[-1] + 1, YEAR_TICK_STEP))
    ax.set_xticks(ticks)
    ax.set_xticklabels(ticks, rotation=YEAR_LABEL_ROTATION, ha="right", rotation_mode="anchor")


def main() -> None:
    """Draw the figure and write its PNG and PDF."""
    fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
    draw_series(ax)
    model.setup_value_axis_y(ax, Y_LIMIT, Y_STEP)
    draw_year_axis(ax)
    # Matplotlib lists line handles before bar handles whatever the drawing order, so reversing puts the proceeds
    # first, as in the slide.
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles[::-1], labels[::-1], loc="upper right", fontsize=model.NOTE_SIZE)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
