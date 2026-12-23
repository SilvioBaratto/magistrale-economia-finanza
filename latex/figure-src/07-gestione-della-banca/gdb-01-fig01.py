"""GDB 01, slide 6: the financial companies (art. 106 TUB) and the payment services bar.

The slide prints the old "106/107" in its title, which the chapter corrects to "art. 106 TUB". The
bar of the payment services sits under the three boxes without a link to any of them, as on the
slide: the chapter does not tie it to a kind of intermediary.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb01 import Paragraph
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, TOP, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-01/fig01.png")

TITLE = "Società finanziarie (art. 106 TUB)"
SUBTITLE = Paragraph("Esercizio del credito senza raccolta di risparmio pubblico", bold=("senza",))
PAYMENT_BAR = "Servizi di pagamento"
# Name and description of each kind of financial company, left to right as on the slide.
KINDS = [
    ("Leasing", "Finanziamento per utilizzo beni"),
    ("Factoring", "Gestione crediti commerciali"),
    ("Credito al consumo", "Prestiti alle famiglie"),
]

SUBTITLE_WRAP_CHARS = 80
DESCRIPTION_WRAP_CHARS = 24
TITLE_SIZE = 10.5
KIND_SIZE = 10.5
DESCRIPTION_SIZE = 9.5
SUBTITLE_SIZE = 9.5
KIND_FILL_SHARE = 0.25
BAR_FILL_SHARE = 0.3
BOX_GAP = 0.12
BOX_HEIGHT = 0.8
BAR_HEIGHT = 0.5
BAR_GAP = 0.14
TITLE_ROW = 0.14
SUBTITLE_ROW = 0.36
HEADING_HEIGHT = 0.55
NAME_GAP = 0.07


def draw_heading(diagram, top):
    """Write the title and the subtitle of the slide above the boxes."""
    centre = CANVAS_WIDTH / 2
    diagram.label(centre, top - TITLE_ROW, TITLE, size=TITLE_SIZE, weight="bold")
    diagram.label(
        centre, top - SUBTITLE_ROW, SUBTITLE.markup(SUBTITLE_WRAP_CHARS), size=SUBTITLE_SIZE
    )


def draw_kinds(diagram, top, width):
    """Draw the three boxes of the financial companies side by side."""
    box_width = (width - (len(KINDS) - 1) * BOX_GAP) / len(KINDS)
    for index, (name, description) in enumerate(KINDS):
        box = diagram.rect(
            EDGE_MARGIN + index * (box_width + BOX_GAP),
            top - BOX_HEIGHT,
            box_width,
            BOX_HEIGHT,
            face=tint(style.BLUE, KIND_FILL_SHARE),
        )
        text = Paragraph(description).block(
            DESCRIPTION_WRAP_CHARS, size=DESCRIPTION_SIZE, space_before=NAME_GAP
        )
        diagram.write(box, [Block(name, "bold", KIND_SIZE), text], anchor=TOP)


def draw_payment_bar(diagram, width):
    """Draw the bar of the payment services along the bottom of the figure."""
    bar = diagram.rect(
        EDGE_MARGIN,
        EDGE_MARGIN,
        width,
        BAR_HEIGHT,
        face=tint(style.GREY, BAR_FILL_SHARE),
        edge=style.GREY,
    )
    diagram.write(bar, [Block(PAYMENT_BAR, "bold", KIND_SIZE)])


def main():
    """Build the figure and write it."""
    width = CANVAS_WIDTH - 2 * EDGE_MARGIN
    height = 2 * EDGE_MARGIN + HEADING_HEIGHT + BOX_HEIGHT + BAR_GAP + BAR_HEIGHT
    diagram = Diagram(height)
    top = height - EDGE_MARGIN
    draw_heading(diagram, top)
    draw_kinds(diagram, top - HEADING_HEIGHT, width)
    draw_payment_bar(diagram, width)
    diagram.save(OUT)


if __name__ == "__main__":
    main()
