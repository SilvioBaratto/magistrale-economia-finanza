"""Tests for the blank paper of an Econometria sitting, derived from its worked solution.

Each test names the function it validates (the repo tracks no work items). Run from the repo root:

    python3 -m unittest discover -s latex/tests -p 'test_*.py'
"""

from __future__ import annotations

import contextlib
import dataclasses
import io
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

LATEX_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LATEX_DIR))

import build_esami  # noqa: E402
import testo_esame  # noqa: E402

SOURCES = sorted((LATEX_DIR / "esami" / "econometria" / "src").glob("ECON_Sol_*.md"))
QUESTIONS_PER_PAPER = 10
QUESTION_HEADING = re.compile(r"^## Domanda \d+( \*\([^)]*\)\*)?$")
IMAGE_PATH = re.compile(r"!\[.*\]\((?P<path>[^)\s]+)", re.MULTILINE)
DEFINED_LABEL = re.compile(r"\\label\{([^}]+)\}|\{#([A-Za-z][\w:.-]*)")
USED_LABEL = re.compile(r"\\(?:eqref|ref|autoref)\{([^}]+)\}")

WORKED = r"""\floatplacement{figure}{H}

# Esercizio 1 — Prezzi delle case

> [!abstract] Testo d'esame — Esercizio 1
> Si consideri il modello.
>
> - `crime`: criminalità.

![Figura 1 del tema d'esame.](figure/2025-01-21/esame/esame-fig1.pdf)

> [!note] Nota sul testo
> Nota del solutore.

*Nota editoriale fuori dai riquadri.*

## Domanda 1 — Serve la correzione robusta *(3 punti)*

> [!question] Testo della domanda
> **Domanda 1 *(3 punti)*.** Si verifichi l'ipotesi.

> [!success] Svolgimento
> La risposta è sì.

> Coda dello svolgimento.

![Grafico del solutore.](figure/2025-01-21/d01-test.pdf)

\FloatBarrier

## Domanda 2 — Un titolo che anticipa il metodo

> [!question] Testo della domanda
> **Domanda 2.** Si commenti.

> Ultima riga della stessa domanda.
"""


class BlankPaperTest(unittest.TestCase):
    """Validates testo_esame.blank_paper on a small worked sitting."""

    def setUp(self) -> None:
        self.paper = testo_esame.blank_paper(WORKED)

    def test_the_text_of_the_paper_is_kept(self) -> None:
        """Validates testo_esame.blank_paper: exercise, data, questions, exam figures and layout stay."""
        for kept in (r"\floatplacement{figure}{H}", "# Esercizio 1 — Prezzi delle case",
                     "> - `crime`: criminalità.", "figure/2025-01-21/esame/esame-fig1.pdf",
                     "Si verifichi l'ipotesi.", r"\FloatBarrier", "Si commenti.",
                     "Ultima riga della stessa domanda."):
            with self.subTest(kept=kept):
                self.assertIn(kept, self.paper)

    def test_nothing_of_the_solver_is_left(self) -> None:
        """Validates testo_esame.blank_paper: solutions, notes and the solver's figures are dropped."""
        for dropped in ("La risposta è sì", "Coda dello svolgimento", "Nota del solutore", "Nota editoriale",
                        "d01-test", "[!success]", "[!note]"):
            with self.subTest(dropped=dropped):
                self.assertNotIn(dropped, self.paper)

    def test_question_headings_lose_the_title_and_keep_the_points(self) -> None:
        """Validates testo_esame.blank_paper: a title that hints at the method is not printed."""
        headings = [line for line in self.paper.splitlines() if line.startswith("## ")]
        self.assertEqual(headings, ["## Domanda 1 *(3 punti)*", "## Domanda 2"])

    def test_captions_carry_no_number_of_their_own(self) -> None:
        """Validates testo_esame.blank_paper: "Figura 2.1: Figura 1 del tema" would name two figures."""
        self.assertEqual(self.paper.splitlines()[0], r"\captionsetup{labelformat=empty}")

    def test_a_question_does_not_start_at_the_foot_of_a_page(self) -> None:
        """Validates testo_esame.blank_paper: each question heading first asks for room on the page."""
        for heading in ("## Domanda 1 *(3 punti)*", "## Domanda 2"):
            with self.subTest(heading=heading):
                self.assertIn(testo_esame.ROOM_FOR_A_QUESTION + "\n\n" + heading, self.paper)

    def test_a_heading_that_is_not_a_question_stops_the_build(self) -> None:
        """Validates testo_esame.blank_paper: an unknown heading could give the answer away."""
        with self.assertRaises(ValueError):
            testo_esame.blank_paper("## Come si risolve\n")


