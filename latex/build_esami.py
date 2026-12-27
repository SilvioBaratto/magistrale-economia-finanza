#!/usr/bin/env python3
"""Render the exam material of every course to PDF.

    python3 build_esami.py --list                                   # courses and sources
    python3 build_esami.py --all                                    # every PDF, every course
    python3 build_esami.py --volume                                 # each course's single volume
    python3 build_esami.py --corso econometria --exam 2023-12-21    # one PDF
    python3 build_esami.py --corso legislazione-bancaria-1 --exam 04
    python3 build_esami.py --all --keep                             # keep LaTeX intermediates

Four kinds of material, one pipeline, the template of the dispense:

- econometria: worked solutions of past written exams, one PDF per sitting, each
  beside the blank paper derived from it (testo_esame.py);
- legislazione-bancaria-1/-2: question-and-answer tracks for the oral exam,
  one PDF per point of the syllabus;
- test-ingresso: the multiple-choice bank of the EMR20 entry test, questions
  and solutions, read straight from Moodle/00-Test-di-Ingresso/ and reshaped
  by quiz_markdown();
- finanza-strategica: past exam papers as the professor set them, without
  answers, one PDF per sitting, plus one volume of all the simulated exams
  and one of all their solutions.

    esami/<corso>/src/*.md
      -> normalisation (front matter, Obsidian callouts, glyphs)
        -> build/esami-<corso>/<slug>.md
          -> pandoc + filters/esami.lua (exam blocks) + filters/callouts.lua
                    + template/dispensa.latex (+ esami/<corso>/macros.tex)
            -> build/esami-<corso>/<slug>/<slug>.tex -> latexmk -xelatex
              -> ../esami/<corso>/<slug>.pdf

Figures are NOT built here: a course with figures owns
esami/<corso>/figure/<data>/plots.py (this script only checks they exist).
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

LATEX = Path(__file__).resolve().parent
REPO = LATEX.parent
# latex/ sits one level below the repository root, where the shared library lives.
sys.path.insert(0, str(REPO / "plugin" / "studio" / "lib"))

from studiolib import piattaforma, scrittura  # noqa: E402
from studiolib.corsi import Corso, carica_corsi  # noqa: E402
from studiolib.repo import carica_repo  # noqa: E402

from testo_esame import blank_paper  # noqa: E402

TEMPLATE = LATEX / "template" / "dispensa.latex"
# Exam blocks first: their callout kinds mean something else in the dispense.
FILTERS = [LATEX / "filters" / "esami.lua", LATEX / "filters" / "callouts.lua"]

_REPO_CONFIG = carica_repo()
UNIVERSITY = _REPO_CONFIG.universita
DEPARTMENT = "Dipartimento di Economia"
DEGREE = "Economia e Finanza"
AUTHOR = _REPO_CONFIG.autore
ACCADEMICO = _REPO_CONFIG.anno_accademico

REGISTRY = carica_corsi()
# Material that belongs to a course without being a course: its file is the parent's.
PRODUCT_COURSES = {"econometria/esercitazioni": "econometria"}
DISCLAIMER_KEYS = ("nome", "codice", "docente")


@dataclass(frozen=True)
class Volume:
    """A single-file edition of the sources of a course that match one glob.

    Attributes:
        stem: File stem of the PDF.
        pattern: Glob of the sources in src/ that go into the edition.
        title: Title of the edition.
        subtitle: Subtitle of the edition.
        disclaimer: Last line of its title page.
        chapter_label: Each source becomes a chapter "<label> NN" (NN from the
            source's file name) and its own headings move one level down. A
            source whose front matter has a ``capitolo`` field is titled by it.
        unit: Name of a source in the statistics line. When set, the line counts
            the sources and the questions of the course instead of tests and answers.
    """

    stem: str
    pattern: str
    title: str
    subtitle: str
    disclaimer: str
    chapter_label: str
    unit: str = ""


@dataclass(frozen=True)
class Paper:
    """The blank paper printed beside each worked source of a course.

    Attributes:
        solution_prefix: Start of a source's file name that marks it as a solution.
        paper_prefix: What takes its place in the file name of the blank paper.
        subtitle: Subtitle of the blank paper.
        disclaimer: Last line of its title page.
    """

    solution_prefix: str
    paper_prefix: str
    subtitle: str
    disclaimer: str


@dataclass(frozen=True)
class Course:
    """What differs between the exam material of two courses.

    Attributes:
        slug: Folder name under esami/ (sources in latex/, PDFs at the root).
        pattern: Glob of the sources in src/.
        coursecode: Code printed on the title page.
        disclaimer: Last line of the title page.
        subtitle: Subtitle of a single PDF whose front matter has none.
        volume: File stem of the single volume, or None when the sources do
            not add up to one (a question bank and its own solutions).
        volume_title: Title of the single volume.
        volume_subtitle: Subtitle of the single volume.
        parts: Whether the volume gives each source a \\part (exam sittings) or
            just runs their chapters on (syllabus points).
        question_re: Counts the questions of a source, for the title page.
        unit: Name of a source in the volume statistics.
        src: Folder of the sources when they live outside esami/<corso>/src/.
        prepare: Turns a whole source file into title-page fields and body,
            for sources not written in the exam format; front matter by default.
        dated: Whether the title page shows the current academic year. Off for
            papers of a past sitting, which belong to no current year.
        volumes: Single-file editions of subsets of the sources, for a course
            whose papers and solutions each deserve one file.
        macros: LaTeX preamble file, for a course whose macros live outside its
            sources folder; by default ``macros.tex`` next to the sources.
        paper: The blank paper derived from each source, for a course whose
            sources are worked exams that carry their own text.
    """

    slug: str
    pattern: str
    coursecode: str
    disclaimer: str
    subtitle: str
    volume: str | None
    volume_title: str
    volume_subtitle: str
    parts: bool
    question_re: str
    unit: str
    src: Path | None = None
    prepare: Callable[[str], tuple[dict[str, str], str]] | None = None
    dated: bool = True
    volumes: tuple[Volume, ...] = ()
    macros: Path | None = None
    paper: Paper | None = None

    @property
    def sources_dir(self) -> Path:
        return LATEX / "esami" / self.slug

    @property
    def macros_file(self) -> Path:
        """The LaTeX preamble file of the course; it may not exist."""
        return self.macros or self.sources_dir / "macros.tex"

    @property
    def src_dir(self) -> Path:
        return self.src or self.sources_dir / "src"

    def load(self, path: Path) -> tuple[dict[str, str], str]:
        """Return the title-page fields and the Markdown body of one source."""
        return (self.prepare or split_frontmatter)(path.read_text(encoding="utf-8-sig"))

    @property
    def outdir(self) -> Path:
        return REPO / "esami" / self.slug

    @property
    def build_dir(self) -> Path:
        return LATEX / "build" / f"esami-{self.slug}"


def config_of(slug: str) -> Corso:
    """Return the configuration of the course that the material of ``esami/<slug>`` belongs to.

    Args:
        slug: A key of ``COURSES``. Material that is a product of a course, such as the
            Econometria exercises, answers with the file of that course.

    Raises:
        KeyError: ``.studio/corsi/`` has no file for the course; the message names the slug.
    """
    course_id = PRODUCT_COURSES.get(slug, slug)
    try:
        return REGISTRY[course_id]
    except KeyError:
        raise KeyError(f"{slug}: manca il file .studio/corsi/{course_id}.toml") from None


def config_for_disclaimer(slug: str) -> Corso:
    """Return the configuration of a course whose disclaimer prints its name, code and teacher.

    Args:
        slug: A key of ``COURSES``.

    Raises:
        KeyError: ``.studio/corsi/`` has no file for the course.
        ValueError: The file does not say one of the three; the message names the slug and the keys,
            because a missing value would otherwise be printed on the title page as ``None``.
    """
    corso = config_of(slug)
    missing = [key for key in DISCLAIMER_KEYS if not getattr(corso, key)]
    if missing:
        raise ValueError(f"{slug}: .studio/corsi/{corso.id}.toml non indica {', '.join(missing)}")
    return corso


def _orale(n: int, points: str) -> Course:
    module = f"mod. {n}"
    corso = config_for_disclaimer(f"legislazione-bancaria-{n}")
    return Course(
        slug=f"legislazione-bancaria-{n}",
        pattern=f"LEGB{n}_Orale_*.md",
        coursecode=corso.codice,
        disclaimer=("Preparazione personale alla prova orale di Legislazione Bancaria "
                    f"({corso.codice}, {module}, prof. {corso.docente}), costruita sul materiale del "
                    "corso e sulle fonti normative. Non è materiale ufficiale del docente."),
        subtitle=points,
        volume=f"LEGB{n}_Orale_Completo",
        volume_title=f"Legislazione Bancaria {n} \u2014 tracce per la prova orale",
        volume_subtitle=points,
        parts=False,
        question_re=r"^##\s+D\d+",
        unit="sezioni",
    )


# ------------------------------------------------------------------ quiz bank
QUIZ_SUBJECT_RE = re.compile(r"^##\s+Materia\s+\d+:\s*(?P<title>.+)$")
QUIZ_QUESTION_RE = re.compile(r"^\*\*(?P<n>\d+)\.\*\*\s*(?P<text>.+)$")
QUIZ_OPTION_RE = re.compile(r"^- (?P<letter>[a-d])\)\s+(?P<text>.+?)\s*(?P<ok>✅)?$")
QUIZ_ANSWER_RE = re.compile(r"^>\s*\*\*(?P<head>Risposta:\s*[A-D])\.?\*\*\s*(?P<text>.*)$")
QUIZ_KEY_RE = re.compile(r"(\d+)=([A-D])")
# Some options repeat their own letter in the text: "a) A) ...", "c) C. ...".
QUIZ_DUP_LABEL_RE = re.compile(r"^(?P<letter>[A-D])[.)]\s+")
# Subscripts written TeX-style in running text ("t_{n−1}", "z_{α/2}") would
# print their underscore and braces; pandoc's ~sub~ sets them as subscripts.
TEXT_SUBSCRIPT_RE = re.compile(r"(?<=\w)_\{([^{}\s]+)\}")
KEY_COLUMNS = 10


def text_subscripts(text: str) -> str:
    return "".join(part if i % 2 else TEXT_SUBSCRIPT_RE.sub(r"~\1~", part)
                   for i, part in enumerate(MATH_SPAN_RE.split(text)))


def answer_key(line: str) -> list[str]:
    """Typeset a "Chiave rapida: 1=B · 2=B · ..." line as a grid, row by row."""
    pairs = [f"{n} & \\textbf{{{a}}}" for n, a in QUIZ_KEY_RE.findall(line)]
    rows = [" & ".join(pairs[i:i + KEY_COLUMNS]) + r" \\"
            for i in range(0, len(pairs), KEY_COLUMNS)]
    return ["## Chiave delle risposte {.unnumbered}", "",
            r"\begin{center}", rf"\begin{{tabular}}{{*{{{KEY_COLUMNS}}}{{r@{{\ }}l}}}}",
            *rows, r"\end{tabular}", r"\end{center}", ""]


def quiz_markdown(raw: str) -> tuple[dict[str, str], str]:
    """Reshape a multiple-choice bank of Moodle/00-Test-di-Ingresso for this pipeline.

    The bank has a "## Materia N: ..." heading per subject, "###" topics and
    "**N.**" questions with options "- a) ..." to "- d) ...". The solutions
    file also marks the right option with ✅, follows each question with a
    one-line "> **Risposta: X.** ..." explanation and opens each subject with
    a "Chiave rapida" line. What precedes the first subject (title, index,
    total) is dropped: the title page and the contents stand in for it.

    Args:
        raw: The whole source file.

    Returns:
        Title-page fields and the body: subjects as chapters, topics as
        sections, each question a "question" block whose right option, when
        marked, is a ``corretta`` span, each explanation a "success" block,
        each answer key an unnumbered section with a grid.

    Raises:
        SystemExit: A line inside a subject matches none of the forms above,
            so the PDF would silently lose or garble it.
    """
    lines = raw.splitlines()
    solutions = "SOLUZIONI" in lines[0]
    out: list[str] = []
    question: list[str] = []
    questions = subjects = 0

    def flush() -> None:
        if question:
            out.extend([*question, FENCE, ""])
            question.clear()

    for no, line in enumerate(lines, 1):
        if m := QUIZ_SUBJECT_RE.match(line):
            flush()
            subjects += 1
            out += [f"# {m['title']}", ""]
            continue
        if not subjects or not line.strip():
            continue
        line = text_subscripts(line)
        if line.startswith("### "):
            flush()
            out += [line[1:], ""]
        elif m := QUIZ_QUESTION_RE.match(line):
            flush()
            questions += 1
            question += [f'{FENCE} {{.callout kind="question" heading="{m["n"]}"}}', m["text"], ""]
        elif (m := QUIZ_OPTION_RE.match(line)) and question:
            text = m["text"]
            dup = QUIZ_DUP_LABEL_RE.match(text)
            if dup and dup["letter"].lower() == m["letter"]:
                text = text[dup.end():]
            if m["ok"]:
                text = f'<span class="corretta">{text}</span>'
            question.append(f"{m['letter']}) {text}")
        elif m := QUIZ_ANSWER_RE.match(line):
            flush()
            out += [f'{FENCE} {{.callout kind="success" heading="{m["head"]}"}}',
                    m["text"], FENCE, ""]
        elif line.startswith("Chiave rapida"):
            flush()
            out += answer_key(line)
        else:
            raise SystemExit(f"riga {no} non riconosciuta: {line[:70]!r}")
    flush()

    meta = {
        "title": lines[0].lstrip("# ").split(" — ")[0],
        "subtitle": ("Risposte corrette e spiegazioni, con la chiave per materia" if solutions
                     else "Domande a risposta multipla: quattro alternative, una sola corretta"),
        "stats": f"{questions} domande · {subjects} materie",
    }
    if not solutions:
        meta["disclaimer"] = (f"{COURSES['test-ingresso'].disclaimer} "
                              "Le risposte, con le spiegazioni, sono nel PDF delle soluzioni.")
    return meta, "\n".join(out)


_ECONOMETRIA = config_for_disclaimer("econometria")
_ECONOMETRIA_EXERCISES = config_for_disclaimer("econometria/esercitazioni")
_FINANZA_STRATEGICA = config_for_disclaimer("finanza-strategica")
_RISCHIO_ASSICURAZIONI = config_for_disclaimer("economia-rischio-assicurazioni")
_GESTIONE_BANCA = config_for_disclaimer("gestione-della-banca")
_POLITICHE_FINANZIARIE = config_for_disclaimer("politiche-finanziarie-aziendali")
_ENTRY_TEST = config_of("test-ingresso")

COURSES = {c.slug: c for c in (
    Course(
        slug="econometria",
        pattern="ECON_Sol_*.md",
        coursecode=_ECONOMETRIA.codice,
        disclaimer=("Svolgimento personale a fini di studio, basato sulla teoria del corso "
                    f"({_ECONOMETRIA.nome} {_ECONOMETRIA.codice}, prof. {_ECONOMETRIA.docente}). "
                    "Non è una soluzione ufficiale."),
        subtitle="Soluzione svolta e commentata",
        volume="ECON_Soluzioni_Raccolta",
        volume_title="Econometria \u2014 soluzioni dei temi d\u2019esame",
        volume_subtitle="Dieci appelli svolti, con derivazioni e grafici",
        parts=True,
        question_re=r"^## ",
        unit="appelli",
        paper=Paper(
            solution_prefix="ECON_Sol_",
            paper_prefix="ECON_Esame_",
            subtitle="Testo d'esame",
            disclaimer=(f"Testo del tema d'esame ({_ECONOMETRIA.nome} {_ECONOMETRIA.codice}, "
                        f"prof. {_ECONOMETRIA.docente}), trascritto per esercitarsi. "
                        "Non è una copia ufficiale."),
        ),
    ),
    _orale(1, "Punti 1\u20137 del programma (prova intermedia)"),
    _orale(2, "Punti 8\u201311 del programma (seconda prova)"),
    Course(
        slug="test-ingresso",
        pattern="EMR20_Prereq_Test-Completo_*.md",
        coursecode=_ENTRY_TEST.codice or "",
        disclaimer=("Banca di domande costruita a fini di studio sul programma della prova di "
                    "verifica della personale preparazione (EMR20) e sugli appunti di "
                    "preparazione. Non \u00e8 materiale ufficiale dell\u2019Ateneo."),
        subtitle="",
        volume=None,
        volume_title="",
        volume_subtitle="",
        parts=False,
        question_re=r'kind="question"',
        unit="file",
        src=REPO / "Moodle" / "00-Test-di-Ingresso",
        prepare=quiz_markdown,
    ),
    Course(
        slug="finanza-strategica",
        pattern="FSTR_*.md",
        coursecode=_FINANZA_STRATEGICA.codice,
        disclaimer=(f"Traccia d’esame di {_FINANZA_STRATEGICA.nome} ({_FINANZA_STRATEGICA.codice}, "
                    f"prof. {_FINANZA_STRATEGICA.docente}) riportata senza risposte né svolgimenti, "
                    "a fini di studio. Non è materiale ufficiale del docente."),
        subtitle="Traccia d’esame integrale, senza risposte",
        volume=None,
        volume_title="",
        volume_subtitle="",
        parts=False,
        question_re=r'kind="question"',
        unit="appelli",
        dated=False,
        volumes=(
            Volume(
                stem="FSTR_Esame_Simulato_Completo",
                pattern="FSTR_Esame_Simulato_*.md",
                title="Finanza Strategica \u2014 dieci appelli simulati",
                subtitle="Tracce complete, senza risposte",
                disclaimer=("Appelli simulati costruiti a fini di studio sul modello dei veri appelli e "
                            f"sui contenuti del corso ({_FINANZA_STRATEGICA.codice}, prof. "
                            f"{_FINANZA_STRATEGICA.docente}). Non sono tracce ufficiali del docente."),
                chapter_label="Appello simulato",
            ),
            Volume(
                stem="FSTR_Soluzioni_Simulato_Completo",
                pattern="FSTR_Soluzioni_Simulato_*.md",
                title="Finanza Strategica \u2014 soluzioni dei dieci appelli simulati",
                subtitle="Chiave del test, svolgimento degli esercizi e tracce di risposta",
                disclaimer=("Soluzioni degli appelli simulati, preparate a fini di studio. Non sono "
                            "soluzioni ufficiali del docente."),
                chapter_label="Appello simulato",
            ),
        ),
    ),
    Course(
        slug="economia-rischio-assicurazioni",
        pattern="ERA_*.md",
        coursecode=_RISCHIO_ASSICURAZIONI.codice,
        disclaimer=(
            f"Traccia d’esame di {_RISCHIO_ASSICURAZIONI.nome} ({_RISCHIO_ASSICURAZIONI.codice}, "
            f"prof. {_RISCHIO_ASSICURAZIONI.docente}) simulata a fini di studio, senza risposte. "
            "Non è una traccia ufficiale del docente."
        ),
        subtitle="Traccia d’esame simulata, senza risposte",
        volume=None,
        volume_title="",
        volume_subtitle="",
        parts=False,
        question_re=r'kind="question"',
        unit="appelli",
        dated=False,
        volumes=(
            Volume(
                stem="ERA_Esame_Simulato_Completo",
                pattern="ERA_Esame_Simulato_*.md",
                title="Economia del Rischio e delle Assicurazioni — appelli simulati",
                subtitle="Tracce complete, senza risposte",
                disclaimer=(
                    "Appelli simulati costruiti a fini di studio sul modello dei veri appelli e sui "
                    f"contenuti del corso ({_RISCHIO_ASSICURAZIONI.codice}, prof. "
                    f"{_RISCHIO_ASSICURAZIONI.docente}). Non sono tracce ufficiali del docente."
                ),
                chapter_label="Appello simulato",
            ),
            Volume(
                stem="ERA_Soluzioni_Simulato_Completo",
                pattern="ERA_Soluzioni_Simulato_*.md",
                title="Economia del Rischio e delle Assicurazioni — soluzioni degli appelli simulati",
                subtitle="Risposte da scrivere in esame e svolgimenti",
                disclaimer=(
                    "Soluzioni degli appelli simulati, preparate a fini di studio. Non sono soluzioni "
                    "ufficiali del docente."
                ),
                chapter_label="Appello simulato",
            ),
        ),
    ),
    Course(
        slug="gestione-della-banca",
        pattern="GDB_*.md",
        coursecode=_GESTIONE_BANCA.codice,
        disclaimer=(
            f"Traccia d’esame di {_GESTIONE_BANCA.nome} ({_GESTIONE_BANCA.codice}, "
            f"prof.ssa {_GESTIONE_BANCA.docente}) simulata a fini di studio, senza risposte. "
            "Non è una traccia ufficiale della docente."
        ),
        subtitle="Traccia d’esame simulata, senza risposte",
        volume=None,
        volume_title="",
        volume_subtitle="",
        parts=False,
        question_re=r'kind="question"',
        unit="appelli",
        dated=False,
        volumes=(
            Volume(
                stem="GDB_Esame_Simulato_Completo",
                pattern="GDB_Esame_Simulato_*.md",
                title="Gestione della Banca — appelli simulati",
                subtitle="Tracce complete, senza risposte",
                disclaimer=(
                    "Appelli simulati costruiti a fini di studio sul modello delle istruzioni "
                    f"d’esame e sui contenuti del corso ({_GESTIONE_BANCA.codice}, prof.ssa "
                    f"{_GESTIONE_BANCA.docente}). Non sono tracce ufficiali della docente."
                ),
                chapter_label="Appello simulato",
            ),
            Volume(
                stem="GDB_Soluzioni_Simulato_Completo",
                pattern="GDB_Soluzioni_Simulato_*.md",
                title="Gestione della Banca — soluzioni degli appelli simulati",
                subtitle="Chiave del test e risposte ragionate alle domande aperte",
                disclaimer=(
                    "Soluzioni degli appelli simulati, preparate a fini di studio. Non sono "
                    "soluzioni ufficiali della docente."
                ),
                chapter_label="Appello simulato",
            ),
        ),
    ),
    Course(
        slug="politiche-finanziarie-aziendali",
        pattern="PFA_*.md",
        coursecode=_POLITICHE_FINANZIARIE.codice,
        disclaimer=(
            f"Simulazione scritta di {_POLITICHE_FINANZIARIE.nome} "
            f"({_POLITICHE_FINANZIARIE.codice}, prof.ssa {_POLITICHE_FINANZIARIE.docente}) "
            "costruita a fini di studio. Non è una traccia ufficiale della docente."
        ),
        subtitle="Simulazione della prova scritta",
        volume=None,
        volume_title="",
        volume_subtitle="",
        parts=False,
        question_re=r'kind="question"',
        unit="simulazioni",
        dated=False,
        volumes=(
            Volume(
                stem="PFA_Esame_Simulato_Completo",
                pattern="PFA_Esame_Simulato_*.md",
                title="Politiche Finanziarie Aziendali — simulazioni scritte",
                subtitle="Tracce complete, senza risposte",
                disclaimer=(
                    "Simulazioni costruite a fini di studio sul modello delle simulazioni "
                    "ufficiali e sui contenuti del corso "
                    f"({_POLITICHE_FINANZIARIE.codice}, prof.ssa "
                    f"{_POLITICHE_FINANZIARIE.docente}). Non sono tracce ufficiali della docente."
                ),
                chapter_label="Simulazione",
            ),
            Volume(
                stem="PFA_Soluzioni_Simulato_Completo",
                pattern="PFA_Soluzioni_Simulato_*.md",
                title="Politiche Finanziarie Aziendali — soluzioni delle simulazioni",
                subtitle="Chiave del test con le motivazioni",
                disclaimer=(
                    "Soluzioni delle simulazioni, preparate a fini di studio. Non sono "
                    "soluzioni ufficiali della docente."
                ),
                chapter_label="Simulazione",
            ),
        ),
    ),
    Course(
        slug="econometria/esercitazioni",
        # One PDF per source: esercitazioni.build writes, for each module and each
        # appello, ECON_Esercizi_NN_<Descrizione>.md and ECON_Soluzioni_NN_<Descrizione>.md.
        pattern="ECON_*.md",
        coursecode=_ECONOMETRIA_EXERCISES.codice,
        disclaimer=("Esercizi sintetici costruiti a fini di studio sul modello dei veri appelli e "
                    f"sulla teoria del corso ({_ECONOMETRIA_EXERCISES.nome} "
                    f"{_ECONOMETRIA_EXERCISES.codice}, prof. {_ECONOMETRIA_EXERCISES.docente}). "
                    "Non sono materiale ufficiale del docente."),
        subtitle="Esercizi di preparazione",
        volume=None,
        volume_title="",
        volume_subtitle="",
        parts=False,
        question_re=r"^> \[!question\]",
        unit="parti",
        src=LATEX / "build" / "esercitazioni-econometria" / "src",
        dated=False,
        macros=LATEX / "esami" / "econometria" / "macros.tex",
    ),
)}

FENCE = ":" * 5
CALLOUT_RE = re.compile(r"^>\s*\[!(?P<kind>\w+)\][-+]?\s*(?P<heading>.*)$")
WIKILINK_RE = re.compile(r"\[\[([^\]|]+?)(?:\|([^\]]*?))?\]\]")
FM_KEY_RE = re.compile(r"^(?P<key>[A-Za-z_][\w-]*):\s*(?P<val>.*)$")


# --------------------------------------------------------------- front matter
def split_frontmatter(raw: str) -> tuple[dict, str]:
    if not raw.startswith("---\n"):
        return {}, raw
    end = raw.find("\n---", 4)
    if end == -1:
        return {}, raw
    head, body = raw[4:end], raw[end + 4:]
    meta: dict[str, str] = {}
    for line in head.splitlines():
        if not line.strip() or line.lstrip().startswith("- "):
            continue
        m = FM_KEY_RE.match(line)
        if m:
            val = m.group("val").strip().strip('"').strip("'")
            if val:
                meta[m.group("key")] = val
    return meta, body.lstrip("\n")


# ---------------------------------------------------------------- glyph fixes
# Symbols go through \ensuremath, never $...$: a generated "$-$" right before a
# digit cannot close, and pandoc pairs the dollars across the paragraph.
TEXT_GLYPHS = {
    "→": r"\ensuremath{\rightarrow}", "⇒": r"\ensuremath{\Rightarrow}", "←": r"\ensuremath{\leftarrow}",
    "⇐": r"\ensuremath{\Leftarrow}", "↔": r"\ensuremath{\leftrightarrow}", "⇔": r"\ensuremath{\Leftrightarrow}",
    "↑": r"\ensuremath{\uparrow}", "↓": r"\ensuremath{\downarrow}",
    "−": r"\ensuremath{-}", "∼": r"\ensuremath{\sim}", "≈": r"\ensuremath{\approx}", "≃": r"\ensuremath{\simeq}",
    "≥": r"\ensuremath{\geq}", "≤": r"\ensuremath{\leq}", "≠": r"\ensuremath{\neq}", "∈": r"\ensuremath{\in}",
    "⋮": r"\ensuremath{\vdots}", "…": r"\ldots{}", "×": r"\ensuremath{\times}",
    "✓": r"\ding{51}", "✗": r"\ding{55}", "●": r"\ensuremath{\bullet}",
    "₀": r"\textsubscript{0}", "₁": r"\textsubscript{1}", "₂": r"\textsubscript{2}",
    "α": r"\ensuremath{\alpha}", "β": r"\ensuremath{\beta}", "γ": r"\ensuremath{\gamma}", "δ": r"\ensuremath{\delta}",
    "ε": r"\ensuremath{\varepsilon}", "λ": r"\ensuremath{\lambda}", "μ": r"\ensuremath{\mu}",
    "ρ": r"\ensuremath{\rho}", "σ": r"\ensuremath{\sigma}", "χ": r"\ensuremath{\chi}", "ω": r"\ensuremath{\omega}",
    "Δ": r"\ensuremath{\Delta}", "Σ": r"\ensuremath{\Sigma}", "Π": r"\ensuremath{\Pi}",
    "≡": r"\ensuremath{\equiv}", "▪": r"\ensuremath{\bullet}",
    "θ": r"\ensuremath{\theta}", "π": r"\ensuremath{\pi}", "∞": r"\ensuremath{\infty}",
    "∪": r"\ensuremath{\cup}", "∩": r"\ensuremath{\cap}", "∅": r"\ensuremath{\emptyset}",
    "⊃": r"\ensuremath{\supset}", "⊆": r"\ensuremath{\subseteq}", "≻": r"\ensuremath{\succ}",
    "ᵢ": r"\textsubscript{i}", "ₖ": r"\textsubscript{k}", "ₙ": r"\textsubscript{n}",
    "ⁿ": r"\textsuperscript{n}", "ᶜ": r"\textsuperscript{c}",
}
MATH_SPAN_RE = re.compile(r"(?<!\\)(\$\$(?:\\.|[^\\])*?\$\$|\$(?:\\.|[^$\\\n])+?\$)", re.DOTALL)


# Latin Modern sets a combining accent at x-height, so over a capital (X̄, S̃)
# it strikes through the letter; a math accent sits on the actual base. Latin
# bases stay upright to match the running text around them.
COMBINING_ACCENTS = {"̂": "hat", "̃": "tilde", "̄": "bar"}
COMBINING_RE = re.compile(r"(\w)([̂̃̄])")


def math_accent(m: re.Match) -> str:
    base = rf"\mathrm{{{m[1]}}}" if m[1].isascii() else m[1]
    return rf"\ensuremath{{\{COMBINING_ACCENTS[m[2]]}{{{base}}}}}"


def fix_glyphs(text: str) -> str:
    def convert(chunk: str) -> str:
        chunk = COMBINING_RE.sub(math_accent, chunk)
        for src, dst in TEXT_GLYPHS.items():
            chunk = chunk.replace(src, dst)
        return chunk
    return "".join(part if i % 2 else convert(part)
                   for i, part in enumerate(MATH_SPAN_RE.split(text)))


# ------------------------------------------------------------------- callouts
def convert_callouts(lines: list[str]) -> list[str]:
    out: list[str] = []
    i = 0
    while i < len(lines):
        m = CALLOUT_RE.match(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        kind = m.group("kind").lower()
        heading = m.group("heading").strip().replace('"', "'")
        i += 1
        body: list[str] = []
        while i < len(lines) and (lines[i].startswith(">") or lines[i].strip() == ""):
            if lines[i].strip() == "":
                # a blank line ends the callout, unless the same quote continues
                # -- but a new `> [!kind]` header starts a SIBLING callout, and
                # solution files stack them back to back.
                nxt = lines[i + 1] if i + 1 < len(lines) else ""
                if nxt.startswith(">") and not CALLOUT_RE.match(nxt):
                    body.append("")
                    i += 1
                    continue
                break
            if body and CALLOUT_RE.match(lines[i]):
                break            # sibling callout with no blank line between
            stripped = lines[i][1:]
            body.append(stripped[1:] if stripped.startswith(" ") else stripped)
            i += 1
        attrs = f'kind="{kind}"' + (f' heading="{heading}"' if heading else "")
        out += ["", f"{FENCE} {{.callout {attrs}}}"] + convert_callouts(body) + [FENCE, ""]
    return out


def strip_wikilinks(text: str) -> str:
    """Obsidian [[Nota|label]] -> italic label (targets live outside this PDF)."""
    def repl(m: re.Match) -> str:
        return (m.group(2) or m.group(1)).strip()
    return WIKILINK_RE.sub(repl, text)


def normalise(body: str) -> str:
    return "\n".join(convert_callouts(fix_glyphs(strip_wikilinks(body)).splitlines()))


# --------------------------------------------------------------------- render
def run(cmd: list[str], cwd: Path | None = None) -> None:
    """Run a build tool and stop the build, with its output, if it fails.

    Args:
        cmd: Program name (found through ``piattaforma``) followed by its arguments.
        cwd: Folder to run in.

    Raises:
        SystemExit: The program is not installed, or it exits with an error.
    """
    try:
        program = piattaforma.risolvi_programma(cmd[0])
    except (piattaforma.ProgrammaAssente, piattaforma.ProgrammaNonAvviabile) as missing:
        raise SystemExit(str(missing)) from missing
    # pandoc and latexmk write UTF-8; the console code page would raise on a closing curly quote.
    proc = subprocess.run([*program, *cmd[1:]], cwd=cwd, capture_output=True,
                          encoding=piattaforma.CODIFICA_DEI_PROGRAMMI, errors=piattaforma.ERRORI_DEI_PROGRAMMI)
    if proc.returncode != 0:
        sys.stderr.write(proc.stdout[-8000:])
        sys.stderr.write(proc.stderr[-8000:])
        raise SystemExit(f"command failed ({proc.returncode}): {' '.join(cmd[:3])} ...")
    for line in proc.stderr.strip().splitlines():
        if "warning" in line.lower() or "Missing" in line:
            print(f"    ! {line}", file=sys.stderr)


# A caption may itself contain "]", so anchor on the "](path)" tail instead of
# trying to match balanced brackets in the alt text.
IMG_RE = re.compile(r"!\[.*\]\((?P<path>[^)\s]+)", re.MULTILINE)


def figure_refs(body: str) -> list[str]:
    return IMG_RE.findall(body)


def count_questions(course: Course, body: str) -> int:
    return len(re.findall(course.question_re, body, re.M))


def render(course: Course, slug: str, body: str, meta: dict[str, str],
           toc_depth: int, keep: bool) -> Path:
    """Compile one Markdown body to ``esami/<corso>/<slug>.pdf``.

    Args:
        course: The course the material belongs to.
        slug: Output file stem.
        body: Markdown without front matter.
        meta: Title-page fields; missing ones fall back to the course's.
        toc_depth: Depth of the table of contents.
        keep: Keep the LaTeX intermediates.

    Returns:
        The written PDF.
    """
    gaps = [r for r in figure_refs(body) if not (course.sources_dir / r).exists()]
    if gaps:
        print(f"    ! figure mancanti: {', '.join(gaps)}", file=sys.stderr)

    aux = course.build_dir / slug
    aux.mkdir(parents=True, exist_ok=True)
    flat = course.build_dir / f"{slug}.md"
    flat.write_text(normalise(body), encoding="utf-8", newline="\n")
    tex = aux / f"{slug}.tex"

    n = count_questions(course, body)
    doc_meta = {
        "title": meta.get("title", slug),
        "subtitle": meta.get("subtitle", course.subtitle),
        "author": AUTHOR,
        "date": meta.get("date", ACCADEMICO if course.dated else ""),
        "university": UNIVERSITY,
        "department": DEPARTMENT,
        "degree": DEGREE,
        "coursecode": meta.get("coursecode", course.coursecode),
        "stats": meta.get("stats", f"{n} domande d\u2019esame" if n else ""),
        "disclaimer": meta.get("disclaimer", course.disclaimer),
        # LaTeX reads backslashes in \graphicspath as control sequences, which breaks every figure on Windows.
        "graphicspath": f"{course.sources_dir.as_posix()}/",
    }

    cmd = [
        "pandoc", str(flat),
        "--from", "markdown+fenced_divs+header_attributes+tex_math_dollars"
                  "+pipe_tables+raw_tex+footnotes+tex_math_single_backslash"
                  "+link_attributes+implicit_figures",
        "--to", "latex",
        "--standalone",
        "--template", str(TEMPLATE),
        *[arg for f in FILTERS for arg in ("--lua-filter", str(f))],
        "--top-level-division=chapter",
        "--toc", f"--toc-depth={toc_depth}",
        "--wrap=preserve",
        f"--resource-path={course.sources_dir}",
        "-V", f"toc-depth={max(toc_depth - 1, 0)}",
        "-o", str(tex),
    ]
    macros = course.macros_file
    if macros.is_file():
        cmd += ["--include-in-header", str(macros)]
    for key, value in doc_meta.items():
        if value:
            cmd += ["-M", f"{key}={value}"]
    run(cmd)

    # The output goes to the working folder itself: an absolute -outdir would put the repository
    # path, with its spaces or non-ASCII user name, into the paths XeLaTeX reads and writes.
    run(["latexmk", "-xelatex", "-interaction=nonstopmode", "-file-line-error",
         "-halt-on-error", "-outdir=.", tex.name], cwd=aux)

    course.outdir.mkdir(parents=True, exist_ok=True)
    dst = course.outdir / f"{slug}.pdf"
    built_pdf = aux / f"{slug}.pdf"
    scrittura.ripeti_se_occupato(lambda: shutil.copy2(built_pdf, dst), dst)
    if not keep:
        flat.unlink(missing_ok=True)
        for junk in aux.iterdir():
            if junk.suffix not in {".tex"}:
                junk.unlink(missing_ok=True) if junk.is_file() else shutil.rmtree(junk, True)
    return dst


# --------------------------------------------------------------- single volume
LABEL_RE = re.compile(r"\\(label|eqref|ref|autoref)\{([^}]+)\}")
# Footnotes are local to a file: two sources that both use [^1] collide, and
# pandoc drops one with "Duplicate note reference".
FOOTNOTE_RE = re.compile(r"\[\^([^\]\s]+)\]")
IMGID_RE = re.compile(r"\{#([A-Za-z][\w:.-]*)([^}]*)\}")


def namespace_references(body: str, key: str) -> str:
    """Prefix labels, references, figure ids and footnotes with a source key.

    The sources are written independently and reuse the same names
    (``eq:d01-derivata``, ``fig:d03``, ``[^1]``): concatenated without a
    prefix, LaTeX reports "multiply defined" and references land in the wrong
    source.
    """
    pre = re.sub(r"[^A-Za-z0-9]", "", key)
    body = LABEL_RE.sub(lambda m: f"\\{m.group(1)}{{{pre}:{m.group(2)}}}", body)
    body = IMGID_RE.sub(lambda m: f"{{#{pre}:{m.group(1)}{m.group(2)}}}", body)
    return FOOTNOTE_RE.sub(rf"[^{pre}-\1]", body)


def volume_markdown(course: Course) -> tuple[str, dict[str, str]]:
    """Join every source of a course into one document.

    Returns:
        The Markdown body and its title-page fields.
    """
    pieces, questions, figures = [], 0, 0
    paths = sources(course)
    for md in paths:
        meta, body = course.load(md)
        questions += count_questions(course, body)
        figures += len(figure_refs(body))
        body = namespace_references(body, md.stem)
        if course.parts:
            title = meta.get("title", md.stem).replace("Econometria \u2014 esame del ", "Esame del ")
            body = f"\\part{{{title}}}\n\n" + body
        pieces.append(body)
    stats = f"{len(paths)} {course.unit} \u00b7 {questions} domande"
    if figures:
        stats += f" \u00b7 {figures} figure"
    meta = {"title": course.volume_title, "subtitle": course.volume_subtitle, "stats": stats}
    return "\n\n".join(pieces), meta


def edition_markdown(course: Course, spec: Volume) -> tuple[str, dict[str, str]]:
    """Join the sources matching ``spec.pattern`` into one document, a chapter per source.

    Args:
        course: The course the sources belong to.
        spec: The edition to build.

    Returns:
        The Markdown body and its title-page fields. Headings of each source move
        one level down under a chapter named after the source.
    """
    pieces, tests, answers, questions = [], 0, 0, 0
    paths = sorted(course.src_dir.glob(spec.pattern))
    for md in paths:
        meta, body = course.load(md)
        tests += len(re.findall(r'heading="(?:T\.)?\d+"', body))
        answers += len(re.findall(r"\*\*(?:T\.)?\d+\) [A-D]\.", body))
        questions += count_questions(course, body)
        body = namespace_references(body, md.stem)
        body = re.sub(r"^(#{1,5}) ", r"\1# ", body, flags=re.M)
        number = re.search(r"_(\d+)$", md.stem)
        title = meta.get("capitolo") or (
            f"{spec.chapter_label} {int(number.group(1)):02d}" if number else md.stem)
        pieces.append(f"# {title}\n\n{body}")
    if spec.unit:
        stats = f"{len(paths)} {spec.unit} \u00b7 {questions} domande"
    else:
        stats = (f"{len(paths)} appelli \u00b7 {tests} domande a risposta multipla" if tests
                 else f"{len(paths)} appelli svolti \u00b7 {answers} risposte motivate")
    meta = {"title": spec.title, "subtitle": spec.subtitle, "stats": stats, "disclaimer": spec.disclaimer}
    return "\n\n".join(pieces), meta


# ------------------------------------------------------------------------ cli
def sources(course: Course) -> list[Path]:
    return sorted(course.src_dir.glob(course.pattern))


def documents(course: Course, source: Path) -> list[tuple[str, dict[str, str], str]]:
    """Return what one source prints, each as (file stem, title-page fields, Markdown body).

    The source itself comes first; a course with blank papers adds the paper of the same sitting.
    """
    meta, body = course.load(source)
    printed = [(source.stem, meta, body)]
    if course.paper:
        printed.append(_blank_edition(course.paper, source.stem, meta, body))
    return printed


def _blank_edition(paper: Paper, stem: str, meta: dict[str, str], body: str) -> tuple[str, dict[str, str], str]:
    try:
        text = blank_paper(body)
    except ValueError as unprintable:
        raise ValueError(f"{stem}: {unprintable}") from unprintable
    paper_stem = stem.replace(paper.solution_prefix, paper.paper_prefix, 1)
    exercises = len(re.findall(r"^# ", text, re.M))
    questions = len(re.findall(r"^## ", text, re.M))
    # A past sitting belongs to no current year, so the title page shows no date.
    fields = {"title": meta.get("title", paper_stem), "subtitle": paper.subtitle,
              "stats": f"{exercises} esercizi \u00b7 {questions} domande",
              "disclaimer": paper.disclaimer, "date": ""}
    return paper_stem, fields, text


def list_course(course: Course) -> None:
    print(f"{course.slug}:")
    for p in sources(course):
        _meta, body = course.load(p)
        pdf = course.outdir / f"{p.stem}.pdf"
        print(f"  {p.stem:52s} {len(body.splitlines()):5d} righe  "
              f"{count_questions(course, body):3d} domande  {len(figure_refs(body)):2d} figure  "
              f"pdf:{'si' if pdf.exists() else 'no'}")


def _print_pdf(course: Course, stem: str, body: str, meta: dict[str, str], toc_depth: int, keep: bool) -> None:
    print(f"==> {stem}")
    out = render(course, stem, body, meta, toc_depth, keep)
    print(f"    {out.relative_to(REPO)}")


def _selected_sources(course: Course, every: bool, key: str | None) -> list[Path]:
    if every:
        return sources(course)
    return [p for p in sources(course) if key in p.stem] if key else []


def _build_sources(course: Course, todo: list[Path], toc_depth: int, keep: bool) -> int:
    built = 0
    for source in todo:
        for stem, meta, body in documents(course, source):
            _print_pdf(course, stem, body, meta, toc_depth, keep)
            built += 1
    return built


def _build_volume(course: Course, toc_depth: int, keep: bool) -> int:
    if not course.volume or not sources(course):
        return 0
    body, meta = volume_markdown(course)
    depth = max(toc_depth, 3) if course.parts else toc_depth
    _print_pdf(course, course.volume, body, meta, depth, keep)
    return 1


def _build_editions(course: Course, toc_depth: int, keep: bool) -> int:
    built = 0
    for spec in course.volumes:
        if not any(course.src_dir.glob(spec.pattern)):
            print(f"nessun sorgente per {spec.stem}: genera prima i sorgenti del corso", file=sys.stderr)
            continue
        body, meta = edition_markdown(course, spec)
        _print_pdf(course, spec.stem, body, meta, max(toc_depth, 2), keep)
        built += 1
    return built


def _build_course(course: Course, args: argparse.Namespace) -> int:
    """Return how many PDFs of ``course`` the request wrote."""
    built = _build_sources(course, _selected_sources(course, args.all, args.exam), args.toc_depth, args.keep)
    if args.volume:
        built += _build_volume(course, args.toc_depth, args.keep)
        built += _build_editions(course, args.toc_depth, args.keep)
    return built


def _parse_arguments(argv: list[str] | None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corso", action="append", choices=sorted(COURSES),
                    help="limita a un corso (ripetibile); di default tutti")
    ap.add_argument("--list", action="store_true", help="elenca i sorgenti e i PDF")
    ap.add_argument("--all", action="store_true", help="compila ogni sorgente")
    ap.add_argument("--exam", metavar="CHIAVE",
                    help="compila i sorgenti il cui nome contiene CHIAVE (es. 2023-12-21, 04)")
    ap.add_argument("--volume", action="store_true", help="compila anche il volume unico")
    ap.add_argument("--toc-depth", type=int, default=2)
    ap.add_argument("--keep", action="store_true", help="conserva i file .tex intermedi")
    return ap.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_arguments(argv)
    courses = [COURSES[c] for c in args.corso] if args.corso else list(COURSES.values())
    if args.list or not (args.all or args.exam or args.volume):
        for course in courses:
            list_course(course)
        return 0

    built = sum(_build_course(course, args) for course in courses)
    if not built:
        print(f"nessun sorgente corrisponde a {args.exam!r}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    piattaforma.usa_utf8_nei_flussi()
    raise SystemExit(main())
