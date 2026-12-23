"""GDB 01, slide 11: the SGR creates and manages the OICR and the pension funds.

Common funds and pension funds are bought as units and are a patrimony separate from the SGR; a
SICAV is bought as shares and coincides with the capital of the company. The OICR container holds
common funds and SICAV only, because the TUF does not count pension funds among the OICR (the
slide draws them inside). The two columns of text sit under the brackets that group the boxes
they describe, as on the slide.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb01 import Paragraph, bracket
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, HEAD_SIZE, TOP, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-01/fig03.png")

BOLD = "bold"
SGR = "SGR"
SGR_NOTE = "Crea e gestisce OICR e fondi pensione"
OICR_TITLE = "Organismi di Investimento Collettivo del Risparmio (OICR)"
PENSION_FUNDS = "Fondi pensione"
COMMON_FUNDS = "Fondi comuni di investimento"
FUNDS = [PENSION_FUNDS, COMMON_FUNDS]
SICAV = "SICAV"
# Text under the brackets, in the order of the slide; the bold words are those the slide stresses.
FUNDS_TEXT = [
    Paragraph("Un soggetto investe acquistando quote del fondo"),
    Paragraph(
        "Le quote non sono scambiate direttamente sui mercati borsistici ma sono intermediate "
        "da banche o intermediari"
    ),
    Paragraph(
        "Il fondo di investimento è un patrimonio separato dal capitale della SGR",
        bold=("separato",),
    ),
]
SICAV_TEXT = [
    Paragraph("Un soggetto investe acquistando azioni della società"),
    Paragraph(
        "La SICAV è un OICR aperto: emette nuove azioni e rimborsa quelle esistenti su "
        "richiesta degli investitori"
    ),
    Paragraph(
        "Il fondo di investimento coincide con il capitale della SICAV",
        bold=("coincide",),
    ),
]

WIDTH = CANVAS_WIDTH - 2 * EDGE_MARGIN
HALF = WIDTH / 2
LEFT_CENTRE = EDGE_MARGIN + HALF / 2
RIGHT_CENTRE = EDGE_MARGIN + HALF + HALF / 2
SGR_WIDTH = 0.9
SGR_HEIGHT = 0.4
SGR_FILL_SHARE = 0.2
NOTE_ROW = 0.16
CONTAINER_GAP = 0.3
CONTAINER_HEIGHT = 1.05
CONTAINER_FILL_SHARE = 0.08
KIND_WIDTH = 1.2
KIND_HEIGHT = 0.5
KIND_GAP = 0.1
KIND_FLOOR = 0.14
FUND_FILL_SHARE = 0.03
SICAV_FILL_SHARE = 0.45
BRACKET_GAP = 0.05
BRACKET_DEPTH = 0.1
BRACKET_STEM = 0.1
TEXT_GAP = 0.02
TEXT_HEIGHT = 1.4
TEXT_SIZE = 9
TEXT_WRAP_CHARS = 44
KIND_WRAP_CHARS = 16
OICR_TITLE_WRAP_CHARS = 36
CONTAINER_PAD = 0.05
PARAGRAPH_GAP = 0.07

HEIGHT = (
    2 * EDGE_MARGIN
    + SGR_HEIGHT
    + CONTAINER_GAP
    + CONTAINER_HEIGHT
    + BRACKET_GAP
    + BRACKET_DEPTH
    + BRACKET_STEM
    + TEXT_GAP
    + TEXT_HEIGHT
)
SGR_BOTTOM = HEIGHT - EDGE_MARGIN - SGR_HEIGHT
CONTAINER_BOTTOM = SGR_BOTTOM - CONTAINER_GAP - CONTAINER_HEIGHT
BRACKET_TOP = CONTAINER_BOTTOM - BRACKET_GAP
FUNDS_WIDTH = len(FUNDS) * KIND_WIDTH + (len(FUNDS) - 1) * KIND_GAP
FUNDS_LEFT = LEFT_CENTRE - FUNDS_WIDTH / 2
COMMON_FUNDS_LEFT = FUNDS_LEFT + KIND_WIDTH + KIND_GAP
SICAV_LEFT = RIGHT_CENTRE - KIND_WIDTH / 2
# The container starts just before the common funds so that the pension funds stay outside it.
CONTAINER_LEFT = COMMON_FUNDS_LEFT - CONTAINER_PAD
CONTAINER_WIDTH = EDGE_MARGIN + WIDTH - CONTAINER_LEFT


def draw_sgr(diagram):
    """Draw the SGR and the note that says what it does."""
    box = diagram.rect(
        CANVAS_WIDTH / 2 - SGR_WIDTH / 2,
        SGR_BOTTOM,
        SGR_WIDTH,
        SGR_HEIGHT,
        face=tint(style.BLUE, SGR_FILL_SHARE),
    )
    diagram.write(box, [Block(SGR, BOLD, HEAD_SIZE)])
    diagram.label(CANVAS_WIDTH / 2, SGR_BOTTOM - NOTE_ROW, SGR_NOTE)


def draw_kind(diagram, x, name, share):
    """Draw the box of one kind of OICR on the floor of the container."""
    box = diagram.rect(
        x, CONTAINER_BOTTOM + KIND_FLOOR, KIND_WIDTH, KIND_HEIGHT, face=tint(style.BLUE, share)
    )
    diagram.write(box, [Block(wrap(name, KIND_WRAP_CHARS), size=HEAD_SIZE)])


def draw_oicr(diagram):
    """Draw the container of the OICR with the two kinds it holds, and the pension funds beside it."""
    container = diagram.rect(
        CONTAINER_LEFT,
        CONTAINER_BOTTOM,
        CONTAINER_WIDTH,
        CONTAINER_HEIGHT,
        face=tint(style.BLUE, CONTAINER_FILL_SHARE),
    )
    title = Block(wrap(OICR_TITLE, OICR_TITLE_WRAP_CHARS), BOLD, HEAD_SIZE)
    diagram.write(container, [title], anchor=TOP)
    draw_kind(diagram, FUNDS_LEFT, PENSION_FUNDS, FUND_FILL_SHARE)
    draw_kind(diagram, COMMON_FUNDS_LEFT, COMMON_FUNDS, FUND_FILL_SHARE)
    draw_kind(diagram, SICAV_LEFT, SICAV, SICAV_FILL_SHARE)


def draw_column(diagram, left, right, paragraphs):
    """Group the boxes from ``left`` to ``right`` with a bracket and write their text under it."""
    stem_end = bracket(diagram, left, right, BRACKET_TOP, depth=BRACKET_DEPTH, stem=BRACKET_STEM)
    centre = (left + right) / 2
    region = diagram.region(
        centre - HALF / 2,
        stem_end - TEXT_GAP - TEXT_HEIGHT,
        HALF,
        TEXT_HEIGHT,
    )
    blocks = [
        paragraph.block(TEXT_WRAP_CHARS, size=TEXT_SIZE, space_before=PARAGRAPH_GAP)
        for paragraph in paragraphs
    ]
    diagram.write(region, blocks, anchor=TOP)


def main():
    """Build the figure and write it."""
    diagram = Diagram(HEIGHT)
    draw_sgr(diagram)
    draw_oicr(diagram)
    draw_column(diagram, FUNDS_LEFT, FUNDS_LEFT + FUNDS_WIDTH, FUNDS_TEXT)
    draw_column(diagram, SICAV_LEFT, SICAV_LEFT + KIND_WIDTH, SICAV_TEXT)
    diagram.save(OUT)


if __name__ == "__main__":
    main()