# The export copy of the tests may ship no exam source; the private repository must have them.
needs_sittings = unittest.skipUnless(SOURCES or (LATEX_DIR.parent / "export_github.py").is_file(),
                                     "nessuna soluzione d'esame in questa copia dell'export pubblico")


@needs_sittings
class SittingsTest(unittest.TestCase):
    """Validates testo_esame.blank_paper on every sitting of the repository."""

    def test_every_sitting_prints_its_questions_and_no_solution(self) -> None:
        """Validates testo_esame.blank_paper: ten questions, plain headings, no solver block."""
        self.assertTrue(SOURCES)
        for source in SOURCES:
            with self.subTest(source=source.stem):
                paper = testo_esame.blank_paper(source.read_text(encoding="utf-8-sig"))
                headings = [line for line in paper.splitlines() if line.startswith("## ")]
                self.assertEqual(len(headings), QUESTIONS_PER_PAPER)
                self.assertTrue(all(QUESTION_HEADING.match(line) for line in headings), headings)
                self.assertEqual(paper.count("> [!question]"), QUESTIONS_PER_PAPER)
                self.assertNotIn("> [!success]", paper)
                self.assertNotIn("> [!note]", paper)

    def test_every_sitting_keeps_exactly_the_figures_of_the_exam(self) -> None:
        """Validates testo_esame.blank_paper: the figures reproduced from the original, and no other."""
        for source in SOURCES:
            with self.subTest(source=source.stem):
                raw = source.read_text(encoding="utf-8-sig")
                of_the_exam = [path for path in IMAGE_PATH.findall(raw) if "/esame/" in path]
                self.assertEqual(IMAGE_PATH.findall(testo_esame.blank_paper(raw)), of_the_exam)

    def test_the_course_preamble_provides_the_commands_of_the_paper(self) -> None:
        """Validates testo_esame.blank_paper: the package of its layout command is loaded."""
        macros = (LATEX_DIR / "esami" / "econometria" / "macros.tex").read_text(encoding="utf-8")
        self.assertIn(r"\usepackage{needspace}", macros)

    def test_every_data_block_of_a_paper_says_it_is_exam_text(self) -> None:
        """Validates testo_esame.blank_paper: a solver's summary in an ``abstract`` block would be printed."""
        for source in SOURCES:
            with self.subTest(source=source.stem):
                paper = testo_esame.blank_paper(source.read_text(encoding="utf-8-sig"))
                for line in paper.splitlines():
                    if line.startswith("> [!abstract]"):
                        self.assertIn("testo d'esame", line.lower())

    def test_every_exam_figure_is_captioned_with_its_number(self) -> None:
        """Validates testo_esame.blank_paper: with no automatic number, the caption must say which figure."""
        for source in SOURCES:
            with self.subTest(source=source.stem):
                paper = testo_esame.blank_paper(source.read_text(encoding="utf-8-sig"))
                for line in paper.splitlines():
                    if line.startswith("!["):
                        self.assertRegex(line, r"Figura \d")

    def test_every_reference_of_a_paper_points_inside_it(self) -> None:
        """Validates testo_esame.blank_paper: no question cites a label that only the solution defines."""
        for source in SOURCES:
            with self.subTest(source=source.stem):
                paper = testo_esame.blank_paper(source.read_text(encoding="utf-8-sig"))
                defined = {latex or pandoc for latex, pandoc in DEFINED_LABEL.findall(paper)}
                self.assertEqual(set(USED_LABEL.findall(paper)) - defined, set())


