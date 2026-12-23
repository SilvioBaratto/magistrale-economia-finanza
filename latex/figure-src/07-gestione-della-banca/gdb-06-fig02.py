"""GDB 06, slide 11: the bank crisis management flow (Banca d'Italia).

From ordinary supervision to liquidation or resolution, with the three phases of a crisis.
"""

import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, HEAD_SIZE, LEFT, TOP, Block, Diagram, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-06/fig02.png")

HEIGHT = 3.74
RIGHT_EDGE = CANVAS_WIDTH - EDGE_MARGIN

# Lanes: the ordinary-supervision box, the supervisory lane, the resolution lane.
ORDINARY_X, ORDINARY_W = EDGE_MARGIN, 0.86
LEFT_LANE_X, LEFT_LANE_W = 0.94, 1.64
RIGHT_LANE_X = 2.62
RIGHT_LANE_W = RIGHT_EDGE - RIGHT_LANE_X
LANE_BOTTOM, LANE_TOP = 0.42, 3.7
HEADER_Y = 3.55
EXCHANGE_X = (2.52, 3.17)
EXCHANGE_OFFSET = 0.06
FILL_GREY_SHARE = 0.25
FILL_BLUE_SHARE = 0.15

# Supervisory lane: preventive measures, the "is the crisis over?" decision and the note under the
# measures.
ROW_Y = 2.87
PREVENTIVE_X, PREVENTIVE_W, PREVENTIVE_H = 0.99, 0.7, 0.5
CRISIS_CX, CRISIS_W, CRISIS_H = 2.2, 0.76, 0.62
PREVENTIVE_NOTE = (0.99, 1.82, 1.1, 0.72)
ORDINARY_RETURN_Y = 1.62
RETURN_MARK = (2.36, 2.3)

# Resolution lane: declaration, "public interest?" decision, the two outcomes and their notes.
DECLARATION_X, DECLARATION_W, DECLARATION_H = 2.79, 1.1, 0.54
COLUMN_CX = 3.34
PUBLIC_CY, PUBLIC_W, PUBLIC_H = 2.13, 1.15, 0.58
OUTCOME_H = 0.28
RESOLUTION_W = 1.0
RESOLUTION_CY = 1.46
LIQUIDATION_CX, LIQUIDATION_W = 4.7, 1.0
RESOLUTION_NOTE = (2.66, 0.46, 1.36, 0.82)
LIQUIDATION_NOTE = (4.05, 0.46, 1.31, 1.4)
PREVENTIVE_WRAP_CHARS = 20
RESOLUTION_WRAP_CHARS = 25
LIQUIDATION_WRAP_CHARS = 25
NOTE_SIZE = 8
NOTE_GAP = 0.04
NOTE_GROUP_GAP = 0.1
MARK_OFFSET = 0.11

STRONG_EDGE_WIDTH = 1.5
NAVY = "#1F3A5F"

# The slide closes with an arrow that runs from green to red under the three situations.
TIMELINE_Y, TIMELINE_H = 0.04, 0.34
TIMELINE_HEAD = 0.2
PHASE_COLORS = [
    (0.0, "#8CC56E"),
    (0.3, "#F6D04D"),
    (0.5, "#F39C3B"),
    (0.72, "#EB6A5E"),
    (1.0, "#EB6A5E"),
]
PHASES = [
    ("Condizioni\nnormali", ORDINARY_X + ORDINARY_W / 2),
    ("Situazione di stress", LEFT_LANE_X + LEFT_LANE_W / 2),
    ("Crisi conclamata", RIGHT_LANE_X + RIGHT_LANE_W / 2),
]

SUPERVISORY_HEADING = "Autorità di vigilanza"
RESOLUTION_HEADING = "Autorità di risoluzione"
ORDINARY_ACTIVITY = (
    "Attività\nordinaria di\nvigilanza e\npianificazione\ndella gestione\ndelle crisi"
)
PREVENTIVE_MEASURES = "Misure\npreventive"
CRISIS_OVER_QUESTION = "La crisi è\nsuperata?"
DECLARATION = "Dichiarazione del\ndissesto o rischio\ndi dissesto"
PUBLIC_INTEREST_QUESTION = "Vi è «interesse\npubblico»?"
RESOLUTION_LABEL = "Risoluzione"
LIQUIDATION_LABEL = "Liquidazione"
# Each note is a list of groups: the items of a group stay close, the groups are set apart.
PREVENTIVE_NOTE_ITEMS = [["Richiesta di misure correttive", "Interventi diretti dell’autorità"]]
RESOLUTION_NOTE_ITEMS = [
    ["Bail-in", "Altri strumenti (ente ponte, cessione attività e passività, bad bank)"],
]
LIQUIDATION_NOTE_ITEMS = [
    ["Cessione di attività e passività a un’altra banca, ove possibile", "Liquidazione «pura»"],
    ["Possibile intervento dei Fondi di garanzia dei depositanti"],
]
BULLET = "• "
BULLET_INDENT = "   "

diagram = Diagram(HEIGHT)


def node(x, cy, w, h, text, **options):
    """Draw a box centred at height ``cy`` with a single centred label."""
    box = diagram.rect(x, cy - h / 2, w, h, **options)
    diagram.write(box, [Block(text)])
    return box


def decision(cx, cy, w, h, text, edge):
    """Draw an ellipse with a single centred label."""
    shape = diagram.ellipse(cx, cy, w, h, edge=edge)
    diagram.write(shape, [Block(text)])
    return shape


def bullet(text, width):
    """Wrap a list item with a bullet and a hanging indent."""
    return textwrap.fill(text, width, initial_indent=BULLET, subsequent_indent=BULLET_INDENT)


