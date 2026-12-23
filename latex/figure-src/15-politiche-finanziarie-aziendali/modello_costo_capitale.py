"""Cost-of-capital model and plot furniture shared by the figures of PFA chapter 01 (fig03 and fig05).

The cost of equity, the cost of debt and the weighted average cost of capital (WACC) are drawn against the
debt-to-equity ratio D/E. Without taxes the WACC stays at the cost of capital of the unlevered firm; with a
corporate tax rate the debt is cheaper after tax and the WACC falls as D/E grows. Both cases come from the same
two functions, so the two figures cannot drift apart.

The figure scripts import this module by name: Python puts the folder of a running script on sys.path.
"""
import sys
from pathlib import Path

import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.ticker import FixedFormatter, PercentFormatter

# Scripts are run as plain files, so the shared style module is only importable once its folder is added
# by hand.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style  # noqa: E402

ASSET_DIR = style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-01"

# Autoveloce SpA, in percent: cost of capital of the unlevered firm (R_0) and cost of debt (R_D).
COST_UNLEVERED = 15.0
COST_DEBT = 10.0
# Illustrative rate of the figure with taxes: the rate of the D&E example of the chapter.
TAX_RATE = 0.35

# Room kept to the right of the last D/E for the names of the curves.
DE_MAX = 2.0
LABEL_ROOM = 0.6
COST_AXIS_MAX = 27.0
DE_TICKS = (0.0, 0.5, 1.0, 1.5, 2.0)
COST_TICK_STEP = 5.0

# A symbol keeps its colour from one figure to the other.
COLOR_EQUITY = style.RED
COLOR_UNLEVERED = style.BLUE
COLOR_WACC = style.DARK
COLOR_DEBT = style.GREY

POINT_SIZE = 28
POINT_Z_ORDER = 5
CURVE_POINTS = 200
END_LABEL_OFFSET = (5, 0)
SYMBOL_SIZE = 11
DOUBLE_ARROW = dict(arrowstyle="<->", color=style.DARK, lw=1.0, shrinkA=0, shrinkB=0)


def cost_of_equity(de, tax_rate=0.0):
    """Cost of equity R_E in percent: R_0 + (R_0 - R_D)(1 - T_C) D/E.

    Args:
        de: Debt-to-equity ratio, scalar or array.
        tax_rate: Corporate tax rate T_C; 0 for the case without taxes.

    Returns:
        The cost of equity, with the shape of ``de``.
    """
    return COST_UNLEVERED + (COST_UNLEVERED - COST_DEBT) * (1 - tax_rate) * de


def wacc(de, tax_rate=0.0):
    """Weighted average cost of capital in percent: E/V R_E + D/V R_D (1 - T_C).

    With D/E = d the weights are 1/(1+d) for equity and d/(1+d) for debt.

    Args:
        de: Debt-to-equity ratio, scalar or array.
        tax_rate: Corporate tax rate T_C; 0 for the case without taxes.

    Returns:
        The WACC, with the shape of ``de``.
    """
    equity_cost = cost_of_equity(de, tax_rate)
    after_tax_debt_cost = COST_DEBT * (1 - tax_rate)
    return (equity_cost + de * after_tax_debt_cost) / (1 + de)


def de_grid() -> np.ndarray:
    """D/E values at which the curves are sampled."""
    return np.linspace(0.0, DE_MAX, CURVE_POINTS)


def flat_cost(de: np.ndarray, cost: float) -> np.ndarray:
    """A cost that does not depend on D/E, as an array shaped like ``de`` so that it can be plotted."""
    return np.full_like(de, cost)


def new_cost_plane() -> tuple[Figure, Axes]:
    """Create the axes of a cost-of-capital plot: D/E on x, cost of capital in percent on y.

    Returns:
        The ``(fig, ax)`` pair, with the labels, the ticks and the room for the names of the curves set.
    """
    fig, ax = style.figure()
    ax.set_xlim(0, DE_MAX + LABEL_ROOM)
    ax.set_ylim(0, COST_AXIS_MAX)
    ax.set_xticks(DE_TICKS)
    # Matplotlib would print "0.5"; the text uses the decimal comma.
    ax.xaxis.set_major_formatter(FixedFormatter([f"{tick:g}".replace(".", ",") for tick in DE_TICKS]))
    ax.set_yticks(np.arange(0, COST_AXIS_MAX, COST_TICK_STEP))
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=100, decimals=0))
    ax.set_xlabel("Rapporto debito/capitale proprio $D/E$")
    ax.set_ylabel("Costo del capitale (%)")
    return fig, ax


def draw_curve(ax: Axes, x, y, color: str, name: str) -> None:
    """Draw a curve and write its name just past its right end.

    Args:
        ax: Axes of the cost-of-capital plane.
        x: Abscissae of the curve.
        y: Ordinates of the curve.
        color: Colour of the curve.
        name: Mathtext name, for example ``$R_E$``.
    """
    ax.plot(x, y, color=color)
    # The name stays dark whatever the curve colour: the grey of R_D is too pale for text.
    ax.annotate(name, xy=(x[-1], y[-1]), xytext=END_LABEL_OFFSET, textcoords="offset points",
                color=style.DARK, fontsize=SYMBOL_SIZE, ha="left", va="center")


def mark_unlevered_point(ax: Axes) -> None:
    """Mark the point D/E = 0, where the cost of equity and the WACC both equal R_0."""
    ax.scatter([0], [COST_UNLEVERED], s=POINT_SIZE, color=style.DARK, zorder=POINT_Z_ORDER, clip_on=False)


def draw_double_arrow(ax: Axes, de: float, low: float, high: float, name: str) -> None:
    """Draw a vertical double arrow between two costs at a given D/E, with its name to the right.

    Args:
        ax: Axes of the cost-of-capital plane.
        de: D/E at which the arrow stands.
        low: Cost, in percent, at the lower end.
        high: Cost, in percent, at the upper end.
        name: Mathtext name of the difference the arrow measures.
    """
    ax.annotate("", xy=(de, high), xytext=(de, low), arrowprops=DOUBLE_ARROW)
    ax.annotate(name, xy=(de, (low + high) / 2), xytext=(END_LABEL_OFFSET[0], 0),
                textcoords="offset points", ha="left", va="center")
