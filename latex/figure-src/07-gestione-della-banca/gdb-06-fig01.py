"""GDB 06, slide 10: the Single Rulebook and the three pillars of the European banking union.

Each element is shown with its key players and its objectives.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, HEAD_SIZE, TOP, Block, Diagram, tint, wrap

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-06/fig01.png")

ACTORS = "Attori"
GOALS = "Obiettivi"
RULEBOOK_TITLE = "Single Rulebook"
RULEBOOK_SCOPE = (
    "(Capital Requirement Regulations, Capital Requirement Directives, Bank Recovery and "
    "Resolution Directives, EBA Binding Technical Standards)"
)
RULEBOOK_ACTORS = ["Parlamento europeo", "Commissione europea", "Autorità bancaria europea (EBA)"]
RULEBOOK_GOALS = [
    "Armonizzazione delle regole prudenziali applicate nell’Unione",
    "Funzionamento più efficace del mercato unico europeo per i servizi finanziari",
]
# Title, key players and objectives of the three pillars, left to right as on the slide.
PILLARS = [
    (
        "Single Supervisory\nMechanism (SSM)",
        ["BCE (braccio di vigilanza)", "Autorità di vigilanza nazionali"],
        [
            "Armonizzare le pratiche di vigilanza",
            "Garantire parità di condizioni per le banche operanti nell’Unione",
        ],
    ),
    (
        "Single Resolution\nMechanism (SRM)",
        ["Single Resolution Board", "Single Resolution Fund"],
        [
            "Armonizzare il framework di risoluzione delle crisi",
            "Scongiurare l’utilizzo di fondi pubblici per il salvataggio delle banche",
        ],
    ),
    (
        "European Deposit\nInsurance Scheme (EDIS)",
        ["Fondi di garanzia nazionali dei depositi"],
        [
            "Uniformare il grado di protezione dei depositanti nei vari Stati dell’Unione",
            "Indebolire il legame tra rischio sovrano e rischio del sistema bancario",
        ],
    ),
]
PILLAR_COUNT = len(PILLARS)
GAP = 0.08
RULEBOOK_HEIGHT = 1.44
PILLAR_HEIGHT = 2.1
RULEBOOK_COLUMNS_HEIGHT = 0.82
RULEBOOK_FILL_SHARE = 0.3
PILLAR_FILL_SHARE = 0.1
PILLAR_TITLE_SIZE = 9
PILLAR_WRAP_CHARS = 29
SCOPE_WRAP_CHARS = 92
ACTORS_WRAP_CHARS = 36
GOALS_WRAP_CHARS = 62
HEADING_GAP = 0.06
ITEM_GAP = 0.035
TITLE_GAP = 0.03
COLUMN_SPLIT = 0.36
COLUMNS_FLOOR = 0.02

width = CANVAS_WIDTH - 2 * EDGE_MARGIN
height = RULEBOOK_HEIGHT + GAP + PILLAR_HEIGHT + 2 * EDGE_MARGIN
diagram = Diagram(height)


def items(lines, wrap_chars):
    """One block per list item, so that the items stay apart without bullet characters."""
    return [Block(wrap(line, wrap_chars), space_before=ITEM_GAP) for line in lines]


def section(heading, lines, wrap_chars):
    """A bold heading followed by its items."""
    return [Block(heading, "bold", space_before=HEADING_GAP)] + items(lines, wrap_chars)


def draw_rulebook():
    """Draw the Single Rulebook box: title and scope on top, actors and goals in two columns."""
    box = diagram.rect(
        EDGE_MARGIN,
        height - EDGE_MARGIN - RULEBOOK_HEIGHT,
        width,
        RULEBOOK_HEIGHT,
        face=tint(style.BLUE, RULEBOOK_FILL_SHARE),
    )
    scope = Block(wrap(RULEBOOK_SCOPE, SCOPE_WRAP_CHARS), space_before=TITLE_GAP)
    diagram.write(box, [Block(RULEBOOK_TITLE, "bold", HEAD_SIZE), scope], anchor=TOP)
    floor = box.bottom + COLUMNS_FLOOR
    split = EDGE_MARGIN + COLUMN_SPLIT * width
    actors = diagram.region(EDGE_MARGIN, floor, split - EDGE_MARGIN, RULEBOOK_COLUMNS_HEIGHT)
    goals = diagram.region(split, floor, box.right - split, RULEBOOK_COLUMNS_HEIGHT)
    actor_blocks = [Block(ACTORS, "bold")] + items(RULEBOOK_ACTORS, ACTORS_WRAP_CHARS)
    goal_blocks = [Block(GOALS, "bold")] + items(RULEBOOK_GOALS, GOALS_WRAP_CHARS)
    diagram.write(actors, actor_blocks, anchor=TOP)
    diagram.write(goals, goal_blocks, anchor=TOP)


def draw_pillars():
    """Draw the three pillar boxes side by side under the Single Rulebook."""
    pillar_width = (width - (PILLAR_COUNT - 1) * GAP) / PILLAR_COUNT
    for index, (title, actors, goals) in enumerate(PILLARS):
        x = EDGE_MARGIN + index * (pillar_width + GAP)
        box = diagram.rect(
            x, EDGE_MARGIN, pillar_width, PILLAR_HEIGHT, face=tint(style.BLUE, PILLAR_FILL_SHARE)
        )
        blocks = (
            [Block(title, "bold", PILLAR_TITLE_SIZE)]
            + section(ACTORS, actors, PILLAR_WRAP_CHARS)
            + section(GOALS, goals, PILLAR_WRAP_CHARS)
        )
        diagram.write(box, blocks, anchor=TOP)


draw_rulebook()
draw_pillars()
diagram.save(OUT)
