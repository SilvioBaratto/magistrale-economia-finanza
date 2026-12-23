"""GDB 07, slide 25: the organisation chart of the control levels, redrawn.

The governing bodies, the senior management, the divisions, the organisational units and the line
controls are stacked from the top; internal auditing sits beside the bodies, compliance and risk
management in a dotted frame beside the senior management, and braces on the right mark the third,
second and first level.
"""

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb07 import BRACE_DEPTH, BRACE_TIP, SchemeDiagram
from modello_schemi import BODY_SIZE, EDGE_MARGIN, WHITE, Block, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-07/fig03.png")

ORGANS = "Organi di\namministrazione e controllo"
SENIOR_MANAGEMENT = "Alta direzione"
DIVISIONS = "Direzioni/divisioni"
UNITS = "Unità organizzative"
LINE_CONTROLS = "Controlli di linea"
INTERNAL_AUDITING = "Internal auditing"
COMPLIANCE = "Compliance"
RISK_MANAGEMENT = "Risk management"
THIRD_LEVEL = "Terzo\nlivello"
SECOND_LEVEL = "Secondo\nlivello"
FIRST_LEVEL = "Primo\nlivello"

STRUCTURE_FILL_SHARE = 0.3


@dataclass(frozen=True)
class BoxLook:
    """How a box is painted: the slide uses light boxes for the structure, black for functions."""

    face: str
    edge: str
    color: str
    weight: str


STRUCTURE = BoxLook(tint(style.GREY, STRUCTURE_FILL_SHARE), style.GREY, style.DARK, "normal")
FUNCTION = BoxLook(style.DARK, style.DARK, WHITE, "bold")

COLUMN_X = 1.52
COLUMN_WIDTH = 1.7
UNITS_WIDTH = 3.3
ORGANS_HEIGHT = 0.46
TIER_HEIGHT = 0.4
STRIP_HEIGHT = 0.28
TIER_GAP = 0.36
STRIP_GAP = 0.08


class Row(NamedTuple):
    """A row of the central stack: its text, size, the gap from the row above and its look."""

    text: str
    height: float
    gap: float
    width: float = COLUMN_WIDTH
    look: BoxLook = STRUCTURE


ROWS = [
    Row(ORGANS, ORGANS_HEIGHT, 0),
    Row(SENIOR_MANAGEMENT, TIER_HEIGHT, TIER_GAP),
    Row(DIVISIONS, TIER_HEIGHT, TIER_GAP),
    Row(UNITS, STRIP_HEIGHT, TIER_GAP, UNITS_WIDTH),
    Row(LINE_CONTROLS, STRIP_HEIGHT, STRIP_GAP, COLUMN_WIDTH, FUNCTION),
]
LINE_ARROW_LENGTH = 0.4
LINE_ARROW_COUNT = 7
LINE_ARROW_MARGIN = 0.14
STACK_ARROW_GAP = 0.05

GROUP_WIDTH = 1.36
GROUP_MARGIN = 0.08
FUNCTION_INSET = 0.07
FUNCTION_HEIGHT = 0.28
COMPLIANCE_RISE = 0.27
RISK_FALL = 0.24
LINK_SPREAD = 0.07
CONNECTOR_GAP = 0.02
COMPLIANCE_ARROW_RUN = 0.4
COMPLIANCE_ARROW_RISE = 0.04
AUDIT_GAP = 0.1
AUDIT_WIDTH = 1.2
AUDIT_HEIGHT = 0.3
AUDIT_DROP = 0.16
AUDIT_LINK_DROP = 0.04
BRACE_GAP = 0.07
LABEL_OFFSET = 0.28

HEIGHT = sum(row.height + row.gap for row in ROWS) + LINE_ARROW_LENGTH + 2 * EDGE_MARGIN
CENTER_X = COLUMN_X + COLUMN_WIDTH / 2

diagram = SchemeDiagram(HEIGHT)


class Chart(NamedTuple):
    """The five boxes of the central stack, from the governing bodies to the line controls."""

    organs: object
    senior: object
    divisions: object
    units: object
    line: object


def box(x, y, width, height, text, look):
    """Draw a box with a centred label and return it."""
    shape = diagram.rect(x, y, width, height, face=look.face, edge=look.edge)
    diagram.write(shape, [Block(text, look.weight, BODY_SIZE, look.color)])
    return shape


