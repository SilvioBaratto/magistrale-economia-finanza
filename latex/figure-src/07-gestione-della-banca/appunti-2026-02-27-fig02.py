"""Appunti Gestione della Banca 2026-02-27: issues reported for legacy core banking systems.

Rebuilt from the audio, not the slide. The lecturer reads three percentages off a list of
"impact and issues": 51% report difficulty connecting with third-party APIs, 51% slow data
processing, 43% scalability problems. She does not say what the percentages are a share of,
so the axis only says "%" and nothing else is drawn. The list also has a compliance and
innovation item with no number; it is left out because no value was given.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/appunti/figure/2026-02-27-fig02.png")

ISSUES = [
    "Difficoltà di connessione con\nle API di terze parti",
    "Lentezza nel data processing",
    "Problemi di scalabilità",
]
SHARE_PERCENT = [51, 51, 43]
BAR_HEIGHT = 0.55
X_AXIS_TOP_PERCENT = 60
LABEL_OFFSET_PERCENT = 0.8
HEIGHT_RATIO = 0.45

fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
bars = ax.barh(range(len(ISSUES)), SHARE_PERCENT, BAR_HEIGHT, color=style.BLUE)

for bar in bars:
    ax.text(bar.get_width() + LABEL_OFFSET_PERCENT, bar.get_y() + bar.get_height() / 2,
            f"{bar.get_width():.0f}%", ha="left", va="center", color=style.DARK)

ax.set_yticks(range(len(ISSUES)))
ax.set_yticklabels(ISSUES)
# Listed top to bottom in the order the lecturer reads them.
ax.invert_yaxis()
ax.set_xlabel("%")
ax.set_xlim(0, X_AXIS_TOP_PERCENT)

style.save(fig, OUT)
