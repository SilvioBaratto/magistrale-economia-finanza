"""Euribor 6M series (2006-2011) and the swap, cap and collar rates built on it, for PFA chapter 09 (fig03-fig06).

The four figures redraw slides 32, 33, 39 and 41, which all plot the same Euribor 6M curve. The curve is read
once from the picture of slide 32 and kept here, so that the figures cannot drift apart; the cap and the collar
are then computed from it with their formulas, as min(Euribor, cap) and min(max(Euribor, floor), cap).

The figure scripts import this module by name: Python puts the folder of a running script on sys.path.
"""
import sys
from pathlib import Path

import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure

# Scripts are run as plain files, so the shared style module is only importable once its folder is added
# by hand.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style  # noqa: E402

ASSET_DIR = style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-09"

START_YEAR = 2006
MONTHS_PER_YEAR = 12

# Euribor 6M in percent, one value per month from January 2006 to October 2011 (70 months). The slide gives
# no numbers: the values are read from the picture of slide 32 at the monthly position of each kink, to
# within about 0.1 percentage points, and the peak of 5.4 is the one the slide shows in late 2008.
EURIBOR_6M = (
    2.65, 2.70, 2.80, 2.95, 3.05, 3.15, 3.25, 3.35, 3.45, 3.60, 3.70, 3.75, 3.85, 3.90, 3.95, 4.05, 4.15, 4.25,
    4.30, 4.40, 4.70, 4.75, 4.65, 4.75, 4.65, 4.40, 4.40, 4.70, 4.85, 4.95, 5.15, 5.15, 5.20, 5.40, 4.80, 3.80,
    3.00, 2.20, 1.90, 1.65, 1.55, 1.45, 1.30, 1.15, 1.10, 1.00, 1.00, 1.00, 1.00, 0.95, 0.95, 0.95, 0.95, 1.00,
    1.05, 1.15, 1.15, 1.20, 1.25, 1.25, 1.25, 1.35, 1.40, 1.55, 1.70, 1.70, 1.80, 1.80, 1.75, 1.75,
)
LAST_MONTH = len(EURIBOR_6M) - 1

# Rates of the slides, in percent. The traditional swap is fixed at 3.46; the multiphase swap changes rate
# twice, the first time a month before 1 January 2008 and the second a month before 1 January 2011 (the
# slide draws the steps just left of the year ticks).
IRS_RATE = 3.46
MULTIPHASE_START_MONTHS = (0, 23, 59)
MULTIPHASE_RATES = (2.46, 3.46, 4.66)
CAP_STRIKE = 4.0
FLOOR_STRIKE = 2.0

# The slides draw the rate axis from 0 to 6 and the time axis from 1 January 2006 to the end of the series.
RATE_RANGE = (0, 6)
TIME_AXIS_END = START_YEAR + LAST_MONTH / MONTHS_PER_YEAR
YEAR_TICKS = tuple(range(START_YEAR, int(TIME_AXIS_END) + 1))
RATE_AXIS_LABEL = "Tasso (%)"
DATE_AXIS_LABEL = "Data"
SAMPLES_PER_MONTH = 20

EURIBOR_COLOR = style.DARK
EURIBOR_LINE_WIDTH = 1.4
RATE_LINE_WIDTH = 1.9
HEDGED_RATE_COLOR = style.RED
MULTIPHASE_COLOR = style.BLUE
LEGEND_LOCATION = "upper right"
DASHED = (0, (4, 2))
LEVEL_LABEL_SIZE = 9.5
LEVEL_LABEL_GAP = 4
# Drawing layers relative to the Euribor curve, so that the figures that put a line above or below it follow
# this module if the Euribor layer ever changes.
EURIBOR_Z_ORDER = 3
ABOVE_EURIBOR_Z_ORDER = EURIBOR_Z_ORDER + 1
BELOW_EURIBOR_Z_ORDER = EURIBOR_Z_ORDER - 1


def month_to_year(months):
    """Convert months from 1 January 2006 into a fractional calendar year, the unit of the time axis."""
    return START_YEAR + np.asarray(months, dtype=float) / MONTHS_PER_YEAR


