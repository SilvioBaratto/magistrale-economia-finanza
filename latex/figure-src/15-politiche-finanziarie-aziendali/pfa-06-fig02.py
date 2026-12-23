"""PFA 06, slide 21: aree del private equity (venture capital e buy-out), stadi e confronto con gli hedge fund."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from matplotlib.patches import Rectangle
from modello_schemi_fondi import TEXT_SIZE, NOTE_SIZE, WHITE, add_arrow, add_box, add_line, new_canvas, tint

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-06/fig02.png")

CANVAS_HEIGHT = 70.0

# Boxes as (left, bottom, width, height). The root sits above the two areas, which hang from one bar.
ROOT_BOX = (33.0, 61.5, 34.0, 7.5)
VENTURE_BOX = (2.0, 45.5, 26.0, 11.0)
BUYOUT_BOX = (61.0, 45.5, 24.0, 11.0)
AREAS_BAR_Y = 58.5

# Venture capital has three stages (the slide colours them orange, yellow and green); the three orange boxes seed,
# start-up and early-stage investment all belong to the early stage, so they are its note and not stages of their own.
# Each stage is (name, note, height); the early stage is taller to hold its two-line note.
STAGES = (
    ("Early stage", "seed, start-up e\nearly-stage investment", 12.0),
    ("Expansion stage", None, 6.0),
    ("Late stage", None, 6.0),
)
STAGE_LEFT = 8.0
STAGE_WIDTH = 29.0
STAGE_TOP_Y = 44.0
STAGE_GAP = 2.0
SPINE_X = 5.0
# The slide names mezzanine investment next to the stages without placing it in the sequence: a box in the same
# column, apart from the spine.
MEZZANINE_CENTER_Y = 7.0
MEZZANINE_HEIGHT = 6.0

# The slide also contrasts hedge funds and private equity funds by what they invest in.
PANEL_BOX = (41.0, 6.0, 59.0, 25.0)
INVESTOR_WIDTH = 21.0
INVESTOR_HEIGHT = 7.0
INVESTOR_LEFTS = (43.5, 76.5)
INVESTOR_BOTTOM = 20.0
TARGET_BOTTOM = 8.0
VERSUS_POSITION = (70.5, 23.5)
ARROW_LABEL_SHIFT = 1.2
INVESTORS = (("Hedge fund", "titoli quotati"), ("Fondo di PE", "imprese private"))

BLUE_SHARE = 0.22
STAGE_SHARE = 0.22
PANEL_SHARE = 0.18
TITLE_WEIGHT = "bold"


def box_center_x(box):
    """Abscissa of the centre of a box given as (left, bottom, width, height)."""
    left, _, width, _ = box
    return left + width / 2


def box_bottom(box):
    """Ordinate of the bottom edge of a box given as (left, bottom, width, height)."""
    _, bottom, _, _ = box
    return bottom


def box_top(box):
    """Ordinate of the top edge of a box given as (left, bottom, width, height)."""
    _, bottom, _, height = box
    return bottom + height


def draw_areas(ax):
    """Draw the root, the two areas of private equity and the bar that joins them."""
    root_x = box_center_x(ROOT_BOX)
    area_tops = box_top(VENTURE_BOX)
    add_box(ax, *ROOT_BOX, "Private equity", fill=style.BLUE, edge=style.BLUE, color=WHITE, weight=TITLE_WEIGHT)
    add_line(ax, [(root_x, box_bottom(ROOT_BOX)), (root_x, AREAS_BAR_Y)])
    add_line(ax, [(box_center_x(VENTURE_BOX), AREAS_BAR_Y), (box_center_x(BUYOUT_BOX), AREAS_BAR_Y)])
    for box in (VENTURE_BOX, BUYOUT_BOX):
        add_line(ax, [(box_center_x(box), AREAS_BAR_Y), (box_center_x(box), area_tops)])
    area_style = dict(fill=tint(style.BLUE, BLUE_SHARE), edge=style.BLUE, weight=TITLE_WEIGHT)
    add_box(ax, *VENTURE_BOX, "Venture capital", note="quota di minoranza", **area_style)
    add_box(ax, *BUYOUT_BOX, "Buy-out", note="quota di maggioranza", **area_style)


def draw_stages(ax):
    """Draw the three stages of venture capital under their area, and the mezzanine box apart."""
    top = STAGE_TOP_Y
    last_center_y = top
    for name, note, height in STAGES:
        last_center_y = top - height / 2
        add_line(ax, [(SPINE_X, last_center_y), (STAGE_LEFT, last_center_y)])
        add_box(ax, STAGE_LEFT, top - height, STAGE_WIDTH, height, name, note=note,
                fill=tint(style.BLUE, STAGE_SHARE), edge=style.BLUE)
        top -= height + STAGE_GAP
    add_line(ax, [(SPINE_X, box_bottom(VENTURE_BOX)), (SPINE_X, last_center_y)])
    add_box(ax, STAGE_LEFT, MEZZANINE_CENTER_Y - MEZZANINE_HEIGHT / 2, STAGE_WIDTH, MEZZANINE_HEIGHT,
            "Mezzanine investment", edge=style.BLUE)


def draw_investor(ax, left, name, target):
    """Draw an investor box with an arrow down to what it invests in."""
    center_x = left + INVESTOR_WIDTH / 2
    add_box(ax, left, INVESTOR_BOTTOM, INVESTOR_WIDTH, INVESTOR_HEIGHT, name, weight=TITLE_WEIGHT)
    target_top = TARGET_BOTTOM + INVESTOR_HEIGHT
    add_arrow(ax, [(center_x, INVESTOR_BOTTOM), (center_x, target_top)])
    ax.text(center_x + ARROW_LABEL_SHIFT, (INVESTOR_BOTTOM + target_top) / 2, "investe in", ha="left", va="center",
            fontsize=NOTE_SIZE, fontstyle="italic", color=style.DARK)
    add_box(ax, left, TARGET_BOTTOM, INVESTOR_WIDTH, INVESTOR_HEIGHT, target)


def draw_hedge_panel(ax):
    """Draw the panel that contrasts hedge funds with private equity funds."""
    left, bottom, width, height = PANEL_BOX
    ax.add_patch(Rectangle((left, bottom), width, height, fc=tint(style.GREY, PANEL_SHARE), ec="none", zorder=0))
    for investor_left, (name, target) in zip(INVESTOR_LEFTS, INVESTORS):
        draw_investor(ax, investor_left, name, target)
    ax.text(*VERSUS_POSITION, "contro", ha="center", va="center", fontsize=TEXT_SIZE, fontstyle="italic",
            color=style.DARK)


def main():
    """Draw the figure and write its PNG and PDF."""
    fig, ax = new_canvas(CANVAS_HEIGHT)
    draw_areas(ax)
    draw_stages(ax)
    draw_hedge_panel(ax)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
