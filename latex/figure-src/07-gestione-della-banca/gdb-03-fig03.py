"""GDB 03, slide 11: matrix of economic potential against degree of personalisation.

Affluent and small business sit where both are high, mass market and POE where both are low; the
other two quadrants are empty.
"""

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, LEFT, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-03/fig03.png")

Y_AXIS = "Potenziale economico"
X_AXIS = "Grado di personalizzazione della gestione\ndella relazione di clientela"
LOW = "Basso"
HIGH = "Alto"
BULLET = "• "


@dataclass(frozen=True)
class Quadrant:
    """A populated quadrant: its column and row (0 is low, 1 is high) and the segments in it."""

    column: int
    row: int
    segments: tuple


QUADRANTS = [
    Quadrant(column=1, row=1, segments=("Affluent", "Small business")),
    Quadrant(column=0, row=0, segments=("Mass market", "POE")),
]
GRID_LEFT = 1.0
GRID_RIGHT = CANVAS_WIDTH - EDGE_MARGIN - 0.06
GRID_BOTTOM = 1.0
GRID_TOP = 3.15
GRID_SPLITS = 2
CELL_WIDTH = (GRID_RIGHT - GRID_LEFT) / GRID_SPLITS
CELL_HEIGHT = (GRID_TOP - GRID_BOTTOM) / GRID_SPLITS
FILL_SHARE = 0.25
AXIS_SIZE = 9.5
TICK_SIZE = 8.5
SEGMENT_SIZE = 10
SEGMENT_GAP = 0.3
Y_LABEL_X = 0.16
Y_ARROW_X = 0.42
Y_TICK_X = 0.78
ARROW_INSET = 0.2
X_TICK_DROP = 0.15
X_ARROW_DROP = 0.4
X_LABEL_DROP = 0.74
CANVAS_TOP_PAD = 0.1
height = GRID_TOP + CANVAS_TOP_PAD
diagram = Diagram(height)


def draw_quadrant(quadrant):
    """Fill a populated quadrant and list its segments, left aligned."""
    x = GRID_LEFT + quadrant.column * CELL_WIDTH
    y = GRID_BOTTOM + quadrant.row * CELL_HEIGHT
    diagram.band(x, y, CELL_WIDTH, CELL_HEIGHT, tint(style.BLUE, FILL_SHARE))
    holder = diagram.region(x, y, CELL_WIDTH, CELL_HEIGHT)
    blocks = [
        Block(BULLET + name, "bold", SEGMENT_SIZE, space_before=SEGMENT_GAP)
        for name in quadrant.segments
    ]
    diagram.write(holder, blocks, align=LEFT)


def draw_grid():
    """Draw the frame of the matrix and the two lines that split it into quadrants."""
    middle_x = GRID_LEFT + CELL_WIDTH
    middle_y = GRID_BOTTOM + CELL_HEIGHT
    frame = [
        (GRID_LEFT, GRID_BOTTOM),
        (GRID_RIGHT, GRID_BOTTOM),
        (GRID_RIGHT, GRID_TOP),
        (GRID_LEFT, GRID_TOP),
        (GRID_LEFT, GRID_BOTTOM),
    ]
    diagram.arrow(frame, head=False)
    diagram.arrow([(middle_x, GRID_BOTTOM), (middle_x, GRID_TOP)], head=False)
    diagram.arrow([(GRID_LEFT, middle_y), (GRID_RIGHT, middle_y)], head=False)


def draw_vertical_axis():
    """Draw the arrow, the name and the two ends of the potential axis."""
    middle = (GRID_BOTTOM + GRID_TOP) / 2
    bottom, top = GRID_BOTTOM + ARROW_INSET, GRID_TOP - ARROW_INSET
    diagram.arrow([(Y_ARROW_X, bottom), (Y_ARROW_X, top)], color=style.BLUE)
    name = diagram.label(Y_LABEL_X, middle, Y_AXIS, size=AXIS_SIZE, weight="bold")
    name.set_rotation(90)
    diagram.label(Y_TICK_X, GRID_BOTTOM + ARROW_INSET, LOW, size=TICK_SIZE)
    diagram.label(Y_TICK_X, GRID_TOP - ARROW_INSET, HIGH, size=TICK_SIZE)


def draw_horizontal_axis():
    """Draw the two ends, the arrow and the name of the personalisation axis."""
    tick_y = GRID_BOTTOM - X_TICK_DROP
    diagram.label(GRID_LEFT + ARROW_INSET, tick_y, LOW, size=TICK_SIZE)
    diagram.label(GRID_RIGHT - ARROW_INSET, tick_y, HIGH, size=TICK_SIZE)
    arrow_y = GRID_BOTTOM - X_ARROW_DROP
    diagram.arrow(
        [(GRID_LEFT + ARROW_INSET, arrow_y), (GRID_RIGHT - ARROW_INSET, arrow_y)], color=style.BLUE
    )
    middle = (GRID_LEFT + GRID_RIGHT) / 2
    diagram.label(middle, GRID_BOTTOM - X_LABEL_DROP, X_AXIS, size=AXIS_SIZE, weight="bold")


for quadrant in QUADRANTS:
    draw_quadrant(quadrant)
draw_grid()
draw_vertical_axis()
draw_horizontal_axis()
diagram.save(OUT)
