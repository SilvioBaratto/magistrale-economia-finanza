"""Turn the worked solution of a past written exam back into the paper the student sat.

A solution source carries the whole exam: the data of each exercise in ``abstract`` blocks, every
question in a ``question`` block and the figures of the original under ``figure/<date>/esame/``.
Everything else is the solver's.
"""

from __future__ import annotations

import re

EXAM_BLOCK_KINDS = frozenset({"abstract", "question"})
BLOCK_OPENING = re.compile(r"^>\s*\[!(?P<kind>\w+)\]")
SECTION_HEADING = re.compile(r"^#{2,} ")
QUESTION_HEADING = re.compile(r"^## (?P<question>Domanda \d+)\b.*?(?P<points> \*\([^)]*\)\*)?\s*$")
EXERCISE_HEADING = "# "
EXAM_FIGURE = re.compile(r"^!\[.*\]\([^)\s]*/esame/[^)\s]*\)")
# Layout commands that keep each figure next to the text that cites it.
LAYOUT_COMMANDS = (r"\floatplacement", r"\FloatBarrier")
# The caption of an exam figure already says which "Figura N" it is; a second number would differ.
CAPTIONS_WITHOUT_NUMBER = r"\captionsetup{labelformat=empty}"
# A question starts on the next page unless this much is free, enough for one with a model and a table;
# \filbreak would keep it whole too, but it leaves stray rules when a longtable follows.
ROOM_FOR_A_QUESTION = r"\Needspace{24\baselineskip}"


def blank_paper(body: str) -> str:
    """Return the blank paper contained in the Markdown of a worked exam.

    Args:
        body: Markdown of one solution source; front matter, if any, is not printed.

    Returns:
        The exercises, their data, the numbered questions and the figures of the exam. A question
        heading keeps its number and points and loses its title, which may hint at the method. The
        LaTeX commands in the text drop the automatic figure numbers and keep a question from
        starting at the foot of a page; the course preamble must load ``needspace``.

    Raises:
        ValueError: A section heading is not a numbered question, so it cannot be printed without
            the risk of giving the answer away.
    """
    kept: list[str] = [CAPTIONS_WITHOUT_NUMBER]
    in_exam_block = False
    for line in body.splitlines():
        opening = BLOCK_OPENING.match(line)
        if opening:
            in_exam_block = opening["kind"] in EXAM_BLOCK_KINDS
            if in_exam_block:
                kept += ["", line]
        elif line.startswith(">") or not line.strip():
            if in_exam_block:
                kept.append(line)
        else:
            in_exam_block = False
            printed = _printed_outside_blocks(line)
            if printed is not None:
                kept += ["", printed]
    return "\n".join(kept).rstrip("\n") + "\n"


def _printed_outside_blocks(line: str) -> str | None:
    if SECTION_HEADING.match(line):
        heading = QUESTION_HEADING.match(line)
        if heading is None:
            raise ValueError(f"l'intestazione non è una domanda numerata: {line!r}")
        return f"{ROOM_FOR_A_QUESTION}\n\n## {heading['question']}{heading['points'] or ''}"
    if line.startswith((EXERCISE_HEADING, *LAYOUT_COMMANDS)) or EXAM_FIGURE.match(line):
        return line
    return None
