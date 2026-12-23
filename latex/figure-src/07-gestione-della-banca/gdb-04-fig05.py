"""GDB 04, slide 13: the Corporate Division and the product factories, inside or outside the bank."""

import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb04 import (
    BOLD,
    FLOW,
    GROUP_COLOR,
    NODE_SIZE,
    NORMAL,
    NodeSpec,
    dashed_frame,
    draw_arrow,
    draw_node,
    drop_links,
    italicize,
    link,
)
from modello_schemi import EDGE_MARGIN, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-04/fig05.png")

DIVISION = "Divisione\nCorporate"
PLANNING = "Pianificazione\ne Marketing\nCorporate"
MARKETING = "Marketing\nCorporate"
CREDIT = "Direzione\nCrediti\nCorporate"
INVESTMENT = "Investment\nBanking"
CAPITAL_MARKETS = "Capital\nMarkets"
CORPORATE_FINANCE = "Corporate\nFinance"
BRANCHES = "Filiali\nCorporate"
AUTONOMOUS = "Società autonome"
# Product factories as (label, column, row) of the 3 x 3 grid; "Società autonome" takes the
# first two cells of the last row.
FACTORIES = [
    ("Merchant\nBanking", 0, 0),
    ("Assicurazione", 1, 0),
    ("Asset\nManagement", 2, 0),
    ("Leasing", 0, 1),
    ("Factoring", 1, 1),
    ("Internet\nBanking", 2, 1),
    ("Project\nFinance", 2, 2),
]
GRID_COLUMNS = 3
GRID_ROWS = 3
AUTONOMOUS_CELLS = 2
AUTONOMOUS_COLUMN = 0

HEIGHT = 3.74
TRUNK_X = 0.4
SIDE_W = 0.72
SIDE_H = 0.44
PLANNING_X = 0.99
PLANNING_Y = 2.86
PLANNING_W = 0.82
PLANNING_H = 0.5
MARKETING_X = 1.6
MARKETING_W = 0.8
ROW_Y = 2.1
ROW_H = 0.42
CREDIT_X = 1.3
CREDIT_W = 0.68
CREDIT_H = 0.5
INVESTMENT_X = 3.15
INVESTMENT_Y = 2.66
UNIT_W = 0.9
UNIT_H = 0.4
AREA_OFFSET = 0.55
CELL_W = 0.88
CELL_H = 0.38
CELL_GAP = 0.05
FRAME_PAD = 0.06
FRAME_RIGHT = 4.55
FRAME_TOP = 1.79
ELLIPSE_X = 3.05
ELLIPSE_Y = 1.53
ELLIPSE_W = 4.6
ELLIPSE_H = 2.96
TOP_FILL_SHARE = 0.3
SUPPORT_FILL_SHARE = 0.25
TRUNK_GAP = 0.08
BUS_GAP = 0.085
ELBOW_RUN = 0.4
ARROW_GAP = 0.04

GRID_W = GRID_COLUMNS * CELL_W + (GRID_COLUMNS - 1) * CELL_GAP
GRID_H = GRID_ROWS * CELL_H + (GRID_ROWS - 1) * CELL_GAP
INVESTMENT_FILL = tint(style.BLUE, TOP_FILL_SHARE)
SUPPORT_FILL = tint(style.GREY, SUPPORT_FILL_SHARE)


def cell_centre(frame, column, row):
    """Centre of a cell of the factories grid inside its frame."""
    x = frame.left + FRAME_PAD + column * (CELL_W + CELL_GAP) + CELL_W / 2
    y = frame.top - FRAME_PAD - row * (CELL_H + CELL_GAP) - CELL_H / 2
    return x, y


def draw_factories(diagram):
    """Draw the dashed frame of the product factories, its cells and the autonomous companies.

    Returns:
        The frame and the vertical centre of the last row of the grid.
    """
    frame_w = GRID_W + 2 * FRAME_PAD
    frame_h = GRID_H + 2 * FRAME_PAD
    frame = dashed_frame(diagram, FRAME_RIGHT - frame_w, FRAME_TOP - frame_h, frame_w, frame_h)
    for label, column, row in FACTORIES:
        x, y = cell_centre(frame, column, row)
        draw_node(diagram, NodeSpec(label, x, y, CELL_W, CELL_H, dashed=True))
    x, y = cell_centre(frame, AUTONOMOUS_COLUMN, GRID_ROWS - 1)
    span = AUTONOMOUS_CELLS * CELL_W + (AUTONOMOUS_CELLS - 1) * CELL_GAP
    region = diagram.region(x - CELL_W / 2, y - CELL_H / 2, span, CELL_H)
    diagram.write(region, [Block(AUTONOMOUS, BOLD, NODE_SIZE)])
    italicize(region)
    return frame, y


