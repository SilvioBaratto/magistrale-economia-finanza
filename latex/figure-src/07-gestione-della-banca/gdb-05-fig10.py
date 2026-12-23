"""GDB 05, slide 21: the chain of strategic success factors of private banking."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from matplotlib.patches import PathPatch
from matplotlib.path import Path as OutlinePath
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, LEFT, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig10.png")

CHAIN = [
    "Efficace segmentazione della clientela",
    "Effettiva comprensione delle esigenze complessive del cliente",
    "Offerta articolata di prodotti e servizi",
]
RESULTS = ["Maggiore retention del cliente", "Incremento di share of wallet"]
ELEMENTS = [
    "Educazione finanziaria",
    "Variabili socio-demografiche",
    "Livello di fidelizzazione",
    "Stile comportamentale",
]

TEXT_SIZE = 9
LIST_SIZE = 9.5
FILL_SHARE = 0.2
WRAP_CHARS = 34
MARGIN = EDGE_MARGIN
CHAIN_WIDTH = 2.2
CHAIN_HEIGHT = 0.4
ARROW_GAP = 0.2
RESULT_GAP = 0.42
RESULT_WIDTH = CANVAS_WIDTH - 2 * MARGIN - CHAIN_WIDTH - RESULT_GAP
RESULT_HEIGHT = 0.3
RESULT_OFFSET = 0.22
RESULT_ARROW_OFFSET = 0.06
UPPER, LOWER = 1, -1
# The two results stick out under the last box of the chain, so the canvas needs room for them.
OVERHANG = RESULT_OFFSET + RESULT_HEIGHT / 2 - CHAIN_HEIGHT / 2
HEIGHT = 2 * MARGIN + len(CHAIN) * CHAIN_HEIGHT + (len(CHAIN) - 1) * ARROW_GAP + OVERHANG

# The brace is a Bezier outline: a rim at each end, a stem and a tip pointing at the chain.
BRACE_GAP = 0.62
BRACE_TIP_X = MARGIN + CHAIN_WIDTH + BRACE_GAP
BRACE_WIDTH = 0.12
BRACE_RADIUS = 0.07
BRACE_LINE_WIDTH = 0.9
BRACE_INSET = 0.06
BRACE_CODES = [
    OutlinePath.MOVETO,
    OutlinePath.CURVE3,
    OutlinePath.CURVE3,
    OutlinePath.LINETO,
    OutlinePath.CURVE3,
    OutlinePath.CURVE3,
    OutlinePath.CURVE3,
    OutlinePath.CURVE3,
    OutlinePath.LINETO,
    OutlinePath.CURVE3,
    OutlinePath.CURVE3,
]
LIST_GAP = 0.04
LIST_WIDTH = 2.05
LIST_HEIGHT = 0.95
NO_FILL = "none"

diagram = Diagram(HEIGHT)


def box(x, top, width, height, text):
    """Draw a filled box hanging from ``top`` and write its text, centred."""
    shape = diagram.rect(x, top - height, width, height, face=tint(style.BLUE, FILL_SHARE))
    diagram.write(shape, [Block(wrap(text, WRAP_CHARS), size=TEXT_SIZE)])
    return shape


def draw_chain():
    """Draw the three boxes of the chain with the arrows between them."""
    tops = [HEIGHT - MARGIN - index * (CHAIN_HEIGHT + ARROW_GAP) for index in range(len(CHAIN))]
    chain = [box(MARGIN, top, CHAIN_WIDTH, CHAIN_HEIGHT, text) for text, top in zip(CHAIN, tops)]
    for above, below in zip(chain, chain[1:]):
        diagram.arrow([(above.cx, above.bottom), (below.cx, below.top)])
    return chain


def draw_results(last):
    """Draw the two results that come from the last box of the chain, one above the other."""
    for text, side in zip(RESULTS, (UPPER, LOWER)):
        top = last.cy + side * RESULT_OFFSET + RESULT_HEIGHT / 2
        result = box(last.right + RESULT_GAP, top, RESULT_WIDTH, RESULT_HEIGHT, text)
        start = (last.right, last.cy + side * RESULT_ARROW_OFFSET)
        diagram.arrow([start, (result.left, result.cy)])


def brace_outline(top, bottom):
    """Outline of a curly brace between two heights, with its tip pointing left."""
    middle = (top + bottom) / 2
    tip, rim, stem = BRACE_TIP_X, BRACE_TIP_X + BRACE_WIDTH, BRACE_TIP_X + BRACE_WIDTH / 2
    radius = BRACE_RADIUS
    points = [
        (rim, top),
        (stem, top),
        (stem, top - radius),
        (stem, middle + radius),
        (stem, middle),
        (tip, middle),
        (stem, middle),
        (stem, middle - radius),
        (stem, bottom + radius),
        (stem, bottom),
        (rim, bottom),
    ]
    return PathPatch(
        OutlinePath(points, BRACE_CODES),
        facecolor=NO_FILL,
        edgecolor=style.DARK,
        linewidth=BRACE_LINE_WIDTH,
    )


def draw_elements(chain):
    """Draw the brace and the four elements it lists, level with the first gap of the chain."""
    top, bottom = chain[0].top - BRACE_INSET, chain[1].top
    diagram.ax.add_patch(brace_outline(top, bottom))
    middle = (top + bottom) / 2
    x = BRACE_TIP_X + BRACE_WIDTH + LIST_GAP
    listing = diagram.region(x, middle - LIST_HEIGHT / 2, LIST_WIDTH, LIST_HEIGHT)
    diagram.write(listing, [Block("\n".join(ELEMENTS), size=LIST_SIZE)], align=LEFT)


chain_boxes = draw_chain()
draw_results(chain_boxes[-1])
draw_elements(chain_boxes)
diagram.save(OUT)
