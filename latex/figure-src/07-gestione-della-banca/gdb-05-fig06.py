"""GDB 05, slide 18: the private banker by sex and by age class (AIPB, 2016)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb05 import align_titles, bar_panel, emphasis, percent_bars

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig06.png")

SEX_TITLE = "Sesso"
SEX = percent_bars([("Uomo", 79), ("Donna", 21)])
AGE_TITLE = "Età"
AGE = percent_bars(
    [
        ("Meno di 30 anni", 1),
        ("31-40 anni", 13),
        ("41-50 anni", 40),
        ("51-60 anni", 38),
        ("Oltre 60 anni", 9),
    ]
)
AVERAGE_CAPTION = "Età media"
AVERAGE_AGE = "49 anni"
AVERAGE_POSITION = (0.82, 0.5)

# One scale for both groups: the slide draws them with different scales, which would make a 21%
# bar look as long as a 38% one.
SCALE_LIMIT = 100
LABEL_WRAP = 20
HEIGHT_RATIO = 0.62
ROW_SHARES = [len(SEX) + 1, len(AGE) + 1]

fig, (ax_sex, ax_age) = style.figure(
    nrows=2, height_ratio=HEIGHT_RATIO, gridspec_kw={"height_ratios": ROW_SHARES}
)
sex_title = bar_panel(ax_sex, SEX, SCALE_LIMIT, SEX_TITLE, LABEL_WRAP)
age_title = bar_panel(ax_age, AGE, SCALE_LIMIT, AGE_TITLE, LABEL_WRAP)
emphasis(ax_age, AVERAGE_CAPTION, AVERAGE_AGE, AVERAGE_POSITION)
align_titles(fig, [(ax_sex, sex_title), (ax_age, age_title)])
style.save(fig, OUT)
