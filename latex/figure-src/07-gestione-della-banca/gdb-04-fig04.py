"""GDB 04, slide 12: the Corporate Division in a pure divisional model by customer segment."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb04 import (
    BOLD,
    NODE_SIZE,
    NORMAL,
    NodeSpec,
    dashed_ellipse,
    dashed_frame,
    draw_exchange,
    draw_node,
    drop_links,
    ellipse_point,
    italic_label,
    italicize,
    link,
    stack_reach,
)
from modello_schemi import EDGE_MARGIN, WHITE, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-04/fig04.png")

DIVISION = "Divisione\nCorporate"
INVESTMENT = "Investment\nBanking"
PLANNING = "Pianificazione\ne Marketing\nCorporate"
COMMERCIAL = "Direzione\nCommerciale\nCorporate"
CREDIT = "Direzione\nCrediti\nCorporate"
TERRITORIAL = "Coordinamenti\nTerritoriali\nCorporate"
CHANNELS = "Area Canali\nInnovativi"
LARGE_ACCOUNTS = "Servizio Grandi\nImprese"
CORPORATE_VALUATION = "Area\nValutazione\nCorporate"
LARGE_VALUATION = "Area Valutaz.\nLarge Corp.te e\nInstitutional"
BRANCHES = "Filiali\nCorporate"
FACTORIES = "Fabbriche Prodotto\naccentrate e Società\nProdotto indipendenti"
NETWORK = "Rete\nCorporate"

# The five boxes of the lowest full level, from left to right.
TERRITORIAL_COLUMN = 0
CHANNELS_COLUMN = 1
ACCOUNTS_COLUMN = 2
CORPORATE_VALUATION_COLUMN = 3
LARGE_VALUATION_COLUMN = 4
PLAIN_LEAVES = 4
LEAF_W = 0.94
LEAF_H = 0.5
LEAF_GAP = 0.1
SIDE_W = 1.0
SIDE_H = 0.5
DIVISION_W = 1.0
DIVISION_H = 0.42
DIRECTION_W = 1.1
DIRECTION_H = 0.5
BRANCHES_H = 0.42
SIDE_GAP = 0.5
LEFT_SIDE = -1
RIGHT_SIDE = 1
# Gap between a unit and the bus line that serves the units under it.
BUS_GAP = 0.11
STACK_COPIES = 2
FRAME_PAD = 0.04
FRAME_GAP = 0.1
NETWORK_GAP = 0.34
PLANNING_SHARE = 0.25
GAP_BELOW_DIVISION = 0.5
GAP_BELOW_SIDE = 0.24
GAP_BELOW_DIRECTION = 0.22
GAP_BELOW_LEAF = 0.17
NO_GAP = 0.0
# Height of each level of the organigram, from the Division down, and the gap below it.
LEVELS = [
    (DIVISION_H, GAP_BELOW_DIVISION),
    (SIDE_H, GAP_BELOW_SIDE),
    (DIRECTION_H, GAP_BELOW_DIRECTION),
    (LEAF_H, GAP_BELOW_LEAF),
    (BRANCHES_H, NO_GAP),
]
FACTORIES_W = 1.85
FACTORIES_H = 0.7
EXCHANGE_GAP = 0.06
EXCHANGE_SHORT = 0.15
FACTORIES_ANGLE = -55
INVESTMENT_ENTRY = 0.28
INVESTMENT_APPROACH = 0.05

STACK = stack_reach(STACK_COPIES)
HEIGHT = 2 * EDGE_MARGIN + sum(height + gap for height, gap in LEVELS) + FRAME_PAD + STACK


def leaf_centres():
    """Centres of the five leaf columns: the framed network first, then the four plain ones."""
    first = EDGE_MARGIN + FRAME_PAD + LEAF_W / 2
    second = first + LEAF_W / 2 + STACK + FRAME_PAD + FRAME_GAP + LEAF_W / 2
    plain = [second + index * (LEAF_W + LEAF_GAP) for index in range(PLAIN_LEAVES)]
    return [first, *plain]


def level_centres(top):
    """Vertical centre of each level, given the top of the first one."""
    centres = []
    for height, gap in LEVELS:
        centres.append(top - height / 2)
        top -= height + gap
    return centres


LEAF_CENTRES = leaf_centres()
COMMERCIAL_X = LEAF_CENTRES[CHANNELS_COLUMN]
CREDIT_X = (LEAF_CENTRES[CORPORATE_VALUATION_COLUMN] + LEAF_CENTRES[LARGE_VALUATION_COLUMN]) / 2
TRUNK_X = (COMMERCIAL_X + CREDIT_X) / 2
DIVISION_Y, SIDE_Y, DIRECTION_Y, LEAF_Y, BRANCHES_Y = level_centres(HEIGHT - EDGE_MARGIN)


def side_unit(label, side, face):
    """A unit that hangs from the trunk on one side of it: ``side`` is -1 (left) or 1 (right)."""
    centre = TRUNK_X + side * (SIDE_GAP + SIDE_W / 2)
    return NodeSpec(label, centre, SIDE_Y, SIDE_W, SIDE_H, face=face)


def draw_head(diagram):
    """Draw the Division and the two units that hang directly from it, beside the trunk."""
    division_spec = NodeSpec(DIVISION, TRUNK_X, DIVISION_Y, DIVISION_W, DIVISION_H)
    division = draw_node(diagram, division_spec)
    investment = draw_node(diagram, side_unit(INVESTMENT, LEFT_SIDE, WHITE))
    planning = draw_node(diagram, side_unit(PLANNING, RIGHT_SIDE, tint(style.GREY, PLANNING_SHARE)))
    link(diagram, [(TRUNK_X, investment.cy), (investment.right, investment.cy)])
    link(diagram, [(TRUNK_X, planning.cy), (planning.left, planning.cy)])
    return division, investment


def draw_factories(diagram, division, investment):
    """Draw the dashed ellipse of the product factories outside the bank and its two exchanges."""
    centre_y = HEIGHT - EDGE_MARGIN - FACTORIES_H / 2
    ellipse = dashed_ellipse(
        diagram, EDGE_MARGIN + FACTORIES_W / 2, centre_y, FACTORIES_W, FACTORIES_H
    )
    diagram.write(ellipse, [Block(FACTORIES, NORMAL, NODE_SIZE)])
    italicize(ellipse)
    reach = (ellipse.right + EXCHANGE_GAP, ellipse.cy)
    towards_division = (division.left - EXCHANGE_SHORT, ellipse.cy)
    draw_exchange(diagram, reach, towards_division)
    start = ellipse_point(ellipse, FACTORIES_ANGLE)
    entry = (investment.left + INVESTMENT_ENTRY, investment.top + INVESTMENT_APPROACH)
    draw_exchange(diagram, start, entry)


def direction(label, centre):
    """A Direction, on the level under the Division."""
    return NodeSpec(label, centre, DIRECTION_Y, DIRECTION_W, DIRECTION_H)


def draw_directions(diagram, division):
    """Draw the two Directions under the Division, joined to it by the trunk and a bus."""
    commercial = draw_node(diagram, direction(COMMERCIAL, COMMERCIAL_X))
    credit = draw_node(diagram, direction(CREDIT, CREDIT_X))
    drop_links(diagram, division, [commercial, credit], commercial.top + BUS_GAP)
    return commercial, credit


def leaf(label, column, weight=NORMAL, copies=0):
    """A box of the lowest full level, placed on one of the five columns."""
    centre = LEAF_CENTRES[column]
    return NodeSpec(label, centre, LEAF_Y, LEAF_W, LEAF_H, weight=weight, copies=copies)


def draw_network_frame(diagram):
    """Frame the Corporate network, the territorial coordination and the branches below it."""
    bottom = BRANCHES_Y - BRANCHES_H / 2 - STACK - FRAME_PAD
    top = LEAF_Y + LEAF_H / 2 + FRAME_PAD
    return dashed_frame(diagram, EDGE_MARGIN, bottom, LEAF_W + STACK + 2 * FRAME_PAD, top - bottom)


def draw_commercial_branch(diagram, commercial):
    """Draw what the Commercial Direction holds, with the Corporate network framed."""
    frame = draw_network_frame(diagram)
    territorial = draw_node(diagram, leaf(TERRITORIAL, TERRITORIAL_COLUMN, BOLD, STACK_COPIES))
    channels = draw_node(diagram, leaf(CHANNELS, CHANNELS_COLUMN))
    accounts = draw_node(diagram, leaf(LARGE_ACCOUNTS, ACCOUNTS_COLUMN))
    centre = LEAF_CENTRES[TERRITORIAL_COLUMN]
    branches_spec = NodeSpec(BRANCHES, centre, BRANCHES_Y, LEAF_W, BRANCHES_H, copies=STACK_COPIES)
    branches = draw_node(diagram, branches_spec)
    drop_links(diagram, commercial, [territorial, channels, accounts], territorial.top + BUS_GAP)
    link(diagram, [(territorial.cx, territorial.bottom), (branches.cx, branches.top)])
    italic_label(diagram, frame.right + NETWORK_GAP, branches.cy, NETWORK)


def draw_credit_branch(diagram, credit):
    """Draw the two valuation areas that depend on the Credit Direction."""
    corporate = draw_node(diagram, leaf(CORPORATE_VALUATION, CORPORATE_VALUATION_COLUMN))
    large = draw_node(diagram, leaf(LARGE_VALUATION, LARGE_VALUATION_COLUMN))
    drop_links(diagram, credit, [corporate, large], corporate.top + BUS_GAP)


def main():
    """Draw the organigram and save it."""
    diagram = Diagram(HEIGHT)
    division, investment = draw_head(diagram)
    draw_factories(diagram, division, investment)
    commercial, credit = draw_directions(diagram, division)
    draw_commercial_branch(diagram, commercial)
    draw_credit_branch(diagram, credit)
    diagram.save(OUT)


main()
