"""PFA 07, slide 5: share of CFOs who agree or strongly agree with each reason to go public.

The slide prints every value on its bar, so the figure uses them as they are. The slide note on the venture capitalists
("most important exit strategy") is not drawn: the bars are reasons stated by CFOs, not a ranking of exit routes.
"""
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
import modello_quotazione as model

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-07/fig01.png")

# Reasons in the order of the slide, from the most to the least shared; values in percent.
REASONS = (
    ("Creare azioni quotate per acquisizioni future", 59.4),
    ("Stabilire un prezzo di mercato per l'impresa", 51.2),
    ("Migliorare la reputazione dell'impresa", 49.1),
    ("Ampliare la base di proprietà", 45.9),
    ("Consentire ai principali azionisti di diversificare le partecipazioni", 44.1),
    ("Minimizzare il costo del capitale", 42.5),
    ("Consentire ai venture capitalist di uscire", 32.2),
    ("Attirare l'attenzione degli analisti", 29.8),
    ("L'impresa ha esaurito il capitale di private equity", 27.6),
    ("Il debito sta diventando troppo costoso", 14.3),
)

HEIGHT_RATIO = 0.68
X_LIMIT = 70
X_STEP = 10
X_LABEL = "CFO che concordano o concordano fortemente (%)"
# Width in characters at which a reason wraps onto a second line, so the labels keep to about 40% of the width.
LABEL_WRAP = 34
VALUE_LABEL_PADDING = 3


def italian_percent(value: float) -> str:
    """Format a percentage with one decimal and the decimal comma."""
    return f"{value:.1f}".replace(".", ",") + "%"


def draw_reasons(ax) -> None:
    """Draw one bar per reason with its value at the end of the bar and the reason on the left."""
    values = [value for _, value in REASONS]
    bars = model.draw_horizontal_bars(ax, values)
    ax.bar_label(bars, labels=[italian_percent(value) for value in values], padding=VALUE_LABEL_PADDING,
                 fontsize=model.NOTE_SIZE)
    ax.set_yticks(range(len(REASONS)))
    ax.set_yticklabels([textwrap.fill(reason, LABEL_WRAP) for reason, _ in REASONS], fontsize=model.NOTE_SIZE)
    ax.tick_params(axis="y", length=0)


def main() -> None:
    """Draw the figure and write its PNG and PDF."""
    fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
    draw_reasons(ax)
    model.setup_value_axis_x(ax, X_LIMIT, X_STEP, X_LABEL)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
