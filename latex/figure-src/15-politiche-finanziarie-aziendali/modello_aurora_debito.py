"""Aurora's two loan offers, shared by the bar charts of PFA chapter 05 (fig02 and fig03).

Every number is printed on slides 17 and 26 of Lezione 5; nothing here is estimated. Amounts are in millions of euro,
years run from 1 to 5.
"""
import style

YEARS = (1, 2, 3, 4, 5)

# Slide 17: net cash flow of the plant and debt service (capital plus interest) of each offer. Offer A is repaid in
# four years, so it has no service in year 5.
PLANT_FLOW = 5.0
SERVICE_A = (6.00, 5.75, 5.50, 5.25)
SERVICE_B = (1.2, 1.2, 1.2, 1.2, 21.2)

# Slide 26: capital repaid each year on the existing debt (40 in total) and on the new loan under each offer.
EXISTING_REPAYMENT = (16, 6, 6, 6, 6)
NEW_REPAYMENT_A = (5, 5, 5, 5, 0)
NEW_REPAYMENT_B = (0, 0, 0, 0, 20)

# Offer A is blue and offer B red in every figure of the chapter; grey is what is already there (plant, old debt).
COLOR_A = style.BLUE
COLOR_B = style.RED
COLOR_PLANT = style.GREY
COLOR_EXISTING_DEBT = style.LIGHT

# Size of the numbers printed on the bars: not below 8 pt once the figure is set on the page.
VALUE_LABEL_SIZE = 8.5
Y_LABEL = "milioni di euro"
X_LABEL = "Anno"


def italian_number(value: float, decimals: int) -> str:
    """Format ``value`` with a decimal comma and a fixed number of decimals, as the text of the dispensa does."""
    return f"{value:.{decimals}f}".replace(".", ",")


def value_labels(values, decimals: int = 0) -> list:
    """Texts to print on a series of bars; a zero gets no text, because the bar is not drawn at all."""
    return [italian_number(value, decimals) if value else "" for value in values]


def total_repayment(existing, new) -> list:
    """Capital repaid in each year on existing debt and new loan together."""
    return [old + added for old, added in zip(existing, new)]


def peak_year(totals) -> int:
    """Year, counted from 1, in which the repayment is highest."""
    return YEARS[max(range(len(totals)), key=totals.__getitem__)]


def peak_share_percent(totals) -> int:
    """Highest yearly repayment as a whole percentage of all the capital repaid."""
    return round(100 * max(totals) / sum(totals))


def setup_year_axis(ax) -> None:
    """Number the years on the horizontal axis and name it."""
    ax.set_xticks(YEARS)
    ax.set_xlabel(X_LABEL)
    ax.tick_params(axis="x", length=0)
