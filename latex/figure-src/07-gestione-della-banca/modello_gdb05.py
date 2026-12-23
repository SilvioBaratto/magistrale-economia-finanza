"""Bar, pie and note helpers shared by the GDB chapter 05 charts drawn from the AIPB slides.

The slides print every number where it is measured, next to its bar or inside its slice, so the
charts keep no axis: only the category names and the values. Every bar scale starts at zero, also
where the slide draws two charts with different scales, so that bars of one chart stay comparable.
"""

import textwrap
from dataclasses import dataclass

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_hex, to_rgb
from matplotlib.patches import Patch
from matplotlib.transforms import ScaledTranslation

import style
from modello_schemi import tint

BAR_HEIGHT = 0.62
LABEL_SIZE = 8.5
VALUE_SIZE = 8.5
TITLE_SIZE = 9.5
NOTE_SIZE = 8.5
EMPHASIS_SIZE = 11
LEGEND_SIZE = 8.5
VALUE_OFFSET_POINTS = 3
NOTE_GAP_POINTS = 2
TITLE_RAISE_POINTS = 4
PERCENT_FORMAT = "{value}%"
BOLD = "bold"
NORMAL = "normal"
WHITE = "white"
AXES_FRACTION = "axes fraction"
OFFSET_POINTS = "offset points"
CONSTRAINED_LAYOUT = "constrained"
TITLE_LEFT = "left"
TITLE_CENTER = "center"
# Darker than the shared blue so that white text keeps its contrast on the first slice.
DEEP_BLUE = "#33596A"
PALE_SHARE = 0.25
BAR_COLOR = style.BLUE
LUMINANCE_WEIGHTS = (0.299, 0.587, 0.114)
DARK_INK_LUMINANCE = 0.55

MIDDLE = 0.5
TOP_OF_AXES = 1.0
SIDE_COLUMN_X = 1.0
PIE_START_ANGLE = 90
SLICE_EDGE_WIDTH = 1.0
INLINE_RADIUS = 0.6
# A thin slice only has room for its label near the rim, where it is widest.
THIN_RADIUS = 0.8
THIN_SLICE_LIMIT = 10
PIE_ANCHOR = "N"
LEADER_RADIUS = 1.3
LEADER_LABEL_GAP = 0.34
LEADER_WIDTH = 0.6
LEGEND_ANCHOR = (0.5, 0.0)
LEGEND_LOCATION = "upper center"
LEGEND_HANDLE_LENGTH = 1
LEGEND_COLUMN_SPACING = 1.0


def percent(value):
    """Format a whole percentage as printed on the slides."""
    return PERCENT_FORMAT.format(value=value)


@dataclass(frozen=True)
class Bar:
    """One bar of a chart.

    ``text`` is printed at the end of the bar and ``side`` in an optional column on the right.
    """

    label: str
    value: float
    text: str
    side: str = ""


@dataclass(frozen=True)
class Slice:
    """One slice of a pie: its name and its share, in percentage points."""

    label: str
    value: float


def percent_bars(rows):
    """Build the bars of a percentage chart from ``(category, percentage)`` pairs."""
    return [Bar(label, value, percent(value)) for label, value in rows]


def percent_slices(rows):
    """Build the slices of a pie from ``(category, percentage)`` pairs."""
    return [Slice(label, value) for label, value in rows]


def page_grid(height_ratio, column_shares, row_shares):
    """Create a page-wide figure and a grid whose cells panels can span.

    Args:
        height_ratio: Height as a fraction of the page-fitting width.
        column_shares: Relative widths of the columns.
        row_shares: Relative heights of the rows.

    Returns:
        The ``(figure, grid)`` pair.
    """
    size = (style.WIDTH_IN, style.WIDTH_IN * height_ratio)
    fig = plt.figure(figsize=size, layout=CONSTRAINED_LAYOUT)
    grid = fig.add_gridspec(
        len(row_shares), len(column_shares), width_ratios=column_shares, height_ratios=row_shares
    )
    return fig, grid


def note_panel(fig, cell):
    """Create an axes without frame in a grid cell, to hold a note under a chart."""
    ax = fig.add_subplot(cell)
    ax.axis("off")
    return ax


def panel_title(ax, text, location=TITLE_LEFT):
    """Write the bold heading of a panel and return it, so that it can be moved."""
    return ax.set_title(
        text, loc=location, fontsize=TITLE_SIZE, fontweight=BOLD, pad=TITLE_RAISE_POINTS
    )


