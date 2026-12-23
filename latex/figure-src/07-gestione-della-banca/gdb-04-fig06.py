"""GDB 04, slide 15: the professional profiles in the new-concept corporate branch."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb04 import (
    NORMAL,
    SINGLE_HEAD,
    ArrowStyle,
    NodeSpec,
    draw_arrow,
    draw_node,
    italic_label,
    link,
)
from modello_schemi import DASH_PATTERN, EDGE_MARGIN, WHITE, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-04/fig06.png")

GOLD = style.PALETTE[4]

HEAD = "Dirigente di\nFiliale Corporate"
ADVISER = "Consulente\nCorporate"
LOWER_MANAGER = "Gestore\nCorporate “Lower”"
UPPER_MANAGER = "Gestore\nCorporate “Upper”"
ASSISTANT = "Addetto Corporate"
ON_REQUEST = "A richiesta"
CONSTANT_SUPPORT = "Supporto costante"
MORE = "…"

BOX_SIZE = 9.5
BOX_W = 1.6
BOX_H = 0.5
ADVISER_W = 1.5
STAFF_FILL_SHARE = 0.35
LOWER_X = 1.2
UPPER_X = 4.1
# The adviser sits to the right of the trunk and over the upper manager, as on the slide.
ADVISER_SHIFT = 0.15
ADVISER_DROP = 0.38
BUS_DROP = 0.9
MANAGER_DROP = 0.45
ASSISTANT_DROP = 0.25
LANDING_SHIFT = 0.12
MORE_SIZE = 16
SUPPORT_LABEL_SHIFT = 0.68
SUPPORT_LABEL_DROP = 0.18
REQUEST_LABEL_X = 1.35
REQUEST_LABEL_RISE = 0.18
ARROW_WIDTH = 1.8
REQUEST_BEND = 0.3
REQUEST_ARROW = ArrowStyle(SINGLE_HEAD, style.BLUE, ARROW_WIDTH, REQUEST_BEND)
SUPPORT_ARROW = ArrowStyle(SINGLE_HEAD, style.BLUE, ARROW_WIDTH)
# Head, managers and assistants: three levels of boxes one under the other.
LEVELS = 3

HEIGHT = 2 * EDGE_MARGIN + LEVELS * BOX_H + BUS_DROP + MANAGER_DROP + ASSISTANT_DROP
TRUNK_X = (LOWER_X + UPPER_X) / 2
HEAD_Y = HEIGHT - EDGE_MARGIN - BOX_H / 2


def staff(label, cx, cy, w=BOX_W):
    """A box of the yellow family of the slide: every role but the head of the branch."""
    fill = tint(GOLD, STAFF_FILL_SHARE)
    return NodeSpec(label, cx, cy, w, BOX_H, face=fill, weight=NORMAL, size=BOX_SIZE)


def draw_hierarchy(diagram):
    """Draw the head of the branch, the two managers and the two assistants under them."""
    head_spec = NodeSpec(HEAD, TRUNK_X, HEAD_Y, BOX_W, BOX_H, WHITE, NORMAL, BOX_SIZE)
    head = draw_node(diagram, head_spec)
    bus_y = head.bottom - BUS_DROP
    manager_y = bus_y - MANAGER_DROP - BOX_H / 2
    assistant_y = manager_y - BOX_H - ASSISTANT_DROP
    lower = draw_node(diagram, staff(LOWER_MANAGER, LOWER_X, manager_y))
    upper = draw_node(diagram, staff(UPPER_MANAGER, UPPER_X, manager_y))
    under_lower = draw_node(diagram, staff(ASSISTANT, LOWER_X, assistant_y))
    under_upper = draw_node(diagram, staff(ASSISTANT, UPPER_X, assistant_y))
    for manager in (lower, upper):
        link(diagram, [(head.cx, head.bottom), (head.cx, bus_y), (manager.cx, bus_y)])
        link(diagram, [(manager.cx, bus_y), (manager.cx, manager.top)])
    link(diagram, [(lower.cx, lower.bottom), (lower.cx, under_lower.top)], DASH_PATTERN)
    link(diagram, [(upper.cx, upper.bottom), (upper.cx, under_upper.top)])
    for row in (manager_y, assistant_y):
        diagram.label(TRUNK_X, row, MORE, size=MORE_SIZE)
    return head, lower, upper


def draw_adviser(diagram, head, lower, upper):
    """Draw the adviser beside the trunk and its two arrows towards the managers."""
    adviser_y = head.bottom - ADVISER_DROP - BOX_H / 2
    adviser = draw_node(diagram, staff(ADVISER, UPPER_X - ADVISER_SHIFT, adviser_y, ADVISER_W))
    link(diagram, [(head.cx, adviser.cy), (adviser.left, adviser.cy)])
    to_lower = (lower.cx + LANDING_SHIFT, lower.top)
    draw_arrow(diagram, (adviser.left, adviser.cy), to_lower, REQUEST_ARROW)
    to_upper = (upper.cx + LANDING_SHIFT, upper.top)
    draw_arrow(diagram, (adviser.cx, adviser.bottom), to_upper, SUPPORT_ARROW)
    request_y = adviser.cy + REQUEST_LABEL_RISE
    italic_label(diagram, REQUEST_LABEL_X, request_y, ON_REQUEST, BOX_SIZE)
    support_x = UPPER_X + SUPPORT_LABEL_SHIFT
    support_y = adviser.bottom - SUPPORT_LABEL_DROP
    italic_label(diagram, support_x, support_y, CONSTANT_SUPPORT, BOX_SIZE)


def main():
    """Draw the organigram and save it."""
    diagram = Diagram(HEIGHT)
    head, lower, upper = draw_hierarchy(diagram)
    draw_adviser(diagram, head, lower, upper)
    diagram.save(OUT)


main()
