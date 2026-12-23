"""Appunti GDB 2026-02-20: liabilities of a typical commercial bank (slide 19).

Rebuilt from the audio, not from the slide. The lecturer reads four shares: sight deposits
55%, bonds 20%, interbank funding 15%, own capital 10%. The chart type on the slide is not
described, so the shares are drawn as plain horizontal bars, without any extra item.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/appunti/figure/2026-02-20-fig02.png")

# Item and share of total liabilities in percent, in the order the lecturer reads them.
SHARES = [
    ("Depositi a vista", 55),
    ("Obbligazioni", 20),
    ("Raccolta interbancaria", 15),
    ("Capitale proprio", 10),
]
TOTAL_PERCENT = 100
LABEL_GAP = 1.0
X_HEADROOM = 1.12
BAR_HEIGHT = 0.6
HEIGHT_RATIO = 0.5

assert sum(share for _, share in SHARES) == TOTAL_PERCENT

names = [name for name, _ in SHARES]
values = [share for _, share in SHARES]

fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
bars = ax.barh(names, values, color=style.BLUE, height=BAR_HEIGHT)
ax.invert_yaxis()
for bar, value in zip(bars, values):
    ax.text(value + LABEL_GAP, bar.get_y() + bar.get_height() / 2, f"{value}%",
            ha="left", va="center", color=style.DARK)
ax.set_xlim(0, max(values) * X_HEADROOM)
ax.set_xticks([])
ax.spines["bottom"].set_visible(False)
ax.set_title("Composizione del passivo di una banca commerciale tipica")
style.save(fig, OUT)
print(OUT)
