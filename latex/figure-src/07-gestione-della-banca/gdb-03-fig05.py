"""GDB 03, slide 28: customer behaviour before and after COVID-19.

Three channels with the share of customers that used them before and that prefer them after, and
two side figures. The values are the whole percentages printed on the Capgemini infographic.
"""

import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import matplotlib.pyplot as plt
import style
from matplotlib.patches import FancyBboxPatch
from modello_gdb03 import (
    DEEP_BLUE,
    WHITE,
    Level,
    bare_axes,
    draw_segment,
    footnote,
    label_categories,
    level_legend,
    percent,
)
from modello_schemi import tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-03/fig05.png")

CHATBOT_MARK = "*"
CHATBOT_NOTE = f"{CHATBOT_MARK} Dopo il COVID-19: chatbot e voice automatizzati."
BEFORE_GREY_SHARE = 0.55
BAR_THICKNESS = 0.36
BEFORE = Level(
    "Prima del COVID-19: clienti che lo usavano",
    tint(style.GREY, BEFORE_GREY_SHARE),
    style.DARK,
    BAR_THICKNESS,
)
AFTER = Level("Dopo il COVID-19: clienti che lo preferiscono", DEEP_BLUE, WHITE, BAR_THICKNESS)
LEVELS = [BEFORE, AFTER]


@dataclass(frozen=True)
class Channel:
    """A banking channel with the share of customers before and after COVID-19."""

    name: str
    before: int
    after: int


CHANNELS = [
    Channel("Internet banking", 49, 57),
    Channel("App mobile per il banking", 47, 55),
    Channel(f"Chatbot{CHATBOT_MARK}", 15, 21),
]


@dataclass(frozen=True)
class SideFigure:
    """A figure of the infographic that is not part of the before and after comparison."""

    value: int
    text: str


SIDE_FIGURES = [
    SideFigure(
        50, "dei clienti dice che la propria banca primaria è ben collegata ad altre piattaforme"
    ),
    SideFigure(
        30,
        "dei clienti è disposto a passare a Big Tech o a fintech per esperienze "
        "insoddisfacenti con la banca primaria",
    ),
]
FIGURE_HEIGHT = 3.75
CHART_SHARE = 2.4
SIDE_SHARE = 1.1
AREA_ROWS = 2
AREA_COLUMNS = 1
LEGEND_COLUMNS = 1
BAR_START = 0
BAR_OFFSET = 0.2
RIGHT_EDGE = 62
FULL = 1
SIDE_GAP = 0.03
SIDE_PAD = 0.012
SIDE_MIDDLE = 0.5
SIDE_NUMBER_X = 0.03
SIDE_NUMBER_SIZE = 15
SIDE_TEXT_X = 0.15
SIDE_TEXT_SIZE = 8.5
SIDE_WRAP_CHARS = 30
SIDE_FILL_SHARE = 0.25
SIDE_CORNER = 0.02
SIDE_LINE_SPACING = 1.15


def draw_chart(ax):
    """Draw the two bars of each channel, the one before COVID-19 above the one after."""
    for row, channel in enumerate(CHANNELS):
        draw_segment(ax, row - BAR_OFFSET, BAR_START, channel.before, BEFORE)
        draw_segment(ax, row + BAR_OFFSET, BAR_START, channel.after, AFTER)
    ax.set_xlim(BAR_START, RIGHT_EDGE)


def draw_side_box(ax, left, width):
    """Draw the rounded box of a side figure, in axes coordinates."""
    box = FancyBboxPatch(
        (left + SIDE_PAD, SIDE_PAD),
        width - 2 * SIDE_PAD,
        FULL - 2 * SIDE_PAD,
        boxstyle=f"round,pad={SIDE_PAD},rounding_size={SIDE_CORNER}",
        facecolor=tint(style.BLUE, SIDE_FILL_SHARE),
        edgecolor=style.BLUE,
        transform=ax.transAxes,
    )
    ax.add_patch(box)


def write_side_figure(ax, left, side):
    """Write the number on the left of a side figure and its description on the right."""
    ax.text(
        left + SIDE_NUMBER_X,
        SIDE_MIDDLE,
        percent(side.value),
        transform=ax.transAxes,
        va="center",
        fontsize=SIDE_NUMBER_SIZE,
        fontweight="bold",
        color=DEEP_BLUE,
    )
    ax.text(
        left + SIDE_TEXT_X,
        SIDE_MIDDLE,
        textwrap.fill(side.text, SIDE_WRAP_CHARS),
        transform=ax.transAxes,
        va="center",
        fontsize=SIDE_TEXT_SIZE,
        color=style.DARK,
        linespacing=SIDE_LINE_SPACING,
    )


def draw_side_figures(ax):
    """Draw the side figures next to each other across the whole width of the axes."""
    width = (FULL - SIDE_GAP) / len(SIDE_FIGURES)
    for index, side in enumerate(SIDE_FIGURES):
        left = index * (width + SIDE_GAP)
        draw_side_box(ax, left, width)
        write_side_figure(ax, left, side)


# Two sub-figures, because the boxed figures must span the whole width while the bars leave room
# for the channel names on the left.
fig = plt.figure(figsize=(style.WIDTH_IN, FIGURE_HEIGHT), layout="constrained")
chart_area, side_area = fig.subfigures(
    AREA_ROWS, AREA_COLUMNS, height_ratios=[CHART_SHARE, SIDE_SHARE]
)
chart = chart_area.subplots()
side = side_area.subplots()
draw_chart(chart)
label_categories(chart, [channel.name for channel in CHANNELS])
bare_axes(chart)
level_legend(chart, LEVELS, LEGEND_COLUMNS)
side.axis("off")
draw_side_figures(side)
footnote(side_area, CHATBOT_NOTE)
style.save(fig, OUT)
