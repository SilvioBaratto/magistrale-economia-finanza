"""GDB 03, slide 29: impact and issues of legacy core banking systems.

Eight issues, each with the share of respondents that sees a significant, moderate or low impact.
The values are the whole percentages printed on the Capgemini chart.
"""

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb03 import (
    LEVELS,
    bare_axes,
    draw_segment,
    footnote,
    label_categories,
    level_legend,
)

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-03/fig06.png")

SCALABILITY_MARK = "*"
SCALABILITY_NOTE = f"{SCALABILITY_MARK} I tre valori sommano 94%."
FIGURE_HEIGHT = 3.45
RIGHT_EDGE = 102


@dataclass(frozen=True)
class Issue:
    """One issue of the legacy systems and its three shares, from significant to low."""

    name: str
    shares: tuple


ISSUES = [
    Issue("Costo elevato di manutenzione IT", (62, 31, 7)),
    Issue("Maggiore complessità IT", (62, 31, 7)),
    Issue("Integrazione inefficiente\ncon le tecnologie emergenti", (57, 35, 9)),
    Issue("Incapacità di collegarsi facilmente\nad API di terze parti", (51, 42, 7)),
    Issue("Lentezza nell’elaborazione\ndei dati", (51, 38, 11)),
    Issue(f"Mancanza di scalabilità{SCALABILITY_MARK}", (43, 36, 15)),
    Issue("Rischio di non conformità\nnormativa", (42, 47, 11)),
    Issue("Rilascio poco frequente\ndi nuovi prodotti", (43, 46, 11)),
]


def draw_chart(ax):
    """Draw one stacked bar per issue, the first issue on top."""
    for row, issue in enumerate(ISSUES):
        start = 0
        for share, level in zip(issue.shares, LEVELS):
            start = draw_segment(ax, row, start, share, level)
    ax.set_xlim(0, RIGHT_EDGE)


fig, ax = style.figure(figsize=(style.WIDTH_IN, FIGURE_HEIGHT))
draw_chart(ax)
label_categories(ax, [issue.name for issue in ISSUES])
bare_axes(ax)
level_legend(ax, LEVELS, len(LEVELS))
footnote(fig, SCALABILITY_NOTE)
style.save(fig, OUT)
