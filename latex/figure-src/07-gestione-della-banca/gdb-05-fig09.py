"""GDB 05, slide 20: portfolio managed by the private banker (AIPB, 2016)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb05 import (
    align_titles,
    bar_panel,
    emphasis,
    note_panel,
    page_grid,
    percent_bars,
    percent_slices,
    pie_inline,
)

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig09.png")

HOUSEHOLDS_TITLE = "(a) Numero di nuclei gestiti"
# The slide prints 19, 13, 16, 17, 18 and 16: the six bars add up to 99.
HOUSEHOLDS = percent_bars(
    [
        ("Oltre 110 nuclei", 19),
        ("91-110 nuclei", 13),
        ("71-90 nuclei", 16),
        ("51-70 nuclei", 17),
        ("31-50 nuclei", 18),
        ("Fino a 30 nuclei", 16),
    ]
)
HOUSEHOLDS_AVERAGE = ("Numero medio di nuclei", "79 nuclei")
LARGE_TITLE = "Nuclei sopra i 5 milioni"
LARGE = percent_slices([("Nessuno", 38), ("Da 1 a 5", 45), ("Oltre 6", 17)])

VALUE_TITLE = "(b) Valore del portafoglio clienti"
VALUE = percent_bars(
    [("Oltre 110 milioni", 16), ("Da 30,1 a 110 milioni", 51), ("Fino a 30 milioni", 33)]
)
VALUE_AVERAGE = ("Portafoglio medio", "73 milioni")

HOUSEHOLDS_LIMIT = 26
VALUE_LIMIT = 70
LABEL_WRAP = 24
LEGEND_COLUMNS = 1
AVERAGE_POSITION = (0.5, 0.5)
HEIGHT_RATIO = 0.56
COLUMN_SHARES = [3.4, 1.9]
ROW_SHARES = [6.5, 1.5, 3.4, 1.5]
BARS_COLUMN, PIE_COLUMN = 0, 1
HOUSEHOLDS_ROW, HOUSEHOLDS_NOTE_ROW, VALUE_ROW, VALUE_NOTE_ROW = range(len(ROW_SHARES))

fig, grid = page_grid(HEIGHT_RATIO, COLUMN_SHARES, ROW_SHARES)
ax_households = fig.add_subplot(grid[HOUSEHOLDS_ROW, BARS_COLUMN])
ax_value = fig.add_subplot(grid[VALUE_ROW, BARS_COLUMN])
ax_large = fig.add_subplot(grid[HOUSEHOLDS_ROW : HOUSEHOLDS_NOTE_ROW + 1, PIE_COLUMN])

households_title = bar_panel(
    ax_households, HOUSEHOLDS, HOUSEHOLDS_LIMIT, HOUSEHOLDS_TITLE, LABEL_WRAP
)
value_title = bar_panel(ax_value, VALUE, VALUE_LIMIT, VALUE_TITLE, LABEL_WRAP)
pie_inline(ax_large, LARGE, LARGE_TITLE, LEGEND_COLUMNS)
for row, (caption, figure) in (
    (HOUSEHOLDS_NOTE_ROW, HOUSEHOLDS_AVERAGE),
    (VALUE_NOTE_ROW, VALUE_AVERAGE),
):
    emphasis(note_panel(fig, grid[row, BARS_COLUMN]), caption, figure, AVERAGE_POSITION)
align_titles(fig, [(ax_households, households_title), (ax_value, value_title)])
style.save(fig, OUT)
