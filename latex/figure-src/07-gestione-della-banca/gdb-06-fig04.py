"""GDB 06, slide 27: the cycle of the prudential supervisory process.

Six phases around the central prudential supervision label.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, HEAD_SIZE, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-06/fig04.png")

# The six phases in the clockwise order of the slide: the first three run left to right along the
# top, the last three right to left along the bottom, and the cycle closes upwards on the first.
TOP_PHASES = [
    "Acquisizione di dati e\ninformazioni",
    "Analisi\nquali-quantitative",
    "Valutazione\ndell’intermediario",
]
BOTTOM_PHASES = [
    "Azione di intervento\nsull’intermediario",
    "Monitoraggio e\nfollow-up",
    "Eventuale escalation\ndell’attività di vigilanza",
]
CENTER_LABEL = "Vigilanza prudenziale"
COLUMNS = len(TOP_PHASES)
BOX_WIDTH = 1.55
BOX_HEIGHT = 0.64
ROW_DISTANCE = 1.9
CENTER_WIDTH = 1.5
CENTER_HEIGHT = 0.46
BOX_FILL_SHARE = 0.1
CENTER_FILL_SHARE = 0.3
PHASE_SIZE = 9.5
ARROW_CLEARANCE = 0.03

height = BOX_HEIGHT + ROW_DISTANCE + 2 * EDGE_MARGIN
column_gap = (CANVAS_WIDTH - 2 * EDGE_MARGIN - COLUMNS * BOX_WIDTH) / (COLUMNS - 1)
top_y = height - EDGE_MARGIN - BOX_HEIGHT
bottom_y = EDGE_MARGIN


def phase_row(diagram, labels, y, columns):
    """Draw one row of phase boxes, one per given column index, and return the boxes."""
    boxes = []
    for label, column in zip(labels, columns):
        x = EDGE_MARGIN + column * (BOX_WIDTH + column_gap)
        box = diagram.rect(x, y, BOX_WIDTH, BOX_HEIGHT, face=tint(style.BLUE, BOX_FILL_SHARE))
        diagram.write(box, [Block(label, size=PHASE_SIZE)])
        boxes.append(box)
    return boxes


def sign(value):
    """Return -1, 0 or 1 according to the sign of ``value``."""
    return (value > 0) - (value < 0)


def connect(diagram, source, target):
    """Draw an arrow between the facing sides of two boxes that share a row or a column."""
    along_row = abs(target.cx - source.cx) > abs(target.cy - source.cy)
    dx = sign(target.cx - source.cx) if along_row else 0
    dy = 0 if along_row else sign(target.cy - source.cy)
    start = (
        source.cx + dx * (source.w / 2 + ARROW_CLEARANCE),
        source.cy + dy * (source.h / 2 + ARROW_CLEARANCE),
    )
    end = (
        target.cx - dx * (target.w / 2 + ARROW_CLEARANCE),
        target.cy - dy * (target.h / 2 + ARROW_CLEARANCE),
    )
    diagram.arrow([start, end])


diagram = Diagram(height)
acquisition, analysis, evaluation = phase_row(diagram, TOP_PHASES, top_y, range(COLUMNS))
action, monitoring, escalation = phase_row(
    diagram, BOTTOM_PHASES, bottom_y, reversed(range(COLUMNS))
)
center = diagram.rect(
    (CANVAS_WIDTH - CENTER_WIDTH) / 2,
    (height - CENTER_HEIGHT) / 2,
    CENTER_WIDTH,
    CENTER_HEIGHT,
    face=tint(style.BLUE, CENTER_FILL_SHARE),
)
diagram.write(center, [Block(CENTER_LABEL, "bold", HEAD_SIZE)])

CYCLE = [acquisition, analysis, evaluation, action, monitoring, escalation]
for source, target in zip(CYCLE, CYCLE[1:] + CYCLE[:1]):
    connect(diagram, source, target)
diagram.save(OUT)
