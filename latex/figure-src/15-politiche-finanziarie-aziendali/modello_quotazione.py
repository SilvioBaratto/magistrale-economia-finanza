"""Shared pieces of the figures of PFA chapter 07: bar colour, text sizes, the value axis and the horizontal bars.

Four charts of the chapter (fig01, fig03, fig04, fig05) are bar charts read against a value axis that starts at 0, so
the scale, the ticks and the light grid of that axis, and the layout of horizontal bars, live here. Each script keeps
only its own data and what is specific to its slide.
"""
import numpy as np

import style

BAR_COLOR = style.BLUE
LABEL_SIZE = 9
NOTE_SIZE = 8.5

HORIZONTAL_BAR_HEIGHT = 0.62


def _ticks(limit: float, step: float) -> np.ndarray:
    """Tick positions from 0 up to ``limit``, ``step`` apart."""
    # Half a step of slack so a limit that is a multiple of the step keeps its last tick despite rounding.
    return np.arange(0, limit + step / 2, step)


def setup_value_axis_x(ax, limit: float, step: float, label: str, last_tick: float | None = None) -> None:
    """Scale the horizontal axis of horizontal bars from 0 to ``limit`` and grid it.

    Args:
        ax: Axes of the chart.
        limit: Upper end of the axis; the lower end is 0, the base of the bars. It may exceed the last tick, to leave
            room for text beside the longest bar.
        step: Distance between the ticks.
        label: Axis name with its unit.
        last_tick: Position of the last tick; the axis limit when omitted.
    """
    ax.set_xlim(0, limit)
    ax.set_xticks(_ticks(limit if last_tick is None else last_tick, step))
    ax.set_xlabel(label)
    ax.xaxis.grid(True)
    ax.set_axisbelow(True)


def setup_value_axis_y(ax, limit: float, step: float, label: str = "") -> None:
    """Scale the vertical axis of vertical bars from 0 to ``limit`` and grid it.

    Args:
        ax: Axes of the chart.
        limit: Upper end of the axis; the lower end is 0, the base of the bars.
        step: Distance between the ticks.
        label: Axis name with its unit; left out when empty, because the legend already names the units.
    """
    ax.set_ylim(0, limit)
    ax.set_yticks(_ticks(limit, step))
    if label:
        ax.set_ylabel(label)
    ax.yaxis.grid(True)
    ax.set_axisbelow(True)


def draw_horizontal_bars(ax, values, height: float = HORIZONTAL_BAR_HEIGHT, color: str = BAR_COLOR):
    """Draw one horizontal bar per value, the first value on the top row.

    Args:
        ax: Axes of the chart.
        values: Bar lengths in axis units, from the top row to the bottom one.
        height: Thickness of a bar, as a fraction of the distance between two rows.
        color: Fill colour of the bars.

    Returns:
        The bar container, one patch per value in the order of ``values``.
    """
    bars = ax.barh(range(len(values)), values, height=height, color=color)
    ax.set_ylim(len(values) - 0.5, -0.5)
    return bars
