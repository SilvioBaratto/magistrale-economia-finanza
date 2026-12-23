"""GDB 07, slide 21: the Risk Appetite Framework (RAF) at the fulcrum of a balance, redrawn.

The RAF stands between the objectives of profitability and growth and capital and protection from
risk; Risk Tolerance, Risk Capacity and Risk Limits derive from it.

The slide also prints a definition under each component and two arrows between the components.
The definition of Risk Tolerance is in dispute (decision D1 of the chapter card) and the arrows
carry no explained meaning, so the figure keeps only the labels and the three links from the RAF.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb07 import SchemeDiagram, TriangleGeometry, lines
from modello_schemi import CANVAS_WIDTH, EDGE_MARGIN, Block, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-07/fig02.png")

GOLD = style.PALETTE[4]
OBJECTIVES_LABEL = "Obiettivi di\nredditività e\ncrescita"
PROTECTION_LABEL = "Capitale e\nprotezione\ndai rischi"
RAF_NAME = "RAF"
RAF_EXPANSION = "(Risk Appetite\nFramework)"
COMPONENTS = ["Risk Tolerance", "Risk Capacity", "Risk Limits"]

CANVAS_HEIGHT = 3.2
CENTER_X = CANVAS_WIDTH / 2
BEAM_Y = 1.3
BEAM_HEIGHT = 0.1
FULCRUM_WIDTH = 1.9
FULCRUM_HEIGHT = 1.78
FULCRUM_TEXT_TOP = 0.7
FULCRUM_TEXT_FLOOR = 0.05
WEIGHT_MARGIN = 0.2
WEIGHT_WIDTH = 1.4
WEIGHT_HEIGHT = 1.15
SHIELD_TIP_HEIGHT = 0.4
COMPONENT_WIDTH = 1.6
COMPONENT_HEIGHT = 0.42
LINK_SPREAD = 0.7
WEIGHT_FILL_SHARE = 0.15
FULCRUM_FILL_SHARE = 0.25
COMPONENT_FILL_SHARE = 0.12
LABEL_SIZE = 9.5
RAF_SIZE = 11
EXPANSION_SIZE = 9
COMPONENT_SIZE = 10

BEAM_TOP = BEAM_Y + BEAM_HEIGHT
COMPONENT_TOP = EDGE_MARGIN + COMPONENT_HEIGHT
FULCRUM = TriangleGeometry(CENTER_X, BEAM_Y + FULCRUM_HEIGHT, FULCRUM_WIDTH / 2 / FULCRUM_HEIGHT)

diagram = SchemeDiagram(CANVAS_HEIGHT)


def draw_beam():
    """Draw the beam of the balance, which passes behind the fulcrum."""
    diagram.band(EDGE_MARGIN, BEAM_Y, CANVAS_WIDTH - 2 * EDGE_MARGIN, BEAM_HEIGHT, style.DARK)


def draw_fulcrum():
    """Draw the triangle that carries the RAF label."""
    diagram.draw_slice(
        FULCRUM, FULCRUM.apex_y, BEAM_Y, face=tint(GOLD, FULCRUM_FILL_SHARE), edge=GOLD
    )
    zone = diagram.text_zone(
        FULCRUM, FULCRUM.apex_y - FULCRUM_TEXT_TOP, BEAM_TOP + FULCRUM_TEXT_FLOOR
    )
    blocks = lines(RAF_NAME, weight="bold", size=RAF_SIZE)
    diagram.write(zone, blocks + lines(RAF_EXPANSION, size=EXPANSION_SIZE))


def draw_objectives():
    """Draw the block on the left pan, with the profitability and growth objectives."""
    box = diagram.rect(
        WEIGHT_MARGIN,
        BEAM_TOP,
        WEIGHT_WIDTH,
        WEIGHT_HEIGHT,
        face=tint(style.BLUE, WEIGHT_FILL_SHARE),
    )
    diagram.write(box, [Block(OBJECTIVES_LABEL, "bold", LABEL_SIZE)])


def draw_protection():
    """Draw the shield on the right pan, with capital and protection from risk."""
    left = CANVAS_WIDTH - WEIGHT_MARGIN - WEIGHT_WIDTH
    right = left + WEIGHT_WIDTH
    top = BEAM_TOP + WEIGHT_HEIGHT
    shoulder = BEAM_TOP + SHIELD_TIP_HEIGHT
    outline = [(left, top), (right, top), (right, shoulder), ((left + right) / 2, BEAM_TOP)]
    diagram.polygon(
        outline + [(left, shoulder)], face=tint(style.BLUE, WEIGHT_FILL_SHARE), edge=style.BLUE
    )
    text_zone = diagram.region(left, shoulder, WEIGHT_WIDTH, top - shoulder)
    diagram.write(text_zone, [Block(PROTECTION_LABEL, "bold", LABEL_SIZE)])


def draw_components():
    """Draw the three components under the balance and the links that lead to them."""
    spare = CANVAS_WIDTH - 2 * EDGE_MARGIN - len(COMPONENTS) * COMPONENT_WIDTH
    gap = spare / (len(COMPONENTS) - 1)
    elbow_y = (BEAM_Y + COMPONENT_TOP) / 2
    starts = [CENTER_X - LINK_SPREAD, CENTER_X, CENTER_X + LINK_SPREAD]
    for index, (title, start_x) in enumerate(zip(COMPONENTS, starts)):
        x = EDGE_MARGIN + index * (COMPONENT_WIDTH + gap)
        box = diagram.rect(
            x,
            EDGE_MARGIN,
            COMPONENT_WIDTH,
            COMPONENT_HEIGHT,
            face=tint(GOLD, COMPONENT_FILL_SHARE),
            edge=GOLD,
        )
        diagram.write(box, [Block(title, "bold", COMPONENT_SIZE)])
        route = [(start_x, BEAM_Y), (start_x, elbow_y), (box.cx, elbow_y), (box.cx, COMPONENT_TOP)]
        diagram.arrow(route, color=GOLD)


draw_beam()
draw_fulcrum()
draw_objectives()
draw_protection()
draw_components()
diagram.save(OUT)
