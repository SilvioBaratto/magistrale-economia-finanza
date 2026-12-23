"""GDB 10, slide 11: the six groups of stakeholders of the bank around the central label.

The slide draws them as rings with a long text beside each group; those texts are in the chapter.
"""

import math
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, HEAD_SIZE, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-10/fig01.png")


@dataclass(frozen=True)
class Stakeholder:
    """A group of stakeholders, named in Italian and as the slide names it."""

    name: str
    slide_name: str


HUB_LABEL = "Portatori d’interesse"
# Clockwise from the top left, which is the order of the chapter and of the ring on the slide.
TOP_ROW = [
    Stakeholder("Agenzie di rating", "Rating Agencies"),
    Stakeholder("Azionisti", "Shareholders"),
    Stakeholder("Creditori", "Debtholders"),
]
BOTTOM_ROW = [
    Stakeholder("Consiglio di amministrazione", "Board"),
    Stakeholder("Analisti azionari", "Equity analyst"),
    Stakeholder("Autorità di regolamentazione", "Regulatory Authority"),
]
COLUMNS = len(TOP_ROW)
COLUMN_GAP = 0.12
BOX_WIDTH = (CANVAS_WIDTH - 2 * EDGE_MARGIN - (COLUMNS - 1) * COLUMN_GAP) / COLUMNS
BOX_HEIGHT = 0.64
SPOKE_LENGTH = 0.32
HUB_WIDTH = 1.9
HUB_HEIGHT = 0.7
BOX_FILL_SHARE = 0.12
HUB_FILL_SHARE = 0.3
NAME_SIZE = 9.5
NAME_WRAP_CHARS = 22
SLIDE_NAME_SIZE = 8.5
SLIDE_NAME_GAP = 0.02
SLIDE_NAME_COLOR = style.DARK


def draw_row(diagram, stakeholders, y):
    """Draw one row of stakeholder boxes and return them in reading order."""
    boxes = []
    for index, stakeholder in enumerate(stakeholders):
        x = EDGE_MARGIN + index * (BOX_WIDTH + COLUMN_GAP)
        box = diagram.rect(x, y, BOX_WIDTH, BOX_HEIGHT, face=tint(style.BLUE, BOX_FILL_SHARE))
        blocks = [
            Block(wrap(stakeholder.name, NAME_WRAP_CHARS), "bold", NAME_SIZE),
            Block(
                f"({stakeholder.slide_name})",
                size=SLIDE_NAME_SIZE,
                color=SLIDE_NAME_COLOR,
                space_before=SLIDE_NAME_GAP,
            ),
        ]
        diagram.write(box, blocks)
        boxes.append(box)
    return boxes


def draw_spoke(diagram, hub, box):
    """Join the hub to a box by a straight line that runs from the hub edge to the box edge."""
    dx = box.cx - hub.cx
    dy = box.cy - hub.cy
    to_hub_edge = 1 / math.hypot(dx / (hub.w / 2), dy / (hub.h / 2))
    box_edge_y = box.cy - dy / abs(dy) * box.h / 2
    to_box_edge = (box_edge_y - hub.cy) / dy
    start = (hub.cx + to_hub_edge * dx, hub.cy + to_hub_edge * dy)
    end = (hub.cx + to_box_edge * dx, box_edge_y)
    diagram.arrow([start, end], head=False)


def main():
    """Draw the two rows, the central label and the lines between them, then save the figure."""
    height = 2 * BOX_HEIGHT + 2 * SPOKE_LENGTH + HUB_HEIGHT + 2 * EDGE_MARGIN
    diagram = Diagram(height)
    top_y = height - EDGE_MARGIN - BOX_HEIGHT
    top = draw_row(diagram, TOP_ROW, top_y)
    bottom = draw_row(diagram, BOTTOM_ROW, EDGE_MARGIN)
    hub = diagram.ellipse(
        CANVAS_WIDTH / 2,
        height / 2,
        HUB_WIDTH,
        HUB_HEIGHT,
        face=tint(style.BLUE, HUB_FILL_SHARE),
    )
    diagram.write(hub, [Block(HUB_LABEL, "bold", HEAD_SIZE)])
    for box in top + bottom:
        draw_spoke(diagram, hub, box)
    diagram.save(OUT)


main()
