"""GDB 05, slide 24: qualities that private bankers consider important (AIPB, 2016)."""

import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb05 import align_titles, bar_panel, percent_bars

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig11.png")

QUESTION = "Nello svolgimento della sua professione, un banker come lei quanto deve essere…?"
UNIT_NOTE = "Voto 7+8 su scala da 3 a 8"
# The twelve qualities in the order of the slide, from the most to the least important.
QUALITIES = percent_bars(
    [
        ("Capace di interpretare i bisogni del cliente", 93),
        (
            "Bravo nell’assistere il cliente, tradurre gli aspetti più complessi della consulenza",
            92,
        ),
        ("Capace di interpretare i bisogni del cliente in termini di bisogni non finanziari", 92),
        ("Competente nell’aggiornamento delle informazioni del cliente", 85),
        ("Capace di spiegare al cliente la pianificazione della strategia d’investimento", 85),
        ("Capace di acquisire nuova clientela", 84),
        ("Abile nel valorizzare il modello di servizio della propria banca", 75),
        ("Capace di spiegare al cliente la proposta strategica e tattica", 72),
        ("Autonomo e protagonista nella gestione del cliente", 67),
        ("In grado di valorizzare al meglio il team a suo supporto", 62),
        ("In grado di gestire in modo ottimale il team di esperti", 60),
        (
            "Capace di utilizzare il sistema di alert per manutenere il portafoglio, "
            "individuando vincoli e rischi",
            58,
        ),
    ]
)

# The scale leaves room for the value after the longest bar and for the unit note above them.
SCALE_LIMIT = 112
LABEL_WRAP = 66
TITLE_WRAP = 62
LABEL_SIZE = 8
# Two-line names sit one per row, so the default spacing makes the last line of a name touch the
# first line of the next one.
LABEL_LINESPACING = 1.0
HEIGHT_RATIO = 0.69

fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
title = bar_panel(
    ax,
    QUALITIES,
    SCALE_LIMIT,
    textwrap.fill(QUESTION, TITLE_WRAP),
    LABEL_WRAP,
    side_header=UNIT_NOTE,
    label_size=LABEL_SIZE,
)
for label in ax.get_yticklabels():
    label.set_linespacing(LABEL_LINESPACING)
align_titles(fig, [(ax, title)])
style.save(fig, OUT)
