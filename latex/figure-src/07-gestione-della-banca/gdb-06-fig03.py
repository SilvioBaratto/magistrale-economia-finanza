"""GDB 06, slide 12: the four resolution tools (gone concern).

Each tool is shown with its definition.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, LEFT, TOP, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-06/fig03.png")

GOLD = style.PALETTE[4]
# Title and definition of each instrument as printed on the slide, in reading order (rows, then
# columns).
INSTRUMENTS = [
    (
        "Vendita dell’attività d’impresa",
        "Cessione parziale o totale di attività e passività aziendali a un altro intermediario",
        style.BLUE,
    ),
    (
        "Ente-ponte",
        "Trasferimento temporaneo delle attività o passività aziendali a un ente-ponte",
        GOLD,
    ),
    (
        "Separazione di attività",
        "Trasferimento di attività e passività a una società veicolo che le gestisce per "
        "massimizzarne il valore attraverso la vendita finale ovvero la liquidazione ordinata",
        style.RED,
    ),
    (
        "Bail-in",
        "Riduzione del valore delle azioni e di alcuni crediti o loro conversione in azioni "
        "per assorbire le perdite e ricapitalizzare la banca",
        style.GREY,
    ),
]
COLUMNS = 2
BOX_HEIGHT = 1.22
GAP = 0.14
FILL_SHARE = 0.2
TITLE_SIZE = 10.5
BODY_SIZE = 10
WRAP_CHARS = 38
TITLE_GAP = 0.08

box_width = (CANVAS_WIDTH - 2 * EDGE_MARGIN - GAP) / COLUMNS
rows = len(INSTRUMENTS) // COLUMNS
height = rows * BOX_HEIGHT + (rows - 1) * GAP + 2 * EDGE_MARGIN

diagram = Diagram(height)
for index, (title, definition, color) in enumerate(INSTRUMENTS):
    row, column = divmod(index, COLUMNS)
    x = EDGE_MARGIN + column * (box_width + GAP)
    y = height - EDGE_MARGIN - (row + 1) * BOX_HEIGHT - row * GAP
    shape = diagram.rect(x, y, box_width, BOX_HEIGHT, face=tint(color, FILL_SHARE), edge=color)
    diagram.write(
        shape,
        [
            Block(title, "bold", TITLE_SIZE),
            Block(wrap(definition, WRAP_CHARS), size=BODY_SIZE, space_before=TITLE_GAP),
        ],
        align=LEFT,
        anchor=TOP,
    )
diagram.save(OUT)