def _annotate(ax, text, xy, **options):
    """Write a text at a point, with an offset in points and the typeface of the panels."""
    return ax.annotate(
        text,
        xy=xy,
        xycoords=options.get("coords", AXES_FRACTION),
        xytext=options.get("nudge", (0, 0)),
        textcoords=OFFSET_POINTS,
        va=options.get("va", "center"),
        ha=options.get("ha", "center"),
        fontsize=options.get("size", VALUE_SIZE),
        fontweight=options.get("weight", NORMAL),
        color=options.get("color", style.DARK),
    )


def align_titles(fig, panels):
    """Start the left-aligned titles of some panels where the widest category names start.

    Call it once every panel of the group is drawn: the positions are measured after the layout
    has settled. The shift is kept in inches, so it survives the resizing of the figure.

    Args:
        fig: The figure that holds the panels.
        panels: ``(axes, title)`` pairs, the title being what ``bar_panel`` returned for the axes.
    """
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    left_edge = min(ax.yaxis.get_tightbbox(renderer).x0 for ax, _ in panels)
    for ax, title in panels:
        shift = ScaledTranslation((left_edge - ax.bbox.x0) / fig.dpi, 0, fig.dpi_scale_trans)
        title.set_transform(ax.transAxes + shift)


def bar_panel(ax, bars, limit, title, label_wrap, side_header="", label_size=LABEL_SIZE):
    """Draw a horizontal bar chart with the value at the end of each bar.

    Args:
        ax: Axes of the panel.
        bars: ``Bar`` rows, from the top one to the bottom one.
        limit: Scale of the panel: the value that fills the whole width. It also leaves the room
            that the printed values and the side column need.
        title: Heading of the panel, written above the category names.
        label_wrap: Characters per line of a category name.
        side_header: Text above the right edge of the panel: the heading of the side column, or
            the unit of the values when the bars have no side figure. Empty for none.
        label_size: Font size of the category names.

    Returns:
        The title of the panel, to be passed to ``align_titles``.
    """
    rows = range(len(bars))
    ax.barh(rows, [bar.value for bar in bars], height=BAR_HEIGHT, color=BAR_COLOR, linewidth=0)
    ax.set_xlim(0, limit)
    ax.set_yticks(rows)
    ax.set_yticklabels([textwrap.fill(bar.label, label_wrap) for bar in bars], fontsize=label_size)
    ax.invert_yaxis()
    for edge in ax.spines.values():
        edge.set_visible(False)
    ax.tick_params(left=False, bottom=False, labelbottom=False)
    for row, bar in zip(rows, bars):
        _annotate(
            ax,
            bar.text,
            (bar.value, row),
            coords="data",
            nudge=(VALUE_OFFSET_POINTS, 0),
            ha="left",
            weight=BOLD,
        )
        if bar.side:
            column = ax.get_yaxis_transform()
            _annotate(ax, bar.side, (SIDE_COLUMN_X, row), coords=column, ha="right")
    if side_header:
        position = (SIDE_COLUMN_X, TOP_OF_AXES)
        nudge = (0, NOTE_GAP_POINTS)
        _annotate(ax, side_header, position, nudge=nudge, va="bottom", ha="right", size=NOTE_SIZE)
    return panel_title(ax, title)


def emphasis(ax, caption, value, position):
    """Write a caption with a figure in bold under it, as the slides do for an average.

    Args:
        ax: Axes that holds the note.
        caption: Short description, for example the name of the average.
        value: The figure, written larger and in bold.
        position: ``(x, y)`` of the centre of the note, in axes fractions.
    """
    _annotate(ax, caption, position, nudge=(0, NOTE_GAP_POINTS), va="bottom", size=NOTE_SIZE)
    _annotate(
        ax,
        value,
        position,
        nudge=(0, -NOTE_GAP_POINTS),
        va="top",
        size=EMPHASIS_SIZE,
        weight=BOLD,
        color=DEEP_BLUE,
    )


def slice_colors(count):
    """Shades from the deep blue to a pale tint, so that neighbouring slices stay apart."""
    ramp = LinearSegmentedColormap.from_list("slices", [DEEP_BLUE, tint(style.BLUE, PALE_SHARE)])
    return [to_hex(ramp(index / max(count - 1, 1))) for index in range(count)]


