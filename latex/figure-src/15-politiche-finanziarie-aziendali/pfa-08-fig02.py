"""PFA 08, slide 7: prezzo del titolo Microsoft dal 9 al 15 novembre 2004, con lo stacco del dividendo straordinario.

The slide is a screenshot of the Yahoo! Finance chart, which has no data table. The prices below are traced on the ink
of the line in the 1170 x 827 render of the slide: the vertical axis is calibrated on its gridlines (30 dollars at
y = 329 px, 64 px per dollar) and every value is the median height of the line over 7 px. The reading is good to about
0.1 dollars, which is why the caption of the chapter calls the curve indicative. The volume panel of the slide is not
redrawn: the text does not use it.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import style

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-08/fig02.png")

# Prices in dollars, one run per trading day (Tue 9, Wed 10, Thu 11, Fri 12, Mon 15 November 2004), sampled every
# STEP_PX pixels of the slide from FIRST_PX pixels after the left edge of the day.
DAY_LABELS = ("Mar 9", "Mer 10", "Gio 11", "Ven 12", "Lun 15")
PRICES_BY_DAY = (
    (29.50, 29.52, 29.45, 29.46, 29.47, 29.43, 29.47, 29.53, 29.55, 29.53, 29.62, 29.62, 29.66, 29.70, 29.78, 29.80,
     29.86, 29.84, 29.81, 29.79),
    (29.88, 29.84, 29.82, 29.79, 29.75, 29.75, 29.80, 29.82, 29.85, 29.84, 29.83, 29.83, 29.82, 29.82, 29.83, 29.83,
     29.85, 29.80, 29.78, 29.79),
    (29.91, 29.93, 29.99, 29.99, 30.05, 30.01, 30.02, 30.01, 30.02, 30.00, 29.95, 29.90, 29.89, 29.91, 29.95, 29.95,
     29.92, 29.95, 29.97, 29.98),
    (30.02, 29.96, 29.91, 29.91, 29.94, 29.97, 29.96, 29.95, 29.89, 29.88, 29.88, 29.95, 29.96, 29.92, 29.91, 29.94,
     29.98, 29.98, 29.92, 29.89),
    (27.37, 27.29, 27.28, 27.27, 27.31, 27.31, 27.32, 27.30, 27.27, 27.27, 27.30, 27.29, 27.29, 27.27, 27.24, 27.26,
     27.28, 27.34, 27.33, 27.34),
)
DAY_WIDTH_PX = 140.0
FIRST_PX = 2.0
STEP_PX = 7.0

# The vertical axis of the slide runs from 27 to 31 dollars.
Y_LIMITS = (27.0, 31.0)
Y_TICKS = range(27, 32)
HEIGHT_RATIO = 0.6

LINE_WIDTH = 1.4
SEPARATOR_WIDTH = 0.7
LABEL_SIZE = 9.5
EX_DIVIDEND_LABEL = "ex-dividend\ndividendo 3 \\$"
EX_DIVIDEND_LABEL_Y = 28.6
EX_DIVIDEND_ARROW_TIP_Y = 27.55
ARROW_WIDTH = 1.0
ARROW_HEAD_SCALE = 8


def day_positions() -> list[np.ndarray]:
    """Return, for each trading day, the horizontal positions of its prices on a scale where a day is 1 wide."""
    return [index + (FIRST_PX + STEP_PX * np.arange(len(prices))) / DAY_WIDTH_PX
            for index, prices in enumerate(PRICES_BY_DAY)]


def draw_prices(ax) -> None:
    """Draw the price line one day at a time: the nights between sessions are not traded, so the line breaks."""
    for positions, prices in zip(day_positions(), PRICES_BY_DAY):
        ax.plot(positions, prices, color=style.BLUE, lw=LINE_WIDTH)


def draw_ex_dividend_mark(ax) -> None:
    """Point at the last session, the ex-dividend date, with a two-line label."""
    last_day = len(PRICES_BY_DAY) - 1
    x = last_day + 0.5
    ax.annotate(EX_DIVIDEND_LABEL, xy=(x, EX_DIVIDEND_ARROW_TIP_Y), xytext=(x, EX_DIVIDEND_LABEL_Y), ha="center",
                va="bottom", fontsize=LABEL_SIZE, color=style.DARK,
                arrowprops=dict(arrowstyle="-|>", color=style.DARK, lw=ARROW_WIDTH, mutation_scale=ARROW_HEAD_SCALE,
                                shrinkA=2, shrinkB=0))


def draw_axes(ax) -> None:
    """Set the dollar scale and name each session under its own band, separated by thin vertical lines."""
    days = len(PRICES_BY_DAY)
    ax.set_xlim(0, days)
    ax.set_ylim(*Y_LIMITS)
    ax.set_yticks(list(Y_TICKS))
    ax.set_ylabel("Prezzo (dollari)")
    ax.set_xticks([day + 0.5 for day in range(days)])
    ax.set_xticklabels(DAY_LABELS)
    ax.tick_params(axis="x", length=0)
    for edge in range(1, days):
        ax.axvline(edge, color=style.GREY, lw=SEPARATOR_WIDTH)


def main() -> None:
    """Draw the figure and write its PNG and PDF."""
    fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
    draw_axes(ax)
    draw_prices(ax)
    draw_ex_dividend_mark(ax)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
