"""Appunti GDB 2026-02-20: average cost of funding by instrument (slide 18).

Rebuilt from the audio, not from the slide. The lecturer reads four values off the chart:
current accounts 0.7%, certificates of deposit 3.2%, senior bonds 4.1%, subordinate bonds
6.5%. Nothing else (period, axis range, bar order beyond the one read out) is described, so
nothing else is drawn.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/appunti/figure/2026-02-20-fig01.png")

# Instrument and average cost in percent, in the order the lecturer reads them.
COSTS = [
    ("Conti correnti", 0.7),
    ("Certificati\ndi deposito", 3.2),
    ("Obbligazioni\nsenior", 4.1),
    ("Obbligazioni\nsubordinate", 6.5),
]
LABEL_GAP = 0.12
Y_HEADROOM = 1.15
BAR_WIDTH = 0.6
HEIGHT_RATIO = 0.6


def percent_label(value):
    """Format a percentage with the Italian decimal comma, for plain-text labels."""
    return f"{value:.1f}".replace(".", ",") + "%"


names = [name for name, _ in COSTS]
values = [value for _, value in COSTS]

fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
bars = ax.bar(names, values, color=style.BLUE, width=BAR_WIDTH)
for bar, value in zip(bars, values):
    ax.text(bar.get_x() + bar.get_width() / 2, value + LABEL_GAP, percent_label(value),
            ha="center", va="bottom", color=style.DARK)
ax.set_ylim(0, max(values) * Y_HEADROOM)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.set_title("Costo medio della raccolta per strumento")
style.save(fig, OUT)
print(OUT)
