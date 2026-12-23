"""Helpers shared by the GDB chapter 03 charts drawn from the Capgemini slides.

Both charts print every value next to its bar, so a segment is drawn together with its label and
the axes keep nothing but the bars and the category names.
"""

from dataclasses import dataclass

from matplotlib.patches import Patch

import style
from modello_schemi import tint

BAR_HEIGHT = 0.62
VALUE_SIZE = 9
LABEL_SIZE = 8.5
NOTE_SIZE = 8
LEGEND_SIZE = 8.5
PERCENT_FORMAT = "{value}%"
WHITE = "white"
LOW_SHARE = 0.4
# Darker than the shared blue so that white text keeps its contrast on the widest segment.
DEEP_BLUE = "#33596A"
LEGEND_ANCHOR = (0.5, 1.0)
LEGEND_LOCATION = "lower center"
LEGEND_HANDLE_LENGTH = 1
LEGEND_COLUMN_SPACING = 1.2
NOTE_X = 0.0
NOTE_ALIGN = "left"


@dataclass(frozen=True)
class Level:
    """One kind of bar: its name in the legend, the colours of bar and value, its thickness."""

    name: str
    color: str
    text_color: str
    height: float = BAR_HEIGHT


LEVELS = [
    Level("Impatto significativo", DEEP_BLUE, WHITE),
    Level("Impatto moderato", style.BLUE, WHITE),
    Level("Impatto basso", tint(style.BLUE, LOW_SHARE), style.DARK),
]


def percent(value):
    """Format a whole percentage as printed on the slides."""
    return PERCENT_FORMAT.format(value=value)


def bare_axes(ax):
    """Remove every frame element but the category names, which sit on the left."""
    for side in ax.spines.values():
        side.set_visible(False)
    ax.tick_params(left=False, bottom=False, labelbottom=False)


def label_categories(ax, names):
    """Write the category names on the left, the first one on top."""
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels(names, fontsize=LABEL_SIZE)
    ax.invert_yaxis()


def draw_segment(ax, y, start, value, level):
    """Draw one stacked segment with its value inside and return where it ends.

    Args:
        ax: Axes of the chart.
        y: Row position of the bar.
        start: Left end of the segment.
        value: Width of the segment, in percentage points.
        level: Colours, thickness and legend name of the kind of bar the segment belongs to.
    """
    ax.barh(y, value, left=start, height=level.height, color=level.color, linewidth=0)
    ax.text(
        start + value / 2,
        y,
        percent(value),
        ha="center",
        va="center",
        fontsize=VALUE_SIZE,
        fontweight="bold",
        color=level.text_color,
    )
    return start + value


def level_legend(ax, levels, columns):
    """Put the legend of the given levels above the bars, in as many columns as asked."""
    handles = [Patch(facecolor=level.color, label=level.name) for level in levels]
    ax.legend(
        handles=handles,
        loc=LEGEND_LOCATION,
        bbox_to_anchor=LEGEND_ANCHOR,
        ncol=columns,
        fontsize=LEGEND_SIZE,
        handlelength=LEGEND_HANDLE_LENGTH,
        columnspacing=LEGEND_COLUMN_SPACING,
    )


def footnote(fig, text):
    """Write a note under the chart, aligned to the left edge of the figure."""
    fig.supxlabel(text, x=NOTE_X, ha=NOTE_ALIGN, fontsize=NOTE_SIZE, color=style.DARK)
