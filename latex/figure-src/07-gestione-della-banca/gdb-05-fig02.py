"""GDB 05, slide 6: causal scheme of the Italian private banking model."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig02.png")

ORIGIN = "Celere predisposizione di Unità Private Banking"
LEFT_CAUSE = "Carenza di professionalità consolidata"
LEFT_EFFECT = "Orientamento ai prodotti e non alla consulenza"
RIGHT_CAUSE = "Necessità di far fronte agli investimenti"
RIGHT_EFFECT = (
    "Obiettivo di incremento dei volumi (con soglie di accesso al servizio inferiori a quelle "
    "minime per la personalizzazione)"
)
OUTCOME = (
    "Svilimento del servizio, limitato al solo asset management "
    "(fenomeno diffuso anche a livello internazionale)"
)

TEXT_SIZE = 9
FILL_SHARE = 0.2
ARROW_GAP = 0.28
MARGIN = EDGE_MARGIN
USABLE_WIDTH = CANVAS_WIDTH - 2 * MARGIN
COLUMN_GAP = 0.27
LEFT_WIDTH = 1.96
RIGHT_WIDTH = USABLE_WIDTH - LEFT_WIDTH - COLUMN_GAP
ORIGIN_WIDTH, ORIGIN_HEIGHT = 3.84, 0.32
OUTCOME_WIDTH, OUTCOME_HEIGHT = 4.49, 0.46
TWO_LINES, THREE_LINES = 0.46, 0.65
ONE_LINE = ORIGIN_HEIGHT
NARROW_WRAP = 29
WIDE_WRAP = 50
ORIGIN_WRAP = WIDE_WRAP + NARROW_WRAP
OUTCOME_WRAP = 72
HEIGHT = 2 * MARGIN + ORIGIN_HEIGHT + TWO_LINES + THREE_LINES + OUTCOME_HEIGHT + 3 * ARROW_GAP

diagram = Diagram(HEIGHT)
left_x = MARGIN
right_x = MARGIN + LEFT_WIDTH + COLUMN_GAP
left_center = left_x + LEFT_WIDTH / 2
right_center = right_x + RIGHT_WIDTH / 2


def box(x, top, width, height, text, wrap_chars):
    """Draw a filled box whose top edge is at ``top`` and write its text, centred."""
    shape = diagram.rect(x, top - height, width, height, face=tint(style.BLUE, FILL_SHARE))
    diagram.write(shape, [Block(wrap(text, wrap_chars), size=TEXT_SIZE)])
    return shape


def down(x, shape_above, shape_below):
    """Draw an arrow from the bottom of a box to the top of the box under it."""
    diagram.arrow([(x, shape_above.bottom), (x, shape_below.top)])


top = HEIGHT - MARGIN
origin = box(
    (CANVAS_WIDTH - ORIGIN_WIDTH) / 2,
    top,
    ORIGIN_WIDTH,
    ORIGIN_HEIGHT,
    ORIGIN,
    ORIGIN_WRAP,
)
top = origin.bottom - ARROW_GAP
left_cause = box(left_x, top, LEFT_WIDTH, TWO_LINES, LEFT_CAUSE, NARROW_WRAP)
right_cause = box(right_x, top, RIGHT_WIDTH, ONE_LINE, RIGHT_CAUSE, WIDE_WRAP)
top = left_cause.bottom - ARROW_GAP
left_effect = box(left_x, top, LEFT_WIDTH, TWO_LINES, LEFT_EFFECT, NARROW_WRAP)
right_effect = box(right_x, top, RIGHT_WIDTH, THREE_LINES, RIGHT_EFFECT, WIDE_WRAP)
top = right_effect.bottom - ARROW_GAP
outcome = box(
    (CANVAS_WIDTH - OUTCOME_WIDTH) / 2, top, OUTCOME_WIDTH, OUTCOME_HEIGHT, OUTCOME, OUTCOME_WRAP
)

down(left_center, origin, left_cause)
down(right_center, origin, right_cause)
down(left_center, left_cause, left_effect)
down(right_center, right_cause, right_effect)
down(left_center, left_effect, outcome)
down(right_center, right_effect, outcome)
diagram.save(OUT)
