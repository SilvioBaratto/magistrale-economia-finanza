"""GDB 03, slide 19: evolution of the generalist branch.

Time spent in the branch under the traditional and the innovative approach, with the segments
served. It is a qualitative sketch: the heights only suggest which activity takes more time.
"""

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import (
    CANVAS_WIDTH,
    EDGE_MARGIN,
    LEFT,
    TOP,
    Z_BAND,
    Block,
    Diagram,
    tint,
    wrap,
)

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-03/fig04.png")

TRADITIONAL_HEADING = "Approccio\ntradizionale"
INNOVATIVE_HEADING = "Approccio\ninnovativo"
BRANCH_LABEL = "Filiale\ngeneralista"
TIME_LABEL = "Tempo dedicato in filiale"
CALLOUT = (
    "Filiali meno concentrate sulle attività “di cassa” e più focalizzate sulle attività "
    "di sviluppo commerciale"
)
SEGMENTS_TITLE = "Segmenti di clientela"
SEGMENT_GROUPS = [["Affluent", "Small business"], ["POE", "Mass market"]]
BULLET = "• "
CONSULTING = "Consulenza\ncommerciale"


@dataclass(frozen=True)
class Part:
    """One block of a stack: its text, its colour and its height, which only suggests a share."""

    text: str
    color: str
    height: float


OPERATIONS_SHARE = 0.55
CONSULTING_COLOR = style.LIGHT
OPERATIONS_COLOR = tint(style.BLUE, OPERATIONS_SHARE)
TRADITIONAL_STACK = [
    Part(CONSULTING, CONSULTING_COLOR, 0.72),
    Part("Operazioni di\nsportello", OPERATIONS_COLOR, 1.5),
]
INNOVATIVE_STACK = [
    Part(CONSULTING, CONSULTING_COLOR, 1.16),
    Part("Operazioni\nautomatizzate", OPERATIONS_COLOR, 0.43),
    Part("Operazioni\nmanuali", OPERATIONS_COLOR, 0.57),
]
LEFT_FRAME_WIDTH = 1.65
FRAME_GAP = 0.2
FRAME_HEIGHT = 2.9
HEADING_ROW = 0.66
HEADING_SIZE = 10.5
PART_GAP = 0.07
PART_SIZE = 9
BRANCH_SIZE = 10
BRANCH_DROP = 0.25
STACK_DROP = 0.5
TIME_LABEL_X = 0.15
TIME_ARROW_X = 0.3
TIME_SIZE = 8
STACK_LEFT_OFFSET = 0.55
INNOVATIVE_STACK_LEFT = 0.12
INNOVATIVE_STACK_WIDTH = 1.15
PANEL_LEFT_OFFSET = 1.67
PANEL_RIGHT_INSET = 0.1
PANEL_TOP_INSET = 0.12
PANEL_BOTTOM_INSET = 0.17
PANEL_TITLE_HEIGHT = 0.6
PANEL_TEXT_SIZE = 10
PANEL_GROUP_GAP = 0.3
PANEL_LINE_GAP = 0.1
STACK_RIGHT_INSET = 0.1
UPWARD = 90
ITALIC = "italic"
CALLOUT_LEFT = 3.3
CALLOUT_HEIGHT = 0.62
CALLOUT_SIZE = 8
CALLOUT_WRAP_CHARS = 30
CALLOUT_POINTER_INSET = 0.2
POINTER_REACH = 0.5
BRACE_HALF_WIDTH = 0.06
BRACE_TOP_RISE = 0.12
BRACE_BOTTOM_DIP = 0.1
CHEVRON_HALF_HEIGHT = 0.25

right_width = CANVAS_WIDTH - 2 * EDGE_MARGIN - LEFT_FRAME_WIDTH - FRAME_GAP
height = 2 * EDGE_MARGIN + HEADING_ROW + FRAME_HEIGHT
diagram = Diagram(height)
frame_top = height - EDGE_MARGIN - HEADING_ROW
frame_bottom = frame_top - FRAME_HEIGHT


def draw_frame(x, width):
    """Draw the outline of one approach."""
    return diagram.rect(x, frame_bottom, width, FRAME_HEIGHT, edge=style.BLUE)


def draw_stack(x, width, parts):
    """Draw the parts of a stack from the top down and return their boxes."""
    y = frame_top - STACK_DROP
    boxes = []
    for part in parts:
        box = diagram.rect(x, y - part.height, width, part.height, face=part.color)
        diagram.write(box, [Block(part.text, "bold", PART_SIZE)])
        boxes.append(box)
        y -= part.height + PART_GAP
    return boxes


def draw_titles(frame, center, heading):
    """Write the heading above a frame and the branch label at the top of it, both on a centre."""
    diagram.label(center, frame.top + HEADING_ROW / 2, heading, size=HEADING_SIZE, weight="bold")
    diagram.label(center, frame.top - BRANCH_DROP, BRANCH_LABEL, size=BRANCH_SIZE, weight="bold")