def readable_ink(color):
    """Pick the text colour, dark or white, that reads better on a filled colour."""
    red, green, blue = to_rgb(color)
    weights = LUMINANCE_WEIGHTS
    luminance = weights[0] * red + weights[1] * green + weights[2] * blue
    return style.DARK if luminance > DARK_INK_LUMINANCE else WHITE


def _draw_pie(ax, slices):
    colors = slice_colors(len(slices))
    wedges, _ = ax.pie(
        [slice_.value for slice_ in slices],
        colors=colors,
        startangle=PIE_START_ANGLE,
        counterclock=False,
        wedgeprops={"edgecolor": WHITE, "linewidth": SLICE_EDGE_WIDTH},
    )
    return wedges, colors


def _direction(wedge):
    """Unit vector from the centre of the pie to the middle of the arc of a wedge."""
    angle = np.deg2rad((wedge.theta1 + wedge.theta2) / 2)
    return np.cos(angle), np.sin(angle)


def pie_inline(ax, slices, title, columns):
    """Draw a pie with each percentage inside its slice and the names in a legend below.

    Args:
        ax: Axes of the panel.
        slices: ``Slice`` rows, clockwise from the top.
        title: Centred heading of the panel.
        columns: Columns of the legend.
    """
    wedges, colors = _draw_pie(ax, slices)
    # Top-anchored, so that the title of a pie sits level with that of the bar panel beside it.
    ax.set_anchor(PIE_ANCHOR)
    for wedge, slice_, color in zip(wedges, slices, colors):
        x, y = _direction(wedge)
        radius = THIN_RADIUS if slice_.value < THIN_SLICE_LIMIT else INLINE_RADIUS
        _annotate(
            ax,
            percent(slice_.value),
            (radius * x, radius * y),
            coords="data",
            weight=BOLD,
            color=readable_ink(color),
        )
    handles = [Patch(facecolor=color, label=slice_.label) for slice_, color in zip(slices, colors)]
    ax.legend(
        handles=handles,
        loc=LEGEND_LOCATION,
        bbox_to_anchor=LEGEND_ANCHOR,
        ncol=columns,
        fontsize=LEGEND_SIZE,
        handlelength=LEGEND_HANDLE_LENGTH,
        columnspacing=LEGEND_COLUMN_SPACING,
    )
    panel_title(ax, title, TITLE_CENTER)


def _spread_labels(directions):
    """Height of each outside label: the height of its slice, pushed apart on each side.

    A label that would touch the one above it moves down, so that thin slices that sit next to
    each other keep readable names.
    """
    heights = [LEADER_RADIUS * y for _, y in directions]
    for side in (1, -1):
        members = [index for index, (x, _) in enumerate(directions) if x * side >= 0]
        members.sort(key=lambda index: -heights[index])
        for upper, lower in zip(members, members[1:]):
            heights[lower] = min(heights[lower], heights[upper] - LEADER_LABEL_GAP)
    return heights


def pie_leader(ax, slices, title, half_width, half_height):
    """Draw a pie with the name and the percentage of each slice written outside, on a leader.

    Args:
        ax: Axes of the panel.
        slices: ``Slice`` rows, clockwise from the top.
        title: Centred heading of the panel.
        half_width: Half of the horizontal range, in pie radii, that holds pie and labels.
        half_height: Half of the vertical range, in pie radii.
    """
    wedges, _ = _draw_pie(ax, slices)
    directions = [_direction(wedge) for wedge in wedges]
    heights = _spread_labels(directions)
    for slice_, (x, y), height in zip(slices, directions, heights):
        side = 1 if x >= 0 else -1
        ax.annotate(
            f"{slice_.label} {percent(slice_.value)}",
            xy=(x, y),
            xytext=(side * LEADER_RADIUS, height),
            ha="left" if side > 0 else "right",
            va="center",
            fontsize=LABEL_SIZE,
            color=style.DARK,
            arrowprops={
                "arrowstyle": "-",
                "color": style.GREY,
                "linewidth": LEADER_WIDTH,
                "shrinkA": 0,
                "shrinkB": 0,
                # The leader must meet the text on the side that faces the pie.
                "relpos": ((1 - side) / 2, MIDDLE),
            },
        )
    ax.set_xlim(-half_width, half_width)
    ax.set_ylim(-half_height, half_height)
    panel_title(ax, title, TITLE_CENTER)
