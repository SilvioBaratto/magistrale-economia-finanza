"""PFA 05, slide 26: calendar of the capital repayments, existing debt plus new loan, under Offers A and B."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from matplotlib.patches import Patch
import style
import modello_aurora_debito as model

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-05/fig03.png")

HEIGHT_RATIO = 0.66
Y_TICK_MAX = 30
# Room above the highest tick for the two-line label of the peak.
Y_LIMIT = 33
Y_TICK_STEP = 5
BAR_WIDTH = 0.62
SEGMENT_TEXT_COLOR_ON_NEW_LOAN = "white"
SEGMENT_TEXT_COLOR_ON_EXISTING = style.DARK
PEAK_LABEL_PADDING = 2
PEAK_LINE_SPACING = 1.0
LEGEND_COLUMNS = 3


def draw_panel(ax, new_repayment, color: str, offer: str) -> None:
    """Draw the stacked bars of one offer, with the value of each segment and the peak year marked.

    Args:
        ax: Axes of the panel.
        new_repayment: Capital repaid each year on the new loan.
        color: Fill colour of the new loan, the one of the offer.
        offer: Letter of the offer, used as the name of the panel.
    """
    existing = ax.bar(model.YEARS, model.EXISTING_REPAYMENT, width=BAR_WIDTH, color=model.COLOR_EXISTING_DEBT)
    new_loan = ax.bar(model.YEARS, new_repayment, width=BAR_WIDTH, color=color, bottom=model.EXISTING_REPAYMENT)
    ax.bar_label(existing, labels=model.value_labels(model.EXISTING_REPAYMENT), label_type="center",
                 fontsize=model.VALUE_LABEL_SIZE, color=SEGMENT_TEXT_COLOR_ON_EXISTING)
    ax.bar_label(new_loan, labels=model.value_labels(new_repayment), label_type="center",
                 fontsize=model.VALUE_LABEL_SIZE, color=SEGMENT_TEXT_COLOR_ON_NEW_LOAN)
    mark_peak(ax, model.total_repayment(model.EXISTING_REPAYMENT, new_repayment))
    ax.set_title(f"Offerta {offer}", loc="left")
    ax.set_ylim(0, Y_LIMIT)
    ax.set_yticks(range(0, Y_TICK_MAX + 1, Y_TICK_STEP))
    ax.yaxis.grid(True)
    ax.set_axisbelow(True)
    model.setup_year_axis(ax)


def mark_peak(ax, totals) -> None:
    """Print the highest yearly repayment and its share of the total above its bar.

    The text takes two lines because the peak can be the first or the last year, and a one-line text wider than
    the bar would run over the vertical axis or past the panel.
    """
    text = f"{model.italian_number(max(totals), 0)}\n({model.peak_share_percent(totals)}%)"
    ax.annotate(text, (model.peak_year(totals), max(totals)), xytext=(0, PEAK_LABEL_PADDING),
                textcoords="offset points", ha="center", va="bottom", fontsize=model.VALUE_LABEL_SIZE,
                fontweight="bold", color=style.DARK, linespacing=PEAK_LINE_SPACING)


def main() -> None:
    """Draw the figure and write the PNG and the PDF."""
    fig, (ax_a, ax_b) = style.figure(1, 2, height_ratio=HEIGHT_RATIO, sharey=True)
    draw_panel(ax_a, model.NEW_REPAYMENT_A, model.COLOR_A, "A")
    draw_panel(ax_b, model.NEW_REPAYMENT_B, model.COLOR_B, "B")
    ax_a.set_ylabel(model.Y_LABEL)
    handles = [Patch(color=model.COLOR_EXISTING_DEBT, label="Debito esistente"),
               Patch(color=model.COLOR_A, label="Nuovo prestito, A"),
               Patch(color=model.COLOR_B, label="Nuovo prestito, B")]
    fig.legend(handles=handles, loc="outside lower center", ncol=LEGEND_COLUMNS)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
