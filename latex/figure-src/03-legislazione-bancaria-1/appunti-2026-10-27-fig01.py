"""Appunti LEGB-1 2026-10-27: market shares of the cooperative banks in Veneto by segment.

Rebuilt from the audio, not the slide. The guest speaker calls these figures estimates and
reads the Italian share only for loans overall and for consumer households.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = style.REPO / "obsidian/03-Legislazione-Bancaria-1/appunti/figure/2026-10-27-fig01.png"

# Label, share in Veneto (%), share in Italy (%) or None when the speaker did not give it.
SEGMENTS = (
    ("Impieghi", 16.0, 8.0),
    ("Famiglie consumatrici", 20.0, 10.0),
    ("Microimprese", 30.0, None),
    ("Piccole imprese", 32.0, None),
    ("Grandi imprese", 14.7, None),
    ("Mutui casa", 18.0, None),
    ("Depositi totali", 16.0, None),
    ("Conti correnti", 20.0, None),
)
HEIGHT_RATIO = 0.72
BAR_HEIGHT = 0.38
VALUE_GAP = 0.4
VALUE_FONT_SIZE = 8
AXIS_MARGIN = 4.0


def italian_percent(value: float) -> str:
    """Format a share the way the text writes it, with a decimal comma."""
    return f"{value:g}".replace(".", ",") + "%"


def draw_bar(axes, y: float, value: float, colour: str, legend_label=None) -> None:
    """Draw one horizontal bar with its value written at the end."""
    axes.barh(y, value, BAR_HEIGHT, color=colour, label=legend_label)
    text = italian_percent(value)
    axes.text(value + VALUE_GAP, y, text, va="center", fontsize=VALUE_FONT_SIZE)


def draw_shares(axes, rows) -> None:
    """Draw the Veneto share of each row, paired with the Italian one where known.

    Args:
        axes: Target matplotlib axes.
        rows: Tuples of label, Veneto share and Italian share (None when unknown). Legend
            entries come from the first row, so it must carry both shares when a legend
            is wanted.
    """
    for position, (_, veneto, italy) in enumerate(rows):
        is_first = position == 0
        offset = 0.0 if italy is None else BAR_HEIGHT / 2
        draw_bar(axes, position - offset, veneto, style.BLUE, "Veneto" if is_first else None)
        if italy is not None:
            label = "Italia" if is_first else None
            draw_bar(axes, position + offset, italy, style.GREY, label)
    axes.set_yticks(range(len(rows)), [label for label, _, _ in rows])
    axes.invert_yaxis()
    axes.set_xlim(0, max(veneto for _, veneto, _ in rows) + AXIS_MARGIN)
    axes.set_xlabel("quota di mercato delle BCC (%)")


def main() -> None:
    """Draw the segment shares and save the figure."""
    fig, axes = style.figure(height_ratio=HEIGHT_RATIO)
    draw_shares(axes, SEGMENTS)
    axes.legend(loc="lower right")
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