def draw_investment(diagram):
    """Draw Investment Banking with Capital Markets and Corporate Finance under it."""
    root = NodeSpec(INVESTMENT, INVESTMENT_X, INVESTMENT_Y, UNIT_W, UNIT_H, face=INVESTMENT_FILL)
    investment = draw_node(diagram, root)
    left = NodeSpec(
        CAPITAL_MARKETS, INVESTMENT_X - AREA_OFFSET, ROW_Y, UNIT_W, UNIT_H, face=INVESTMENT_FILL
    )
    right = replace(left, label=CORPORATE_FINANCE, cx=INVESTMENT_X + AREA_OFFSET)
    areas = [draw_node(diagram, left), draw_node(diagram, right)]
    drop_links(diagram, investment, areas, investment.bottom - BUS_GAP)
    return investment


def draw_support_units(diagram, frame):
    """Draw Planning outside the ellipse, and Marketing and the Credit Direction inside it."""
    planning_spec = NodeSpec(
        PLANNING, PLANNING_X, PLANNING_Y, PLANNING_W, PLANNING_H, face=SUPPORT_FILL, weight=NORMAL
    )
    planning = draw_node(diagram, planning_spec)
    marketing_spec = NodeSpec(MARKETING, MARKETING_X, ROW_Y, MARKETING_W, ROW_H, face=SUPPORT_FILL)
    marketing = draw_node(diagram, marketing_spec)
    credit_y = frame.top - FRAME_PAD - CREDIT_H / 2
    credit_spec = NodeSpec(CREDIT, CREDIT_X, credit_y, CREDIT_W, CREDIT_H, face=SUPPORT_FILL)
    credit = draw_node(diagram, credit_spec)
    drop_links(diagram, planning, [marketing], (planning.bottom + marketing.top) / 2)
    return planning, credit


def draw_trunk(diagram, division, investment, planning, credit):
    """Join the Division to its units: down the trunk, then out to each unit."""
    trunk_x = division.cx
    link(diagram, [(trunk_x, division.bottom), (trunk_x, credit.cy)])
    branch_y = division.bottom - TRUNK_GAP
    bend_x = investment.left - ELBOW_RUN
    to_investment = [(trunk_x, branch_y), (bend_x, branch_y), (bend_x, investment.cy)]
    link(diagram, to_investment + [(investment.left, investment.cy)])
    link(diagram, [(trunk_x, planning.cy), (planning.left, planning.cy)])
    link(diagram, [(trunk_x, credit.cy), (credit.left, credit.cy)])


def draw_flow(diagram, frame, branches):
    """Draw the red arrow from the product factories to the corporate branches."""
    start = (frame.left - ARROW_GAP, branches.cy)
    end = (branches.right + ARROW_GAP, branches.cy)
    draw_arrow(diagram, start, end, FLOW)


def main():
    """Draw the organigram and save it."""
    diagram = Diagram(HEIGHT)
    diagram.ellipse(ELLIPSE_X, ELLIPSE_Y, ELLIPSE_W, ELLIPSE_H, edge=GROUP_COLOR)
    frame, last_row_y = draw_factories(diagram)
    investment = draw_investment(diagram)
    planning, credit = draw_support_units(diagram, frame)
    division_y = HEIGHT - EDGE_MARGIN - SIDE_H / 2
    division = draw_node(diagram, NodeSpec(DIVISION, TRUNK_X, division_y, SIDE_W, SIDE_H))
    branches = draw_node(diagram, NodeSpec(BRANCHES, TRUNK_X, last_row_y, SIDE_W, SIDE_H))
    draw_trunk(diagram, division, investment, planning, credit)
    draw_flow(diagram, frame, branches)
    diagram.save(OUT)


main()
