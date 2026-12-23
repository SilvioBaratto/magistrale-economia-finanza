"""GDB 07, slide 19: the pyramid of controls in banks (Figure 5.1 in Bruno), redrawn.

Three bands, from the top: third-level controls (internal audit), second-level controls
(compliance and risk management) and first-level controls (line controls).
"""

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb07 import SchemeDiagram, TriangleGeometry, lines
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, WHITE, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-07/fig01.png")

THIRD_LEVEL = "Controlli\ndi terzo livello\n(funzione\ndi revisione interna)"
SECOND_LEVEL = (
    "Controlli di secondo livello\n(funzione di compliance\ne funzione di risk management)"
)
FIRST_LEVEL = "Controlli di primo livello (controlli di linea)"

PYRAMID_WIDTH = 4.4
PYRAMID_HEIGHT = 2.8
TEXT_SIZE = 9


@dataclass(frozen=True)
class Level:
    """One band of the pyramid.

    Attributes:
        label: Text of the band, one line per newline.
        shade: Share of grey kept in the fill; the higher the level, the darker the band.
        depth_top: Top edge of the band, as a share of the pyramid height measured from the apex.
        depth_bottom: Bottom edge of the band, in the same unit.
        text_depth: Where the text zone starts, in the same unit. The band under the apex is
            narrow at the top, so its text sits lower than the top edge.
    """

    label: str
    shade: float
    depth_top: float
    depth_bottom: float
    text_depth: float


# Depths are shares of the pyramid height below the apex. The band edges are read from the slide:
# the apex band is 47% of the height and the middle one 24%.
APEX_DEPTH = 0.0
THIRD_LEVEL_END = 0.47
SECOND_LEVEL_END = 0.71
BASE_DEPTH = 1.0
APEX_TEXT_START = 0.2
THIRD_SHADE = 0.65
SECOND_SHADE = 0.45
FIRST_SHADE = 0.25

LEVELS = [
    Level(THIRD_LEVEL, THIRD_SHADE, APEX_DEPTH, THIRD_LEVEL_END, APEX_TEXT_START),
    Level(SECOND_LEVEL, SECOND_SHADE, THIRD_LEVEL_END, SECOND_LEVEL_END, THIRD_LEVEL_END),
    Level(FIRST_LEVEL, FIRST_SHADE, SECOND_LEVEL_END, BASE_DEPTH, SECOND_LEVEL_END),
]

BASE_Y = EDGE_MARGIN
APEX_Y = BASE_Y + PYRAMID_HEIGHT
PYRAMID = TriangleGeometry(CANVAS_WIDTH / 2, APEX_Y, PYRAMID_WIDTH / 2 / PYRAMID_HEIGHT)


def height_at(depth):
    """Height on the canvas of a point at a given share of the pyramid height below the apex."""
    return APEX_Y - depth * PYRAMID_HEIGHT


def draw_level(diagram, level):
    """Draw one band of the pyramid and write its label."""
    y_top, y_bottom = height_at(level.depth_top), height_at(level.depth_bottom)
    diagram.draw_slice(PYRAMID, y_top, y_bottom, face=tint(style.GREY, level.shade), edge=WHITE)
    zone = diagram.text_zone(PYRAMID, height_at(level.text_depth), y_bottom)
    diagram.write(zone, lines(level.label, size=TEXT_SIZE))


diagram = SchemeDiagram(PYRAMID_HEIGHT + 2 * EDGE_MARGIN)
for level in LEVELS:
    draw_level(diagram, level)
diagram.save(OUT)
