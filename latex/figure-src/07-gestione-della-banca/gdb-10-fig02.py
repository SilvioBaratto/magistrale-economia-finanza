"""GDB 10, slide 13: the Basel II tree, with its three pillars and their methods and components."""

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, WHITE, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-10/fig02.png")

TREE_SIZE = 8.5
LEAF_SIZE = 8
ROOT_SIZE = 10
DETAIL_GAP = 0.01
ROOT_HEIGHT = 0.26
PILLAR_HEIGHT = 0.44
BRANCH_HEIGHT = 0.4
LEAF_HEIGHT = 0.22
THREE_LINE_STEP_HEIGHT = 0.64
FOUR_LINE_STEP_HEIGHT = 0.76
ROOT_FILL_SHARE = 1.0
PILLAR_FILL_SHARE = 0.4
BRANCH_FILL_SHARE = 0.25
LEAF_FILL_SHARE = 0.12


@dataclass(frozen=True)
class Node:
    """A box of the tree: a title, optional lines under it, and how it is drawn.

    The subclasses only change the defaults, so each level of the tree is data and the drawing code
    treats every node alike.
    """

    title: str
    details: tuple = ()
    weight: str = "normal"
    size: float = LEAF_SIZE
    height: float = LEAF_HEIGHT
    color: str = style.BLUE
    fill_share: float = LEAF_FILL_SHARE
    text_color: str = style.DARK

    def blocks(self):
        """The paragraphs written in the box."""
        title = Block(self.title, self.weight, self.size, self.text_color)
        details = [
            Block(text, size=self.size, color=self.text_color, space_before=DETAIL_GAP)
            for text in self.details
        ]
        return [title] + details


@dataclass(frozen=True)
class Root(Node):
    """The top of the tree."""

    weight: str = "bold"
    size: float = ROOT_SIZE
    height: float = ROOT_HEIGHT
    color: str = style.DARK
    fill_share: float = ROOT_FILL_SHARE
    text_color: str = WHITE


@dataclass(frozen=True)
class Pillar(Node):
    """One of the three pillars."""

    weight: str = "bold"
    size: float = TREE_SIZE
    height: float = PILLAR_HEIGHT
    fill_share: float = PILLAR_FILL_SHARE


@dataclass(frozen=True)
class Branch(Node):
    """A risk of the first pillar, which has its own methods."""

    weight: str = "bold"
    size: float = TREE_SIZE
    height: float = BRANCH_HEIGHT
    fill_share: float = BRANCH_FILL_SHARE


@dataclass(frozen=True)
class Step(Node):
    """A process of the second pillar, with its name written out."""

    weight: str = "bold"
    fill_share: float = BRANCH_FILL_SHARE


@dataclass(frozen=True)
class Risk:
    """A risk of the first pillar and the methods to measure its capital requirement."""

    title: str
    methods: tuple

    def method_nodes(self):
        """The methods as boxes of the tree."""
        return [Node(method) for method in self.methods]


ROOT = Root("Basilea 2")
PILLARS = [
    Pillar("Pilastro 1", ("Capitale minimo",)),
    Pillar("Pilastro 2", ("Supervisione",)),
    Pillar("Pilastro 3", ("Market discipline",)),
]
# Method names as printed on the slide, in the order of the slide.
RISKS = [
    Risk("Rischio di\ncredito", ("Standardised", "IRB Foundation", "IRB Advanced")),
    Risk("Rischio\noperativo", ("Basic", "Standardised", "AMA")),
    Risk("Rischio\ndi mercato", ("Standardised", "Internal")),
]
SUPERVISION = [
    Step(
        "ICAAP",
        ("Internal Capital\nAdequacy\nAssessment\nProcess",),
        height=FOUR_LINE_STEP_HEIGHT,
    ),
    Step(
        "SREP",
        ("Supervisory\nReview and\nEvaluation Process",),
        height=THREE_LINE_STEP_HEIGHT,
    ),
]
# On the slide these two hang from the SREP box, one under the other.
SREP_OUTCOMES = [Node("Minimum Capital"), Node("Intervention")]
DISCLOSURE = [Node("Disclosure"), Node("Risk Exposures"), Node("Capital Adequacy")]

INDENT = 0.09
SPINE_OFFSET = 0.05
NODE_GAP = 0.05
FIRST_LEAF_GAP = 0.1
LEVEL_GAP = 0.1
ROOT_WIDTH = 1.2
PILLAR_ONE_WIDTH = 1.3
RISK_WIDTH = 0.98
RISK_GAP = 0.04
PILLAR_TWO_WIDTH = 1.13
PILLAR_THREE_WIDTH = 1.07
GROUP_GAP = 0.04
PILLAR_ONE_GROUP_WIDTH = len(RISKS) * RISK_WIDTH + (len(RISKS) - 1) * RISK_GAP
TREE_WIDTH = (
    PILLAR_ONE_GROUP_WIDTH + PILLAR_TWO_WIDTH + PILLAR_THREE_WIDTH + (len(PILLARS) - 1) * GROUP_GAP
)
SREP_INDEX = len(SUPERVISION) - 1
PILLAR_ONE_LEFT = (CANVAS_WIDTH - TREE_WIDTH) / 2
PILLAR_TWO_LEFT = PILLAR_ONE_LEFT + PILLAR_ONE_GROUP_WIDTH + GROUP_GAP
PILLAR_THREE_LEFT = PILLAR_TWO_LEFT + PILLAR_TWO_WIDTH + GROUP_GAP
PILLAR_LEFTS = [
    PILLAR_ONE_LEFT + (PILLAR_ONE_GROUP_WIDTH - PILLAR_ONE_WIDTH) / 2,
    PILLAR_TWO_LEFT,
    PILLAR_THREE_LEFT,
]
PILLAR_WIDTHS = [PILLAR_ONE_WIDTH, PILLAR_TWO_WIDTH, PILLAR_THREE_WIDTH]


