"""PFA 05, slide 17: net cash flow of the plant against the debt service of Offers A and B, years 1 to 5."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
import modello_aurora_debito as model

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-05/fig02.png")

HEIGHT_RATIO = 0.6
Y_MAX = 25
Y_TICK_STEP = 5
# Three bars per year, side by side: the plant, offer A, offer B.
BAR_WIDTH = 0.26
SLOT_PLANT, SLOT_A, SLOT_B = -1, 0, 1
LABEL_PADDING = 1.5
PLANT_DECIMALS = 1
SERVICE_A_DECIMALS = 2
SERVICE_B_DECIMALS = 1


def draw_series(ax, values, slot: int, color: str, decimals: int, name: str) -> None:
    """Draw one bar per year for a series and print its value above each bar.

    Args:
        ax: Axes of the chart.
        values: Amount of each year, starting from year 1; a shorter series leaves the last years empty.
        slot: Position of the bar in the group of a year: -1 left, 0 middle, 1 right.
        color: Fill colour of the bars.
        decimals: Decimals printed on the bars, as the text of the chapter writes that series.
        name: Text of the legend entry.
    """
    years = model.YEARS[:len(values)]
    bars = ax.bar([year + slot * BAR_WIDTH for year in years], values, width=BAR_WIDTH, color=color, label=name)
    ax.bar_label(bars, labels=model.value_labels(values, decimals), padding=LABEL_PADDING,
                 fontsize=model.VALUE_LABEL_SIZE)


def draw_axes(ax) -> None:
    """Set the scale, the grid, the axis names and the legend."""
    ax.set_ylim(0, Y_MAX)
    ax.set_yticks(range(0, Y_MAX + 1, Y_TICK_STEP))
    ax.set_ylabel(model.Y_LABEL)
    ax.yaxis.grid(True)
    ax.set_axisbelow(True)
    model.setup_year_axis(ax)
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none", framealpha=1)


def main() -> None:
    """Draw the figure and write the PNG and the PDF."""
    fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
    draw_series(ax, [model.PLANT_FLOW] * len(model.YEARS), SLOT_PLANT, model.COLOR_PLANT, PLANT_DECIMALS,
                "Flusso netto dell'impianto")
    draw_series(ax, model.SERVICE_A, SLOT_A, model.COLOR_A, SERVICE_A_DECIMALS, "Servizio del debito, Offerta A")
    draw_series(ax, model.SERVICE_B, SLOT_B, model.COLOR_B, SERVICE_B_DECIMALS, "Servizio del debito, Offerta B")
    draw_axes(ax)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
