"""PFA 08, slide 6: prezzo del titolo intorno alla data ex-dividend in un mercato perfetto senza imposte.

The slide is a symbolic drawing: the price is P + 1 up to the day before the ex-dividend date (time -1) and P on the
ex-dividend date (time 0), a drop of 1 euro equal to the dividend. There is no data, so the figure draws the two levels
and the drop from the constants below.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-08/fig01.png")

# Price levels in drawing units: the dividend is the gap between them.
LEVEL_LOW = 1.0
LEVEL_HIGH = 2.0
# Time ticks of the slide: -t, ..., -2, -1, 0, +1, +2, ..., t. The ellipses sit where the slide has them.
TIME_TICKS = {-4: r"$-t$", -3: "...", -2: "$-2$", -1: "$-1$", 0: "0", 1: "$+1$", 2: "$+2$", 3: "...", 4: "$t$"}
X_LIMITS = (-4.6, 4.9)
Y_LIMITS = (0.55, 2.65)
HEIGHT_RATIO = 0.5

PRICE_LINE_WIDTH = 2.0
EX_DATE_LINE_WIDTH = 0.8
EX_DATE_DASHES = (3, 2)
ARROW_WIDTH = 1.3
ARROW_HEAD_SCALE = 9
AXIS_ARROW_SIZE = 5
LABEL_SIZE = 9.5
EX_DATE_LABEL_RAISE = 0.1
DROP_LABEL_GAP = 0.2
TIME_LABEL_RAISE = 0.04


def draw_price_levels(ax) -> None:
    """Draw the price as P + 1 up to time 0 and as P from time 0 on."""
    ax.plot([X_LIMITS[0], 0], [LEVEL_HIGH, LEVEL_HIGH], color=style.BLUE, lw=PRICE_LINE_WIDTH, solid_capstyle="butt")
    ax.plot([0, X_LIMITS[1]], [LEVEL_LOW, LEVEL_LOW], color=style.BLUE, lw=PRICE_LINE_WIDTH, solid_capstyle="butt")


def draw_ex_date(ax) -> None:
    """Mark the ex-dividend date with a dashed vertical line and a double arrow across the drop."""
    ax.plot([0, 0], [Y_LIMITS[0], LEVEL_HIGH + EX_DATE_LABEL_RAISE], color=style.GREY, lw=EX_DATE_LINE_WIDTH,
            dashes=EX_DATE_DASHES, zorder=0)
    ax.annotate("", xy=(0, LEVEL_LOW), xytext=(0, LEVEL_HIGH),
                arrowprops=dict(arrowstyle="<|-|>", color=style.DARK, lw=ARROW_WIDTH, mutation_scale=ARROW_HEAD_SCALE,
                                shrinkA=0, shrinkB=0))
    ax.text(0, LEVEL_HIGH + 2 * EX_DATE_LABEL_RAISE, "data ex-dividend", ha="center", va="bottom", fontsize=LABEL_SIZE,
            color=style.DARK)
    ax.text(DROP_LABEL_GAP, (LEVEL_LOW + LEVEL_HIGH) / 2, "il prezzo diminuisce\ndi 1 euro", ha="left", va="center",
            fontsize=LABEL_SIZE, color=style.DARK)


def draw_axes(ax) -> None:
    """Label the price levels on the vertical axis and the times on the horizontal one."""
    ax.set_xlim(*X_LIMITS)
    ax.set_ylim(*Y_LIMITS)
    ax.set_xticks(list(TIME_TICKS))
    ax.set_xticklabels(list(TIME_TICKS.values()))
    ax.set_yticks([LEVEL_LOW, LEVEL_HIGH])
    ax.set_yticklabels(["$P$", "$P+1$"])
    ax.set_ylabel("Prezzo")
    ax.plot(1, 0, ">", color=style.DARK, ms=AXIS_ARROW_SIZE, transform=ax.transAxes, clip_on=False)
    ax.text(X_LIMITS[1], Y_LIMITS[0] + TIME_LABEL_RAISE, "tempo", ha="right", va="bottom", fontsize=LABEL_SIZE,
            color=style.DARK)


def main() -> None:
    """Draw the figure and write its PNG and PDF."""
    fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
    draw_axes(ax)
    draw_price_levels(ax)
    draw_ex_date(ax)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
