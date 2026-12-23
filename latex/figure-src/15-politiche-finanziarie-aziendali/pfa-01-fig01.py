"""PFA 01, slide 12: the circuit of corporate finance, from the capital market to the assets and back."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from matplotlib.patches import Ellipse, FancyArrowPatch, Rectangle

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-01/fig01.png")

# Canvas in drawing units; the axes keep equal units so that the ellipse is a true ellipse.
CANVAS_WIDTH = 100.0
CANVAS_HEIGHT = 70.0
CANVAS_BOTTOM = 3.0

# Same colour code as the slide: investment flows in the warm colour, the remuneration that comes back in blue.
INVESTMENT_COLOR = style.PALETTE[4]
REMUNERATION_COLOR = style.BLUE

# Boxes as (left, bottom, width, height).
ASSETS_BOX = (2.0, 18.0, 24.0, 31.0)
LIABILITIES_BOX = (36.0, 18.0, 24.0, 31.0)
ALTERNATIVES_BOX = (74.0, 52.0, 20.0, 9.0)
MARKET_CENTER = (84.0, 34.0)
MARKET_SIZE = (26.0, 16.0)

TEXT_SIZE = 10
TITLE_STYLE = dict(fontweight="bold")
NOTE_STYLE = dict(fontstyle="italic")
NO_STYLE = {}
BOX_EDGE_WIDTH = 1.1
FLOW_WIDTH = 1.8
FLOW_HEAD_SCALE = 12
BIG_ARROW_STYLE = "simple,head_width=1.0,head_length=1.0,tail_width=0.5"
BIG_ARROW_SCALE = 10
BIG_ARROW_ALPHA = 0.55
TEXT_LINE_SPACING = 1.15
LABEL_STYLE = dict(fontsize=11, fontweight="bold", ha="center", va="center")

# Text inside the boxes, as (x, y, text, style): the title of each box, its contents, and the
# expectations (assets) or contingent claims (liabilities) that the slide writes under it.
BOX_TEXTS = (
    (14.0, 44.5, "Attivo\n(impieghi)", TITLE_STYLE),
    (14.0, 33.0, "capitale\ninvestito netto\nal lavoro", NO_STYLE),
    (14.0, 22.0, "attese", NOTE_STYLE),
    (48.0, 44.5, "Passivo\n(fonti)", TITLE_STYLE),
    (48.0, 38.0, "debiti\nfinanziari", NO_STYLE),
    (48.0, 29.0, "capitale\nproprio", NO_STYLE),
    (48.0, 22.2, "diritti\ncontingenti", NOTE_STYLE),
    (*MARKET_CENTER, "Mercato\ndei capitali", NO_STYLE),
    (84.0, 56.5, "Impieghi\nalternativi", NO_STYLE),
)

# Straight arrows as (start, end): the funds go from the liabilities to the assets, from the market to
# the two sources and to the alternative uses. The starts on the ellipse lie on its outline.
FLOWS = (
    ((36.0, 33.5), (26.4, 33.5)),
    ((74.6, 39.5), (60.4, 38.0)),
    ((74.6, 28.5), (60.4, 29.0)),
    ((84.0, 42.2), (84.0, 51.8)),
)

# Curved arrows as (start, end, curvature, colour). A positive curvature bulges to the left of the
# direction of travel: the investment arc rises above the boxes, the remuneration arc dips below them.
INVESTMENT_ARC = ((84.0, 61.5), (14.0, 49.5), 0.3, INVESTMENT_COLOR)
REMUNERATION_ARC = ((14.0, 17.5), (84.0, 25.5), 0.35, REMUNERATION_COLOR)
# The names sit inside the concavity of their arcs, clear of the thick arrows.
ARC_NAMES = (
    (49.0, 59.0, "investimento", INVESTMENT_COLOR),
    (49.0, 14.8, "remunerazione", REMUNERATION_COLOR),
)


def add_box(ax, box):
    """Draw an empty rectangle given as (left, bottom, width, height)."""
    left, bottom, width, height = box
    ax.add_patch(Rectangle((left, bottom), width, height, fill=False, ec=style.DARK, lw=BOX_EDGE_WIDTH))


def add_text(ax, x, y, text, text_style):
    """Write centred text at a point of the canvas."""
    kwargs = dict(color=style.DARK, ha="center", va="center", fontsize=TEXT_SIZE, linespacing=TEXT_LINE_SPACING)
    ax.text(x, y, text, **{**kwargs, **text_style})


def add_arrow(ax, start, end):
    """Draw a straight arrow with a head at ``end``."""
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=FLOW_HEAD_SCALE,
                                 color=INVESTMENT_COLOR, lw=FLOW_WIDTH, shrinkA=0, shrinkB=0))


def add_big_arrow(ax, start, end, curvature, color):
    """Draw a thick curved arrow from ``start`` to ``end``."""
    ax.add_patch(FancyArrowPatch(start, end, connectionstyle=f"arc3,rad={curvature}", arrowstyle=BIG_ARROW_STYLE,
                                 mutation_scale=BIG_ARROW_SCALE, facecolor=color, edgecolor=color,
                                 alpha=BIG_ARROW_ALPHA, shrinkA=0, shrinkB=0))


fig, ax = style.figure(height_ratio=(CANVAS_HEIGHT - CANVAS_BOTTOM) / CANVAS_WIDTH)
ax.set_xlim(0, CANVAS_WIDTH)
ax.set_ylim(CANVAS_BOTTOM, CANVAS_HEIGHT)
ax.set_aspect("equal")
ax.axis("off")

for box in (ASSETS_BOX, LIABILITIES_BOX, ALTERNATIVES_BOX):
    add_box(ax, box)
ax.add_patch(Ellipse(MARKET_CENTER, *MARKET_SIZE, fill=False, ec=style.DARK, lw=BOX_EDGE_WIDTH))
for x, y, text, text_style in BOX_TEXTS:
    add_text(ax, x, y, text, text_style)
for start, end in FLOWS:
    add_arrow(ax, start, end)
for start, end, curvature, color in (INVESTMENT_ARC, REMUNERATION_ARC):
    add_big_arrow(ax, start, end, curvature, color)
for x, y, text, color in ARC_NAMES:
    ax.text(x, y, text, color=color, **LABEL_STYLE)
style.save(fig, OUT)
