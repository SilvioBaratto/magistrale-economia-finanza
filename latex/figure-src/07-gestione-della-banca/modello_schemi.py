"""Block-and-arrow toolkit shared by the GDB chapter 06 figures.

The canvas is as wide as a page figure and its data units are inches, so a font size in points maps
directly onto the size of a box. ``Diagram.save`` refuses to write a figure whose text spills out of
the shape that holds it: that defect is invisible in the editor and obvious once the build scales
the figure to the width of the page.

The scripts add ``latex/figure-src`` to ``sys.path`` before importing this module, so ``style`` is
found as in every other figure script.
"""

import textwrap
from abc import ABC, abstractmethod
from dataclasses import dataclass, field

import numpy as np
from matplotlib.colors import LinearSegmentedColormap, to_hex, to_rgb
from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon, Rectangle

import style

CANVAS_WIDTH = style.WIDTH_IN
EDGE_MARGIN = 0.04
BODY_SIZE = 8.5
HEAD_SIZE = 9.5
LINE_SPACING = 1.2
LINE_WIDTH = 0.9
ARROW_HEAD_SIZE = 11
CORNER_RADIUS = 0.05
TEXT_PADDING = 0.04
LEFT_INSET = 0.08
TOP_INSET = 0.07
BLOCK_GAP = 0.05
ELLIPSE_FILL_LIMIT_SQUARED = 0.9
MARK_SIZE = 0.08
MARK_WIDTH = 1.6
# Proportions of the marks, as shares of the half-size of the mark.
TICK_ELBOW_X = 0.3
TICK_ELBOW_DROP = 0.7
CROSS_SCALE = 0.8
GRADIENT_STEPS = 256
DASH_PATTERN = (0, (2.5, 1.8))
OK_GREEN = "#2E7D32"
WHITE = "white"

CENTER = "center"
LEFT = "left"
TOP = "top"

Z_BAND = 0
Z_SHAPE = 1
Z_ARROW = 2
Z_TEXT = 3


def tint(color, share):
    """Blend a colour with white.

    Args:
        color: Any matplotlib colour.
        share: Part of the colour that is kept, from 0 (white) to 1 (the colour itself).

    Returns:
        The blended colour as a hex string.
    """
    return to_hex([share * channel + (1 - share) for channel in to_rgb(color)])


def wrap(text, width):
    """Break a paragraph into lines of at most ``width`` characters."""
    return textwrap.fill(text, width)


@dataclass(frozen=True)
class Block:
    """One paragraph written inside a shape."""

    text: str
    weight: str = "normal"
    size: float = BODY_SIZE
    color: str = style.DARK
    space_before: float = BLOCK_GAP


@dataclass
class Shape(ABC):
    """A region of the canvas, and the texts that must stay inside it.

    Subclasses decide what "inside" means by implementing ``contains``, so a new kind of shape
    needs no change here.
    """

    x: float
    y: float
    w: float
    h: float
    texts: list = field(default_factory=list)

    @property
    def cx(self):
        """Horizontal centre."""
        return self.x + self.w / 2

    @property
    def cy(self):
        """Vertical centre."""
        return self.y + self.h / 2

    @property
    def left(self):
        """Left edge."""
        return self.x

    @property
    def right(self):
        """Right edge."""
        return self.x + self.w

    @property
    def bottom(self):
        """Bottom edge."""
        return self.y

    @property
    def top(self):
        """Top edge."""
        return self.y + self.h

    @abstractmethod
    def contains(self, x0, y0, x1, y1):
        """Tell whether a text box, given by its corners, sits inside the shape with some margin."""


class RectShape(Shape):
    """A rectangle: a text box fits when it clears every side by the text padding."""

    def contains(self, x0, y0, x1, y1):
        """Tell whether a text box, given by its corners, sits inside the shape with some margin."""
        return (
            x0 >= self.left + TEXT_PADDING
            and x1 <= self.right - TEXT_PADDING
            and y0 >= self.bottom + TEXT_PADDING
            and y1 <= self.top - TEXT_PADDING
        )