def draw_traditional(frame):
    """Draw the traditional approach with its time arrow."""
    draw_titles(frame, frame.cx, TRADITIONAL_HEADING)
    left = frame.left + STACK_LEFT_OFFSET
    boxes = draw_stack(left, frame.right - STACK_RIGHT_INSET - left, TRADITIONAL_STACK)
    middle = (boxes[0].top + boxes[-1].bottom) / 2
    x = frame.left + TIME_ARROW_X
    diagram.arrow([(x, boxes[-1].bottom), (x, boxes[0].top)])
    label = diagram.label(
        frame.left + TIME_LABEL_X, middle, TIME_LABEL, size=TIME_SIZE, weight="bold"
    )
    label.set_rotation(UPWARD)
    label.set_fontstyle(ITALIC)


def draw_brace(x, top, bottom):
    """Draw a curly brace that opens to the right, from ``top`` down to ``bottom``."""
    half = BRACE_HALF_WIDTH
    middle = (top + bottom) / 2
    tip = (x + 2 * half, middle)
    points = [
        (x, top),
        (x + half, top - half),
        (x + half, middle + half),
        tip,
        (x + half, middle - half),
        (x + half, bottom + half),
        (x, bottom),
    ]
    diagram.arrow(points, color=style.BLUE, head=False)
    return tip


def segment_blocks(group):
    """One bullet per segment; the first of a group sits further from what precedes it."""
    first, *others = group
    gaps = [PANEL_GROUP_GAP] + [PANEL_LINE_GAP] * len(others)
    return [
        Block(BULLET + name, size=PANEL_TEXT_SIZE, space_before=gap)
        for name, gap in zip([first, *others], gaps)
    ]


def draw_panel(frame, tip):
    """Draw the segments panel and the wedge that joins it to the brace."""
    x = frame.left + PANEL_LEFT_OFFSET
    panel = diagram.rect(
        x,
        frame.bottom + PANEL_BOTTOM_INSET,
        frame.right - PANEL_RIGHT_INSET - x,
        FRAME_HEIGHT - PANEL_TOP_INSET - PANEL_BOTTOM_INSET,
        edge=style.LIGHT,
    )
    for corner in ((panel.left, panel.top), (panel.left, panel.bottom)):
        diagram.arrow([tip, corner], color=style.LIGHT, head=False)
    title = diagram.region(panel.left, panel.top - PANEL_TITLE_HEIGHT, panel.w, PANEL_TITLE_HEIGHT)
    diagram.write(title, [Block(SEGMENTS_TITLE, size=PANEL_TEXT_SIZE)])
    lines = [block for group in SEGMENT_GROUPS for block in segment_blocks(group)]
    body = diagram.region(panel.left, panel.bottom, panel.w, panel.h - PANEL_TITLE_HEIGHT)
    diagram.write(body, lines, align=LEFT, anchor=TOP)


def draw_innovative(frame):
    """Draw the innovative approach, the brace and the segments it serves."""
    left = frame.left + INNOVATIVE_STACK_LEFT
    draw_titles(frame, left + INNOVATIVE_STACK_WIDTH / 2, INNOVATIVE_HEADING)
    boxes = draw_stack(left, INNOVATIVE_STACK_WIDTH, INNOVATIVE_STACK)
    brace_top = boxes[0].bottom + BRACE_TOP_RISE
    tip = draw_brace(boxes[0].right, brace_top, boxes[1].top - BRACE_BOTTOM_DIP)
    draw_panel(frame, tip)


def draw_callout(frame):
    """Draw the note above the innovative approach, pointing at the branch label."""
    box = diagram.rect(
        CALLOUT_LEFT,
        frame.top + HEADING_ROW - CALLOUT_HEIGHT,
        frame.right - CALLOUT_LEFT,
        CALLOUT_HEIGHT,
        edge=style.BLUE,
    )
    diagram.write(box, [Block(wrap(CALLOUT, CALLOUT_WRAP_CHARS), "bold", CALLOUT_SIZE)])
    target_x = frame.left + INNOVATIVE_STACK_LEFT + INNOVATIVE_STACK_WIDTH / 2 + POINTER_REACH
    start = (box.left + CALLOUT_POINTER_INSET, box.bottom)
    diagram.arrow([start, (target_x, frame.top - BRANCH_DROP)], color=style.BLUE, head=False)


def draw_chevron(left_frame, right_frame):
    """Draw the pale arrow head that leads from the traditional to the innovative approach."""
    middle = frame_bottom + FRAME_HEIGHT / 2
    xs = [left_frame.right, right_frame.left, left_frame.right]
    ys = [middle + CHEVRON_HALF_HEIGHT, middle, middle - CHEVRON_HALF_HEIGHT]
    diagram.ax.fill(xs, ys, color=style.LIGHT, linewidth=0, zorder=Z_BAND)


left_frame = draw_frame(EDGE_MARGIN, LEFT_FRAME_WIDTH)
right_frame = draw_frame(left_frame.right + FRAME_GAP, right_width)
draw_chevron(left_frame, right_frame)
draw_traditional(left_frame)
draw_innovative(right_frame)
draw_callout(right_frame)
diagram.save(OUT)
