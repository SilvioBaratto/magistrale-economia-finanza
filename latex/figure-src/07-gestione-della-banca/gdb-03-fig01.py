"""GDB 03, slide 4: the four segments of retail banking and their thresholds.

Mass market, affluent, POE and small business, from the lowest wealth to the lowest turnover.
The thresholds are printed as on the slide, without saying whether they are gross or net.
"""

import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-03/fig01.png")

# Name and definition of each segment as printed on the slide, in reading order.
SEGMENTS = [
    ("Mass market", "Privati con patrimonio finanziario inferiore a € 100.000"),
    ("Affluent", "Privati con un patrimonio finanziario tra € 100.000 e 1 milione"),
    (
        "Piccoli operatori economici (POE)",
        "Artigiani, commercianti, professionisti e ditte individuali con un fatturato "
        "non superiore al milione di €",
    ),
    ("Small business", "Altre piccole imprese con fatturato non superiore al milione di €"),
]
BOX_WIDTH = 4.5
BOX_BASE_HEIGHT = 0.52
LINE_HEIGHT = 0.16
CONNECTOR_HEIGHT = 0.16
FILL_SHARE = 0.2
TITLE_SIZE = 10
BODY_SIZE = 9.5
WRAP_CHARS = 70
TITLE_GAP = 0.03


def box_height(definition):
    """Height of a box whose definition has already been broken into lines."""
    return BOX_BASE_HEIGHT + LINE_HEIGHT * definition.count("\n")


def draw_segment(diagram, top, title, definition):
    """Draw one segment box hanging from ``top`` and return it."""
    shape = diagram.rect(
        (CANVAS_WIDTH - BOX_WIDTH) / 2,
        top - box_height(definition),
        BOX_WIDTH,
        box_height(definition),
        face=tint(style.BLUE, FILL_SHARE),
    )
    diagram.write(
        shape,
        [
            Block(title, "bold", TITLE_SIZE),
            Block(definition, size=BODY_SIZE, space_before=TITLE_GAP),
        ],
    )
    return shape


def draw_chain(diagram, top, segments):
    """Draw the boxes one under the other, joined by short connectors."""
    previous = None
    for title, definition in segments:
        box = draw_segment(diagram, top, title, definition)
        if previous is not None:
            x = box.cx
            diagram.arrow([(x, previous.bottom), (x, box.top)], color=style.GREY, head=False)
        previous = box
        top = box.bottom - CONNECTOR_HEIGHT


segments = [(title, textwrap.fill(text, WRAP_CHARS)) for title, text in SEGMENTS]
total = sum(box_height(text) for _, text in segments) + CONNECTOR_HEIGHT * (len(segments) - 1)
height = total + 2 * EDGE_MARGIN
diagram = Diagram(height)
draw_chain(diagram, height - EDGE_MARGIN, segments)
diagram.save(OUT)
