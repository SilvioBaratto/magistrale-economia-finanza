"""GDB 04, slide 4: the turnover threshold that defines the corporate customers."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb04 import BOLD
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-04/fig01.png")

DEFINITION = (
    "Area d’affari caratterizzata dall’offerta di servizi finanziari finalizzati al "
    "soddisfacimento dei bisogni finanziari espressi dalle imprese, definite anche clientela "
    "corporate."
)
THRESHOLD = "Fatturato pari a minimo 2,5 milioni di euro"

DEFINITION_SIZE = 10
THRESHOLD_SIZE = 10.5
DEFINITION_WRAP_CHARS = 74
DEFINITION_HEIGHT = 0.7
ARROW_LENGTH = 0.5
THRESHOLD_WIDTH = 3.9
THRESHOLD_HEIGHT = 0.55
THRESHOLD_FILL_SHARE = 0.3

HEIGHT = 2 * EDGE_MARGIN + DEFINITION_HEIGHT + ARROW_LENGTH + THRESHOLD_HEIGHT
CENTRE_X = CANVAS_WIDTH / 2


def draw_definition(diagram):
    """Write the definition of the business area at the top and return the region that holds it."""
    region = diagram.region(
        EDGE_MARGIN,
        HEIGHT - EDGE_MARGIN - DEFINITION_HEIGHT,
        CANVAS_WIDTH - 2 * EDGE_MARGIN,
        DEFINITION_HEIGHT,
    )
    text = Block(wrap(DEFINITION, DEFINITION_WRAP_CHARS), size=DEFINITION_SIZE)
    diagram.write(region, [text])
    return region


def draw_threshold(diagram):
    """Draw the box with the turnover threshold at the bottom and return it."""
    box = diagram.rect(
        CENTRE_X - THRESHOLD_WIDTH / 2,
        EDGE_MARGIN,
        THRESHOLD_WIDTH,
        THRESHOLD_HEIGHT,
        face=tint(style.BLUE, THRESHOLD_FILL_SHARE),
    )
    diagram.write(box, [Block(THRESHOLD, BOLD, THRESHOLD_SIZE)])
    return box


def main():
    """Draw the figure and save it."""
    diagram = Diagram(HEIGHT)
    definition = draw_definition(diagram)
    threshold = draw_threshold(diagram)
    diagram.arrow([(CENTRE_X, definition.bottom), (CENTRE_X, threshold.top)])
    diagram.save(OUT)


main()
