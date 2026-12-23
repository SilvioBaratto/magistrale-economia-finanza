"""Qualitative trade-off model drawn in PFA chapter 02 (fig01): firm value and cost-of-capital curves against debt D.

Only the straight line V_L = V_U + T_C D comes from a formula. The slide sketches the other curves without a
scale, so they are built here as curves whose slope changes smoothly around the optimal debt D*, and every number
is a drawing unit read from the slide (1 unit = 10 px of its 2000 px wide render), not a value of the model.
"""
import numpy as np

# Axes of the drawing, in drawing units.
AXIS_D_END = 127.5
AXIS_V_END = 72.4

# Optimal debt D*, where the firm value peaks and the cost of capital is lowest.
D_STAR = 87.3

# Value of the unlevered firm V_U, the level at which every curve of the slide starts.
V_UNLEVERED = 37.2
# Slope of the straight line V_L = V_U + T_C D.
SHIELD_SLOPE = 0.324
LINE_D_END = 121.0
FIRM_VALUE_D_END = 119.7

# Present value of the distress costs: its slope grows from nothing up to this value as D increases.
DISTRESS_SLOPE_MAX = 1.2
DISTRESS_WIDTH = 7.5

# R_WACC falls linearly, then rises past D*.
WACC_START = V_UNLEVERED
WACC_SLOPE_BEFORE = -0.185
WACC_SLOPE_AFTER = 1.0
WACC_WIDTH = 5.0
WACC_D_END = 106.5

# R_D (1 - T_C) is flat, then rises past D*.
DEBT_COST_START = 15.7
DEBT_COST_SLOPE_BEFORE = 0.0
DEBT_COST_SLOPE_AFTER = 1.2
# Not exactly zero: a flat curve would need the kink infinitely far from D*.
DEBT_COST_SLOPE_AT_STAR = 0.1
DEBT_COST_WIDTH = 4.0
DEBT_COST_D_END = 105.0

CURVE_POINTS = 300


def d_grid(d_end: float) -> np.ndarray:
    """Debt values from 0 to ``d_end`` at which a curve is sampled."""
    return np.linspace(0.0, d_end, CURVE_POINTS)


def kinked_curve(d, start: float, slope_before: float, slope_after: float, slope_at_star: float,
                 width: float):
    """Curve whose slope moves smoothly from ``slope_before`` to ``slope_after`` and equals ``slope_at_star`` at D*.

    The slope is a logistic step, so the curve is the integral of the step starting from ``start`` at D = 0. The
    step is centred where the slope at D* comes out as asked: with ``slope_at_star`` = 0 the curve has its extremum
    exactly at D*, which is the point of the figure.

    Args:
        d: Debt values, scalar or array.
        start: Ordinate of the curve at D = 0.
        slope_before: Slope far to the left of D*.
        slope_after: Slope far to the right of D*.
        slope_at_star: Slope at D*, strictly between the other two.
        width: Width of the transition, in debt units; the larger, the rounder the bend.

    Returns:
        The ordinate of the curve at ``d``, with the shape of ``d``.
    """
    share = (slope_at_star - slope_before) / (slope_after - slope_before)
    kink = D_STAR - width * np.log(share / (1.0 - share))

    def softplus(position):
        return width * np.logaddexp(0.0, (position - kink) / width)

    return start + slope_before * d + (slope_after - slope_before) * (softplus(d) - softplus(0.0))


def tax_shield_line(d):
    """Value of the levered firm with the tax shield only: V_L = V_U + T_C D, as drawn on the slide."""
    return V_UNLEVERED + SHIELD_SLOPE * d


def firm_value(d):
    """Value of the levered firm net of the present value of the distress costs, with its maximum at D*."""
    return kinked_curve(d, V_UNLEVERED, SHIELD_SLOPE, SHIELD_SLOPE - DISTRESS_SLOPE_MAX, 0.0, DISTRESS_WIDTH)


def distress_costs(d):
    """Present value of the distress costs: the distance between the straight line and the firm value."""
    return tax_shield_line(d) - firm_value(d)


def wacc(d):
    """Weighted average cost of capital R_WACC, with its minimum at D*."""
    return kinked_curve(d, WACC_START, WACC_SLOPE_BEFORE, WACC_SLOPE_AFTER, 0.0, WACC_WIDTH)


def after_tax_debt_cost(d):
    """After-tax cost of debt R_D (1 - T_C): flat up to D*, then rising."""
    return kinked_curve(d, DEBT_COST_START, DEBT_COST_SLOPE_BEFORE, DEBT_COST_SLOPE_AFTER,
                        DEBT_COST_SLOPE_AT_STAR, DEBT_COST_WIDTH)
