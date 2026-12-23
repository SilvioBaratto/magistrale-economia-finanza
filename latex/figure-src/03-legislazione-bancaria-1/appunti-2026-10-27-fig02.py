"""Appunti LEGB-1 2026-10-27: market shares of the cooperative banks in their core sectors.

Rebuilt from the audio, not the slide. The speaker also names lodging and food services as a
core sector but reads no share for it, so that sector has no bar.
"""
import importlib.util
from pathlib import Path

SHARED_PATH = Path(__file__).with_name("appunti-2026-10-27-fig01.py")


def load_shared_chart():
    """Load the first figure's module, whose hyphenated name rules out a plain import."""
    spec = importlib.util.spec_from_file_location("bcc_market_shares", SHARED_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


shares = load_shared_chart()
style = shares.style

OUT = style.REPO / "obsidian/03-Legislazione-Bancaria-1/appunti/figure/2026-10-27-fig02.png"

SECTORS = (
    ("Agricoltura, silvicoltura e pesca", 32.6, None),
    ("Imprese artigiane", 32.2, None),
    ("Costruzioni", 27.0, None),
    ("Totale imprese", 16.5, None),
)
HEIGHT_RATIO = 0.36
# A single region has no legend, so the axis label must name it.
AXIS_LABEL = "quota di mercato delle BCC in Veneto (%)"


def main() -> None:
    """Draw the sector shares and save the figure."""
    fig, axes = style.figure(height_ratio=HEIGHT_RATIO)
    shares.draw_shares(axes, SECTORS)
    axes.set_xlabel(AXIS_LABEL)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
