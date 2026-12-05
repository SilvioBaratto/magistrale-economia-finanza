"""Appunti FSTR 2026-12-04: value of target B, stand-alone equity plus three synergy layers.

Rebuilt from the audio, not the slide: the lecturer reads the figures of the worked example aloud.
Numbers stated aloud: tax shield on 6,000 of new debt at 37% gives 2,220 ("sinergia di debito");
the rate synergy gives 3,750 ("sinergia sul tasso"); the saving of 1,000 a year discounted at 16%
gives 6,250; B alone is worth 14,960 of equity; the total acquisition value is 27,180.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from matplotlib.ticker import FuncFormatter

OUT = str(style.REPO / "obsidian/11-Finanza-Strategica/appunti/figure/2026-12-04-fig01.png")

STAND_ALONE_EQUITY_B = 14_960
DEBT_SYNERGY = 2_220
RATE_SYNERGY = 3_750
FLOW_SYNERGY = 6_250
ACQUISITION_VALUE = 27_180
BAR_WIDTH = 0.5
EDGE_WIDTH = 0.8
LABEL_SIZE = 9
HEIGHT_RATIO = 0.62
TOTAL_LABEL_OFFSET = 500
Y_AXIS_TOP = 30_000
X_AXIS_LEFT = -0.45
X_AXIS_RIGHT = 1.9
LABEL_GAP = 0.05
ORANGE = style.PALETTE[4]

# The sum is the lecturer's stated total: a mismatch means a number was transcribed wrongly.
assert STAND_ALONE_EQUITY_B + DEBT_SYNERGY + RATE_SYNERGY + FLOW_SYNERGY == ACQUISITION_VALUE


def italian_number(value: int) -> str:
    """Format an integer with the dot as thousands separator, as the lecturer writes it."""
    return f"{value:,}".replace(",", ".")


layers = [
    ("Valore stand alone di B (equity)", STAND_ALONE_EQUITY_B, style.LIGHT),
    ("Sinergie di debito (scudo fiscale)", DEBT_SYNERGY, style.BLUE),
    ("Sinergie di tasso", RATE_SYNERGY, ORANGE),
    ("Sinergie di flusso", FLOW_SYNERGY, style.RED),
]

fig, ax = style.figure(height_ratio=HEIGHT_RATIO)

bottom = 0
for label, amount, fill in layers:
    ax.bar(0, amount, bottom=bottom, width=BAR_WIDTH, color=fill,
           edgecolor=style.DARK, linewidth=EDGE_WIDTH)
    # A label beside the bar because the debt layer is too thin to hold its text.
    ax.text(BAR_WIDTH / 2 + LABEL_GAP, bottom + amount / 2,
            f"{label}: {italian_number(amount)}", ha="left", va="center",
            fontsize=LABEL_SIZE, color=style.DARK)
    bottom += amount

ax.text(0, ACQUISITION_VALUE + TOTAL_LABEL_OFFSET,
        f"Valore di acquisizione: {italian_number(ACQUISITION_VALUE)}", ha="center",
        va="bottom", fontsize=LABEL_SIZE, color=style.DARK)

ax.set_xlim(X_AXIS_LEFT, X_AXIS_RIGHT)
ax.set_ylim(0, Y_AXIS_TOP)
ax.set_xticks([])
ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: italian_number(int(value))))
ax.set_ylabel("Euro")

style.save(fig, OUT)
