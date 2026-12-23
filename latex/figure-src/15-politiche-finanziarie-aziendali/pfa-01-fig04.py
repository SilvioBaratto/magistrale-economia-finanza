"""PFA 01, slide 28: value of the levered firm against total debt, V_L = V_U + T_C D."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-01/fig04.png")

# The slide draws the line with no scale. These numbers only fix the shape, and the axes keep equal units
# so that the triangle of the slope has the true slope T_C.
UNLEVERED_VALUE = 25.0
TAX_RATE = 0.35
DEBT_MAX = 100.0
VALUE_AXIS_MAX = 68.0
LABEL_ROOM = 12.0

# Debt at which the vertical brackets stand, and the two ends of the run of the slope triangle.
BRACKET_DEBT = 45.0
TRIANGLE_RUN = (70.0, 90.0)

SYMBOL_SIZE = 11
LINE_NAME_GAP = 2.0
BRACKET_ARROW = dict(arrowstyle="<->", color=style.DARK, lw=1.0, shrinkA=0, shrinkB=0)
TRIANGLE_STYLE = dict(color=style.DARK, lw=0.9)
# Offsets in points: a side name from the arrow, line or leg it names, and the "1" label under the run.
SIDE_NAME_OFFSET = (6, 0)
RUN_LABEL_OFFSET = (0, -3)


def levered_value(debt):
    """Value of the levered firm: the unlevered value plus the tax shield T_C D (perpetual flows)."""
    return UNLEVERED_VALUE + TAX_RATE * debt


def draw_bracket(ax, debt, low, high, name):
    """Draw a vertical double arrow at ``debt`` between two values, with its name to the right."""
    ax.annotate("", xy=(debt, high), xytext=(debt, low), arrowprops=BRACKET_ARROW)
    ax.annotate(name, xy=(debt, (low + high) / 2), xytext=SIDE_NAME_OFFSET, textcoords="offset points",
                fontsize=SYMBOL_SIZE, ha="left", va="center")


def draw_slope_triangle(ax):
    """Draw the right triangle under the line whose run is 1 and whose rise is T_C."""
    start, end = TRIANGLE_RUN
    base = levered_value(start)
    top = levered_value(end)
    ax.plot([start, end, end], [base, base, top], **TRIANGLE_STYLE)
    ax.annotate("$1$", xy=((start + end) / 2, base), xytext=RUN_LABEL_OFFSET, textcoords="offset points",
                fontsize=SYMBOL_SIZE, ha="center", va="top")
    ax.annotate("$T_C$", xy=(end, (base + top) / 2), xytext=SIDE_NAME_OFFSET, textcoords="offset points",
                fontsize=SYMBOL_SIZE, ha="left", va="center")


fig, ax = style.figure()
ax.set_xlim(0, DEBT_MAX + LABEL_ROOM)
ax.set_ylim(0, VALUE_AXIS_MAX)
ax.set_aspect("equal", adjustable="box")
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("Debito totale $D$")
ax.set_ylabel("Valore dell’impresa")

ax.plot([0, DEBT_MAX], [UNLEVERED_VALUE, UNLEVERED_VALUE], color=style.BLUE)
ax.plot([0, DEBT_MAX], [levered_value(0), levered_value(DEBT_MAX)], color=style.RED)
ax.annotate("$V_U$", xy=(DEBT_MAX, UNLEVERED_VALUE), xytext=SIDE_NAME_OFFSET, textcoords="offset points",
            fontsize=SYMBOL_SIZE, ha="left", va="center")
ax.text(DEBT_MAX, levered_value(DEBT_MAX) + LINE_NAME_GAP, "$V_L=V_U+T_C D$", fontsize=SYMBOL_SIZE,
        ha="right", va="bottom")

draw_bracket(ax, BRACKET_DEBT, 0, UNLEVERED_VALUE, "$V_U$")
draw_bracket(ax, BRACKET_DEBT, UNLEVERED_VALUE, levered_value(BRACKET_DEBT), "$T_C D$")
draw_slope_triangle(ax)
style.save(fig, OUT)
