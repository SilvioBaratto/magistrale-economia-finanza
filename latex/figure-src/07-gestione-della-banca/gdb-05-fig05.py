"""GDB 05, slide 16: age, wealth and volumes of the private client, by age class and profession."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb05 import (
    Bar,
    align_titles,
    bar_panel,
    page_grid,
    percent_slices,
    pie_inline,
    pie_leader,
)

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig05.png")

AGE_TITLE = "(a) Distribuzione asset\nper fasce di età"
AGE_CLASSES = percent_slices([("fino a 44", 14), ("45-54", 18), ("55-64", 23), ("oltre 64", 45)])

WEALTH_TITLE = "(b) Patrimonio medio per professione"
AGE_HEADER = "Età media"
# Average wealth as printed on the slide, which gives no unit, and average age of each profession.
WEALTH = [
    Bar("Imprenditore", 3.55, "3,55", "60"),
    Bar("Libero professionista", 2.38, "2,38", "58"),
    Bar("Casalinga", 2.26, "2,26", "65"),
    Bar("Lavoro dipendente", 2.14, "2,14", "56"),
    Bar("Pensionato", 1.70, "1,70", "76"),
    Bar("Altro", 1.63, "1,63", "57"),
    Bar("Dirigente", 1.08, "1,08", "53"),
]

VOLUMES_TITLE = "(c) Volumi per professione"
# In the order of the slide, which is alphabetical: the thin slices end up side by side.
VOLUMES = percent_slices(
    [
        ("Altro", 4),
        ("Casalinga", 8),
        ("Dirigente", 3),
        ("Ereditiere", 2),
        ("Imprenditore", 39),
        ("Lavoro dipendente", 7),
        ("Libero professionista", 14),
        ("Pensionato", 23),
    ]
)

WEALTH_LIMIT = 5.0
WEALTH_LABEL_WRAP = 22
AGE_LEGEND_COLUMNS = 2
VOLUMES_HALF_WIDTH = 4.2
VOLUMES_HALF_HEIGHT = 1.5
HEIGHT_RATIO = 0.68
COLUMN_SHARES = [1, 1.8]
ROW_SHARES = [1.05, 1]
AGE_CELL = (0, 0)
WEALTH_CELL = (0, 1)
VOLUMES_ROW = 1

fig, grid = page_grid(HEIGHT_RATIO, COLUMN_SHARES, ROW_SHARES)
ax_age = fig.add_subplot(grid[AGE_CELL])
ax_wealth = fig.add_subplot(grid[WEALTH_CELL])
ax_volumes = fig.add_subplot(grid[VOLUMES_ROW, :])

pie_inline(ax_age, AGE_CLASSES, AGE_TITLE, AGE_LEGEND_COLUMNS)
wealth_title = bar_panel(
    ax_wealth, WEALTH, WEALTH_LIMIT, WEALTH_TITLE, WEALTH_LABEL_WRAP, side_header=AGE_HEADER
)
pie_leader(ax_volumes, VOLUMES, VOLUMES_TITLE, VOLUMES_HALF_WIDTH, VOLUMES_HALF_HEIGHT)
align_titles(fig, [(ax_wealth, wealth_title)])
style.save(fig, OUT)