SECOND_EXERCISE = """
# Esercizio 2 — Serie storiche

## Domanda 3 — Il test adeguato

> [!question] Testo della domanda
> **Domanda 3.** Si scelga il test.
"""


class DocumentsTest(unittest.TestCase):
    """Validates build_esami.documents."""

    def printed(self, slug: str, name: str, text: str) -> list[tuple[str, dict[str, str], str]]:
        """Return what a source called ``name`` and holding ``text`` prints for the course ``slug``."""
        with tempfile.TemporaryDirectory() as scratch:
            source = Path(scratch) / name
            source.write_text(text, encoding="utf-8", newline="\n")
            return build_esami.documents(build_esami.COURSES[slug], source)

    def test_an_econometria_source_prints_its_solution_and_its_blank_paper(self) -> None:
        """Validates build_esami.documents: stems and title page of the two editions."""
        source = '---\ntitle: "Econometria — esame di prova"\n---\n' + WORKED + SECOND_EXERCISE
        solution, paper = self.printed("econometria", "ECON_Sol_2030-01-15.md", source)
        self.assertEqual([solution[0], paper[0]], ["ECON_Sol_2030-01-15", "ECON_Esame_2030-01-15"])
        meta = paper[1]
        self.assertEqual(meta["title"], "Econometria — esame di prova")
        self.assertEqual(meta["subtitle"], "Testo d'esame")
        self.assertEqual(meta["stats"], "2 esercizi · 3 domande")
        self.assertEqual(meta["date"], "")

    def test_a_source_the_paper_cannot_be_taken_from_is_named(self) -> None:
        """Validates build_esami.documents: with ten sources, the error must say which one."""
        with self.assertRaisesRegex(ValueError, "ECON_Sol_2030-01-15"):
            self.printed("econometria", "ECON_Sol_2030-01-15.md", "## Come si risolve\n")

    def test_a_course_without_blank_papers_prints_each_source_once(self) -> None:
        """Validates build_esami.documents: the other courses are unchanged."""
        printed = self.printed("legislazione-bancaria-1", "LEGB1_Orale_01_Prova.md", "## D1\n")
        self.assertEqual([stem for stem, _meta, _body in printed], ["LEGB1_Orale_01_Prova"])


class CommandLineTest(unittest.TestCase):
    """Validates build_esami.main: which PDFs each request prints, and at which contents depth."""

    def rendered(self, *arguments: str) -> tuple[int, list[tuple[str, int]]]:
        """Return the exit status and the (stem, toc depth) pairs printed for two scratch sittings."""
        printed: list[tuple[str, int]] = []

        def fake_render(course, stem, body, meta, toc_depth, keep):
            printed.append((stem, toc_depth))
            return course.outdir / f"{stem}.pdf"

        with tempfile.TemporaryDirectory() as scratch:
            for date in ("2030-01-15", "2030-06-15"):
                (Path(scratch) / f"ECON_Sol_{date}.md").write_text(WORKED, encoding="utf-8", newline="\n")
            course = dataclasses.replace(build_esami.COURSES["econometria"], src=Path(scratch))
            with mock.patch.dict(build_esami.COURSES, {"econometria": course}, clear=True), \
                    mock.patch.object(build_esami, "render", fake_render), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                status = build_esami.main(list(arguments))
        return status, printed

    def test_one_sitting_prints_its_solution_and_its_paper(self) -> None:
        """Validates build_esami.main with ``--exam``."""
        self.assertEqual(self.rendered("--exam", "2030-06"),
                         (0, [("ECON_Sol_2030-06-15", 2), ("ECON_Esame_2030-06-15", 2)]))

    def test_the_single_volume_holds_the_solutions_only(self) -> None:
        """Validates build_esami.main with ``--volume``: one file, with a deeper table of contents."""
        self.assertEqual(self.rendered("--volume"), (0, [("ECON_Soluzioni_Raccolta", 3)]))

    def test_a_key_that_matches_nothing_fails(self) -> None:
        """Validates build_esami.main: nothing printed is an error."""
        self.assertEqual(self.rendered("--exam", "1999"), (1, []))


if __name__ == "__main__":
    unittest.main()
