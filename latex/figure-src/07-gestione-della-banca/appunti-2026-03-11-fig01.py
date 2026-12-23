"""Appunti GDB 2026-03-11: total capital ratio of Cherry Bank against the SREP minimum.

Rebuilt from the audio, not from the slide. The guest says the Bank of Italy, through the SREP
process, asked Cherry Bank for a minimum total capital ratio of 14.3 and that the bank stands at
16.85%. Nothing else is described (period, other ratios, the gap between the two), so nothing
else is drawn.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/appunti/figure/2026-03-11-fig01.png")

# Label, value in percent and colour, in the order the guest gives them: the bank's own ratio
# first, the SREP minimum second.
RATIOS = [
    ("Total capital ratio\ndi Cherry Bank", 16.85, style.BLUE),
    ("Minimo richiesto\ndallo SREP", 14.3, style.GREY),
]
BAR_WIDTH = 0.5
LABEL_PADDING = 3
Y_AXIS_BOTTOM = 0
Y_HEADROOM = 1.15
HEIGHT_RATIO = 0.6


def percent_label(value):
    """Format a percentage with the Italian decimal comma, for plain-text labels."""
    return f"{value:g}".replace(".", ",") + "%"


names = [name for name, _, _ in RATIOS]
values = [value for _, value, _ in RATIOS]
colors = [color for _, _, color in RATIOS]

fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
bars = ax.bar(names, values, color=colors, width=BAR_WIDTH)
ax.bar_label(bars, labels=[percent_label(value) for value in values],
             padding=LABEL_PADDING, color=style.DARK)
ax.set_ylim(Y_AXIS_BOTTOM, max(values) * Y_HEADROOM)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.set_title("Total capital ratio e minimo indicato dallo SREP")
style.save(fig, OUT)
print(OUT)
