"""Net payoff at expiry of a held option, shared by the figures of PFA chapter 09 (fig01 call, fig02 put).

Both figures use the same example (strike 100, premium 1, expiry price between 97 and 102.5) and the same
axes, so a reader can compare the call with the put at a glance. The payoff is the exercise value minus the
premium, which is paid in every case.

The figure scripts import this module by name: Python puts the folder of a running script on sys.path.
"""
import sys
from pathlib import Path

import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure

# Scripts are run as plain files, so the shared style module is only importable once its folder is added
# by hand.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style  # noqa: E402

ASSET_DIR = style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-09"

# Example of the slides: a bond option with strike X = 100 and premium 1, in points.
STRIKE = 100.0
PREMIUM = 1.0

# The slides draw the price axis from about 97 to 102.5 and label 98 to 102.
PRICE_RANGE = (97.0, 102.5)
PRICE_TICKS = (98, 99, 100, 101, 102)
PAYOFF_RANGE = (-1.5, 2.3)
PAYOFF_TICKS = (-1, 0, 1, 2)

PAYOFF_LINE_WIDTH = 1.9
GUIDE_LINE_WIDTH = 0.8
STRIKE_LABEL = "$X = 100$"
STRIKE_LABEL_OFFSET = (4, -2)
Y_AXIS_LABEL = "Payoff netto a scadenza"
X_AXIS_LABEL = "$S_T$"


def call_payoff(price):
    """Net payoff of a held call: max(S_T - X, 0) - premium.

    Args:
        price: Price of the underlying at expiry, scalar or array.

    Returns:
        The payoff, with the shape of ``price``.
    """
    return np.maximum(price - STRIKE, 0.0) - PREMIUM


def put_payoff(price):
    """Net payoff of a held put: max(X - S_T, 0) - premium.

    Args:
        price: Price of the underlying at expiry, scalar or array.

    Returns:
        The payoff, with the shape of ``price``.
    """
    return np.maximum(STRIKE - price, 0.0) - PREMIUM


def draw_payoff(payoff) -> tuple[Figure, Axes]:
    """Draw the net payoff of an option against the price at expiry.

    Args:
        payoff: Function of the price at expiry that is piecewise linear with its only kink at the strike.

    Returns:
        The ``(fig, ax)`` pair, ready to be saved.
    """
    fig, ax = style.figure()
    # The kink sits at the strike, so three points draw the exact curve.
    prices = np.array([PRICE_RANGE[0], STRIKE, PRICE_RANGE[1]])
    ax.axhline(0, color=style.GREY, lw=GUIDE_LINE_WIDTH)
    ax.axvline(STRIKE, color=style.GREY, lw=GUIDE_LINE_WIDTH, ls=":")
    ax.plot(prices, payoff(prices), color=style.RED, lw=PAYOFF_LINE_WIDTH)
    ax.annotate(STRIKE_LABEL, xy=(STRIKE, PAYOFF_RANGE[1]), xytext=STRIKE_LABEL_OFFSET,
                textcoords="offset points", ha="left", va="top", color=style.DARK)
    ax.set_xlim(*PRICE_RANGE)
    ax.set_ylim(*PAYOFF_RANGE)
    ax.set_xticks(PRICE_TICKS)
    ax.set_yticks(PAYOFF_TICKS)
    ax.set_xlabel(X_AXIS_LABEL, loc="right")
    ax.set_ylabel(Y_AXIS_LABEL)
    return fig, ax
