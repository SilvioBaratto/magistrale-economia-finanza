"""GDB 01, slide 10: collective asset management reserved to the SGR.

Investors put their money in a pool that flows into a common fund (OICR) managed by an SGR, and the
fund is invested in assets. The box on the right is the slide's note on banks, which may sell funds
but not manage them.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb01 import PERSON_HEIGHT, Paragraph, person
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, HEAD_SIZE, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-01/fig02.png")

INVESTORS = "Investitori"
POOL = "Pool"
FUND_TITLE = "Fondo comune / OICR"
FUND_MANAGER = "gestito da SGR"
ASSETS = "Attivi (assets)"
BANK_NOTE = Paragraph(
    "Le banche NON possono gestire fondi direttamente, ma possono solo venderli.", bold=("NON",)
)

GOLD = style.PALETTE[4]
PERSONS_PER_SIDE = 4
PERSON_STEP = 0.27
POOL_SPAN = 0.62
FIRST_PERSON_X = 1.05
INVESTORS_X = 0.5
ARROW_LENGTH = 0.55
ARROW_INSET = 0.2
FUND_WIDTH = 2.3
FUND_HEIGHT = 0.72
FUND_FILL_SHARE = 0.3
FUND_MANAGER_SIZE = 9
DOWN_ARROW = 0.34
ASSETS_WIDTH = 1.3
ASSETS_HEIGHT = 0.38
ASSETS_FILL_SHARE = 0.25
NOTE_X = 3.62
NOTE_HEIGHT = 1.3
NOTE_FILL_SHARE = 0.12
NOTE_SIZE = 10
NOTE_WRAP_CHARS = 22

HEIGHT = 2 * EDGE_MARGIN + PERSON_HEIGHT + ARROW_LENGTH + FUND_HEIGHT + DOWN_ARROW + ASSETS_HEIGHT
TOP = HEIGHT - EDGE_MARGIN
FEET = TOP - PERSON_HEIGHT
FUND_TOP = FEET - ARROW_LENGTH
FUND_BOTTOM = FUND_TOP - FUND_HEIGHT
ASSETS_TOP = FUND_BOTTOM - DOWN_ARROW
# The two groups of investors sit symmetrically around the label of the pool.
LEFT_GROUP = [FIRST_PERSON_X + index * PERSON_STEP for index in range(PERSONS_PER_SIDE)]
RIGHT_GROUP = [
    LEFT_GROUP[-1] + POOL_SPAN + index * PERSON_STEP for index in range(PERSONS_PER_SIDE)
]
INVESTOR_X = LEFT_GROUP + RIGHT_GROUP
CENTRE_X = (INVESTOR_X[0] + INVESTOR_X[-1]) / 2


def draw_investors(diagram):
    """Draw the row of investors with the label of the group and the one of the pool."""
    for x in INVESTOR_X:
        person(diagram, x, TOP, style.BLUE)
    row_middle = TOP - PERSON_HEIGHT / 2
    diagram.label(INVESTORS_X, row_middle, INVESTORS, size=HEAD_SIZE)
    diagram.label(CENTRE_X, row_middle, POOL, size=HEAD_SIZE, weight="bold")


def draw_flows(diagram, fund):
    """Draw one arrow from each investor to the top of the fund, converging on it."""
    last = len(INVESTOR_X) - 1
    span = fund.w - 2 * ARROW_INSET
    for index, x in enumerate(INVESTOR_X):
        target = fund.left + ARROW_INSET + span * index / last
        diagram.arrow([(x, FEET), (target, fund.top)], color=GOLD)


def draw_fund(diagram):
    """Draw the common fund managed by the SGR and return it."""
    fund = diagram.rect(
        CENTRE_X - FUND_WIDTH / 2,
        FUND_BOTTOM,
        FUND_WIDTH,
        FUND_HEIGHT,
        face=tint(style.BLUE, FUND_FILL_SHARE),
    )
    diagram.write(
        fund, [Block(FUND_TITLE, "bold", HEAD_SIZE), Block(FUND_MANAGER, size=FUND_MANAGER_SIZE)]
    )
    return fund


def draw_assets(diagram):
    """Draw the arrow from the fund to the assets in which it is invested, and the assets box."""
    diagram.arrow([(CENTRE_X, FUND_BOTTOM), (CENTRE_X, ASSETS_TOP)], color=GOLD)
    box = diagram.rect(
        CENTRE_X - ASSETS_WIDTH / 2,
        EDGE_MARGIN,
        ASSETS_WIDTH,
        ASSETS_HEIGHT,
        face=tint(GOLD, ASSETS_FILL_SHARE),
    )
    diagram.write(box, [Block(ASSETS, "bold", HEAD_SIZE)])


def draw_bank_note(diagram, fund):
    """Draw the note on banks, level with the fund and apart from the flow, as on the slide."""
    note = diagram.rect(
        NOTE_X,
        fund.cy - NOTE_HEIGHT / 2,
        CANVAS_WIDTH - EDGE_MARGIN - NOTE_X,
        NOTE_HEIGHT,
        face=tint(style.RED, NOTE_FILL_SHARE),
        edge=style.RED,
    )
    diagram.write(note, [BANK_NOTE.block(NOTE_WRAP_CHARS, size=NOTE_SIZE)])


def main():
    """Build the figure and write it."""
    diagram = Diagram(HEIGHT)
    draw_investors(diagram)
    fund = draw_fund(diagram)
    draw_flows(diagram, fund)
    draw_assets(diagram)
    draw_bank_note(diagram, fund)
    diagram.save(OUT)


if __name__ == "__main__":
    main()
