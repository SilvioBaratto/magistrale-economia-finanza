"""PFA 09, slide 43: qualitative rate paths for which an IRS (sharp rise) or a cap (gradual rise) is suited."""
import sys
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import style
from matplotlib.axes import Axes
from scipy.interpolate import UnivariateSpline

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-09/fig07.png")


class Panel(NamedTuple):
    """One small chart of the slide, traced on the 1334 x 750 render of the slide.

    Attributes:
        title: Text of the box above the chart.
        origin_px: Slide pixel (x, y) where the two axes meet; y grows downward on the slide.
        reference_y_px: Slide pixel row of the horizontal reference line.
        curve_px: Points (x, y) of the rate path in slide pixels, from left to right.
    """

    title: str
    origin_px: tuple[float, float]
    reference_y_px: float
    curve_px: tuple[tuple[float, float], ...]


# The slide draws no scale: curves are traced on the ink, one point every 8 px along x except at the start.
# At the crossing of the reference line the ink is hidden by the line, so the spline smooths those points.
IRS_PANEL = Panel(
    title="IRS: attesa di aumento\nrepentino dei tassi",
    origin_px=(383, 639),
    reference_y_px=576,
    curve_px=(
        (384, 604.0), (386, 600.0), (388, 596.0), (390, 592.0), (392, 589.5), (394, 586.5), (402, 577.0),
        (410, 567.5), (418, 558.0), (426, 549.0), (434, 541.0), (442, 532.5), (450, 525.0), (458, 517.0),
        (466, 511.0), (474, 506.5), (482, 502.0), (490, 500.0), (498, 497.5), (506, 496.5), (514, 495.0),
        (522, 493.0), (530, 491.5), (538, 491.5), (547, 491.5),
    ),
)
CAP_PANEL = Panel(
    title="Cap: attesa di aumento\ngraduale dei tassi",
    origin_px=(733, 636),
    reference_y_px=570,
    curve_px=(
        (736, 613.0), (744, 608.0), (752, 603.5), (760, 599.5), (768, 595.0), (776, 591.0), (784, 587.0),
        (792, 584.0), (800, 581.0), (808, 579.0), (816, 577.0), (824, 575.5), (832, 574.0), (840, 572.0),
        (848, 568.0), (856, 566.0), (864, 563.5), (872, 561.0), (880, 558.0), (888, 555.0), (896, 552.0),
        (904, 549.5), (908, 548.0),
    ),
)

# Length of the two axes in slide pixels, the same in both charts.
AXIS_LENGTH_PX = (175, 185)
# Root-mean-square error of the tracing in slide pixels: the spline may move each point by about this much.
TRACE_NOISE_PX = 0.8
CURVE_POINTS = 300
CURVE_LINE_WIDTH = 1.8
REFERENCE_LINE_WIDTH = 0.9
ARROW_MARKER_SIZE = 5
LABEL_SIZE = 9.5
TITLE_PAD = 8
FIGURE_HEIGHT_RATIO = 0.56
TITLE_BOX = dict(boxstyle="square,pad=0.35", fc="white", ec=style.DARK, lw=0.8)


def smooth_curve(panel: Panel) -> tuple[np.ndarray, np.ndarray]:
    """Return a dense (x, y) pair along the traced rate path, in pixels from the axes origin, y upward.

    Args:
        panel: The chart whose path is smoothed.
    """
    origin_x, origin_y = panel.origin_px
    x = np.array([point[0] - origin_x for point in panel.curve_px], dtype=float)
    y = np.array([origin_y - point[1] for point in panel.curve_px], dtype=float)
    spline = UnivariateSpline(x, y, s=len(x) * TRACE_NOISE_PX**2)
    dense_x = np.linspace(x[0], x[-1], CURVE_POINTS)
    return dense_x, spline(dense_x)


def draw_panel(ax: Axes, panel: Panel) -> None:
    """Draw one chart: the two axes with arrowheads, the reference line and the rate path.

    Args:
        ax: Axes of the chart.
        panel: Title, geometry and traced path of the chart.
    """
    width, height = AXIS_LENGTH_PX
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(panel.title, fontsize=LABEL_SIZE, pad=TITLE_PAD, bbox=TITLE_BOX)
    ax.set_xlabel("Tempo", loc="right", fontsize=LABEL_SIZE)
    ax.set_ylabel("Tassi", loc="top", fontsize=LABEL_SIZE)
    ax.plot(1, 0, ">", color=style.DARK, ms=ARROW_MARKER_SIZE, transform=ax.get_yaxis_transform(), clip_on=False)
    ax.plot(0, 1, "^", color=style.DARK, ms=ARROW_MARKER_SIZE, transform=ax.get_xaxis_transform(), clip_on=False)
    reference_height = panel.origin_px[1] - panel.reference_y_px
    ax.plot([0, width], [reference_height, reference_height], color=style.GREY, lw=REFERENCE_LINE_WIDTH)
    x, y = smooth_curve(panel)
    ax.plot(x, y, color=style.DARK, lw=CURVE_LINE_WIDTH)


def main():
    """Draw the two charts side by side and write the PNG and the PDF."""
    fig, axes = style.figure(1, 2, height_ratio=FIGURE_HEIGHT_RATIO)
    for ax, panel in zip(axes, (IRS_PANEL, CAP_PANEL), strict=True):
        draw_panel(ax, panel)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
