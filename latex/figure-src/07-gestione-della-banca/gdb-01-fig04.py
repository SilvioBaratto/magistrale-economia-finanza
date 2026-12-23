"""GDB 01, slide 24: the two forms of crowdfunding.

The slide draws two bars of different length, but it gives neither a scale nor a value, so their
length means nothing. The bars are drawn equal on purpose, so that no one reads a size into them.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, HEAD_SIZE, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-01/fig04.png")

GOLD = style.PALETTE[4]
# Form of crowdfunding, what the funder is, and what is provided, top to bottom as on the slide.
FORMS = [
    ("Equity crowdfunding (socio)", "Capitale di rischio", style.BLUE),
    ("P2P lending (creditore)", "Debito diretto", GOLD),
]

LABEL_WIDTH = 1.75
LABEL_WRAP_CHARS = 20
BAR_FILL_SHARE = 0.4
BAR_HEIGHT = 0.5
ROW_GAP = 0.16
LABEL_GAP = 0.1


def draw_form(diagram, y, label, provided, color):
    """Draw one form of crowdfunding: its name on the left and the bar that says what it gives."""
    name = diagram.region(EDGE_MARGIN, y, LABEL_WIDTH, BAR_HEIGHT)
    diagram.write(name, [Block(wrap(label, LABEL_WRAP_CHARS), "bold", HEAD_SIZE)])
    bar_left = EDGE_MARGIN + LABEL_WIDTH + LABEL_GAP
    bar = diagram.rect(
        bar_left,
        y,
        CANVAS_WIDTH - EDGE_MARGIN - bar_left,
        BAR_HEIGHT,
        face=tint(color, BAR_FILL_SHARE),
        edge=color,
    )
    diagram.write(bar, [Block(provided, "bold", HEAD_SIZE)])


def main():
    """Build the figure and write it."""
    height = 2 * EDGE_MARGIN + len(FORMS) * BAR_HEIGHT + (len(FORMS) - 1) * ROW_GAP
    diagram = Diagram(height)
    for row, (label, provided, color) in enumerate(FORMS):
        y = height - EDGE_MARGIN - (row + 1) * BAR_HEIGHT - row * ROW_GAP
        draw_form(diagram, y, label, provided, color)
    diagram.save(OUT)


if __name__ == "__main__":
    main()
