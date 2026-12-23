"""Appunti LEGB-1 2026-10-23: how a BCC's territorial competence grows one branch at a time.

Rebuilt from the audio, not the slide: the lecturer describes a drawing in three steps. The head
office commune covers every bordering commune; a first branch opens in the bordering commune to the
south-east and adds three communes marked "1"; a second branch opens in a commune already covered
and bordering the first branch, and adds further communes marked "2".

The hexagonal communes and the exact commune of the second branch are drawing choices: the audio
fixes neither. The second figure of the lesson continues the same map and reuses these helpers.
"""
import math
import sys
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from matplotlib.patches import RegularPolygon

OUT = str(style.REPO / "obsidian/03-Legislazione-Bancaria-1/appunti/figure/2026-10-23-fig01.png")

Commune = tuple[int, int]


class Office(NamedTuple):
    """An office on the map.

    Attributes:
        commune: Commune that hosts the office.
        label: Text written inside that commune.
        mark: Number written on the communes the office adds; empty when the lecturer gives none.
    """

    commune: Commune
    label: str
    mark: str = ""


# Axial (column, row) coordinates on a pointy-top hexagonal grid; rows grow southwards.
NEIGHBOUR_STEPS = ((1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1))
HEAD_OFFICE = Office((0, 0), "sede\nlegale")
FIRST_BRANCH = Office((0, 1), "succ.\n1", "1")
SECOND_BRANCH = Office((0, 2), "succ.\n2", "2")
OFFICES = (HEAD_OFFICE, FIRST_BRANCH, SECOND_BRANCH)
PANEL_TITLES = ("Sede legale", "Prima succursale", "Seconda succursale")
WITH_FIRST_BRANCH = 2
COMMUNES_ADDED_BY_FIRST_BRANCH = 3

HEX_SIDES = 6
HEX_RADIUS = 1.0
ROW_HEIGHT = 1.5 * HEX_RADIUS
COLUMN_WIDTH = math.sqrt(3) * HEX_RADIUS
BACKGROUND_COLUMNS = range(-5, 9)
BACKGROUND_ROWS = range(-4, 6)
HEIGHT_RATIO = 0.46
EDGE_WIDTH = 0.7
LABEL_SIZE = 7
LABEL_LINE_SPACING = 1.0
NUMBER_SIZE = 9
MARGIN = 0.15


def neighbours(commune: Commune) -> set[Commune]:
    """Return the communes bordering the given one."""
    return {(commune[0] + step[0], commune[1] + step[1]) for step in NEIGHBOUR_STEPS}


def area(offices: tuple[Office, ...]) -> set[Commune]:
    """Return the area of competence of the given offices: their communes and the bordering ones."""
    hosts = {office.commune for office in offices}
    return hosts.union(*(neighbours(host) for host in hosts))


def added_by_last(offices: tuple[Office, ...]) -> set[Commune]:
    """Return the communes that the last office brings into the area of competence."""
    return area(offices) - area(offices[:-1])


def centre(commune: Commune) -> tuple[float, float]:
    """Return the drawing coordinates of a commune."""
    column, row = commune
    return COLUMN_WIDTH * (column + row / 2), -ROW_HEIGHT * row


def frame(communes: set[Commune]) -> tuple[tuple[float, float], tuple[float, float]]:
    """Return the x and y limits that enclose the communes with a small margin."""
    xs, ys = zip(*(centre(commune) for commune in communes))
    half_width = COLUMN_WIDTH / 2 + MARGIN
    half_height = HEX_RADIUS + MARGIN
    return ((min(xs) - half_width, max(xs) + half_width),
            (min(ys) - half_height, max(ys) + half_height))


def draw_commune(ax, commune: Commune, fill: str) -> None:
    """Draw one commune as a hexagon."""
    ax.add_patch(RegularPolygon(centre(commune), HEX_SIDES, radius=HEX_RADIUS, facecolor=fill,
                                edgecolor=style.GREY, linewidth=EDGE_WIDTH))


def draw_area(ax, offices: tuple[Office, ...]) -> None:
    """Draw the map and shade the communes within competence."""
    for column in BACKGROUND_COLUMNS:
        for row in BACKGROUND_ROWS:
            draw_commune(ax, (column, row), "white")
    for commune in area(offices):
        draw_commune(ax, commune, style.LIGHT)


def draw_offices(ax, offices: tuple[Office, ...]) -> None:
    """Draw and name the communes that host an office."""
    for office in offices:
        draw_commune(ax, office.commune, style.BLUE)
        ax.text(*centre(office.commune), office.label, ha="center", va="center", color="white",
                fontsize=LABEL_SIZE, linespacing=LABEL_LINE_SPACING)


def number_added_communes(ax, offices: tuple[Office, ...]) -> None:
    """Write on each commune the mark of the office that brought it in."""
    hosts = {office.commune for office in offices}
    for count in range(1, len(offices) + 1):
        office = offices[count - 1]
        for commune in added_by_last(offices[:count]) - hosts:
            ax.text(*centre(commune), office.mark, ha="center", va="center", color=style.DARK,
                    fontsize=NUMBER_SIZE)


def draw_map(ax, offices: tuple[Office, ...], window: set[Commune], title: str) -> None:
    """Draw one panel.

    Args:
        ax: Target axes.
        offices: Offices in opening order.
        window: Communes the panel must show, shared by the panels of a figure.
        title: Panel title.
    """
    draw_area(ax, offices)
    draw_offices(ax, offices)
    number_added_communes(ax, offices)
    x_limits, y_limits = frame(window)
    ax.set_xlim(*x_limits)
    ax.set_ylim(*y_limits)
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax.set_title(title)


def main() -> None:
    """Draw the three steps and check them against the lecturer's description."""
    assert len(added_by_last(OFFICES[:WITH_FIRST_BRANCH])) == COMMUNES_ADDED_BY_FIRST_BRANCH
    assert SECOND_BRANCH.commune in area(OFFICES[:WITH_FIRST_BRANCH])
    assert SECOND_BRANCH.commune in neighbours(FIRST_BRANCH.commune)

    fig, axes = style.figure(ncols=len(OFFICES), height_ratio=HEIGHT_RATIO)
    for count, panel in enumerate(axes, start=1):
        draw_map(panel, OFFICES[:count], area(OFFICES), PANEL_TITLES[count - 1])
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
