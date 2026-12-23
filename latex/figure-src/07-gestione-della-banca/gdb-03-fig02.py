"""GDB 03, slide 5: from mass marketing to target marketing in retail banking.

Flow of the marketing choices: the two pairs of alternatives, the segmentation of demand with the
four segments and the customer data base, the segment strategy, the product policy and the
global offer.
"""

import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-03/fig02.png")

START = "Dal mass marketing al target marketing"
WHAT_AND_WHOM = ["Che cosa", "A chi"]
APPROACHES = ["Dall’approccio transazionale", "All’approccio relazionale"]
SEGMENTS = ["Mass market", "Affluent", "POE", "Small business"]
SEGMENTATION = "Segmentazione della domanda dei servizi di retail banking"
DATABASE = "Customer data base"
STRATEGY = "Strategia di segmento"
PRICE = "Price / non price competition"
COMMUNICATION = "La comunicazione: prodotto o marchio?"
PRODUCT = "Politica di prodotto"
OFFER = "Offerta globale: pacchetto di servizi"

SIDE_WIDTH = 1.4
CENTER_WIDTH = 1.62
CHAR_WIDTH = 0.058
NODE_PADDING = 0.12
PAIR_BOX_HEIGHT = 0.38
PAIR_GAP = 0.08
SPINE_ONE_LINE = 0.28
SPINE_TWO_LINES = 0.4
SEGMENTATION_HEIGHT = 0.94
DATABASE_HEIGHT = 0.34
BRANCH_HEIGHT = 0.4
GAP_START_TO_SEGMENTATION = 0.18
GAP_SEGMENTATION_TO_STRATEGY = 0.16
GAP_STRATEGY_TO_PRODUCT = 0.34
GAP_PRODUCT_TO_OFFER = 0.16
SPINE_FILL_SHARE = 0.25
SIDE_FILL_SHARE = 0
PAIR_HEIGHT = 2 * PAIR_BOX_HEIGHT + PAIR_GAP
HALF = 0.5

center_x = (CANVAS_WIDTH - CENTER_WIDTH) / 2
height = (
    2 * EDGE_MARGIN
    + PAIR_HEIGHT
    + GAP_START_TO_SEGMENTATION
    + SEGMENTATION_HEIGHT
    + GAP_SEGMENTATION_TO_STRATEGY
    + SPINE_ONE_LINE
    + GAP_STRATEGY_TO_PRODUCT
    + SPINE_ONE_LINE
    + GAP_PRODUCT_TO_OFFER
    + SPINE_TWO_LINES
)
diagram = Diagram(height)


@dataclass(frozen=True)
class Size:
    """Width and height of a box, in inches."""

    width: float
    height: float


@dataclass(frozen=True)
class Side:
    """A column beside the central one.

    Arrows run between ``far_edge``, the edge of the central column that faces this column, and
    ``near_edge``, the edge of the boxes of this column that faces the central one.
    """

    x: float
    near_edge: float
    far_edge: float


RIGHT_COLUMN_X = CANVAS_WIDTH - EDGE_MARGIN - SIDE_WIDTH
LEFT_SIDE = Side(EDGE_MARGIN, EDGE_MARGIN + SIDE_WIDTH, center_x)
RIGHT_SIDE = Side(RIGHT_COLUMN_X, RIGHT_COLUMN_X, center_x + CENTER_WIDTH)
START_PAIRS = [(LEFT_SIDE, WHAT_AND_WHOM), (RIGHT_SIDE, APPROACHES)]
BRANCHES = [(LEFT_SIDE, PRICE), (RIGHT_SIDE, COMMUNICATION)]


def node(text, x, top, size, fill_share):
    """Draw a box of the given size hanging from ``top``, with the text broken to fit it."""
    chars = int((size.width - NODE_PADDING) / CHAR_WIDTH)
    box = diagram.rect(
        x, top - size.height, size.width, size.height, face=tint(style.BLUE, fill_share)
    )
    diagram.write(box, [Block(textwrap.fill(text, chars))])
    return box


