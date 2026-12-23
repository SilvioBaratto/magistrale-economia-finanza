"""GDB 05, slide 19: previous role and education of the private banker (AIPB, 2016)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb05 import align_titles, bar_panel, percent_bars, percent_slices, pie_inline

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig07.png")

ROLES_TITLE = "(a) Ruolo di provenienza"
# The percentages add up to 101: the slide rounds each bar.
ROLES = percent_bars(
    [
        ("Direttore di filiale", 20),
        ("Addetto titoli", 16),
        ("Gestore retail", 5),
        ("Gestore affluent", 29),
        ("Gestore PMI/corporate", 1),
        ("Assistente-gestore", 3),
        ("SGR, asset manager", 4),
        ("Agente assicurativo", 1),
        ("Altro", 22),
    ]
)
EDUCATION_TITLE = "(b) Istruzione"
EDUCATION = percent_slices([("Diploma", 58), ("Laurea", 35), ("Master", 7)])

SCALE_LIMIT = 36
LABEL_WRAP = 24
LEGEND_COLUMNS = 1
HEIGHT_RATIO = 0.5
COLUMN_SHARES = [3.2, 1.9]

fig, (ax_roles, ax_education) = style.figure(
    ncols=2, height_ratio=HEIGHT_RATIO, gridspec_kw={"width_ratios": COLUMN_SHARES}
)
roles_title = bar_panel(ax_roles, ROLES, SCALE_LIMIT, ROLES_TITLE, LABEL_WRAP)
pie_inline(ax_education, EDUCATION, EDUCATION_TITLE, LEGEND_COLUMNS)
align_titles(fig, [(ax_roles, roles_title)])
style.save(fig, OUT)
