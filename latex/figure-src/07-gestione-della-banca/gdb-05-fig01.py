"""GDB 05, slide 4: the wealth pyramid, with its five levels and the private clientele band."""

import math
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from matplotlib.patches import Polygon
from modello_gdb05 import readable_ink
from modello_schemi import Z_SHAPE, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig01.png")


@dataclass(frozen=True)
class Level:
    """One level of the pyramid.

    ``lower`` and ``upper`` are heights as shares of the pyramid, measured from the base. ``shade``
    is the share of dark grey in the fill. ``tag`` is the acronym written in the box on the right,
    empty for the levels that have none.
    """

    text: str
    lower: float
    upper: float
    shade: float
    tag: str = ""


# Heights and names as drawn on the slide, from the base to the vertex. The levels are separated
# by a thin gap, which is why each one starts a little above the end of the previous one.
# The dollar sign is escaped because matplotlib reads a pair of them as a formula.
DOLLAR = r"\$"
LEVELS = [
    Level(f"Mass market < {DOLLAR} 100.000", 0.0, 0.1175, 0.85),
    Level(f"Affluent {DOLLAR} 100.000 - {DOLLAR} 1 million", 0.134, 0.2536, 0.7),
    Level(
        f"High net worth individuals\n{DOLLAR} 1 million - {DOLLAR} 5 million",
        0.272,
        0.392,
        0.5,
        "HNWI",
    ),
    Level(
        f"Very high net worth individuals\n{DOLLAR} 5 million - {DOLLAR} 50 million",
        0.408,
        0.577,
        0.35,
        "VHNWI",
    ),
    Level(f"Ultra high net\nworth individuals\n> {DOLLAR} 50 million", 0.594, 1.0, 0.25, "UHNWI"),
]
BAND_TEXT = "Clientela private"

BASE_Y = 0.06
PYRAMID_HEIGHT = 3.1
HALF_BASE = 2.15
CENTER_X = 2.45
APEX_Y = BASE_Y + PYRAMID_HEIGHT
CANVAS_HEIGHT = 3.62
TEXT_SIZE = 8
TAG_SIZE = 9
TEXT_ROOM = 0.52
TAG_GAP = 0.2
TAG_WIDTH = 0.72
TAG_HEIGHT = 0.26
TAG_FILL_SHARE = 0.25

# The band runs along the left edge of the pyramid, from just above the first private level to just
# beyond the vertex.
GOLD = style.PALETTE[4]
BAND_FILL_SHARE = 0.4
BAND_START = 0.29
BAND_END = 1.05
BAND_GAP = 0.08
BAND_WIDTH = 0.3
BAND_TEXT_SIZE = 9
BAND_LINE_WIDTH = 0.8

diagram = Diagram(CANVAS_HEIGHT)


def level_y(share):
    """Height on the canvas of a share of the pyramid."""
    return BASE_Y + share * PYRAMID_HEIGHT


def half_width(y):
    """Half of the width of the pyramid at a height on the canvas."""
    return HALF_BASE * (APEX_Y - y) / PYRAMID_HEIGHT


def draw_level(level):
    """Draw a level as a trapezoid, or a triangle at the vertex, with its text inside."""
    lower, upper = level_y(level.lower), level_y(level.upper)
    corners = [
        (CENTER_X - half_width(lower), lower),
        (CENTER_X + half_width(lower), lower),
        (CENTER_X + half_width(upper), upper),
        (CENTER_X - half_width(upper), upper),
    ]
    fill = tint(style.DARK, level.shade)
    diagram.ax.add_patch(
        Polygon(corners, closed=True, facecolor=fill, edgecolor="none", zorder=Z_SHAPE)
    )
    # The text goes in the widest rectangle that the level can hold.
    top = min(upper, lower + TEXT_ROOM)
    room = diagram.region(CENTER_X - half_width(top), lower, 2 * half_width(top), top - lower)
    diagram.write(room, [Block(level.text, size=TEXT_SIZE, color=readable_ink(fill))])


def draw_tag(level):
    """Write the acronym of a level in a box beside the pyramid."""
    middle = level_y((level.lower + level.upper) / 2)
    x = CENTER_X + half_width(middle) + TAG_GAP
    box = diagram.rect(
        x, middle - TAG_HEIGHT / 2, TAG_WIDTH, TAG_HEIGHT, face=tint(style.BLUE, TAG_FILL_SHARE)
    )
    diagram.write(box, [Block(level.tag, size=TAG_SIZE)])


def edge_point(share, distance):
    """Point at a share of the left edge of the pyramid, moved ``distance`` away from it."""
    run, rise = HALF_BASE, PYRAMID_HEIGHT
    length = math.hypot(run, rise)
    x = CENTER_X - HALF_BASE * (1 - share)
    return x - distance * rise / length, level_y(share) + distance * run / length


def draw_band():
    """Draw the slanted band that marks the private clientele, with its text along it."""
    near, far = BAND_GAP, BAND_GAP + BAND_WIDTH
    corners = [
        edge_point(BAND_START, near),
        edge_point(BAND_START, far),
        edge_point(BAND_END, far),
        edge_point(BAND_END, near),
    ]
    face = tint(GOLD, BAND_FILL_SHARE)
    diagram.ax.add_patch(
        Polygon(corners, closed=True, facecolor=face, edgecolor=GOLD, linewidth=BAND_LINE_WIDTH)
    )
    x, y = edge_point((BAND_START + BAND_END) / 2, (near + far) / 2)
    angle = math.degrees(math.atan2(PYRAMID_HEIGHT, HALF_BASE))
    diagram.ax.text(
        x,
        y,
        BAND_TEXT,
        rotation=angle,
        rotation_mode="anchor",
        ha="center",
        va="center",
        fontsize=BAND_TEXT_SIZE,
        color=style.DARK,
        zorder=Z_SHAPE + 1,
    )


for level in LEVELS:
    draw_level(level)
    if level.tag:
        draw_tag(level)
draw_band()
diagram.save(OUT)
