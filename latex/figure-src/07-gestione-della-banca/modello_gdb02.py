"""Flow diagram for the GDB chapter 02 figures: dashed arrows and italic flow captions.

``modello_schemi.Diagram`` draws only solid arrows and upright labels, while a flow scheme must tell
payments (dashed) from transfers of assets (solid) and name each flow in italics. ``FlowDiagram``
adds those two primitives without touching the shared module.
"""

import math

import style
from modello_schemi import (
    ARROW_HEAD_SIZE,
    BODY_SIZE,
    CENTER,
    DASH_PATTERN,
    LINE_SPACING,
    LINE_WIDTH,
    Z_ARROW,
    Z_TEXT,
    Diagram,
)

POINTS_PER_INCH = 72
# Matplotlib draws the "-|>" head 0.4 times the mutation scale long. The dashed shaft stops there so
# that its end does not stick out on both sides of the pointed tip.
HEAD_LENGTH_RATIO = 0.4
HEAD_LENGTH = HEAD_LENGTH_RATIO * ARROW_HEAD_SIZE / POINTS_PER_INCH
ITALIC = "italic"
BOLD_WEIGHT = "bold"
NORMAL_WEIGHT = "normal"


def shorten_last_segment(points, length):
    """Move the last point back along the last segment, towards the one before it.

    Args:
        points: The vertices of a polyline, at least two.
        length: How far to move the end back, in the units of the points.

    Returns:
        The vertices with the last one moved.
    """
    (x0, y0), (x1, y1) = points[-2], points[-1]
    share = length / math.hypot(x1 - x0, y1 - y0)
    return list(points[:-1]) + [(x1 - (x1 - x0) * share, y1 - (y1 - y0) * share)]


class FlowDiagram(Diagram):
    """A ``Diagram`` that can also draw dashed arrows and italic captions."""

    def dashed_arrow(self, points, *, color=style.DARK):
        """Draw a dashed polyline whose last segment ends in an arrow head."""
        shaft = shorten_last_segment(points, HEAD_LENGTH)
        xs, ys = zip(*shaft)
        self.ax.plot(
            xs,
            ys,
            color=color,
            linewidth=LINE_WIDTH,
            linestyle=DASH_PATTERN,
            solid_capstyle="butt",
            zorder=Z_ARROW,
        )
        self.arrow([shaft[-1], points[-1]], color=color)

    def caption(self, x, y, text, *, size=BODY_SIZE, color=style.DARK):
        """Write an italic label centred on a point, to name a flow."""
        artist = self.ax.text(
            x,
            y,
            text,
            fontsize=size,
            fontstyle=ITALIC,
            color=color,
            ha=CENTER,
            va=CENTER,
            multialignment=CENTER,
            linespacing=LINE_SPACING,
            zorder=Z_TEXT,
        )
        self._canvas.texts.append(artist)
        return artist
