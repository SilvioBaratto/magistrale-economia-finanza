"""GDB 05, slide 15: qualitative profile of the private client (AIPB), six pairs of attributes."""

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb05 import DEEP_BLUE

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-05/fig04.png")


@dataclass(frozen=True)
class Pair:
    """A pair of opposite attributes joined by a double arrow.

    ``position`` is where the profile falls on the arrow, from -2.5 (bottom end) to 2.5 (top end).
    The notes are written in smaller type under the name of the attribute they qualify.
    """

    top: str
    bottom: str
    position: float
    top_note: str = ""
    bottom_note: str = ""


FINANCE_NOTE = "(in materia\nfinanziaria)"
# Positions are read from the slide, which has no numeric scale: they are only approximate.
PAIRS = [
    Pair("Uomo", "Donna", 1.3),
    Pair("Giovane", "Maturo", -0.7),
    Pair("Tradizionale", "Innovativo", -0.4),
    Pair("Di cultura\nelevata", "Di cultura\nmodesta", 1.2),
    Pair("Competente", "Non\ncompetente", 1.0, FINANCE_NOTE, FINANCE_NOTE),
    Pair("Conservare\ncapitale", "Incrementare\ncapitale", -0.6),
]
# The slide draws a second, dark blue point on the last pair, joined to the profile line.
SECOND_POINT = 0.9
SECOND_POINT_FROM = 4

# Qualitative scale: one, two or three pluses on each side of the neutral line.
SCALE_LABELS = ["+++", "++", "+", "+", "++", "+++"]
SCALE_TICKS = [2.5, 1.5, 0.5, -0.5, -1.5, -2.5]
ARROW_END = 2.5
AXIS_X = -0.8
X_RANGE = (-0.95, 5.6)
Y_RANGE = (-3.5, 3.5)

LABEL_SIZE = 8.5
NOTE_SIZE = 8
LINE_FACTOR = 1.2
LABEL_GAP_POINTS = 4
ARROW_WIDTH = 1.6
ARROW_HEAD = 7
MARK_SIZE = 7
LINE_WIDTH = 0.9
GUIDE_STYLE = (0, (2.5, 2))
GUIDE_WIDTH = 0.8
AXIS_STYLE = ":"
HEIGHT_RATIO = 0.62
POINTS = "offset points"
NOTE_WEIGHT = "normal"
NAME_WEIGHT = "bold"
SQUARE_MARKER = "s"
# The squares must sit above the profile line they mark.
PROFILE_LINE_Z = 2
PROFILE_MARK_Z = 3


def stacked(pair, above):
    """Texts of an end of the arrow, from the one nearest the arrow to the farthest, with sizes.

    The slide writes the name first and the note under it, so at the top end the note is the
    nearest to the arrow and at the bottom end the name is.
    """
    name, note = (pair.top, pair.top_note) if above else (pair.bottom, pair.bottom_note)
    items = [(note, NOTE_SIZE, NOTE_WEIGHT), (name, LABEL_SIZE, NAME_WEIGHT)]
    ordered = items if above else items[::-1]
    return [item for item in ordered if item[0]]


def write_end(ax, x, pair, above):
    """Write the name and the notes of one end of an arrow, stacked away from the arrow."""
    sign = 1 if above else -1
    offset = LABEL_GAP_POINTS
    for text, size, weight in stacked(pair, above):
        ax.annotate(
            text,
            xy=(x, sign * ARROW_END),
            xytext=(0, sign * offset),
            textcoords=POINTS,
            ha="center",
            va="bottom" if above else "top",
            fontsize=size,
            fontweight=weight,
            color=style.DARK,
            linespacing=LINE_FACTOR,
        )
        offset += (text.count("\n") + 1) * size * LINE_FACTOR


def draw_arrows(ax):
    """Draw the double arrow of each pair and the names of its two ends."""
    for x, pair in enumerate(PAIRS):
        ax.annotate(
            "",
            xy=(x, ARROW_END),
            xytext=(x, -ARROW_END),
            arrowprops={
                "arrowstyle": "<|-|>",
                "color": style.GREY,
                "linewidth": ARROW_WIDTH,
                "shrinkA": 0,
                "shrinkB": 0,
                "mutation_scale": ARROW_HEAD,
            },
        )
        write_end(ax, x, pair, above=True)
        write_end(ax, x, pair, above=False)


def draw_profile(ax):
    """Draw the line and the squares of the profile, and the second point of the last pair."""
    columns = range(len(PAIRS))
    heights = [pair.position for pair in PAIRS]
    ax.plot(columns, heights, color=style.RED, linewidth=LINE_WIDTH, zorder=PROFILE_LINE_Z)
    ax.plot(
        columns,
        heights,
        SQUARE_MARKER,
        color=style.RED,
        markersize=MARK_SIZE,
        zorder=PROFILE_MARK_Z,
    )
    last = len(PAIRS) - 1
    start = (SECOND_POINT_FROM, PAIRS[SECOND_POINT_FROM].position)
    ax.plot([start[0], last], [start[1], SECOND_POINT], color=DEEP_BLUE, linewidth=LINE_WIDTH)
    ax.plot(
        last,
        SECOND_POINT,
        SQUARE_MARKER,
        color=DEEP_BLUE,
        markersize=MARK_SIZE,
        zorder=PROFILE_MARK_Z,
    )


def draw_scale(ax):
    """Draw the dotted axis with its pluses and the dashed line of the neutral level."""
    ax.set_xlim(*X_RANGE)
    ax.set_ylim(*Y_RANGE)
    ax.set_xticks([])
    ax.set_yticks(SCALE_TICKS)
    ax.set_yticklabels(SCALE_LABELS, fontsize=LABEL_SIZE)
    ax.tick_params(left=False)
    ax.spines["left"].set_position(("data", AXIS_X))
    ax.spines["left"].set_linestyle(AXIS_STYLE)
    ax.spines["bottom"].set_visible(False)
    ax.hlines(0, AXIS_X, X_RANGE[1], color=style.GREY, linestyle=GUIDE_STYLE, linewidth=GUIDE_WIDTH)


fig, ax = style.figure(height_ratio=HEIGHT_RATIO)
draw_scale(ax)
draw_arrows(ax)
draw_profile(ax)
style.save(fig, OUT)
