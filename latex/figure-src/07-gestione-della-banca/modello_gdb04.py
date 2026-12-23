"""Organigram toolkit shared by the GDB chapter 04 figures (slides 12, 13 and 15).

Boxes and texts go through ``modello_schemi.Diagram``, so its fit check still refuses a text that
spills out of its box. The helpers here add what an organigram needs and the shared module lacks:
stacked boxes, dashed ellipses, orthogonal links and dotted, double-headed or curved arrows.

The scripts add ``latex/figure-src`` to ``sys.path`` before importing this module, so ``style``
is found as in every other figure script.
"""

import math
from dataclasses import dataclass

import style
from modello_schemi import ARROW_HEAD_SIZE, DASH_PATTERN, LINE_WIDTH, WHITE, Z_ARROW, Block

NORMAL = "normal"
BOLD = "bold"
ITALIC = "italic"
SINGLE_HEAD = "-|>"
NODE_SIZE = 8
LINK_COLOR = style.DARK
GROUP_COLOR = style.GREY
DOT_PATTERN = (0, (1.2, 2.4))
ARROW_WIDTH = 1.3
# Length of the shaft drawn with each head of a double-headed arrow, in canvas inches.
HEAD_STUB = 0.04
SOLID = "solid"
NO_FILL = "none"
# Each sheet of a stacked box peeks out by this much, down and to the right.
STACK_OFFSET = 0.03


@dataclass(frozen=True)
class NodeSpec:
    """A box of an organigram: what it says, where it sits and how it looks.

    ``cx`` and ``cy`` are the centre of the front box in canvas inches; ``copies`` is the number
    of sheets drawn behind it to show that the unit exists in several instances.
    """

    label: str
    cx: float
    cy: float
    w: float
    h: float
    face: str = WHITE
    weight: str = BOLD
    size: float = NODE_SIZE
    dashed: bool = False
    copies: int = 0


@dataclass(frozen=True)
class ArrowStyle:
    """How an arrow looks: the matplotlib head, the colour, the stroke and the bend of the shaft."""

    head: str
    color: str
    width: float = ARROW_WIDTH
    bend: float = 0.0


FLOW = ArrowStyle(SINGLE_HEAD, style.RED)
EXCHANGE_HEAD = ArrowStyle(SINGLE_HEAD, GROUP_COLOR)


def draw_node(diagram, spec):
    """Draw a box with its label, behind it the sheets of a stacked box, and return its shape."""
    x = spec.cx - spec.w / 2
    y = spec.cy - spec.h / 2
    for sheet in range(spec.copies, 0, -1):
        shift = sheet * STACK_OFFSET
        diagram.rect(x + shift, y - shift, spec.w, spec.h, face=spec.face, dashed=spec.dashed)
    shape = diagram.rect(x, y, spec.w, spec.h, face=spec.face, dashed=spec.dashed)
    diagram.write(shape, [Block(spec.label, spec.weight, spec.size)])
    return shape


def stack_reach(copies):
    """How far the sheets of a stacked box stick out beyond the front box, down and to the right."""
    return copies * STACK_OFFSET


def dashed_ellipse(diagram, cx, cy, w, h):
    """Draw an ellipse with a dashed outline and return it as a shape that can hold text."""
    shape = diagram.ellipse(cx, cy, w, h, edge=GROUP_COLOR)
    # Diagram.ellipse always strokes a solid line and other chapters share that module.
    diagram.ax.patches[-1].set_linestyle(DASH_PATTERN)
    return shape


def dashed_frame(diagram, x, y, w, h):
    """Draw a dashed rectangle that groups the boxes standing inside it."""
    return diagram.rect(x, y, w, h, face=NO_FILL, edge=GROUP_COLOR, dashed=True)


def italicize(shape):
    """Set in italics every text written in a shape, as the slides do for notes and captions."""
    for artist in shape.texts:
        artist.set_fontstyle(ITALIC)


def italic_label(diagram, x, y, text, size=NODE_SIZE):
    """Write a free label in italics, centred on a point."""
    artist = diagram.label(x, y, text, size=size)
    artist.set_fontstyle(ITALIC)
    return artist


def link(diagram, points, linestyle=SOLID):
    """Draw a plain organigram line through the given points."""
    xs, ys = zip(*points)
    diagram.ax.plot(
        xs, ys, color=LINK_COLOR, linewidth=LINE_WIDTH, linestyle=linestyle, zorder=Z_ARROW
    )


def drop_links(diagram, parent, children, bus_y):
    """Join a box to the boxes under it: down to a bus line, along it, down into each child."""
    for child in children:
        stem = [(parent.cx, parent.bottom), (parent.cx, bus_y)]
        branch = [(child.cx, bus_y), (child.cx, child.top)]
        link(diagram, stem + branch)


def draw_arrow(diagram, start, end, arrow_style):
    """Draw an arrow from ``start`` to ``end`` in the given style."""
    diagram.ax.annotate(
        "",
        xy=end,
        xytext=start,
        zorder=Z_ARROW,
        arrowprops=dict(
            arrowstyle=arrow_style.head,
            color=arrow_style.color,
            linewidth=arrow_style.width,
            shrinkA=0,
            shrinkB=0,
            mutation_scale=ARROW_HEAD_SIZE,
            connectionstyle=f"arc3,rad={arrow_style.bend}",
        ),
    )


def draw_exchange(diagram, start, end):
    """Draw a dotted line with an arrow head at each end, for a link that works both ways.

    The shaft and the heads are drawn apart because matplotlib strokes a head with the dash
    pattern of its shaft, and a dotted head turns into a blot.
    """
    xs, ys = zip(start, end)
    diagram.ax.plot(
        xs, ys, color=GROUP_COLOR, linewidth=ARROW_WIDTH, linestyle=DOT_PATTERN, zorder=Z_ARROW
    )
    length = math.dist(start, end)
    for tip, other in ((end, start), (start, end)):
        share = HEAD_STUB / length
        base = tuple(t + share * (o - t) for t, o in zip(tip, other))
        draw_arrow(diagram, base, tip, EXCHANGE_HEAD)


def ellipse_point(shape, degrees):
    """Return the point of an ellipse at the given angle, counted anticlockwise from the right."""
    angle = math.radians(degrees)
    return (shape.cx + shape.w / 2 * math.cos(angle), shape.cy + shape.h / 2 * math.sin(angle))
