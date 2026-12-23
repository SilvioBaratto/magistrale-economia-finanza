"""Shapes that the GDB chapter 07 figures need and ``modello_schemi`` does not offer.

The pyramid of controls and the fulcrum of the risk appetite framework have slanted sides, so a
text box cannot be checked against a rectangle: ``TriangleSlice`` knows the sides, and
``SchemeDiagram`` registers it with the same fit check as every other shape. The module also draws
the curly brace that marks the control levels.

The scripts add ``latex/figure-src`` to ``sys.path`` before importing this module, so ``style`` and
``modello_schemi`` are found as in every other figure script.
"""

from dataclasses import dataclass

from matplotlib.patches import PathPatch, Polygon
from matplotlib.path import Path as CurvePath

import style
from modello_schemi import LINE_WIDTH, TEXT_PADDING, WHITE, Z_ARROW, Z_SHAPE, Block, Diagram, Shape

NO_FILL = "none"
LINE_GAP = 0.02
BRACE_DEPTH = 0.07
BRACE_TIP = 0.07
BRACE_ROUND = 0.05
# One code per vertex of the brace: the top hook, the stem, the tip and the bottom hook.
BRACE_CODES = [
    CurvePath.MOVETO,
    CurvePath.CURVE3,
    CurvePath.CURVE3,
    CurvePath.LINETO,
    CurvePath.CURVE3,
    CurvePath.CURVE3,
    CurvePath.CURVE3,
    CurvePath.CURVE3,
    CurvePath.LINETO,
    CurvePath.CURVE3,
    CurvePath.CURVE3,
]


def lines(text, **options):
    """Split a text into one block per line, so that the fit check looks at each line on its own.

    Args:
        text: Lines separated by newlines.
        **options: ``Block`` options shared by all the lines (weight, size, colour).

    Returns:
        One ``Block`` per line, stacked with a small gap.
    """
    return [Block(line, space_before=LINE_GAP, **options) for line in text.split("\n")]


@dataclass(frozen=True)
class TriangleGeometry:
    """An isosceles triangle with the apex up, of which the pyramid bands are slices.

    Attributes:
        cx: Horizontal position of the axis.
        apex_y: Height of the apex.
        half_slope: Half-width gained for every inch below the apex.
    """

    cx: float
    apex_y: float
    half_slope: float

    def half_width(self, y):
        """Half-width of the triangle at a given height."""
        return (self.apex_y - y) * self.half_slope

    def corners(self, y_top, y_bottom):
        """Corners of the slice between two heights, from the top left going clockwise."""
        top, bottom = self.half_width(y_top), self.half_width(y_bottom)
        return [
            (self.cx - top, y_top),
            (self.cx + top, y_top),
            (self.cx + bottom, y_bottom),
            (self.cx - bottom, y_bottom),
        ]


class TriangleSlice(Shape):
    """A horizontal slice of a triangle: a text box fits when it stays between the slanted sides."""

    def __init__(self, geometry, y_top, y_bottom):
        half_bottom = geometry.half_width(y_bottom)
        super().__init__(geometry.cx - half_bottom, y_bottom, 2 * half_bottom, y_top - y_bottom)
        self.geometry = geometry

    def contains(self, x0, y0, x1, y1):
        """Tell whether a text box, given by its corners, sits inside the slice with some margin."""
        if y0 < self.bottom + TEXT_PADDING or y1 > self.top - TEXT_PADDING:
            return False
        # The sides close in towards the apex, so the top edge of the box is the one that limits it.
        reach = max(self.geometry.cx - x0, x1 - self.geometry.cx)
        return reach + TEXT_PADDING <= self.geometry.half_width(y1)


class SchemeDiagram(Diagram):
    """A ``Diagram`` that also draws polygons, triangle slices and braces."""

    def polygon(self, points, *, face=WHITE, edge=style.BLUE):
        """Draw a filled polygon; it holds no text, so pair it with ``region`` or ``text_zone``."""
        self.ax.add_patch(
            Polygon(
                points,
                closed=True,
                facecolor=face,
                edgecolor=edge,
                linewidth=LINE_WIDTH,
                zorder=Z_SHAPE,
            )
        )

    def draw_slice(self, geometry, y_top, y_bottom, *, face=WHITE, edge=style.BLUE):
        """Draw the slice of a triangle between two heights."""
        self.polygon(geometry.corners(y_top, y_bottom), face=face, edge=edge)

    def text_zone(self, geometry, y_top, y_bottom):
        """Return an invisible slice of a triangle that holds text.

        The text of a band that ends in the apex sits in its lower part, where the band is wide
        enough, so the zone can be smaller than the slice that is drawn.
        """
        return self._register(TriangleSlice(geometry, y_top, y_bottom))

    def brace(self, x, y_bottom, y_top):
        """Draw a curly brace whose tip points to the right, from ``y_bottom`` to ``y_top``."""
        middle = (y_top + y_bottom) / 2
        near, tip = x + BRACE_DEPTH, x + BRACE_DEPTH + BRACE_TIP
        points = [
            (x, y_top),
            (near, y_top),
            (near, y_top - BRACE_ROUND),
            (near, middle + BRACE_ROUND),
            (near, middle),
            (tip, middle),
            (near, middle),
            (near, middle - BRACE_ROUND),
            (near, y_bottom + BRACE_ROUND),
            (near, y_bottom),
            (x, y_bottom),
        ]
        outline = PathPatch(
            CurvePath(points, BRACE_CODES),
            facecolor=NO_FILL,
            edgecolor=style.DARK,
            linewidth=LINE_WIDTH,
            zorder=Z_ARROW,
        )
        self.ax.add_patch(outline)