def spine(text, top, box_height):
    """Draw a box of the central column, which carries the flow."""
    return node(text, center_x, top, Size(CENTER_WIDTH, box_height), SPINE_FILL_SHARE)


def side_node(text, side, top, box_height):
    """Draw a box of a side column."""
    return node(text, side.x, top, Size(SIDE_WIDTH, box_height), SIDE_FILL_SHARE)


def link_down(upper, lower):
    """Draw an arrow from the bottom of a box to the top of the box below it."""
    diagram.arrow([(upper.cx, upper.bottom), (lower.cx, lower.top)])


def draw_start_row(top):
    """Draw the start box with the two pairs of alternatives and return the start box."""
    start_top = top - (PAIR_HEIGHT - SPINE_TWO_LINES) * HALF
    start = spine(START, start_top, SPINE_TWO_LINES)
    for side, texts in START_PAIRS:
        for index, text in enumerate(texts):
            box_top = top - index * (PAIR_BOX_HEIGHT + PAIR_GAP)
            box = side_node(text, side, box_top, PAIR_BOX_HEIGHT)
            diagram.arrow([(side.far_edge, start.cy), (side.near_edge, box.cy)])
    return start


def draw_segment_stack(segmentation):
    """Draw the four segments as one stack of cells, each reached by an arrow."""
    stack = diagram.rect(LEFT_SIDE.x, segmentation.bottom, SIDE_WIDTH, SEGMENTATION_HEIGHT)
    cell = SEGMENTATION_HEIGHT / len(SEGMENTS)
    for index, name in enumerate(SEGMENTS):
        cell_top = stack.top - index * cell
        holder = diagram.region(LEFT_SIDE.x, cell_top - cell, SIDE_WIDTH, cell)
        diagram.write(holder, [Block(name)])
        if index:
            divider = [(stack.left, cell_top), (stack.right, cell_top)]
            diagram.arrow(divider, color=style.BLUE, head=False)
        diagram.arrow([(LEFT_SIDE.far_edge, segmentation.cy), (LEFT_SIDE.near_edge, holder.cy)])


def draw_segmentation(start, top):
    """Draw the segmentation box, the stack of the four segments and the customer data base."""
    segmentation = spine(SEGMENTATION, top, SEGMENTATION_HEIGHT)
    link_down(start, segmentation)
    draw_segment_stack(segmentation)
    database_top = segmentation.cy + DATABASE_HEIGHT * HALF
    database = side_node(DATABASE, RIGHT_SIDE, database_top, DATABASE_HEIGHT)
    diagram.arrow([(RIGHT_SIDE.far_edge, segmentation.cy), (RIGHT_SIDE.near_edge, database.cy)])
    return segmentation


def draw_strategy(segmentation):
    """Draw the strategy, the two choices that follow from it, the product policy and the offer."""
    strategy = spine(STRATEGY, segmentation.bottom - GAP_SEGMENTATION_TO_STRATEGY, SPINE_ONE_LINE)
    link_down(segmentation, strategy)
    product = spine(PRODUCT, strategy.bottom - GAP_STRATEGY_TO_PRODUCT, SPINE_ONE_LINE)
    link_down(strategy, product)
    junction = (strategy.bottom + product.top) * HALF
    for side, text in BRANCHES:
        branch_top = junction + BRANCH_HEIGHT * HALF
        branch = side_node(text, side, branch_top, BRANCH_HEIGHT)
        diagram.arrow([(side.far_edge, junction), (side.near_edge, branch.cy)])
    offer = spine(OFFER, product.bottom - GAP_PRODUCT_TO_OFFER, SPINE_TWO_LINES)
    link_down(product, offer)


first_row_top = height - EDGE_MARGIN
start_box = draw_start_row(first_row_top)
segmentation_top = first_row_top - PAIR_HEIGHT - GAP_START_TO_SEGMENTATION
draw_strategy(draw_segmentation(start_box, segmentation_top))
diagram.save(OUT)
