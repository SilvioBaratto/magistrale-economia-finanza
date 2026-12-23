"""GDB 02, slide 7: classification criteria of traditional funding (Bruno, Figure 1.1).

A root box splits into direct and indirect funding, each with its accounting effects; two dashed
boxes below hold the criteria that classify the traditional (direct) forms.
"""

import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb02 import BOLD_WEIGHT, NORMAL_WEIGHT
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, HEAD_SIZE, LEFT, TOP, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-02/fig01.png")

ROOT_TITLE = "Raccolta"
DIRECT_TITLE = "DIRETTA"
DIRECT_LEAD = "Risorse acquisite dalla banca con obbligo di rimborso. Implicano:"
DIRECT_ITEMS = [
    "passività in stato patrimoniale;",
    "interessi passivi in conto economico;",
    "a seconda della forma tecnica, commissioni attive in conto economico (per esempio, per "
    "prestazione di servizi di pagamento associati all’emissione di depositi a vista).",
]
INDIRECT_TITLE = "INDIRETTA"
INDIRECT_LEAD = (
    "Risorse e strumenti finanziari di proprietà della clientela gestiti e amministrati dalla "
    "banca (per conto della clientela medesima). Implicano:"
)
INDIRECT_ITEMS = [
    "la registrazione in nota integrativa in relazione alle masse amministrate e gestite;",
    "commissioni attive in conto economico a fronte dei servizi svolti.",
]
CLIENT_CRITERION = "Tipologia della clientela/importo unitario dell’operazione:"
CLIENT_ITEMS = [
    "raccolta tra il pubblico, al dettaglio o retail;",
    "raccolta all’ingrosso o wholesale da investitori istituzionali (altre banche, grandi "
    "imprese, intermediari finanziari non bancari, banca centrale).",
]
MATURITY_CRITERION = "Scadenza/Funzione:"
MATURITY_ITEMS = [
    "prodotti che svolgono funzione monetaria: depositi in conto corrente;",
    "prodotti che svolgono funzione di investimenti: depositi a scadenza, pronti contro "
    "termine, obbligazioni.",
]
BULLET = "– "
BULLET_INDENT = "  "

TEXT_SIZE = 8
WRAP_CHARS = 50
COLUMN_COUNT = 2
COLUMN_GAP = 0.16
ROOT_HEIGHT = 0.3
ROW_GAP = 0.07
BRANCH_HEIGHT = 1.6
TITLE_STRIP_HEIGHT = 0.25
ITEM_GAP = 0.05
BRANCH_FILL_SHARE = 0.12
ROOT_FILL_SHARE = 0.28

# The slide staggers the two criteria: the maturity box sits higher than the client box.
MATURITY_DROP = 0.16
CLIENT_DROP = 0.34
MATURITY_HEIGHT = 1.04
CLIENT_HEIGHT = 1.16
CLIENT_WIDTH = 2.5
ARROW_ORIGIN_X = 1.9
CLIENT_ARROW_X = 1.3
MATURITY_ARROW_RISE = 0.17

CONTENT_WIDTH = CANVAS_WIDTH - 2 * EDGE_MARGIN
HEIGHT = 2 * EDGE_MARGIN + ROOT_HEIGHT + ROW_GAP + BRANCH_HEIGHT + CLIENT_DROP + CLIENT_HEIGHT


@dataclass(frozen=True)
class Column:
    """Horizontal extent of one of the two columns."""

    x: float
    width: float


COLUMN_WIDTH = (CONTENT_WIDTH - COLUMN_GAP) / COLUMN_COUNT
LEFT_COLUMN = Column(EDGE_MARGIN, COLUMN_WIDTH)
RIGHT_COLUMN = Column(EDGE_MARGIN + COLUMN_WIDTH + COLUMN_GAP, COLUMN_WIDTH)

diagram = Diagram(HEIGHT)


def bullet(text):
    """Wrap a list item with a dash and a hanging indent."""
    return textwrap.fill(text, WRAP_CHARS, initial_indent=BULLET, subsequent_indent=BULLET_INDENT)


def body_blocks(lead, items, lead_weight):
    """Stack a lead line and its dashed items as text blocks."""
    blocks = [Block(textwrap.fill(lead, WRAP_CHARS), lead_weight, TEXT_SIZE, space_before=0)]
    blocks += [Block(bullet(item), size=TEXT_SIZE, space_before=ITEM_GAP) for item in items]
    return blocks


def draw_root(top):
    """Draw the box that holds the word «Raccolta», as wide as the two columns together."""
    box = diagram.rect(
        EDGE_MARGIN,
        top - ROOT_HEIGHT,
        CONTENT_WIDTH,
        ROOT_HEIGHT,
        face=tint(style.BLUE, ROOT_FILL_SHARE),
    )
    diagram.write(box, [Block(ROOT_TITLE, BOLD_WEIGHT, HEAD_SIZE)])


def draw_branch(column, bottom, title, lead, items):
    """Draw a solid box with a centred bold title and its left-aligned body."""
    box = diagram.rect(
        column.x, bottom, column.width, BRANCH_HEIGHT, face=tint(style.BLUE, BRANCH_FILL_SHARE)
    )
    strip = diagram.region(column.x, box.top - TITLE_STRIP_HEIGHT, column.width, TITLE_STRIP_HEIGHT)
    body = diagram.region(column.x, bottom, column.width, BRANCH_HEIGHT - TITLE_STRIP_HEIGHT)
    diagram.write(strip, [Block(title, BOLD_WEIGHT, HEAD_SIZE)])
    diagram.write(body, body_blocks(lead, items, NORMAL_WEIGHT), align=LEFT, anchor=TOP)


def draw_criterion(x, width, top, height, criterion, items):
    """Draw a dashed box with a bold criterion name followed by its dashed items."""
    box = diagram.rect(x, top - height, width, height, dashed=True, edge=style.DARK)
    diagram.write(box, body_blocks(criterion, items, BOLD_WEIGHT), align=LEFT, anchor=TOP)
    return box


def draw_branch_arrows(origin, client_box, maturity_box):
    """Draw the two arrows that lead from direct funding to its two criteria."""
    maturity_entry = (maturity_box.left, maturity_box.top - MATURITY_ARROW_RISE)
    diagram.arrow([origin, (CLIENT_ARROW_X, client_box.top)], color=style.GREY)
    diagram.arrow([origin, maturity_entry], color=style.GREY)


root_top = HEIGHT - EDGE_MARGIN
branch_bottom = root_top - ROOT_HEIGHT - ROW_GAP - BRANCH_HEIGHT
draw_root(root_top)
draw_branch(LEFT_COLUMN, branch_bottom, DIRECT_TITLE, DIRECT_LEAD, DIRECT_ITEMS)
draw_branch(RIGHT_COLUMN, branch_bottom, INDIRECT_TITLE, INDIRECT_LEAD, INDIRECT_ITEMS)
client = draw_criterion(
    EDGE_MARGIN,
    CLIENT_WIDTH,
    branch_bottom - CLIENT_DROP,
    CLIENT_HEIGHT,
    CLIENT_CRITERION,
    CLIENT_ITEMS,
)
maturity = draw_criterion(
    RIGHT_COLUMN.x,
    RIGHT_COLUMN.width,
    branch_bottom - MATURITY_DROP,
    MATURITY_HEIGHT,
    MATURITY_CRITERION,
    MATURITY_ITEMS,
)
draw_branch_arrows((ARROW_ORIGIN_X, branch_bottom), client, maturity)
diagram.save(OUT)
