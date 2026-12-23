"""GDB 05, slide 19: length of service in the role and professional certifications (AIPB, 2016)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb05 import align_titles, bar_panel, emphasis, percent_bars

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig08.png")

SERVICE_TITLE = "Anzianità nel ruolo"
SERVICE = percent_bars(
    [
        ("Da 20 anni o più", 36),
        ("Da 16 a 19 anni", 27),
        ("Da 10 a 15 anni", 25),
        ("Da 6 a 9 anni", 8),
        ("Da 3 a 5 anni", 3),
        ("Da 1 a 2 anni", 1),
        ("Meno di un anno", 0),
    ]
)
AVERAGE_CAPTION = "Anzianità media"
AVERAGE_SERVICE = "18 anni"
AVERAGE_POSITION = (0.8, 0.3)

CERTIFICATIONS_TITLE = "Certificazioni professionali"
# More than one certification per person is possible, so these shares are not meant to add up.
CERTIFICATIONS = percent_bars(
    [
        ("EFPA livello I (DEFS)", 6),
        ("EFPA livello II (EFA)", 8),
        ("EFPA livello III (EFP)", 1),
        ("Certificazione AIPB", 44),
        ("Certificazione ABI", 20),
        ("Altre certificazioni", 29),
    ]
)

SCALE_LIMIT = 50
LABEL_WRAP = 26
HEIGHT_RATIO = 0.66
ROW_SHARES = [len(SERVICE) + 1, len(CERTIFICATIONS) + 1]

fig, (ax_service, ax_certifications) = style.figure(
    nrows=2, height_ratio=HEIGHT_RATIO, gridspec_kw={"height_ratios": ROW_SHARES}
)
service_title = bar_panel(ax_service, SERVICE, SCALE_LIMIT, SERVICE_TITLE, LABEL_WRAP)
certifications_title = bar_panel(
    ax_certifications, CERTIFICATIONS, SCALE_LIMIT, CERTIFICATIONS_TITLE, LABEL_WRAP
)
emphasis(ax_service, AVERAGE_CAPTION, AVERAGE_SERVICE, AVERAGE_POSITION)
align_titles(fig, [(ax_service, service_title), (ax_certifications, certifications_title)])
style.save(fig, OUT)
