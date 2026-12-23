"""PFA 01, slide 19: earnings per share against EBIT for Autoveloce SpA, with and without debt."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import style

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-01/fig02.png")

# Autoveloce SpA, in thousands of euro and thousands of shares: interest on 4.000 of debt at 10%, and the
# shares outstanding before and after the buy-back that the debt pays for.
INTEREST = 400.0
SHARES_UNLEVERED = 400.0
SHARES_LEVERED = 200.0

# The slide stops both lines at the same level of earnings per share.
UPA_TOP = 4.0
EBIT_MAX = 2000.0
EBIT_AXIS_MAX = 2300.0
UPA_AXIS_RANGE = (-2.3, 5.0)
EBIT_TICKS = np.arange(0.0, EBIT_MAX + 1, 400.0)
UPA_TICKS = np.arange(-2, 6)

SHADE_ALPHA = 0.35
# Drawing order: guides under the zero axis, the axis under the two lines, the points on top.
Z_GUIDE, Z_AXIS, Z_LINE, Z_POINT = 1, 2, 3, 4
GUIDE_STYLE = dict(color=style.GREY, lw=0.9, ls=(0, (2, 2)), zorder=Z_GUIDE)
AXIS_LINE_STYLE = dict(color=style.DARK, lw=0.8, zorder=Z_AXIS)
NOTE_ARROW = dict(arrowstyle="-|>", color=style.DARK, lw=0.8, shrinkA=2, shrinkB=0)
POINT_SIZE = 28
NOTE_SIZE = 10
# Offsets in points of the two line names from the ends of the lines.
DEBT_NAME_OFFSET = (-6, 3)
NO_DEBT_NAME_OFFSET = (6, 0)
# Positions of the three notes in data coordinates (EBIT in thousands of euro, UPA in euro), and the points
# the two arrows of the notes about the debt point to.
BREAK_EVEN_NOTE_DX = 40.0
BREAK_EVEN_NOTE_Y = 1.45
DISADVANTAGE_NOTE_XY = (30.0, 1.45)
DISADVANTAGE_ARROW_TIP = (330.0, 0.15)
ADVANTAGE_NOTE_XY = (1300.0, 2.4)
ADVANTAGE_ARROW_TIP = (1090.0, 3.1)


def upa_without_debt(ebit):
    """Earnings per share of the firm without debt, in euro; EBIT in thousands of euro."""
    return ebit / SHARES_UNLEVERED


def upa_with_debt(ebit):
    """Earnings per share of the firm with debt, in euro: the interest comes off the earnings first."""
    return (ebit - INTEREST) / SHARES_LEVERED


def break_even_ebit() -> float:
    """EBIT at which the two earnings per share coincide: (E - I)/S_L = E/S_U."""
    return INTEREST * SHARES_UNLEVERED / (SHARES_UNLEVERED - SHARES_LEVERED)


def note(ax, text, xy, xytext, arrow_to=None, **kwargs):
    """Write a note at ``xytext`` and, if ``arrow_to`` is given, an arrow from the note to that point."""
    arrow = NOTE_ARROW if arrow_to else None
    ax.annotate(text, xy=arrow_to or xy, xytext=xytext, arrowprops=arrow, fontsize=NOTE_SIZE, **kwargs)


ebit_even = break_even_ebit()
upa_even = upa_without_debt(ebit_even)
ebit_no_debt_end = UPA_TOP * SHARES_UNLEVERED
ebit_debt_end = INTEREST + UPA_TOP * SHARES_LEVERED

fig, ax = style.figure()
ax.set_xlim(0, EBIT_AXIS_MAX)
ax.set_ylim(*UPA_AXIS_RANGE)
ax.set_xticks(EBIT_TICKS)
ax.set_yticks(UPA_TICKS)
ax.set_xlabel("EBIT (migliaia di euro)")
ax.set_ylabel("UPA (euro)")
ax.axhline(0, **AXIS_LINE_STYLE)

ax.fill([0, 0, ebit_even], [0, upa_with_debt(0), upa_even], color=style.BLUE, alpha=SHADE_ALPHA, lw=0)
ax.fill([ebit_even, ebit_debt_end, ebit_no_debt_end], [upa_even, UPA_TOP, UPA_TOP],
        color=style.BLUE, alpha=SHADE_ALPHA, lw=0)
ax.plot([0, ebit_no_debt_end], [0, UPA_TOP], color=style.DARK, zorder=Z_LINE)
ax.plot([0, ebit_debt_end], [upa_with_debt(0), UPA_TOP], color=style.DARK, ls="--", zorder=Z_LINE)

ax.plot([0, ebit_even], [upa_even, upa_even], **GUIDE_STYLE)
ax.plot([ebit_even, ebit_even], [0, upa_even], **GUIDE_STYLE)
ax.scatter([INTEREST, ebit_even], [0, upa_even], s=POINT_SIZE, color=style.DARK, zorder=Z_POINT)

note(ax, "Debito", (ebit_debt_end, UPA_TOP), DEBT_NAME_OFFSET, textcoords="offset points", ha="right", va="bottom")
note(ax, "Assenza di debito", (ebit_no_debt_end, UPA_TOP), NO_DEBT_NAME_OFFSET, textcoords="offset points",
     ha="left", va="center")
note(ax, "Punto di\npareggio", (ebit_even, upa_even), (ebit_even + BREAK_EVEN_NOTE_DX, BREAK_EVEN_NOTE_Y),
     ha="left", va="center")
note(ax, "Svantaggio\ndel debito", None, DISADVANTAGE_NOTE_XY, arrow_to=DISADVANTAGE_ARROW_TIP,
     ha="left", va="center")
note(ax, "Vantaggio\ndel debito", None, ADVANTAGE_NOTE_XY, arrow_to=ADVANTAGE_ARROW_TIP,
     ha="left", va="center")
style.save(fig, OUT)
