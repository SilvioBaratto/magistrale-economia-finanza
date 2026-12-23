"""PFA 06, slide 23: flussi di un fondo di private equity o di venture capital, fasi di investimento e di pay-out."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_schemi_fondi import NOTE_SIZE, WHITE, add_arrow, add_box, add_line, new_canvas, tint

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-06/fig03.png")

CANVAS_HEIGHT = 66.0

# The slide colours the boxes of each phase: the investment phase in warm tones, the pay-out phase in cool ones.
WARM = style.PALETTE[4]
COOL = style.BLUE
HEADER_SHARE = 0.3
YELLOW_SHARE = 0.35
HEADER_WEIGHT = "bold"
DIVIDER_X = 50.0
DIVIDER_BOTTOM = 2.0
DIVIDER_TOP_GAP = 2.0
DIVIDER_STYLE = (0, (4, 3))

# Boxes as (left, bottom, width, height).
INVESTMENT_HEADER = (0.0, 59.0, 46.0, 7.0)
PAYOUT_HEADER = (54.0, 59.0, 46.0, 7.0)

# Investment phase: the limited partners and the general partners put in the capital of the partnership, which
# invests in the companies and pays the management fee to the general partners.
LIMITED_INVESTMENT_BOX = (0.0, 28.0, 20.0, 9.0)
PARTNERSHIP_INVESTMENT_BOX = (26.0, 28.0, 18.0, 9.0)
GENERAL_INVESTMENT_BOX = (24.0, 44.0, 22.0, 9.0)
COMPANIES = (
    ("Società 1", (38.0, 21.0, 20.0, 5.0)),
    ("Società 2", (38.0, 15.0, 20.0, 5.0)),
    ("Società N", (38.0, 3.0, 20.0, 5.0)),
)
CAPITAL_FROM_GENERAL_X = 29.0
FEE_TO_GENERAL_X = 34.5
FEE_LABEL_POSITION = (35.8, 40.5)
INVESTING_ROW_Y = 17.5

# Pay-out phase: the sale or the listing of the companies brings the proceeds back to the partnership, which pays
# the carried interest to the general partners and the capital and the profits to the limited partners.
PARTNERSHIP_PAYOUT_BOX = (54.0, 28.0, 18.0, 9.0)
GENERAL_PAYOUT_BOX = (52.0, 44.0, 26.0, 11.0)
LIMITED_PAYOUT_BOX = (77.0, 26.5, 23.0, 12.0)
EXIT_BOX = (67.0, 10.0, 28.0, 9.0)
PROCEEDS_X = 63.0
MIDDLE_ROW_Y = 32.5


def box_edge(box, side):
    """Return the abscissa or ordinate of a side of a box given as (left, bottom, width, height)."""
    left, bottom, width, height = box
    return {"left": left, "right": left + width, "bottom": bottom, "top": bottom + height}[side]


def draw_headers(ax):
    """Draw the two phase headers and the dashed line that divides the phases."""
    add_box(ax, *INVESTMENT_HEADER, "Fase di investimento", fill=tint(style.GREY, HEADER_SHARE), edge=style.GREY,
            weight=HEADER_WEIGHT)
    add_box(ax, *PAYOUT_HEADER, "Fase di pay-out", fill=tint(COOL, HEADER_SHARE), edge=COOL, weight=HEADER_WEIGHT)
    add_line(ax, [(DIVIDER_X, DIVIDER_BOTTOM), (DIVIDER_X, INVESTMENT_HEADER[1] - DIVIDER_TOP_GAP)], color=style.GREY,
             linestyle=DIVIDER_STYLE)


def draw_investment_phase(ax):
    """Draw the capital that goes in, the partnership, the fee that comes out and the investments."""
    add_box(ax, *LIMITED_INVESTMENT_BOX, "Limited partner:\n99% del capitale", edge=WARM)
    add_box(ax, *GENERAL_INVESTMENT_BOX, "General partner:\n1% del capitale", edge=WARM)
    add_box(ax, *PARTNERSHIP_INVESTMENT_BOX, "Partnership", fill=style.GREY, edge=style.GREY, color=WHITE)
    add_arrow(ax, [(box_edge(LIMITED_INVESTMENT_BOX, "right"), MIDDLE_ROW_Y),
                   (box_edge(PARTNERSHIP_INVESTMENT_BOX, "left"), MIDDLE_ROW_Y)])
    add_arrow(ax, [(CAPITAL_FROM_GENERAL_X, box_edge(GENERAL_INVESTMENT_BOX, "bottom")),
                   (CAPITAL_FROM_GENERAL_X, box_edge(PARTNERSHIP_INVESTMENT_BOX, "top"))])
    add_arrow(ax, [(FEE_TO_GENERAL_X, box_edge(PARTNERSHIP_INVESTMENT_BOX, "top")),
                   (FEE_TO_GENERAL_X, box_edge(GENERAL_INVESTMENT_BOX, "bottom"))])
    ax.text(*FEE_LABEL_POSITION, "Management\nfee", ha="left", va="center", fontsize=NOTE_SIZE,
            fontstyle="italic", color=style.DARK)
    for name, box in COMPANIES:
        add_box(ax, *box, name, edge=style.GREY)
    add_arrow(ax, [(CAPITAL_FROM_GENERAL_X, box_edge(PARTNERSHIP_INVESTMENT_BOX, "bottom")),
                   (CAPITAL_FROM_GENERAL_X, INVESTING_ROW_Y), (box_edge(COMPANIES[1][1], "left"), INVESTING_ROW_Y)])


def draw_payout_phase(ax):
    """Draw the proceeds that come back, the partnership and the two shares of the profits."""
    add_box(ax, *PARTNERSHIP_PAYOUT_BOX, "Partnership", fill=COOL, edge=COOL, color=WHITE)
    add_box(ax, *GENERAL_PAYOUT_BOX, "General partner:\ncarried interest\ndel 20% dei profitti", edge=COOL)
    add_box(ax, *LIMITED_PAYOUT_BOX, "Limited partner:\ncapitale investito,\npoi 80% dei profitti", edge=COOL)
    add_box(ax, *EXIT_BOX, "Vendita o quotazione\n(IPO) delle società", fill=tint(WARM, YELLOW_SHARE), edge=WARM)
    add_arrow(ax, [(box_edge(COMPANIES[1][1], "right"), INVESTING_ROW_Y), (PROCEEDS_X, INVESTING_ROW_Y),
                   (PROCEEDS_X, box_edge(PARTNERSHIP_PAYOUT_BOX, "bottom"))])
    add_arrow(ax, [(PROCEEDS_X, box_edge(PARTNERSHIP_PAYOUT_BOX, "top")),
                   (PROCEEDS_X, box_edge(GENERAL_PAYOUT_BOX, "bottom"))])
    add_arrow(ax, [(box_edge(PARTNERSHIP_PAYOUT_BOX, "right"), MIDDLE_ROW_Y),
                   (box_edge(LIMITED_PAYOUT_BOX, "left"), MIDDLE_ROW_Y)])


def main():
    """Draw the figure and write its PNG and PDF."""
    fig, ax = new_canvas(CANVAS_HEIGHT)
    draw_headers(ax)
    draw_investment_phase(ax)
    draw_payout_phase(ax)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
