"""PFA 07, slide 11: calendar of an IPO over four months, in weeks, with its three groups of phases.

The slide is a Gantt chart drawn on a table of 16 week columns (4 months of 4 weeks). Every bar was placed by measuring
the coloured cells against the roman numerals of the weeks, so the weeks are exact but a bar is a whole number of weeks.
The columns of the slide are not equally wide (a typesetting effect); the figure uses 16 equal columns.
"""
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
import modello_quotazione as model
from matplotlib.patches import Patch

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-07/fig02.png")

PREPARING = "Preparazione"
APPROACHING = "Avvicinamento al mercato"
GOING_PUBLIC = "Quotazione"
# Slide colours: red, blue and green. Green is not in the shared palette, so the third group takes its last colour.
PHASE_COLORS = {PREPARING: style.RED, APPROACHING: style.BLUE, GOING_PUBLIC: style.PALETTE[-1]}

# (task, first week, end week, phase); weeks are counted from 0 at the first week of month I, the end is exclusive.
TASKS = (
    ("Due diligence e redazione del prospetto", 0, 13, PREPARING),
    ("Deposito presso l'autorità e la borsa", 4, 5, PREPARING),
    ("Pubblicazione dei report di ricerca pre-IPO", 10, 11, APPROACHING),
    ("Periodo di black-out della ricerca", 10, 15, APPROACHING),
    ("Pre-marketing", 10, 12, APPROACHING),
    ("Definizione dell'intervallo di prezzo", 11, 12, APPROACHING),
    ("Roadshow e bookbuilding", 12, 14, APPROACHING),
    ("Fissazione del prezzo massimo", 13, 14, APPROACHING),
    ("Periodo di offerta al dettaglio", 13, 14, APPROACHING),
    ("Pricing e allocazione", 14, 15, GOING_PUBLIC),
    ("Inizio delle negoziazioni (stabilizzazione)", 15, 16, GOING_PUBLIC),
)

MONTHS = 4
WEEKS_PER_MONTH = 4
WEEKS = MONTHS * WEEKS_PER_MONTH
ROMAN = ("I", "II", "III", "IV")
HEIGHT_RATIO = 0.66
BAR_HEIGHT = 0.7
TASK_LABEL_WRAP = 30
# Distance, in points, from the week numerals up to the month names.
MONTH_LABEL_OFFSET = 14
MONTH_DIVIDER_WIDTH = 0.8


def draw_tasks(ax) -> None:
    """Draw each task as a bar over its weeks, coloured by the group of phases it belongs to."""
    for row, (_, start, end, phase) in enumerate(TASKS):
        ax.barh(row, end - start, left=start, height=BAR_HEIGHT, color=PHASE_COLORS[phase])
    ax.set_ylim(len(TASKS) - 0.5, -0.5)
    ax.set_yticks(range(len(TASKS)))
    ax.set_yticklabels([textwrap.fill(task, TASK_LABEL_WRAP) for task, *_ in TASKS], fontsize=model.NOTE_SIZE)
    ax.tick_params(axis="y", length=0)


def draw_calendar(ax) -> None:
    """Number the weeks, name the months above them and separate the months with a light vertical line."""
    ax.set_xlim(0, WEEKS)
    ax.xaxis.tick_top()
    ax.set_xticks([week + 0.5 for week in range(WEEKS)])
    ax.set_xticklabels([ROMAN[week % WEEKS_PER_MONTH] for week in range(WEEKS)], fontsize=model.NOTE_SIZE)
    ax.tick_params(axis="x", length=0)
    for month in range(MONTHS):
        ax.annotate(f"Mese {ROMAN[month]}", xy=((month + 0.5) * WEEKS_PER_MONTH, 1), xycoords=("data", "axes fraction"),
                    xytext=(0, MONTH_LABEL_OFFSET), textcoords="offset points", ha="center", va="bottom",
                    fontsize=model.LABEL_SIZE)
    for border in range(WEEKS_PER_MONTH, WEEKS, WEEKS_PER_MONTH):
        ax.axvline(border, color=style.LIGHT, lw=MONTH_DIVIDER_WIDTH, zorder=0)
    ax.spines["top"].set_visible(True)


def draw_legend(ax) -> None:
    """Name the three groups of phases in the empty lower left corner."""
    handles = [Patch(color=color, label=phase) for phase, color in PHASE_COLORS.items()]
    ax.legend(handles=handles, loc="lower left", fontsize=model.NOTE_SIZE)


def main() -> None:
    """Draw the figure and write its PNG and PDF."""
    fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
    draw_tasks(ax)
    draw_calendar(ax)
    draw_legend(ax)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
