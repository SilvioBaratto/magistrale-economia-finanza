"""GDB 04, slide 7: the business areas of corporate banking, split into its two branches."""

import math
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb04 import BOLD, NODE_SIZE
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-04/fig03.png")

GOLD = style.PALETTE[4]
ROOT = "Corporate Banking"
INVESTMENT_TITLE = "Investment Banking"
INVESTMENT_AREAS = [
    "Risk\nManagement",
    "Corporate\nFinance",
    "Capital\nMarkets",
    "Merchant\nBanking",
    "Project\nFinance",
    "Asset\nManagement",
    "Advisory",
]
COMMERCIAL_TITLE = "Commercial Banking"
COMMERCIAL_AREAS = [
    "Corporate\nLending",
    "Cash\nManagement",
    "Foreign Trade\nFinancial\nServices",
]

INVESTMENT_W = 2.9
INVESTMENT_COLUMNS = 2
INVESTMENT_AREA_W = 1.3
COMMERCIAL_W = 2.14
COMMERCIAL_COLUMNS = 1
COMMERCIAL_AREA_W = 1.6
ROOT_W = 1.9
ROOT_H = 0.36
ROOT_FILL_SHARE = 0.3
ROOT_SIZE = 10.5
BRANCH_H = 2.7
BRANCH_FILL_SHARE = 0.08
BRANCH_EDGE_WIDTH = 1.4
HEADER_W = 1.85
HEADER_H = 0.34
HEADER_FILL_SHARE = 0.35
HEADER_SIZE = 9.5
AREA_FILL_SHARE = 0.3
AREAS_HEIGHT = 2.05
AREA_FILL = 0.86
ROW_MIDDLE = 0.5
PAD = 0.1
ARROW_LENGTH = 0.42
ROOT_FEET = 0.3
COLUMN_PITCH = 1.4


@dataclass(frozen=True)
class Branch:
    """One branch of corporate banking: its title and areas, and where it sits on the canvas."""

    title: str
    areas: list
    color: str
    x: float
    w: float
    columns: int
    area_w: float


INVESTMENT = Branch(
    title=INVESTMENT_TITLE,
    areas=INVESTMENT_AREAS,
    color=style.BLUE,
    x=EDGE_MARGIN,
    w=INVESTMENT_W,
    columns=INVESTMENT_COLUMNS,
    area_w=INVESTMENT_AREA_W,
)
COMMERCIAL = Branch(
    title=COMMERCIAL_TITLE,
    areas=COMMERCIAL_AREAS,
    color=GOLD,
    x=CANVAS_WIDTH - EDGE_MARGIN - COMMERCIAL_W,
    w=COMMERCIAL_W,
    columns=COMMERCIAL_COLUMNS,
    area_w=COMMERCIAL_AREA_W,
)

HEIGHT = 2 * EDGE_MARGIN + ROOT_H + ARROW_LENGTH + BRANCH_H
BRANCH_TOP = HEIGHT - EDGE_MARGIN - ROOT_H - ARROW_LENGTH


def area_positions(count, columns):
    """Place ``count`` areas on a grid, centring the last row when it is not full.

    Returns:
        One ``(offset, row)`` pair per area: the horizontal offset from the centre of the branch,
        in column pitches, and the row counted from the top.
    """
    positions = []
    for index in range(count):
        row, column = divmod(index, columns)
        in_row = min(columns, count - row * columns)
        positions.append((column - (in_row - 1) / 2, row))
    return positions


def draw_branch(diagram, branch):
    """Draw a branch: its frame, its header and the ellipse of each of its areas."""
    frame = diagram.rect(
        branch.x,
        BRANCH_TOP - BRANCH_H,
        branch.w,
        BRANCH_H,
        face=tint(branch.color, BRANCH_FILL_SHARE),
        edge=branch.color,
        edge_width=BRANCH_EDGE_WIDTH,
    )
    header = diagram.rect(
        frame.cx - HEADER_W / 2,
        frame.top - PAD - HEADER_H,
        HEADER_W,
        HEADER_H,
        face=tint(branch.color, HEADER_FILL_SHARE),
        edge=branch.color,
    )
    diagram.write(header, [Block(branch.title, BOLD, HEADER_SIZE)])
    draw_areas(diagram, branch, frame, header)
    return frame


def draw_areas(diagram, branch, frame, header):
    """Draw the areas of a branch as ellipses on a grid under its header."""
    rows = math.ceil(len(branch.areas) / branch.columns)
    pitch = AREAS_HEIGHT / rows
    top = header.bottom - PAD
    positions = area_positions(len(branch.areas), branch.columns)
    for text, (offset, row) in zip(branch.areas, positions):
        ellipse = diagram.ellipse(
            frame.cx + offset * COLUMN_PITCH,
            top - (row + ROW_MIDDLE) * pitch,
            branch.area_w,
            AREA_FILL * pitch,
            face=tint(branch.color, AREA_FILL_SHARE),
            edge=branch.color,
        )
        diagram.write(ellipse, [Block(text, BOLD, NODE_SIZE)])


def draw_root(diagram):
    """Draw the box at the top of the tree and return its shape."""
    root = diagram.rect(
        CANVAS_WIDTH / 2 - ROOT_W / 2,
        HEIGHT - EDGE_MARGIN - ROOT_H,
        ROOT_W,
        ROOT_H,
        face=tint(style.GREY, ROOT_FILL_SHARE),
        edge=style.GREY,
    )
    diagram.write(root, [Block(ROOT, BOLD, ROOT_SIZE)])
    return root


def main():
    """Draw the tree and save it."""
    diagram = Diagram(HEIGHT)
    root = draw_root(diagram)
    for branch in (INVESTMENT, COMMERCIAL):
        frame = draw_branch(diagram, branch)
        foot = root.cx + math.copysign(ROOT_FEET, frame.cx - root.cx)
        diagram.arrow([(foot, root.bottom), (frame.cx, frame.top)])
    diagram.save(OUT)


main()
