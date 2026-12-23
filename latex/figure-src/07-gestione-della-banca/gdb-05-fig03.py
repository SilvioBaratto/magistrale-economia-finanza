"""GDB 05, slides 11-13: the three organisational models of private banking, as three org charts."""

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig03.png")
BOLD = "bold"


@dataclass(frozen=True)
class Unit:
    """An organisational unit and the units that report to it.

    A unit with ``below`` set is drawn straight under its parent; any other unit hangs from the
    vertical line that leaves the parent, indented to the right, as in the slides.
    """

    text: str
    children: tuple = ()
    below: bool = False


@dataclass(frozen=True)
class Panel:
    """One org chart: its label, its head and the units of the second level."""

    label: str
    head: Unit
    branches: tuple
    box_height: float
    box_width: float
    head_width: float


UNIT_MODEL = Panel(
    "(a) L’unità private",
    Unit("Direzione commerciale"),
    (
        Unit("Direzione Marketing", (Unit("Retail"), Unit("Corporate"))),
        Unit("Coordinamento Rete", (Unit("Aree", (Unit("Filiali"),), below=True),)),
        Unit("Unità Private Banking", (Unit("Marketing Private"), Unit("Filiali Private"))),
    ),
    box_height=0.28,
    box_width=1.45,
    head_width=1.45,
)
BUSINESS_UNIT_MODEL = Panel(
    "(b) La business unit",
    Unit("Direzione generale"),
    (Unit("Divisione Retail"), Unit("Divisione Private"), Unit("Divisione Corporate")),
    box_height=0.28,
    box_width=1.5,
    head_width=1.5,
)
LEGAL_ENTITY_MODEL = Panel(
    "(c) L’entità giuridica\nautonoma",
    Unit("Holding Gruppo\nBancario"),
    (
        Unit("Banca\nCommerciale"),
        Unit("SGR"),
        Unit("Private\nBank"),
        Unit("Società\ndi Leasing"),
        Unit("Eventuali\naltre Società"),
    ),
    box_height=0.4,
    box_width=0.98,
    head_width=1.3,
)
PANELS = [UNIT_MODEL, BUSINESS_UNIT_MODEL, LEGAL_ENTITY_MODEL]

FILL_SHARE = 0.3
TEXT_SIZE = 8.5
MARGIN = EDGE_MARGIN
LEVEL_GAP = 0.2
PANEL_GAP = 0.15
ARROW_GAP = 0.14
RAIL_GAP = 0.1
CHILD_GAP = 0.08
# The vertical line sits near the left edge of its parent, not in the middle, so that the
# indented units of neighbouring branches keep apart.
RAIL_OFFSET = 0.15
CHILD_INDENT = 0.1
LABEL_SIZE = 9
COLUMN_GAP = 0.1
LEFT = "left"


def gap_before(child, index):
    """Vertical space between a unit and the child that follows it, or its previous sibling."""
    if child.below:
        return ARROW_GAP
    return RAIL_GAP if index == 0 else CHILD_GAP


def depth(unit, box_height):
    """Vertical space taken by a unit and everything that hangs under it."""
    total = box_height
    for index, child in enumerate(unit.children):
        total += gap_before(child, index) + depth(child, box_height)
    return total


def panel_height(panel):
    """Vertical space taken by an org chart: its head, the gap and the deepest branch."""
    deepest = max(depth(branch, panel.box_height) for branch in panel.branches)
    return panel.box_height + LEVEL_GAP + deepest


HEIGHT = 2 * MARGIN + sum(panel_height(panel) for panel in PANELS) + (len(PANELS) - 1) * PANEL_GAP
diagram = Diagram(HEIGHT)


def draw_unit(unit, x, top, panel, width):
    """Draw a unit with the units under it and return its box and the lowest edge reached."""
    height = panel.box_height
    box = diagram.rect(x, top - height, width, height, face=tint(style.BLUE, FILL_SHARE))
    diagram.write(box, [Block(unit.text, size=TEXT_SIZE)])
    lowest = box.bottom
    for index, child in enumerate(unit.children):
        child_top = lowest - gap_before(child, index)
        if child.below:
            child_box, lowest = draw_unit(child, x, child_top, panel, width)
            diagram.arrow([(box.cx, box.bottom), (child_box.cx, child_box.top)], head=False)
        else:
            rail = box.left + RAIL_OFFSET
            child_box, lowest = draw_unit(child, rail + CHILD_INDENT, child_top, panel, width)
            elbow = [(rail, box.bottom), (rail, child_box.cy), (child_box.left, child_box.cy)]
            diagram.arrow(elbow, head=False)
    return box, lowest


def draw_branches(panel, row_top):
    """Draw the second level side by side and return the box of each unit.

    A branch that has units hanging from it needs room on its right for their indent.
    """
    count = len(panel.branches)
    indent = RAIL_OFFSET + CHILD_INDENT if any(b.children for b in panel.branches) else 0
    column = panel.box_width + COLUMN_GAP + indent
    left = (CANVAS_WIDTH - count * column + COLUMN_GAP) / 2
    return [
        draw_unit(branch, left + index * column, row_top, panel, panel.box_width)[0]
        for index, branch in enumerate(panel.branches)
    ]


def draw_panel(panel, top):
    """Draw one org chart hanging from ``top`` and return the height it took."""
    row_top = top - panel.box_height - LEVEL_GAP
    heads = draw_branches(panel, row_top)
    centre = heads[len(heads) // 2].cx
    head_x = centre - panel.head_width / 2
    head, _ = draw_unit(panel.head, head_x, top, panel, panel.head_width)
    bus_y = (head.bottom + row_top) / 2
    diagram.arrow([(head.cx, head.bottom), (head.cx, bus_y)], head=False)
    diagram.arrow([(heads[0].cx, bus_y), (heads[-1].cx, bus_y)], head=False)
    for box in heads:
        diagram.arrow([(box.cx, bus_y), (box.cx, box.top)], head=False)
    label = diagram.label(MARGIN, head.cy, panel.label, size=LABEL_SIZE, weight=BOLD)
    label.set_ha(LEFT)
    label.set_multialignment(LEFT)
    return panel_height(panel)


top = HEIGHT - MARGIN
for panel in PANELS:
    top -= draw_panel(panel, top) + PANEL_GAP
diagram.save(OUT)