def time_grid() -> np.ndarray:
    """Fractional years at which the curves are sampled, from the first to the last month of the series."""
    return month_to_year(np.linspace(0, LAST_MONTH, LAST_MONTH * SAMPLES_PER_MONTH + 1))


def euribor_6m(years) -> np.ndarray:
    """Euribor 6M in percent at the given fractional years, linear between the monthly values.

    Args:
        years: Fractional years inside the series, scalar or array.

    Returns:
        The rate, with the shape of ``years``.
    """
    months = (np.asarray(years, dtype=float) - START_YEAR) * MONTHS_PER_YEAR
    return np.interp(months, np.arange(len(EURIBOR_6M)), EURIBOR_6M)


def rate_with_cap(rate, strike=CAP_STRIKE):
    """Rate paid by a borrower who buys a cap, before the premium: min(rate, strike)."""
    return np.minimum(rate, strike)


def rate_with_collar(rate, floor=FLOOR_STRIKE, cap=CAP_STRIKE):
    """Rate of a borrower who buys a cap and sells a floor, before the premiums: min(max(rate, floor), cap)."""
    return np.minimum(np.maximum(rate, floor), cap)


def multiphase_path() -> tuple[np.ndarray, np.ndarray]:
    """Vertices of the step line of the multiphase swap rate, from the first to the last month of the series.

    Returns:
        The fractional years and the rates in percent of the vertices, with a vertical step at each change.
    """
    first_month, *change_months = MULTIPHASE_START_MONTHS
    years = np.concatenate([[month_to_year(first_month)], np.repeat(month_to_year(change_months), 2),
                            [month_to_year(LAST_MONTH)]])
    rates = np.repeat(MULTIPHASE_RATES, 2)
    return years, rates


def new_rate_plane() -> tuple[Figure, Axes]:
    """Create the axes of a rate-against-time plot: dates on x, rate in percent on y.

    Returns:
        The ``(fig, ax)`` pair, with the year ticks written as the 1 January dates of the slides.
    """
    fig, ax = style.figure()
    ax.set_xlim(START_YEAR, TIME_AXIS_END)
    ax.set_ylim(*RATE_RANGE)
    ax.set_xticks(YEAR_TICKS, [f"01/01/{year % 100:02d}" for year in YEAR_TICKS])
    ax.set_yticks(range(RATE_RANGE[0], RATE_RANGE[1] + 1))
    ax.set_xlabel(DATE_AXIS_LABEL)
    ax.set_ylabel(RATE_AXIS_LABEL)
    return fig, ax


def draw_euribor(ax: Axes, dashed: bool = False) -> None:
    """Draw the Euribor 6M curve, solid as in the swap slides or dashed as in the cap and collar slides."""
    years = time_grid()
    ax.plot(years, euribor_6m(years), color=EURIBOR_COLOR, lw=EURIBOR_LINE_WIDTH,
            ls=DASHED if dashed else "-", label="Euribor 6M", zorder=EURIBOR_Z_ORDER)


def rate_label(rate: float, name: str = "") -> str:
    """Write a rate level for a label: the rate in percent with a decimal comma, after ``name`` if one is given.

    Args:
        rate: Rate in percent, for example ``2.46`` or ``4.0``.
        name: Optional name written before the rate, for example ``cap``.

    Returns:
        The label, for example ``2,46%`` or ``cap 4%``.
    """
    text = f"{rate:g}%".replace(".", ",")
    return f"{name} {text}" if name else text


def draw_level_label(ax: Axes, year: float, rate: float, text: str, above: bool) -> None:
    """Write the name of a rate level next to its line, centred on a given year.

    Args:
        ax: Axes of the rate plane.
        year: Fractional year at which the label is centred.
        rate: Rate in percent of the line the label belongs to.
        text: Label, for example ``cap 4%``.
        above: True to write the label above the line, False to write it below.
    """
    offset = LEVEL_LABEL_GAP if above else -LEVEL_LABEL_GAP
    ax.annotate(text, xy=(year, rate), xytext=(0, offset), textcoords="offset points", ha="center",
                va="bottom" if above else "top", fontsize=LEVEL_LABEL_SIZE, color=style.DARK)