def note(geometry, groups, wrap_chars):
    """Draw a dashed note box; the items of a group stay close, the groups are set apart."""
    box = diagram.rect(*geometry, dashed=True, edge=style.DARK)
    blocks = []
    for group_index, group in enumerate(groups):
        for item_index, item in enumerate(group):
            gap = NOTE_GROUP_GAP if group_index and item_index == 0 else NOTE_GAP
            blocks.append(Block(bullet(item, wrap_chars), size=NOTE_SIZE, space_before=gap))
    diagram.write(box, blocks, align=LEFT, anchor=TOP)


def draw_lanes():
    """Draw the two lane backgrounds, their headings and the arrows between the authorities."""
    height = LANE_TOP - LANE_BOTTOM
    diagram.band(LEFT_LANE_X, LANE_BOTTOM, LEFT_LANE_W, height, tint(style.GREY, FILL_GREY_SHARE))
    diagram.band(RIGHT_LANE_X, LANE_BOTTOM, RIGHT_LANE_W, height, tint(style.BLUE, FILL_BLUE_SHARE))
    diagram.label(
        LEFT_LANE_X + LEFT_LANE_W / 2, HEADER_Y, SUPERVISORY_HEADING, size=HEAD_SIZE, weight="bold"
    )
    diagram.label(
        RIGHT_LANE_X + RIGHT_LANE_W / 2, HEADER_Y, RESOLUTION_HEADING, size=HEAD_SIZE, weight="bold"
    )
    start, end = EXCHANGE_X
    diagram.arrow([(start, HEADER_Y + EXCHANGE_OFFSET), (end, HEADER_Y + EXCHANGE_OFFSET)])
    diagram.arrow([(end, HEADER_Y - EXCHANGE_OFFSET), (start, HEADER_Y - EXCHANGE_OFFSET)])


def draw_supervision():
    """Draw the supervisory lane: ordinary activity, preventive measures and the first decision."""
    ordinary = diagram.rect(
        ORDINARY_X, LANE_BOTTOM, ORDINARY_W, LANE_TOP - LANE_BOTTOM, edge_width=STRONG_EDGE_WIDTH
    )
    diagram.write(ordinary, [Block(ORDINARY_ACTIVITY)])
    preventive = node(PREVENTIVE_X, ROW_Y, PREVENTIVE_W, PREVENTIVE_H, PREVENTIVE_MEASURES)
    crisis = decision(CRISIS_CX, ROW_Y, CRISIS_W, CRISIS_H, CRISIS_OVER_QUESTION, style.BLUE)
    note(PREVENTIVE_NOTE, PREVENTIVE_NOTE_ITEMS, PREVENTIVE_WRAP_CHARS)
    diagram.arrow([(preventive.right, ROW_Y), (crisis.left, ROW_Y)])
    diagram.arrow(
        [
            (crisis.cx, crisis.bottom),
            (crisis.cx, ORDINARY_RETURN_Y),
            (ORDINARY_X + ORDINARY_W, ORDINARY_RETURN_Y),
        ]
    )
    diagram.tick(*RETURN_MARK)
    return crisis


def draw_resolution(crisis):
    """Draw the resolution lane: declaration, public-interest decision and the two outcomes."""
    declaration = node(
        DECLARATION_X,
        ROW_Y,
        DECLARATION_W,
        DECLARATION_H,
        DECLARATION,
        edge=style.RED,
        edge_width=STRONG_EDGE_WIDTH,
    )
    public = decision(COLUMN_CX, PUBLIC_CY, PUBLIC_W, PUBLIC_H, PUBLIC_INTEREST_QUESTION, NAVY)
    resolution = node(
        COLUMN_CX - RESOLUTION_W / 2,
        RESOLUTION_CY,
        RESOLUTION_W,
        OUTCOME_H,
        RESOLUTION_LABEL,
        edge=NAVY,
    )
    liquidation = node(
        LIQUIDATION_CX - LIQUIDATION_W / 2,
        PUBLIC_CY,
        LIQUIDATION_W,
        OUTCOME_H,
        LIQUIDATION_LABEL,
        edge=NAVY,
    )
    note(RESOLUTION_NOTE, RESOLUTION_NOTE_ITEMS, RESOLUTION_WRAP_CHARS)
    note(LIQUIDATION_NOTE, LIQUIDATION_NOTE_ITEMS, LIQUIDATION_WRAP_CHARS)
    diagram.arrow([(crisis.right, ROW_Y), (declaration.left, ROW_Y)])
    diagram.cross((crisis.right + declaration.left) / 2, ROW_Y + MARK_OFFSET)
    diagram.arrow([(COLUMN_CX, declaration.bottom), (COLUMN_CX, public.top)])
    diagram.arrow([(public.right, PUBLIC_CY), (liquidation.left, PUBLIC_CY)])
    diagram.cross((public.right + liquidation.left) / 2, PUBLIC_CY + MARK_OFFSET)
    diagram.arrow([(COLUMN_CX, public.bottom), (COLUMN_CX, resolution.top)])
    diagram.tick(COLUMN_CX + MARK_OFFSET, (public.bottom + resolution.top) / 2)


def draw_timeline():
    """Draw the arrow that runs from green to red and the three situations written on it."""
    diagram.gradient_arrow(
        EDGE_MARGIN, RIGHT_EDGE, TIMELINE_Y, TIMELINE_H, TIMELINE_HEAD, PHASE_COLORS
    )
    for text, x in PHASES:
        diagram.label(x, TIMELINE_Y + TIMELINE_H / 2, text, weight="bold")


draw_lanes()
draw_resolution(draw_supervision())
draw_timeline()
diagram.save(OUT)
