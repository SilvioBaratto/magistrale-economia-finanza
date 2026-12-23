"""Appunti GDB 2026-03-23: the three levels of defence of the internal control system.

Rebuilt from the audio, not from the slide. The lecturer calls it "la piramide dei controlli" and
names the levels in order: first level, line controls run by the operating functions (branches,
departments); second level, risk management and compliance, with the AML function inside
compliance; third level, internal audit, "il più alto in assoluto" that "vigila sopra tutti".
Nothing else is described, so nothing else is drawn: no sizes, no arrows, no further functions.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from matplotlib.patches import Rectangle

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/appunti/figure/2026-03-23-fig01.png")

# Bottom to top, as the lecturer climbs the pyramid: label, tier fill colour, label colour.
TIERS = [
    ("Primo livello\nControlli operativi (line control)\nFunzioni operative: filiali, dipartimenti",
     "#B9CDD5", style.DARK),
    ("Secondo livello\nRisk management, compliance e AML", "#8FB0BE", style.DARK),
    ("Terzo livello\nInternal audit", style.BLUE, "white"),
]
# Widths shrink towards the top so the stack reads as a pyramid.
TIER_WIDTHS = [9.0, 6.4, 3.8]
TIER_HEIGHT = 1.0
TIER_GAP = 0.08
HALF = 0.5
CENTER_X = 5.0
CANVAS_LEFT = 0.0
CANVAS_RIGHT = 10.0
CANVAS_BOTTOM = 0.0
CANVAS_TOP = 3.3
EDGE_WIDTH = 0.8
HEIGHT_RATIO = 0.42
TITLE = "I tre livelli di difesa del sistema dei controlli interni"

fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
for index, ((label, fill, text_color), width) in enumerate(zip(TIERS, TIER_WIDTHS)):
    bottom = CANVAS_BOTTOM + index * (TIER_HEIGHT + TIER_GAP)
    ax.add_patch(Rectangle((CENTER_X - width * HALF, bottom), width, TIER_HEIGHT, facecolor=fill,
                           edgecolor=style.DARK, linewidth=EDGE_WIDTH))
    ax.text(CENTER_X, bottom + TIER_HEIGHT * HALF, label, ha="center", va="center",
            color=text_color)

ax.set_xlim(CANVAS_LEFT, CANVAS_RIGHT)
ax.set_ylim(CANVAS_BOTTOM, CANVAS_TOP)
ax.axis("off")
ax.set_title(TITLE)
style.save(fig, OUT)
print(OUT)
