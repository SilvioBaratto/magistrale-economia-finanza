"""PFA 02, slide 16: firm value and cost of capital against debt, with the optimal debt D* (trade-off theory)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
import modello_trade_off as model

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-02/fig01.png")

# Room around the drawing for the labels of the slide, which sit outside the axes.
X_LIMITS = (-3.0, 158.0)
Y_LIMITS = (-8.0, 88.0)
HEIGHT_RATIO = 0.6

# Colour code: the blue curves are the ones that have their optimum at D*.
LINE_COLOR = style.DARK
OPTIMUM_COLOR = style.BLUE
BASELINE_COLOR = style.GREY
DEBT_COST_COLOR = style.DARK
GUIDE_STYLE = dict(color=style.DARK, linestyle="--", linewidth=0.8)
CURVE_WIDTH = 1.8
THIN_WIDTH = 1.2
LINE_Z_ORDER = 3

SYMBOL_SIZE = 10.5
LABEL_SIZE = 9.5
ARROW_STYLE = dict(arrowstyle="<|-|>", color=style.DARK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=8)
POINTER_STYLE = dict(arrowstyle="-|>", color=style.DARK, lw=0.8, shrinkA=2, shrinkB=0, mutation_scale=8)

BASELINE_D_END = 117.5

# Debt at which the two vertical double arrows of the slide stand.
SHIELD_ARROW_D = 97.8
DISTRESS_ARROW_D = 108.5
# Where a label pointer lands on its arrow, as a share of the arrow length from the lower end.
SHIELD_POINTER_SHARE = 0.8
DISTRESS_POINTER_SHARE = 0.6

# Positions of the labels, in drawing units.
MAX_VALUE_LABEL_OFFSET = (3.0, 2.0)
SHIELD_LABEL = (60.0, 73.0)
DISTRESS_LABEL = (123.5, 52.0)
LINE_LABEL_OFFSET = (4.0, 3.0)
END_LABEL_GAP = 1.5
# The two cost curves end 5 units apart: the names are pushed apart so that they do not touch.
END_LABEL_SHIFT = 1.2
AXIS_NAME_GAP = 2.0


def draw_axes(ax) -> None:
    """Draw the two axes as plain lines through the origin, with no ticks, and name them."""
    ax.set_xlim(*X_LIMITS)
    ax.set_ylim(*Y_LIMITS)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines["left"].set_position(("data", 0.0))
    ax.spines["bottom"].set_position(("data", 0.0))
    ax.spines["left"].set_bounds(0.0, model.AXIS_V_END)
    ax.spines["bottom"].set_bounds(0.0, model.AXIS_D_END)
    ax.text(0.0, model.AXIS_V_END + AXIS_NAME_GAP, "$V$", ha="center", va="bottom", fontsize=SYMBOL_SIZE)
    ax.text(model.AXIS_D_END + AXIS_NAME_GAP, 0.0, "$D$", ha="left", va="center", fontsize=SYMBOL_SIZE)
    ax.text(model.D_STAR, -AXIS_NAME_GAP, "$D^*$", ha="center", va="top", fontsize=SYMBOL_SIZE)


def draw_value_curves(ax) -> None:
    """Draw the baseline V_U, the straight line V_L and the firm value net of the distress costs."""
    ax.plot([0.0, BASELINE_D_END], [model.V_UNLEVERED] * 2, color=BASELINE_COLOR, lw=THIN_WIDTH)
    value_d = model.d_grid(model.FIRM_VALUE_D_END)
    ax.plot(value_d, model.firm_value(value_d), color=OPTIMUM_COLOR, lw=CURVE_WIDTH)
    # The line goes on top: where the curve still follows it the straight line has to stay visible.
    line_d = model.d_grid(model.LINE_D_END)
    ax.plot(line_d, model.tax_shield_line(line_d), color=LINE_COLOR, lw=THIN_WIDTH, zorder=LINE_Z_ORDER)


def draw_cost_curves(ax) -> None:
    """Draw R_WACC and R_D (1 - T_C), with the names at the end of the curves."""
    curves = (
        (model.wacc, model.WACC_D_END, OPTIMUM_COLOR, CURVE_WIDTH, "$R_{WACC}$", END_LABEL_SHIFT),
        (model.after_tax_debt_cost, model.DEBT_COST_D_END, DEBT_COST_COLOR, THIN_WIDTH, "$R_D(1 - T_C)$",
         -END_LABEL_SHIFT),
    )
    for curve, d_end, color, width, name, shift in curves:
        d = model.d_grid(d_end)
        ax.plot(d, curve(d), color=color, lw=width)
        ax.text(d_end + END_LABEL_GAP, float(curve(d_end)) + shift, name, ha="left", va="center",
                fontsize=SYMBOL_SIZE)


def draw_optimum_guides(ax) -> None:
    """Draw the dashed guides from the peak of the firm value to the V axis and down to D*."""
    peak = float(model.firm_value(model.D_STAR))
    ax.plot([0.0, model.D_STAR], [peak, peak], **GUIDE_STYLE)
    ax.plot([model.D_STAR, model.D_STAR], [0.0, peak], **GUIDE_STYLE)
    ax.text(MAX_VALUE_LABEL_OFFSET[0], peak + MAX_VALUE_LABEL_OFFSET[1], "Valore massimo\ndell'impresa",
            ha="left", va="bottom", fontsize=LABEL_SIZE)


def draw_gap_arrow(ax, d: float, low: float, high: float, text: str, text_xy: tuple, pointer_share: float) -> None:
    """Draw a vertical double arrow between two ordinates and a label whose pointer lands on it.

    Args:
        ax: Axes of the drawing.
        d: Debt at which the arrow stands.
        low: Ordinate of the lower end.
        high: Ordinate of the upper end.
        text: Label of the quantity the arrow measures.
        text_xy: Position of the label, left-aligned and centred vertically.
        pointer_share: Where the pointer of the label lands, from 0 (lower end) to 1 (upper end).
    """
    ax.annotate("", xy=(d, high), xytext=(d, low), arrowprops=ARROW_STYLE)
    ax.annotate(text, xy=(d, low + pointer_share * (high - low)), xytext=text_xy, ha="left", va="center",
                fontsize=LABEL_SIZE, arrowprops=POINTER_STYLE)


def draw_gap_arrows(ax) -> None:
    """Draw the arrow of the tax shield (from V_U to the line) and the one of the distress costs (line to curve)."""
    draw_gap_arrow(ax, SHIELD_ARROW_D, model.V_UNLEVERED, float(model.tax_shield_line(SHIELD_ARROW_D)),
                   "Valore attuale\ndello scudo fiscale", SHIELD_LABEL, SHIELD_POINTER_SHARE)
    draw_gap_arrow(ax, DISTRESS_ARROW_D, float(model.firm_value(DISTRESS_ARROW_D)),
                   float(model.tax_shield_line(DISTRESS_ARROW_D)), "Valore attuale\ndei costi\ndel dissesto",
                   DISTRESS_LABEL, DISTRESS_POINTER_SHARE)


def draw_line_label(ax) -> None:
    """Name the straight line above its right end."""
    end_d = model.LINE_D_END
    ax.text(end_d + LINE_LABEL_OFFSET[0], float(model.tax_shield_line(end_d)) + LINE_LABEL_OFFSET[1],
            "$V_L = V_U + T_C D$", ha="right", va="bottom", fontsize=SYMBOL_SIZE)


def main() -> None:
    """Draw the figure and write the PNG and the PDF."""
    fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
    draw_axes(ax)
    draw_value_curves(ax)
    draw_cost_curves(ax)
    draw_optimum_guides(ax)
    draw_gap_arrows(ax)
    draw_line_label(ax)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
