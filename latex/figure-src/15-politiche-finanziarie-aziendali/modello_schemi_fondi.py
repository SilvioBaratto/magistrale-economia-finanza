"""Drawing helpers shared by the box diagrams of PFA chapter 06 (fig02: areas of private equity, fig03: fund flows).

Both figures are drawn on a canvas 100 units wide with equal axes, so that one unit is the same length in x and y and
boxes keep the proportions given here. The page shows the figure 5.4 in wide, so 1 unit is about 0.054 in and a line
of 9 pt text is about 2.7 units high; box sizes in the scripts are chosen with that in mind.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch, Rectangle

CANVAS_WIDTH = 100.0

TEXT_SIZE = 9.0
NOTE_SIZE = 8.5
LINE_SPACING = 1.15
BOX_EDGE_WIDTH = 1.0
ARROW_WIDTH = 1.5
ARROW_HEAD_SCALE = 10
WHITE = "#FFFFFF"

# Offsets from the centre of a box with a title and a note, as a share of the box height.
TITLE_SHIFT = 0.22
NOTE_SHIFT = -0.20


def tint(color, share):
    """Mix ``color`` with white: ``share`` 1 gives the colour itself, 0 gives white."""
    return tuple(share * channel + (1.0 - share) for channel in to_rgb(color))


def new_canvas(height):
    """Create a figure whose axes are a ``CANVAS_WIDTH`` by ``height`` canvas with equal units and no frame."""
    fig, ax = style.figure(height_ratio=height / CANVAS_WIDTH)
    ax.set_xlim(0, CANVAS_WIDTH)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def add_box(ax, left, bottom, width, height, text, *, note=None, fill=WHITE, edge=style.DARK, color=style.DARK,
            weight="normal", linestyle="-"):
    """Draw a rectangle with centred text; with ``note`` the text becomes its title and the note an italic line below.

    Args:
        ax: Axes of the canvas.
        left: Abscissa of the left side.
        bottom: Ordinate of the bottom side.
        width: Width of the box.
        height: Height of the box.
        text: Text of the box, or its title when ``note`` is given; lines are separated by newlines.
        note: Optional second text, written in italic below the title.
        fill: Background colour.
        edge: Outline colour.
        color: Text colour.
        weight: Font weight of ``text``.
        linestyle: Outline style.
    """
    ax.add_patch(Rectangle((left, bottom), width, height, fc=fill, ec=edge, lw=BOX_EDGE_WIDTH, ls=linestyle,
                           zorder=2))
    center_x = left + width / 2
    center_y = bottom + height / 2
    text_style = dict(ha="center", va="center", color=color, linespacing=LINE_SPACING, zorder=3)
    if note is None:
        ax.text(center_x, center_y, text, fontsize=TEXT_SIZE, fontweight=weight, **text_style)
        return
    ax.text(center_x, center_y + TITLE_SHIFT * height, text, fontsize=TEXT_SIZE, fontweight=weight, **text_style)
    ax.text(center_x, center_y + NOTE_SHIFT * height, note, fontsize=NOTE_SIZE, fontstyle="italic", **text_style)


def add_line(ax, points, *, color=style.DARK, linestyle="-", width=BOX_EDGE_WIDTH):
    """Draw a polyline through ``points``, given as (x, y) pairs."""
    xs, ys = zip(*points)
    ax.plot(xs, ys, color=color, ls=linestyle, lw=width, solid_capstyle="butt", zorder=1)


def add_arrow(ax, points, *, color=style.DARK):
    """Draw a polyline through ``points`` with an arrowhead on the last segment, given as (x, y) pairs."""
    if len(points) > 2:
        add_line(ax, points[:-1], color=color, width=ARROW_WIDTH)
    ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle="-|>", mutation_scale=ARROW_HEAD_SCALE,
                                 color=color, lw=ARROW_WIDTH, shrinkA=0, shrinkB=0, zorder=1))
