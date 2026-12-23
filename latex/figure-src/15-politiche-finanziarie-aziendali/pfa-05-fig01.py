"""PFA 05, slide 10: firm value V, debt D and equity E = V - D with only short-term debt and with long-term debt.

The slide plots no data: its curves are a sine for V and shifted copies for D, so the figure draws them from the same
formulas. The constants below are read from the axis of the slide and are indicative, which is why the caption of the
chapter calls the curves illustrative.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
from matplotlib.lines import Line2D
import style

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-05/fig01.png")

# Two economic cycles, starting from the mean of V on the way up, as the slide does.
CYCLES = 2
CURVE_POINTS = 400
V_MEAN = 100.0
V_AMPLITUDE = 16.0
# Short-term debt is renewed at a fixed amount whatever the value of the firm.
SHORT_DEBT = 90.0
# Equity under long-term debt moves little around its mean: D keeps pace with V.
LONG_EQUITY_MEAN = 20.0
LONG_EQUITY_AMPLITUDE = 3.0

Y_TICKS = range(0, 121, 20)
# The axis starts below zero so that E = 0 is a visible dashed line and not a line hidden under the axis.
Y_LIMITS = (-6.0, 126.0)
HEIGHT_RATIO = 0.56
CURVE_WIDTH = 1.8
EQUITY_WIDTH = 1.6
EQUITY_DASHES = (4, 2)
TITLE_SIZE = 9.5
ANNOTATION_SIZE = 9.5
ZERO_EQUITY_LABEL_XY = (0.75, 5.0)
LEGEND_COLUMNS = 3

V_COLOR = style.BLUE
D_COLOR = style.DARK
E_COLOR = style.RED


def cycle_time() -> np.ndarray:
    """Time axis, in economic cycles, from 0 to ``CYCLES``."""
    return np.linspace(0.0, CYCLES, CURVE_POINTS)


def firm_value(time: np.ndarray) -> np.ndarray:
    """Value of the firm V, which swings around its mean with the cycle."""
    return V_MEAN + V_AMPLITUDE * np.sin(2.0 * np.pi * time)


def short_term_equity(time: np.ndarray) -> np.ndarray:
    """Equity E = V - D with constant debt: it cannot be negative, it is zero once V falls below D."""
    return np.maximum(firm_value(time) - SHORT_DEBT, 0.0)


def long_term_equity(time: np.ndarray) -> np.ndarray:
    """Equity E = V - D when D follows V: positive throughout, with small swings."""
    return LONG_EQUITY_MEAN + LONG_EQUITY_AMPLITUDE * np.sin(2.0 * np.pi * time)


def draw_curves(ax, debt: np.ndarray, equity: np.ndarray) -> None:
    """Draw V, D and E on a panel."""
    time = cycle_time()
    ax.plot(time, firm_value(time), color=V_COLOR, lw=CURVE_WIDTH)
    ax.plot(time, debt, color=D_COLOR, lw=CURVE_WIDTH)
    ax.plot(time, equity, color=E_COLOR, lw=EQUITY_WIDTH, dashes=EQUITY_DASHES)


def decorate_panel(ax, title: str) -> None:
    """Title the panel and strip the horizontal axis: the cycle has no scale on the slide."""
    ax.set_title(title, loc="left", fontsize=TITLE_SIZE)
    ax.set_ylim(*Y_LIMITS)
    ax.set_yticks(list(Y_TICKS))
    ax.set_xticks([])
    ax.set_xlabel("tempo")


def curve_handle(color: str, label: str, dashes=None) -> Line2D:
    """Legend handle for a curve, with the same colour and dashing as the curve."""
    handle = Line2D([], [], color=color, lw=CURVE_WIDTH, label=label)
    if dashes:
        handle.set_dashes(dashes)
    return handle


def add_legend(fig) -> None:
    """Add the legend shared by the two panels below them."""
    handles = [
        curve_handle(V_COLOR, "$V$ valore dell'impresa"),
        curve_handle(D_COLOR, "$D$ debito"),
        curve_handle(E_COLOR, "$E = V - D$ capitale proprio", dashes=EQUITY_DASHES),
    ]
    fig.legend(handles=handles, loc="outside lower center", ncol=LEGEND_COLUMNS)


def main() -> None:
    """Draw the figure and write the PNG and the PDF."""
    fig, (ax_short, ax_long) = style.figure(1, 2, height_ratio=HEIGHT_RATIO, sharey=True)
    time = cycle_time()
    draw_curves(ax_short, np.full_like(time, SHORT_DEBT), short_term_equity(time))
    draw_curves(ax_long, firm_value(time) - long_term_equity(time), long_term_equity(time))
    decorate_panel(ax_short, "Solo debito a breve")
    decorate_panel(ax_long, "Debito a lungo allineato")
    ax_short.text(*ZERO_EQUITY_LABEL_XY, "$E = 0$", ha="center", va="bottom", fontsize=ANNOTATION_SIZE,
                  color=E_COLOR)
    add_legend(fig)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
