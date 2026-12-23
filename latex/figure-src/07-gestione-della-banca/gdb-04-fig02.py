"""GDB 04, slide 5: the four stages of the evolution of the corporate banking models.

Qualitative chart after Caselli (2009): the two axes carry words, not values.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb04 import BOLD, NODE_SIZE, NORMAL, SINGLE_HEAD, ArrowStyle, draw_arrow
from modello_schemi import CANVAS_WIDTH, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-04/fig02.png")

# Each axis lists its low end, its title (in bold on the slide) and its high end, from the origin.
VERTICAL_LABELS = [
    ("BASSO:\nlimitata o assente\ndistinzione dell’area\ncorporate", NORMAL),
    (
        "Grado di autonomia\nformale e sostanziale\ndel “sistema\ncorporate” rispetto\n"
        "alla struttura\norganizzativa della\nbanca",
        BOLD,
    ),
    (
        "ELEVATO:\nchiara e netta\nindividuazione\ndell’area corporate\nall’interno della banca",
        NORMAL,
    ),
]
HORIZONTAL_LABELS = [
    ("BASSO:\nconcentrazione sul\nlending tradizionale", NORMAL),
    ("Grado di\ndiversificazione\nproduttiva della\nbanca", BOLD),
    ("ELEVATO:\ndiversificazione nel\nlending ed extra\nlending", NORMAL),
]
STAGES = [
    "Corporate Banking quale “movimento di opinione” e “stato nascente organizzativo”",
    "Corporate Banking quale tensione commerciale nei confronti del mercato e dell’organizzazione",
    "Corporate Banking integrato nel sistema di valore del Credit Risk Management della banca",
    "Corporate Banking quale divisione autonoma nella banca che propone soluzioni integrate "
    "al mercato",
]

HEIGHT = 3.72
AXIS_X = 1.5
AXIS_Y = 0.74
AXIS_TIP_MARGIN = 0.06
VERTICAL_LABELS_X = 0.74
# Where each axis label sits along its axis, as a share of the axis length from the origin.
VERTICAL_LABEL_SHARES = (0.1, 0.5, 0.88)
HORIZONTAL_LABEL_SHARES = (0.12, 0.5, 0.88)
HORIZONTAL_LABELS_DROP = 0.34
BOX_W = 2.2
BOX_H = 0.52
BOX_FILL_SHARE = 0.15
BOX_WRAP_CHARS = 33
BOX_INSET_X = 0.08
BOX_INSET_Y = 0.1
BOX_STEP_X = 0.5
BOX_GAP_Y = 0.2
ARROW_START_X = 0.45
ARROW_END_X = 0.6
ARROW_CLEARANCE = 0.03
STAGE_ARROW_WIDTH = 1.6
STAGE_ARROW = ArrowStyle(SINGLE_HEAD, style.DARK, width=STAGE_ARROW_WIDTH)


def draw_axes(diagram):
    """Draw the two axes, both pointing towards the high end of their dimension."""
    right = CANVAS_WIDTH - AXIS_TIP_MARGIN
    top = HEIGHT - AXIS_TIP_MARGIN
    diagram.arrow([(AXIS_X, AXIS_Y), (AXIS_X, top)])
    diagram.arrow([(AXIS_X, AXIS_Y), (right, AXIS_Y)])
    return right - AXIS_X, top - AXIS_Y


def draw_axis_labels(diagram, horizontal_length, vertical_length):
    """Write the three labels of each axis: low end, title and high end."""
    for (text, weight), share in zip(VERTICAL_LABELS, VERTICAL_LABEL_SHARES):
        y = AXIS_Y + share * vertical_length
        diagram.label(VERTICAL_LABELS_X, y, text, size=NODE_SIZE, weight=weight)
    for (text, weight), share in zip(HORIZONTAL_LABELS, HORIZONTAL_LABEL_SHARES):
        x = AXIS_X + share * horizontal_length
        diagram.label(x, AXIS_Y - HORIZONTAL_LABELS_DROP, text, size=NODE_SIZE, weight=weight)


def draw_stages(diagram):
    """Draw the four stages as a staircase and the arrows that lead from one to the next."""
    boxes = []
    for index, text in enumerate(STAGES):
        x = AXIS_X + BOX_INSET_X + index * BOX_STEP_X
        y = AXIS_Y + BOX_INSET_Y + index * (BOX_H + BOX_GAP_Y)
        box = diagram.rect(x, y, BOX_W, BOX_H, face=tint(style.BLUE, BOX_FILL_SHARE))
        diagram.write(box, [Block(wrap(text, BOX_WRAP_CHARS), BOLD, NODE_SIZE)])
        boxes.append(box)
    for lower, upper in zip(boxes, boxes[1:]):
        start = (lower.left + ARROW_START_X, lower.top + ARROW_CLEARANCE)
        end = (upper.left + ARROW_END_X, upper.bottom - ARROW_CLEARANCE)
        draw_arrow(diagram, start, end, STAGE_ARROW)


def main():
    """Draw the chart and save it."""
    diagram = Diagram(HEIGHT)
    horizontal_length, vertical_length = draw_axes(diagram)
    draw_axis_labels(diagram, horizontal_length, vertical_length)
    draw_stages(diagram)
    diagram.save(OUT)


main()
