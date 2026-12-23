"""PFA 07, slide 13: first-day return of IPOs in about fifty countries.

The slide gives no figures, only 54 bars against a 0-300 axis. The lengths below were measured on the image of the
chart (1.53 px per percentage point, so about half a point of precision) and rounded to whole points: the figure is a
reconstruction and shows the order of magnitude. At the size of the page the 54 country names do not fit, so only nine
are written; the other bars are drawn fainter.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
import modello_quotazione as model

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-07/fig03.png")

# Countries from the top bar of the slide to the bottom one, with the return in percent.
COUNTRIES = (
    ("Russia", 3), ("Argentina", 6), ("Austria", 6), ("Canada", 6), ("Norvegia", 7), ("Cile", 7), ("Danimarca", 7),
    ("Spagna", 9), ("Egitto", 9), ("Turchia", 10), ("Francia", 10), ("Messico", 10), ("Belgio", 11),
    ("Portogallo", 11), ("Polonia", 12), ("Nigeria", 13), ("Italia", 13), ("Paesi Bassi", 13), ("Israele", 14),
    ("Finlandia", 14), ("Mauritius", 15), ("Regno Unito", 16), ("Nuova Zelanda", 16), ("Sudafrica", 17),
    ("Filippine", 17), ("Stati Uniti", 18), ("Australia", 20), ("Cipro", 20), ("Irlanda", 22), ("Tunisia", 22),
    ("Germania", 22), ("Pakistan", 22), ("Vietnam", 22), ("Iran", 22), ("Svizzera", 25), ("Singapore", 26),
    ("Svezia", 26), ("Sri Lanka", 29), ("Brasile", 30), ("Marocco", 33), ("Bulgaria", 37), ("Taiwan", 37),
    ("Thailandia", 40), ("Hong Kong", 45), ("Indonesia", 46), ("Giappone", 49), ("Malesia", 50), ("Grecia", 51),
    ("Corea", 55), ("India", 84), ("Giordania", 149), ("Cina", 170), ("Arabia Saudita", 240),
    ("Emirati Arabi Uniti", 270),
)

# Written countries and how many rows above its own bar each label sits: the labels of the long bars are stacked in the
# empty upper right of the chart, because the bars are only about 4 pt apart and a label is taller than that.
LABELLED = {
    "Russia": 0, "Italia": 0, "Stati Uniti": 0,
    "Corea": 14.5, "India": 12, "Giordania": 9.5, "Cina": 7, "Arabia Saudita": 4.5, "Emirati Arabi Uniti": 2,
}
FAINT_ALPHA = 0.4

HEIGHT_RATIO = 0.7
# The axis of the slide stops at 300, the last tick; it runs further here so that the name of the longest bar fits.
X_LIMIT = 390
X_LAST_TICK = 300
X_STEP = 50
X_LABEL = "Rendimento del primo giorno (%)"
LABEL_GAP = 6
LEADER_WIDTH = 0.6
# White backing so a name that crosses a grid line stays readable.
LABEL_BOX = dict(facecolor="white", edgecolor="none", pad=0.8)
# The leader starts at the left middle of the label and stops one point short of it, touching the bar at the other end.
LEADER_ARROW = dict(arrowstyle="-", color=style.GREY, lw=LEADER_WIDTH, relpos=(0, 0.5), shrinkA=1, shrinkB=0)


def draw_labels(ax) -> None:
    """Write the name of each labelled country beside its bar, with a thin leader line when the label is raised."""
    for row, (country, value) in enumerate(COUNTRIES):
        if country not in LABELLED:
            continue
        raise_rows = LABELLED[country]
        ax.annotate(country, xy=(value, row), xytext=(value + LABEL_GAP, row - raise_rows), textcoords="data",
                    ha="left", va="center", fontsize=model.NOTE_SIZE, bbox=LABEL_BOX,
                    arrowprops=LEADER_ARROW if raise_rows else None)


def main() -> None:
    """Draw the figure and write its PNG and PDF."""
    fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
    bars = model.draw_horizontal_bars(ax, [value for _, value in COUNTRIES])
    for bar, (country, _) in zip(bars, COUNTRIES):
        if country not in LABELLED:
            bar.set_alpha(FAINT_ALPHA)
    draw_labels(ax)
    model.setup_value_axis_x(ax, X_LIMIT, X_STEP, X_LABEL, X_LAST_TICK)
    ax.set_yticks([])
    ax.spines["bottom"].set_bounds(0, X_LAST_TICK)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