class EllipseShape(Shape):
    """An ellipse: a text box fits when its corners stay near the middle of the ellipse."""

    def contains(self, x0, y0, x1, y1):
        """Tell whether a text box, given by its corners, sits inside the shape with some margin."""
        corners = [(x0, y0), (x0, y1), (x1, y0), (x1, y1)]
        return all(self._distance_squared(x, y) <= ELLIPSE_FILL_LIMIT_SQUARED for x, y in corners)

    def _distance_squared(self, x, y):
        """Squared distance of a point from the centre, in units of the ellipse semi-axes."""
        return ((x - self.cx) / (self.w / 2)) ** 2 + ((y - self.cy) / (self.h / 2)) ** 2


class Diagram:
    """A canvas in inches on which boxes, ellipses, texts and arrows are placed."""

    def __init__(self, height):
        self.height = height
        self.fig, self.ax = style.figure(figsize=(CANVAS_WIDTH, height), constrained_layout=False)
        self.ax.set_position([0, 0, 1, 1])
        self._fit_axes_to_canvas()
        self.ax.axis("off")
        self.renderer = self.fig.canvas.get_renderer()
        self._shapes = []
        # Free labels must clear the page margin, so the canvas is checked like any other shape.
        inset = EDGE_MARGIN - TEXT_PADDING
        self._canvas = RectShape(inset, inset, CANVAS_WIDTH - 2 * inset, height - 2 * inset)

    def band(self, x, y, w, h, face):
        """Draw a flat coloured background rectangle."""
        self.ax.add_patch(Rectangle((x, y), w, h, facecolor=face, edgecolor="none", zorder=Z_BAND))

    def rect(self, x, y, w, h, *, face=WHITE, edge=style.BLUE, dashed=False, edge_width=LINE_WIDTH):
        """Draw a rounded rectangle and return it as a shape that can hold text."""
        inner = FancyBboxPatch(
            (x + CORNER_RADIUS, y + CORNER_RADIUS),
            w - 2 * CORNER_RADIUS,
            h - 2 * CORNER_RADIUS,
            boxstyle=f"round,pad={CORNER_RADIUS},rounding_size={CORNER_RADIUS}",
            facecolor=face,
            edgecolor=edge,
            linewidth=edge_width,
            linestyle=DASH_PATTERN if dashed else "solid",
            zorder=Z_SHAPE,
        )
        self.ax.add_patch(inner)
        return self._register(RectShape(x, y, w, h))

    def ellipse(self, cx, cy, w, h, *, face=WHITE, edge=style.BLUE, edge_width=LINE_WIDTH):
        """Draw an ellipse and return it as a shape that can hold text."""
        self.ax.add_patch(
            Ellipse(
                (cx, cy),
                w,
                h,
                facecolor=face,
                edgecolor=edge,
                linewidth=edge_width,
                zorder=Z_SHAPE,
            )
        )
        return self._register(EllipseShape(cx - w / 2, cy - h / 2, w, h))

    def region(self, x, y, w, h):
        """Return an invisible rectangle that holds text, to split a box into columns or bands."""
        return self._register(RectShape(x, y, w, h))

    def write(self, shape, blocks, *, align=CENTER, anchor=CENTER):
        """Stack text blocks one under the other inside a shape.

        Args:
            shape: The shape that holds the text.
            blocks: ``Block`` paragraphs, from the first to the last.
            align: ``CENTER`` or ``LEFT``, for the lines of each paragraph and the paragraph itself.
            anchor: ``CENTER`` centres the stack vertically, ``TOP`` starts under the top edge.
        """
        x = shape.cx if align == CENTER else shape.left + LEFT_INSET
        artists = [self._text(x, block, align) for block in blocks]
        heights = [self._height(artist) for artist in artists]
        gaps = [block.space_before for block in blocks[1:]]
        total = sum(heights) + sum(gaps)
        y = shape.cy + total / 2 if anchor == CENTER else shape.top - TOP_INSET
        for artist, height, gap in zip(artists, heights, [0] + gaps):
            y -= gap
            artist.set_position((x, y))
            y -= height
        shape.texts.extend(artists)

    def label(self, x, y, text, *, size=BODY_SIZE, weight="normal", color=style.DARK):
        """Write a free label centred on a point."""
        artist = self.ax.text(
            x,
            y,
            text,
            fontsize=size,
            fontweight=weight,
            color=color,
            ha="center",
            va="center",
            multialignment="center",
            linespacing=LINE_SPACING,
            zorder=Z_TEXT,
        )
        self._canvas.texts.append(artist)
        return artist

    def arrow(self, points, *, color=style.DARK, head=True):
        """Draw a polyline, with the arrow head on its last segment."""
        corners = points[:-1] if head else points
        if len(corners) > 1:
            xs, ys = zip(*corners)
            self.ax.plot(
                xs, ys, color=color, linewidth=LINE_WIDTH, solid_capstyle="butt", zorder=Z_ARROW
            )
        if head:
            self.ax.annotate(
                "",
                xy=points[-1],
                xytext=points[-2],
                zorder=Z_ARROW,
                arrowprops=dict(
                    arrowstyle="-|>",
                    color=color,
                    linewidth=LINE_WIDTH,
                    shrinkA=0,
                    shrinkB=0,
                    mutation_scale=ARROW_HEAD_SIZE,
                ),
            )

    def gradient_arrow(self, start, tip, y, height, head_length, stops):
        """Draw a horizontal block arrow filled with a colour gradient.

        Args:
            start: Left end of the arrow, in canvas inches.
            tip: Right end of the arrow, where the head points.
            y: Bottom edge of the arrow.
            height: Thickness of the arrow body and of its head.
            head_length: Horizontal length of the triangular head.
            stops: ``(position, colour)`` pairs, with positions from 0 (start) to 1 (tip).
        """
        neck = tip - head_length
        outline = Polygon(
            [
                (start, y),
                (neck, y),
                (tip, y + height / 2),
                (neck, y + height),
                (start, y + height),
            ],
            closed=True,
            facecolor="none",
            edgecolor="none",
        )
        self.ax.add_patch(outline)
        colors = LinearSegmentedColormap.from_list("gradient_arrow", stops, N=GRADIENT_STEPS)
        image = self.ax.imshow(
            np.linspace(0, 1, GRADIENT_STEPS).reshape(1, -1),
            cmap=colors,
            aspect="auto",
            extent=(start, tip, y, y + height),
        )
        image.set_clip_path(outline)
        # imshow rescales the axes to the image, which would crop the diagram.
        self._fit_axes_to_canvas()

    def tick(self, x, y):
        """Draw a green check mark centred on a point."""
        half_size = MARK_SIZE
        self.ax.plot(
            [x - half_size, x - TICK_ELBOW_X * half_size, x + half_size],
            [y, y - TICK_ELBOW_DROP * half_size, y + half_size],
            color=OK_GREEN,
            linewidth=MARK_WIDTH,
            solid_capstyle="round",
            zorder=Z_ARROW,
        )

    def cross(self, x, y):
        """Draw a red cross centred on a point."""
        half_size = CROSS_SCALE * MARK_SIZE
        for sign in (1, -1):
            self.ax.plot(
                [x - half_size, x + half_size],
                [y - sign * half_size, y + sign * half_size],
                color=style.RED,
                linewidth=MARK_WIDTH,
                solid_capstyle="round",
                zorder=Z_ARROW,
            )

    def save(self, path):
        """Check that every text fits its shape, then write the PNG and the vector PDF."""
        self._check_fit()
        return style.save(self.fig, path)

    def _fit_axes_to_canvas(self):
        self.ax.set_xlim(0, CANVAS_WIDTH)
        self.ax.set_ylim(0, self.height)

    def _register(self, shape):
        self._shapes.append(shape)
        return shape

    def _text(self, x, block, align):
        return self.ax.text(
            x,
            0,
            block.text,
            fontsize=block.size,
            fontweight=block.weight,
            color=block.color,
            ha=align,
            va="top",
            multialignment=align,
            linespacing=LINE_SPACING,
            zorder=Z_TEXT,
        )

    def _extent(self, artist):
        """Return the text box as (x0, y0, x1, y1) in canvas inches."""
        inverse = self.ax.transData.inverted()
        (x0, y0), (x1, y1) = inverse.transform(artist.get_window_extent(self.renderer).get_points())
        return x0, y0, x1, y1

    def _height(self, artist):
        _, y0, _, y1 = self._extent(artist)
        return y1 - y0

    def _check_fit(self):
        crowded = [
            artist.get_text().replace("\n", " / ")
            for shape in self._shapes + [self._canvas]
            for artist in shape.texts
            if not shape.contains(*self._extent(artist))
        ]
        if crowded:
            raise ValueError("text does not fit its shape: " + "; ".join(crowded))