def place(diagram, node, left, top, width):
    """Draw a node whose top edge sits at ``top`` and return its shape."""
    shape = diagram.rect(
        left,
        top - node.height,
        width,
        node.height,
        face=tint(node.color, node.fill_share),
        edge=node.color,
    )
    diagram.write(shape, node.blocks())
    return shape


def stack(diagram, nodes, left, top, width):
    """Draw nodes one under the other, with the same left edge, and return their shapes."""
    shapes = []
    for node in nodes:
        shape = place(diagram, node, left, top, width)
        shapes.append(shape)
        top = shape.bottom - NODE_GAP
    return shapes


def stack_height(nodes):
    """Height taken by nodes drawn with ``stack``."""
    return sum(node.height for node in nodes) + (len(nodes) - 1) * NODE_GAP


def bus(diagram, parent, children):
    """Join a parent to children placed in a row below it, through a bus half way between them."""
    bus_y = (parent.bottom + children[0].top) / 2
    for child in children:
        corners = [(parent.cx, parent.bottom), (parent.cx, bus_y), (child.cx, bus_y)]
        diagram.arrow(corners + [(child.cx, child.top)], head=False)


def spine(diagram, parent, children):
    """Join a parent to children stacked under it, by a line along their left edge."""
    spine_x = parent.left + SPINE_OFFSET
    diagram.arrow([(spine_x, parent.bottom), (spine_x, children[-1].cy)], head=False)
    for child in children:
        diagram.arrow([(spine_x, child.cy), (child.left, child.cy)], head=False)


def chain(diagram, shapes):
    """Join boxes stacked one under the other, each to the next."""
    for upper, lower in zip(shapes, shapes[1:]):
        diagram.arrow([(upper.cx, upper.bottom), (lower.cx, lower.top)], head=False)


def draw_pillar_one(diagram, pillar, top):
    """Draw the three risks of the first pillar, each with its methods."""
    risks = []
    for index, risk in enumerate(RISKS):
        left = PILLAR_ONE_LEFT + index * (RISK_WIDTH + RISK_GAP)
        shape = place(diagram, Branch(risk.title), left, top, RISK_WIDTH)
        top_method = shape.bottom - FIRST_LEAF_GAP
        method_width = RISK_WIDTH - INDENT
        shapes = stack(diagram, risk.method_nodes(), left + INDENT, top_method, method_width)
        spine(diagram, shape, shapes)
        risks.append(shape)
    bus(diagram, pillar, risks)


def draw_pillar_two(diagram, pillar, top):
    """Draw ICAAP and SREP, with the two voices that the slide hangs from SREP."""
    width = PILLAR_TWO_WIDTH - INDENT
    shapes = stack(diagram, SUPERVISION + SREP_OUTCOMES, pillar.left + INDENT, top, width)
    spine(diagram, pillar, shapes[: SREP_INDEX + 1])
    chain(diagram, shapes[SREP_INDEX:])


def draw_pillar_three(diagram, pillar, top):
    """Draw the three components of market discipline."""
    shapes = stack(diagram, DISCLOSURE, pillar.left + INDENT, top, PILLAR_THREE_WIDTH - INDENT)
    spine(diagram, pillar, shapes)


def pillar_one_height():
    """Height of the first pillar's body: a risk box over its longest list of methods."""
    longest = max(RISKS, key=lambda risk: len(risk.methods))
    return BRANCH_HEIGHT + FIRST_LEAF_GAP + stack_height(longest.method_nodes())


def main():
    """Draw the tree from the root down and save the figure."""
    body = max(
        pillar_one_height(),
        stack_height(SUPERVISION + SREP_OUTCOMES),
        stack_height(DISCLOSURE),
    )
    height = ROOT_HEIGHT + LEVEL_GAP + PILLAR_HEIGHT + LEVEL_GAP + body + 2 * EDGE_MARGIN
    diagram = Diagram(height)
    root_top = height - EDGE_MARGIN
    root = place(diagram, ROOT, (CANVAS_WIDTH - ROOT_WIDTH) / 2, root_top, ROOT_WIDTH)
    pillar_top = root.bottom - LEVEL_GAP
    pillars = [
        place(diagram, pillar, left, pillar_top, width)
        for pillar, left, width in zip(PILLARS, PILLAR_LEFTS, PILLAR_WIDTHS)
    ]
    bus(diagram, root, pillars)
    body_top = pillars[0].bottom - LEVEL_GAP
    draw_pillar_one(diagram, pillars[0], body_top)
    draw_pillar_two(diagram, pillars[1], body_top)
    draw_pillar_three(diagram, pillars[2], body_top)
    diagram.save(OUT)


main()
