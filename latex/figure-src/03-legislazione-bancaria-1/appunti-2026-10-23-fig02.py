"""Appunti LEGB-1 2026-10-23: a BCC's detached office and the continuity it can create.

Rebuilt from the audio, not the slide. The lecturer continues the map of the first figure: a
detached office ("sede distaccata") opens in a commune with no territorial continuity and covers it
together with the bordering communes; a branch opened next to the detached office then adds the
communes marked "3", which join the two areas.

Where the detached office sits, and the width of the gap, are drawing choices: the audio fixes
neither.
"""
import importlib.util
from pathlib import Path

SHARED_PATH = Path(__file__).with_name("appunti-2026-10-23-fig01.py")


def load_shared_map():
    """Load the first figure's module, whose hyphenated name rules out a plain import."""
    spec = importlib.util.spec_from_file_location("bcc_competence_map", SHARED_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bcc_map = load_shared_map()
style = bcc_map.style

OUT = str(style.REPO / "obsidian/03-Legislazione-Bancaria-1/appunti/figure/2026-10-23-fig02.png")

DETACHED_OFFICE = bcc_map.Office((4, 0), "sede\ndist.")
BRANCH_FROM_DETACHED = bcc_map.Office((3, 0), "succ.\n3", "3")
BEFORE = bcc_map.OFFICES + (DETACHED_OFFICE,)
AFTER = BEFORE + (BRANCH_FROM_DETACHED,)
PANEL_TITLES = ("Sede distaccata", "Succursale dalla sede distaccata")
HEIGHT_RATIO = 0.38


def touches(first: set, second: set) -> bool:
    """Tell whether two areas share or border at least one commune."""
    return any(commune in second or bcc_map.neighbours(commune) & second for commune in first)


def main() -> None:
    """Draw the two steps and check them against the lecturer's description."""
    original = bcc_map.area(bcc_map.OFFICES)
    detached = bcc_map.area((DETACHED_OFFICE,))
    assert not touches(original, detached)
    assert BRANCH_FROM_DETACHED.commune in bcc_map.neighbours(DETACHED_OFFICE.commune)
    assert touches(original, detached | bcc_map.area((BRANCH_FROM_DETACHED,)))

    fig, axes = style.figure(ncols=len(PANEL_TITLES), height_ratio=HEIGHT_RATIO)
    for panel, offices, title in zip(axes, (BEFORE, AFTER), PANEL_TITLES):
        bcc_map.draw_map(panel, offices, bcc_map.area(AFTER), title)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