def draw_stack():
    """Draw the central stack of boxes, with the arrow that leads from each box to the next."""
    top = HEIGHT - EDGE_MARGIN
    shapes = []
    for row in ROWS:
        top -= row.gap + row.height
        shapes.append(box(CENTER_X - row.width / 2, top, row.width, row.height, row.text, row.look))
    chart = Chart(*shapes)
    for upper, lower in [
        (chart.organs, chart.senior),
        (chart.senior, chart.divisions),
        (chart.divisions, chart.units),
    ]:
        start, end = upper.bottom - STACK_ARROW_GAP, lower.top + STACK_ARROW_GAP
        diagram.arrow([(CENTER_X, start), (CENTER_X, end)])
    return chart


def draw_line_arrows(chart):
    """Draw the row of arrows that leaves the line controls across the width of the units."""
    units, line = chart.units, chart.line
    step = (units.w - 2 * LINE_ARROW_MARGIN) / (LINE_ARROW_COUNT - 1)
    for index in range(LINE_ARROW_COUNT):
        x = units.left + LINE_ARROW_MARGIN + index * step
        diagram.arrow([(x, line.bottom), (x, line.bottom - LINE_ARROW_LENGTH)])


def draw_audit(chart):
    """Draw internal auditing beside the governing bodies, joined to them by a line."""
    organs = chart.organs
    center = organs.cy - AUDIT_DROP
    left = organs.right + AUDIT_GAP
    audit = box(
        left, center - AUDIT_HEIGHT / 2, AUDIT_WIDTH, AUDIT_HEIGHT, INTERNAL_AUDITING, FUNCTION
    )
    diagram.arrow([(organs.right, organs.cy), (left, center + AUDIT_LINK_DROP)], head=False)
    return audit


def draw_function_group(chart):
    """Draw the dotted frame with compliance and risk management; return the three shapes."""
    organs, senior, divisions = chart.organs, chart.senior, chart.divisions
    group = diagram.rect(
        EDGE_MARGIN,
        divisions.top - GROUP_MARGIN,
        GROUP_WIDTH,
        organs.bottom - divisions.top + 2 * GROUP_MARGIN,
        dashed=True,
        edge=style.DARK,
    )
    x, width = group.left + FUNCTION_INSET, GROUP_WIDTH - 2 * FUNCTION_INSET
    above = senior.cy + COMPLIANCE_RISE - FUNCTION_HEIGHT / 2
    below = senior.cy - RISK_FALL - FUNCTION_HEIGHT / 2
    compliance = box(x, above, width, FUNCTION_HEIGHT, COMPLIANCE, FUNCTION)
    risk = box(x, below, width, FUNCTION_HEIGHT, RISK_MANAGEMENT, FUNCTION)
    return group, compliance, risk


def draw_function_links(chart, group, compliance, risk):
    """Link the dotted frame to the bodies and the senior management, as the slide does."""
    organs, senior = chart.organs, chart.senior
    start = compliance.right + CONNECTOR_GAP
    diagram.arrow([(group.cx, group.top), (organs.left, organs.cy)], head=False)
    to_senior = [
        (compliance.cy - LINK_SPREAD, senior.cy + LINK_SPREAD),
        (risk.cy, senior.cy - LINK_SPREAD),
    ]
    for from_y, to_y in to_senior:
        diagram.arrow([(start, from_y), (senior.left, to_y)], head=False)
    reports_to = (senior.left + COMPLIANCE_ARROW_RUN, organs.bottom - STACK_ARROW_GAP)
    diagram.arrow([(start, compliance.cy + COMPLIANCE_ARROW_RISE), reports_to])


def draw_levels(chart, audit):
    """Draw the three braces on the right and write the name of the level beside each."""
    brace_x = audit.right + BRACE_GAP
    spans = [
        (THIRD_LEVEL, min(audit.bottom, chart.organs.bottom), chart.organs.top),
        (SECOND_LEVEL, chart.divisions.bottom, chart.senior.top),
        (FIRST_LEVEL, EDGE_MARGIN, chart.units.top),
    ]
    for text, bottom, top in spans:
        diagram.brace(brace_x, bottom, top)
        label_x = brace_x + BRACE_DEPTH + BRACE_TIP + LABEL_OFFSET
        diagram.label(label_x, (bottom + top) / 2, text)


chart = draw_stack()
audit = draw_audit(chart)
draw_function_links(chart, *draw_function_group(chart))
draw_line_arrows(chart)
draw_levels(chart, audit)
diagram.save(OUT)
