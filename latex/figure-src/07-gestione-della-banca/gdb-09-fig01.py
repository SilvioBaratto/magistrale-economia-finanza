"""GDB 09, slide 2: the three fundamental drivers of a bank, each with its purpose."""

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, WHITE, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-09/fig01.png")

GOLD = style.PALETTE[4]


@dataclass(frozen=True)
class Driver:
    """One column of the slide: the principle tab, the driver and what it is for."""

    tab: str
    title: str
    purpose: str
    color: str


# Left to right as on the slide. The colours only tell the columns apart, as on the slide, and the
# first title says "patrimonio di vigilanza" where the slide has "capitale regolamentare".
DRIVERS = [
    Driver(
        "Principio 1",
        "controllo del patrimonio di vigilanza",
        "per proteggere i depositanti e assorbire perdite inattese",
        style.BLUE,
    ),
    Driver(
        "Principio 2",
        "controllo della liquidità",
        "per far fronte ai propri impegni, senza ritardi",
        style.RED,
    ),
    Driver(
        "Principio 3",
        "controllo della redditività corretta per il rischio",
        "per rendimenti corretti",
        GOLD,
    ),
]
COLUMNS = len(DRIVERS)
COLUMN_GAP = 0.12
COLUMN_WIDTH = (CANVAS_WIDTH - 2 * EDGE_MARGIN - (COLUMNS - 1) * COLUMN_GAP) / COLUMNS
BOX_HEIGHT = 0.95
ROW_GAP = 0.14
TAB_WIDTH = 0.98
TAB_HEIGHT = 0.26
TAB_OVERHANG = TAB_HEIGHT / 2
TITLE_SIZE = 10
TAB_SIZE = 9.5
PURPOSE_SIZE = 9
TITLE_WRAP_CHARS = 21
PURPOSE_WRAP_CHARS = 25
TITLE_FILL_SHARE = 0.22
PURPOSE_FILL_SHARE = 0.12


def column_x(index):
    """Left edge of a column."""
    return EDGE_MARGIN + index * (COLUMN_WIDTH + COLUMN_GAP)


def draw_purpose(diagram, index, driver):
    """Draw the lower box, with what the driver is for."""
    box = diagram.rect(
        column_x(index),
        EDGE_MARGIN,
        COLUMN_WIDTH,
        BOX_HEIGHT,
        face=tint(driver.color, PURPOSE_FILL_SHARE),
        edge=driver.color,
    )
    block = Block(wrap(driver.purpose, PURPOSE_WRAP_CHARS), size=PURPOSE_SIZE)
    diagram.write(box, [block])


def draw_driver(diagram, index, driver):
    """Draw the upper box with the driver, and the principle tab that straddles its top edge."""
    y = EDGE_MARGIN + BOX_HEIGHT + ROW_GAP
    box = diagram.rect(
        column_x(index),
        y,
        COLUMN_WIDTH,
        BOX_HEIGHT,
        face=tint(driver.color, TITLE_FILL_SHARE),
        edge=driver.color,
    )
    # Centring the title below the tab keeps a long title from running into it.
    below_tab = diagram.region(box.x, box.y, box.w, box.h - TAB_OVERHANG)
    title = Block(wrap(driver.title, TITLE_WRAP_CHARS), "bold", TITLE_SIZE)
    diagram.write(below_tab, [title])
    tab = diagram.rect(
        box.cx - TAB_WIDTH / 2,
        box.top - TAB_OVERHANG,
        TAB_WIDTH,
        TAB_HEIGHT,
        face=WHITE,
        edge=driver.color,
    )
    diagram.write(tab, [Block(driver.tab, "bold", TAB_SIZE)])


def main():
    """Draw the three columns and save the figure."""
    height = TAB_OVERHANG + 2 * BOX_HEIGHT + ROW_GAP + 2 * EDGE_MARGIN
    diagram = Diagram(height)
    for index, driver in enumerate(DRIVERS):
        draw_purpose(diagram, index, driver)
        draw_driver(diagram, index, driver)
    diagram.save(OUT)


main()
