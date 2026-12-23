"""Pictograms and text helpers for the GDB chapter 01 figures.

``modello_schemi`` draws boxes, ellipses and arrows but has no pictogram, no bracket and no way to
set a single word of a paragraph in bold. The slides rely on all three: a crowd of investors, a
brace that groups two boxes, and a bold ``NON`` or ``coincide`` that carries the point of a
sentence. They are added here, on top of ``Diagram``, so that the shared module stays untouched.
"""

import textwrap
from dataclasses import dataclass

from matplotlib.patches import Ellipse, FancyBboxPatch

import style
from modello_schemi import BLOCK_GAP, BODY_SIZE, Z_SHAPE, Block

HEAD_RADIUS = 0.045
NECK_GAP = 0.012
BODY_WIDTH = 0.14
TORSO_HEIGHT = 0.17
BODY_ROUNDING = 0.05
HEAD_DIAMETER = 2 * HEAD_RADIUS
PERSON_HEIGHT = HEAD_DIAMETER + NECK_GAP + TORSO_HEIGHT


def bold_word(word):
    """Mark a word so that it prints in bold inside a paragraph of regular text."""
    return rf"$\mathbf{{{word}}}$"


def balanced_wrap(text, limit):
    """Break a paragraph into the fewest lines that fit ``limit``, and make them even.

    A plain greedy wrap leaves a last line with a single word, which reads badly in a box a few
    words wide; shrinking the width while the line count holds spreads the words evenly.

    Args:
        text: The paragraph.
        limit: Longest line allowed, in characters.

    Returns:
        The paragraph with newlines between the lines.
    """
    count = len(textwrap.wrap(text, limit))
    width = limit
    while width > 1 and len(textwrap.wrap(text, width - 1)) == count:
        width -= 1
    return textwrap.fill(text, width)


@dataclass(frozen=True)
class Paragraph:
    """Running text and the words that the slide prints in bold."""

    text: str
    bold: tuple = ()

    def markup(self, wrap_chars):
        """Wrap the text and then mark the bold words.

        Wrapping comes first because the markup adds characters that take no room on the page,
        and would make the lines break too early.

        Args:
            wrap_chars: Longest line, in characters of the plain text.

        Returns:
            The wrapped text with each bold word marked.
        """
        lines = balanced_wrap(self.text, wrap_chars)
        for word in self.bold:
            lines = lines.replace(word, bold_word(word))
        return lines

    def block(self, wrap_chars, *, size=BODY_SIZE, space_before=BLOCK_GAP):
        """Return the paragraph as a text block for ``Diagram.write``."""
        return Block(self.markup(wrap_chars), size=size, space_before=space_before)


def person(diagram, cx, top, color):
    """Draw a pictogram of a person.

    Args:
        diagram: The ``Diagram`` to draw on.
        cx: Horizontal centre of the pictogram.
        top: Top of the head.
        color: Fill colour.

    Returns:
        The y of the bottom of the pictogram, where an arrow can start.
    """
    head = Ellipse(
        (cx, top - HEAD_RADIUS),
        HEAD_DIAMETER,
        HEAD_DIAMETER,
        facecolor=color,
        edgecolor="none",
        zorder=Z_SHAPE,
    )
    shoulders = top - HEAD_DIAMETER - NECK_GAP
    feet = shoulders - TORSO_HEIGHT
    torso = FancyBboxPatch(
        (cx - BODY_WIDTH / 2 + BODY_ROUNDING, feet + BODY_ROUNDING),
        BODY_WIDTH - 2 * BODY_ROUNDING,
        TORSO_HEIGHT - 2 * BODY_ROUNDING,
        boxstyle=f"round,pad={BODY_ROUNDING},rounding_size={BODY_ROUNDING}",
        facecolor=color,
        edgecolor="none",
        zorder=Z_SHAPE,
    )
    diagram.ax.add_patch(head)
    diagram.ax.add_patch(torso)
    return feet


def bracket(diagram, left, right, top, *, depth, stem):
    """Draw a bracket that groups what lies above it, with a stem pointing at what it leads to.

    Args:
        diagram: The ``Diagram`` to draw on.
        left: x of the left end of the bracket.
        right: x of the right end of the bracket.
        top: y of the two ends, which point up at the grouped boxes.
        depth: How far the horizontal bar hangs below the ends.
        stem: Length of the stem that leaves the middle of the bar.

    Returns:
        The y of the end of the stem.
    """
    bar = top - depth
    middle = (left + right) / 2
    diagram.arrow([(left, top), (left, bar), (right, bar), (right, top)], head=False)
    diagram.arrow([(middle, bar), (middle, bar - stem)], head=False, color=style.DARK)
    return bar - stem
