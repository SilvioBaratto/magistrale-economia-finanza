"""Tests that the build scripts and the export print the title pages and the README the golden files pin.

Each test names the requirement it checks (``design §6``, migration step 4: the build scripts read
author, university, year, course codes and teachers from ``.studio/``, and the printed output is
fixed by the golden files; the repo tracks no work items) and the function it validates. Run from
the repo root:

    python3 -m unittest discover -s latex/tests -p 'test_*.py'

The golden files in ``golden/`` hold the title pages and the README rows; a legitimate change of
either rewrites them on purpose.
"""

import contextlib
import dataclasses
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from types import ModuleType
from unittest import mock

# tests/ -> latex/ -> repository root
LATEX_LEVEL = 1
REPO_LEVEL = 2
LATEX_DIR = Path(__file__).resolve().parents[LATEX_LEVEL]
REPO_DIR = Path(__file__).resolve().parents[REPO_LEVEL]
GOLDEN_DIR = Path(__file__).resolve().parent / "golden"
sys.path.insert(0, str(LATEX_DIR))
sys.path.insert(0, str(REPO_DIR))

import build_esami  # noqa: E402
from studiolib import piattaforma  # noqa: E402
from studiolib.corsi import TOP_KEYS, carica_corsi  # noqa: E402
from studiolib.repo import REPO_CONFIG, ROOT_VARIABLE, carica_repo  # noqa: E402

try:
    import export_github  # noqa: E402
except ModuleNotFoundError as missing:
    # The copy of this file inside the public export has no export script beside it.
    if missing.name != "export_github":
        raise
    export_github = None

needs_export_script = unittest.skipIf(
    export_github is None, "export_github.py non e' nell'export pubblico: prova solo del repository privato")

TOC_DEPTH = 2
CLEAN_ENVIRONMENT_KEYS = ("PATH", "HOME", "LANG", "LC_ALL")
# What render() hands to pandoc as "-M key=value" is the title page; graphicspath is an absolute
# path of the machine, not metadata.
MACHINE_KEYS = ("graphicspath",)
README_DISPENSE_HEADING = "## Dispense"
VAULT_FOLDERS = ("01-Econometria", "03-Legislazione-Bancaria-1", "04-Legislazione-Bancaria-2",
                 "11-Finanza-Strategica")
LECTURE_NOTE = "2026-01-15 Prova.md"
LIBRARY_DIR = REPO_DIR / "plugin" / "studio" / "lib"
# A frozen course, and a vault no course file claims: the README lists the first by its name and code.
FROZEN_VAULT = "14-Economia-Rischio-Assicurazioni"
UNCONFIGURED_VAULT = "99-Senza-Configurazione"
# Vault folders that do not exist: the README must name none of them.
REMOVED_VAULT_PREFIXES = ("05-", "08-", "09-", "10-")
EXPECTED_EXPORT_COURSES = {
    "01-Econometria": ("Econometria", "EM0004"),
    "03-Legislazione-Bancaria-1": ("Legislazione Bancaria — modulo 1", "EM2101"),
    "04-Legislazione-Bancaria-2": ("Legislazione Bancaria — modulo 2", "EM2101"),
    "07-Gestione-della-Banca": ("Gestione della Banca", "EM2102"),
    "11-Finanza-Strategica": ("Finanza Strategica", "EM5005"),
    FROZEN_VAULT: ("Economia del Rischio e delle Assicurazioni", "EM2080"),
    "15-Politiche-Finanziarie-Aziendali": ("Politiche Finanziarie Aziendali", "EM0010"),
}
QUIZ_EXAM = """# Test completo — ESAME

## Materia 1: Matematica

**1.** Quanto fa due più due?
- a) tre
- b) quattro
- c) cinque
- d) sei
"""
QUIZ_SOLUTIONS = """# Test completo — SOLUZIONI

## Materia 1: Matematica

Chiave rapida: 1=B

**1.** Quanto fa due più due?
- a) tre
- b) quattro ✅
- c) cinque
- d) sei

> **Risposta: B.** La somma è quattro.
"""


class StopBeforePandoc(Exception):
    """Raised by the stand-in for ``run`` once the pandoc command line is known."""


def pandoc_metadata(course: build_esami.Course, slug: str, meta: dict[str, str]) -> dict[str, str]:
    """Return the title-page fields ``render`` passes to pandoc, without running pandoc.

    Args:
        course: Course whose material is rendered.
        slug: Output file stem.
        meta: Fields the source or the volume supplies itself.
    """
    seen: dict[str, str] = {}

    def fake_run(cmd: list[str], cwd: Path | None = None) -> None:
        seen.update(cmd[i + 1].split("=", 1) for i, arg in enumerate(cmd) if arg == "-M")
        raise StopBeforePandoc

    with tempfile.TemporaryDirectory() as scratch:
        build_dir = property(lambda self: Path(scratch) / self.slug.replace("/", "_"))
        with mock.patch.object(build_esami, "run", fake_run), \
                mock.patch.object(build_esami.Course, "build_dir", build_dir):
            try:
                build_esami.render(course, slug, "", meta, TOC_DEPTH, keep=False)
            except StopBeforePandoc:
                pass
    return {key: value for key, value in seen.items() if key not in MACHINE_KEYS}


def course_title_pages(course: build_esami.Course) -> dict[str, dict[str, str]]:
    """Return every title page ``build_esami.main`` can print for ``course``.

    The keys are ``single`` (a source with no front matter of its own), ``volume`` (the single
    volume, when there is one), ``edition:<stem>`` for each extra edition and ``paper`` (the blank
    paper of a source, for a course that derives one).
    """
    pages = {"single": pandoc_metadata(course, "sorgente", {})}
    if course.volume:
        pages["volume"] = pandoc_metadata(
            course, course.volume,
            {"title": course.volume_title, "subtitle": course.volume_subtitle})
    for edition in course.volumes:
        pages[f"edition:{edition.stem}"] = pandoc_metadata(
            course, edition.stem,
            {"title": edition.title, "subtitle": edition.subtitle, "disclaimer": edition.disclaimer})
    if course.paper:
        with tempfile.TemporaryDirectory() as scratch:
            source = Path(scratch) / f"{course.paper.solution_prefix}sorgente.md"
            source.write_text("", encoding="utf-8", newline="\n")
            _solution, (stem, meta, _body) = build_esami.documents(course, source)
            pages["paper"] = pandoc_metadata(course, stem, meta)
    return pages


def collect_title_pages() -> dict[str, dict]:
    """Return the title pages of every ``build_esami.COURSES`` entry, plus the entry-test bank's."""
    pages: dict[str, dict] = {slug: course_title_pages(course)
                              for slug, course in build_esami.COURSES.items()}
    entry_test = build_esami.COURSES["test-ingresso"]
    for kind, raw in (("esame", QUIZ_EXAM), ("soluzioni", QUIZ_SOLUTIONS)):
        quiz_meta, _body = build_esami.quiz_markdown(raw)
        pages["test-ingresso"][f"quiz:{kind}"] = pandoc_metadata(entry_test, f"quiz-{kind}", quiz_meta)
    return pages


def build_fake_export(out: Path) -> None:
    """Fill ``out`` with the empty vaults, handout PDFs and lecture notes the README lists."""
    (out / "dispense").mkdir()
    for folder in VAULT_FOLDERS:
        (out / "obsidian" / folder).mkdir(parents=True)
        (out / "dispense" / f"{export_github.slugify(folder)}.pdf").write_bytes(b"")
    for version in export_github.APPUNTI_VERSIONS:
        (out / "dispense" / version.folder).mkdir()
        for folder in VAULT_FOLDERS[:2]:
            notes = out / "obsidian" / folder / version.folder
            notes.mkdir()
            (notes / LECTURE_NOTE).write_text("# Prova\n", encoding="utf-8", newline="\n")
            merged = out / "dispense" / version.folder / f"{export_github.slugify(folder)}.pdf"
            merged.write_bytes(b"")


def collect_export_readme() -> dict[str, object]:
    """Return the parts of the export README that name courses, authors and years."""
    with tempfile.TemporaryDirectory() as scratch, \
            mock.patch.object(export_github, "OUT", Path(scratch)):
        build_fake_export(Path(scratch))
        text = export_github.readme()
        return {
            "intro": text[:text.index(README_DISPENSE_HEADING)],
            "dispense_rows": [line for line in text.splitlines()
                              if line.startswith("| ") and "[note](obsidian/" in line],
            "appunti_section": export_github.appunti_section(),
        }


def read_golden(name: str) -> dict:
    """Return the parsed golden file ``name``."""
    return json.loads((GOLDEN_DIR / name).read_text(encoding="utf-8"))


class GoldenOutputTest(unittest.TestCase):
    """The title pages and the export README equal the golden files."""

    maxDiff = None

    def test_title_page_meta_matches_golden(self) -> None:
        """Validates `build_esami.render`: title, author, university, year, course code and
        disclaimer of every ``COURSES`` entry equal the golden file."""
        golden = read_golden("build_esami_meta.json")
        current = collect_title_pages()
        self.assertEqual(sorted(current), sorted(golden))
        for slug, pages in golden.items():
            with self.subTest(slug=slug):
                self.assertEqual(current[slug], pages)

    @needs_export_script
    def test_export_rows_match_golden(self) -> None:
        """Validates `export_github.readme`: the intro text, the Legislazione Bancaria, Econometria
        and Finanza Strategica rows and the lecture-note tables of the README equal the golden file."""
        golden = read_golden("export_rows.json")
        current = collect_export_readme()
        for part, expected in golden.items():
            with self.subTest(part=part):
                self.assertEqual(current[part], expected)


def load_module(path: Path, studio_root: Path) -> ModuleType:
    """Import ``path`` under a throw-away name while ``$STUDIO_ROOT`` points at ``studio_root``.

    The module is registered while it runs because its dataclasses look themselves up there.
    """
    name = f"_config_build_{path.stem}"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        with mock.patch.dict(os.environ, {ROOT_VARIABLE: str(studio_root)}):
            spec.loader.exec_module(module)
    finally:
        del sys.modules[name]
    return module


def set_toml_text(path: Path, key: str, value: str) -> bool:
    """Rewrite the top-level ``key = "..."`` line of ``path``; return whether the key was there."""
    text = path.read_text(encoding="utf-8")
    edited, count = re.subn(rf'^{key} = ".*"$', f'{key} = "{value}"', text, flags=re.M)
    path.write_text(edited, encoding="utf-8", newline="\n")
    return bool(count)


class EditionStatisticsTest(unittest.TestCase):
    """The title page of a single-file edition counts what its sources hold."""

    def edition_stats(self, source: str) -> str:
        """Return the statistics line of an edition built from one ``source``."""
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        folder = Path(scratch.name)
        (folder / "PFA_Simulato_01.md").write_text(source, encoding="utf-8", newline="\n")
        course = dataclasses.replace(
            build_esami.COURSES["politiche-finanziarie-aziendali"], src=folder)
        edition = dataclasses.replace(course.volumes[0], pattern="PFA_*.md")
        _body, meta = build_esami.edition_markdown(course, edition)
        return meta["stats"]

    def test_question_headed_with_a_t_prefix_is_counted(self) -> None:
        """Validates `build_esami.edition_markdown`: a block headed ``T.1`` counts as a question."""
        source = '::::: {.callout kind="question" heading="T.1"}\nDomanda?\n:::::\n'
        self.assertEqual(self.edition_stats(source), "1 appelli · 1 domande a risposta multipla")

    def test_answer_with_a_t_prefix_and_the_letter_d_is_counted(self) -> None:
        """Validates `build_esami.edition_markdown`: the answer line ``**T.1) D.**`` is counted."""
        stats = self.edition_stats("**T.1) D.** Motivazione.\n")
        self.assertEqual(stats, "1 appelli svolti · 1 risposte motivate")


class ScratchStudioTestCase(unittest.TestCase):
    """Base for the tests that run the scripts against a copy of ``.studio/`` they may edit."""

    def scratch_studio(self) -> Path:
        """Return the root of a temporary repository holding a copy of the real ``.studio/``."""
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        root = Path(scratch.name)
        shutil.copytree(REPO_DIR / ".studio", root / ".studio")
        return root


class BuildConfigTest(ScratchStudioTestCase):
    """The build scripts take what they print from ``.studio/``, not from literals."""

    def test_author_university_and_year_come_from_the_repo_config(self) -> None:
        """Validates `build.py` and `build_esami.py`: ``AUTHOR``, ``UNIVERSITY`` and the year follow
        ``.studio/repo.toml``."""
        root = self.scratch_studio()
        for key, value in (("autore", "Mario Rossi"), ("universita", "Università di Prova"),
                           ("anno_accademico", "2030/2031")):
            self.assertTrue(set_toml_text(root / ".studio" / "repo.toml", key, value))
        handout = load_module(LATEX_DIR / "build.py", root)
        exams = load_module(LATEX_DIR / "build_esami.py", root)
        self.assertEqual((handout.AUTHOR, handout.UNIVERSITY, handout.DATE),
                         ("Mario Rossi", "Università di Prova", "2030/2031"))
        self.assertEqual((exams.AUTHOR, exams.UNIVERSITY, exams.ACCADEMICO),
                         ("Mario Rossi", "Università di Prova", "2030/2031"))

    def test_course_code_and_teacher_come_from_the_course_config(self) -> None:
        """Validates `build_esami.COURSES`: the code and the teacher named in every disclaimer
        follow the course files, including the exercises product of Econometria."""
        root = self.scratch_studio()
        for course_file in (root / ".studio" / "corsi").glob("*.toml"):
            set_toml_text(course_file, "codice", "EM0000")
            set_toml_text(course_file, "docente", "Anna Bianchi")
        exams = load_module(LATEX_DIR / "build_esami.py", root)
        for slug in ("econometria", "econometria/esercitazioni", "legislazione-bancaria-1",
                     "legislazione-bancaria-2", "finanza-strategica", "economia-rischio-assicurazioni"):
            course = exams.COURSES[slug]
            with self.subTest(slug=slug):
                self.assertEqual(course.coursecode, "EM0000")
                self.assertIn("EM0000", course.disclaimer)
                self.assertIn("prof. Anna Bianchi", course.disclaimer)
        for slug in ("finanza-strategica", "economia-rischio-assicurazioni"):
            with self.subTest(slug=slug, edition="simulated exams"):
                self.assertIn("EM0000, prof. Anna Bianchi", exams.COURSES[slug].volumes[0].disclaimer)
        self.assertEqual(exams.COURSES["test-ingresso"].coursecode, "")

    def test_course_without_a_config_file_stops_the_import_naming_the_slug(self) -> None:
        """Validates `build_esami.config_of`: a ``COURSES`` slug with no file in ``.studio/corsi/``
        raises ``KeyError`` naming the slug when the module loads."""
        root = self.scratch_studio()
        (root / ".studio" / "corsi" / "test-ingresso.toml").unlink()
        with self.assertRaises(KeyError) as raised:
            load_module(LATEX_DIR / "build_esami.py", root)
        self.assertIn("test-ingresso", str(raised.exception))

    def test_exercises_are_a_product_of_econometria(self) -> None:
        """Validates `build_esami.config_of`: ``econometria/esercitazioni`` has no file of its own
        and takes the one of ``econometria``."""
        self.assertEqual(build_esami.config_of("econometria/esercitazioni").id, "econometria")
        with self.assertRaises(KeyError):
            build_esami.config_of("corso-inventato")

    def test_course_with_a_disclaimer_but_no_teacher_is_reported(self) -> None:
        """Validates `build_esami.config_for_disclaimer`: a course whose disclaimer names a teacher
        and whose file lacks one stops the import with a message naming the course and the key."""
        root = self.scratch_studio()
        course_file = root / ".studio" / "corsi" / "finanza-strategica.toml"
        course_file.write_text(re.sub(r"^docente = .*\n", "", course_file.read_text(encoding="utf-8"),
                                      flags=re.M), encoding="utf-8", newline="\n")
        with self.assertRaises(ValueError) as raised:
            load_module(LATEX_DIR / "build_esami.py", root)
        self.assertIn("finanza-strategica", str(raised.exception))
        self.assertIn("docente", str(raised.exception))


@needs_export_script
class ExportConfigTest(ScratchStudioTestCase):
    """The export names courses, university and year from ``.studio/``."""

    def readme_rows(self, *vaults: str) -> list[str]:
        """Return the dispense-table rows of a fake export whose vault holds only ``vaults``."""
        with tempfile.TemporaryDirectory() as scratch, \
                mock.patch.object(export_github, "OUT", Path(scratch)):
            for vault in vaults:
                (Path(scratch) / "obsidian" / vault).mkdir(parents=True)
            return [line for line in export_github.readme().splitlines()
                    if line.startswith("| ") and "[note](obsidian/" in line]

    def test_export_courses_come_from_the_config(self) -> None:
        """Validates `export_github.COURSES`: one entry per configured vault, with its display
        name and code, and none for a vault whose folder does not exist."""
        self.assertEqual(export_github.COURSES, EXPECTED_EXPORT_COURSES)
        self.assertFalse([folder for folder in export_github.COURSES
                          if folder.startswith(REMOVED_VAULT_PREFIXES)])

    def test_frozen_course_row_carries_its_name_and_code(self) -> None:
        """Validates `export_github.readme`: a frozen course shows its display name and code, not
        its folder name."""
        (row,) = self.readme_rows(FROZEN_VAULT)
        self.assertTrue(row.startswith("| Economia del Rischio e delle Assicurazioni | EM2080 | "), row)

    def test_folder_without_a_config_keeps_its_folder_name(self) -> None:
        """Validates `export_github.readme`: a vault no course file claims is listed by its folder
        name with an empty code."""
        (row,) = self.readme_rows(UNCONFIGURED_VAULT)
        self.assertTrue(row.startswith(f"| {UNCONFIGURED_VAULT} |  | "), row)

    def test_university_and_year_come_from_the_repo_config(self) -> None:
        """Validates `export_github.readme`: the intro names the university and the academic year
        of ``.studio/repo.toml``."""
        root = self.scratch_studio()
        repo_file = root / ".studio" / "repo.toml"
        self.assertTrue(set_toml_text(repo_file, "universita", "Università di Prova"))
        self.assertTrue(set_toml_text(repo_file, "anno_accademico", "2030/2031"))
        export = load_module(REPO_DIR / "export_github.py", root)
        with tempfile.TemporaryDirectory() as scratch:
            export.OUT = Path(scratch)
            (export.OUT / "obsidian").mkdir()
            readme = export.readme()
        self.assertIn("dell'Università di Prova, A.A. 2030/2031", readme)

    def test_rebuilds_inside_github_read_the_config_of_the_export(self) -> None:
        """Validates `export_github.rebuild_dispense` and `rebuild_appunti`: the scripts copied into
        ``github/latex`` take their configuration from ``github/``, even when the shell exports a
        ``$STUDIO_ROOT`` of its own."""
        with tempfile.TemporaryDirectory() as scratch, \
                mock.patch.dict(os.environ, {ROOT_VARIABLE: "/altro/repository"}), \
                mock.patch.object(export_github, "OUT", Path(scratch)), \
                mock.patch.object(export_github.subprocess, "run") as run, \
                contextlib.redirect_stdout(io.StringIO()):
            export_github.rebuild_dispense({"01-Econometria"})
            export_github.rebuild_appunti({("appunti", "01-Econometria")})
        self.assertEqual(run.call_count, 2)
        for call in run.call_args_list:
            with self.subTest(command=call.args[0][1]):
                self.assertEqual(call.kwargs["env"][ROOT_VARIABLE], scratch)


@needs_export_script
class ExportStandaloneTest(unittest.TestCase):
    """The export builds by itself: it ships the library and the configuration, minus the private part.

    One scratch export is made from a trimmed copy of this repository with the functions of
    ``export_github`` that copy; ``main`` is never run.
    """

    @classmethod
    def setUpClass(cls) -> None:
        scratch = tempfile.TemporaryDirectory()
        cls.addClassCleanup(scratch.cleanup)
        cls.export = Path(scratch.name) / "github"
        source = cls.make_source(Path(scratch.name) / "sorgente")
        with mock.patch.object(export_github, "ROOT", source), \
                mock.patch.object(export_github, "OUT", cls.export):
            cls.export.mkdir()
            export_github.copy_sources()
            export_github.copy_build_support()
        cls.private = carica_repo(REPO_DIR)

    @staticmethod
    def make_source(source: Path) -> Path:
        """Return a repository root holding the scripts, the library and the configuration of this one.

        The library comes with its tests and caches, and ``.studio/`` with a ledger and a Syncthing
        conflict copy, so that the export has something to leave out. The vault has one note, because
        ``build.py`` stops on an empty one; the other content folders are empty.
        """
        latex = source / "latex"
        latex.mkdir(parents=True)
        for script in LATEX_DIR.glob("*.py"):
            shutil.copy2(script, latex / script.name)
        shutil.copytree(LATEX_DIR / "tests", latex / "tests", ignore=shutil.ignore_patterns("__pycache__"))
        (latex / "Makefile").write_bytes((LATEX_DIR / "Makefile").read_bytes())
        for folder in ("dispense", "esami", "Formulari"):
            (source / folder).mkdir()
        (source / "obsidian" / "01-Prova").mkdir(parents=True)
        (source / "obsidian" / "01-Prova" / "Indice.md").write_text("# Prova\n", encoding="utf-8", newline="\n")
        shutil.copytree(LIBRARY_DIR / "studiolib", source / "plugin" / "studio" / "lib" / "studiolib")
        shutil.copytree(REPO_DIR / ".studio", source / ".studio")
        (source / ".studio" / "registro-portatile.jsonl").write_text("{}\n", encoding="utf-8", newline="\n")
        shutil.copy2(source / ".studio" / "corsi" / "econometria.toml",
                     source / ".studio" / "corsi" / "econometria.sync-conflict-20260101-000000-ABCDEFG.toml")
        return source

    def run_clean(self, *command: str) -> "subprocess.CompletedProcess[str]":
        """Run ``command`` in the exported tree, with no ``PYTHONPATH`` and no ``$STUDIO_ROOT``.

        Validates the clean environment of portabilita design A s.2 and D (T9): the variables Windows
        needs to start Python at all (``SYSTEMROOT``) stay, because without them ``asyncio`` cannot load.
        """
        environment = piattaforma.ambiente_figlio(solo=CLEAN_ENVIRONMENT_KEYS)
        return subprocess.run([sys.executable, *command], cwd=self.export / "latex", env=environment,
                              capture_output=True, encoding="utf-8", errors="replace", check=False)

    def test_exported_repo_toml_leaves_out_the_private_fields(self) -> None:
        """Validates `export_github.public_repo_config`: the generated ``repo.toml`` has the public
        keys with the real values, and neither the recorder nor the private repository."""
        text = (self.export / REPO_CONFIG).read_text(encoding="utf-8")
        for private in (*self.private.recorder, self.private.repo_privato, "recorder", "repo_privato"):
            with self.subTest(private=private):
                self.assertNotIn(private, text)
        exported = carica_repo(self.export)
        self.assertEqual((exported.recorder, exported.repo_privato), ((), None))
        for key in export_github.PUBLIC_REPO_KEYS:
            with self.subTest(key=key):
                self.assertEqual(getattr(exported, key), getattr(self.private, key))

    def test_exported_library_has_the_modules_and_nothing_else(self) -> None:
        """Validates `export_github.copy_build_support`: ``studiolib`` ships its modules, without
        ``tests/`` or caches."""
        library = self.export / "plugin" / "studio" / "lib" / "studiolib"
        modules = sorted(path.name for path in (LIBRARY_DIR / "studiolib").glob("*.py"))
        self.assertEqual(sorted(path.name for path in library.iterdir()), modules)

    def test_exported_studio_holds_the_courses_and_the_generated_repo_toml(self) -> None:
        """Validates `export_github.copy_build_support`: ``.studio/`` has ``repo.toml`` and one file
        per course that loads with the public keys at their real values, with no ledger, no
        conflict copy and no run state."""
        courses = sorted(path.name for path in (REPO_DIR / ".studio" / "corsi").glob("*.toml"))
        self.assertEqual(sorted(path.name for path in (self.export / ".studio" / "corsi").iterdir()), courses)
        self.assertEqual(sorted(path.name for path in (self.export / ".studio").iterdir()),
                         ["corsi", "repo.toml"])
        exported, private = carica_corsi(self.export), carica_corsi(REPO_DIR)
        self.assertEqual(sorted(exported), sorted(private))
        for course_id, course in exported.items():
            for key in export_github.PUBLIC_COURSE_KEYS:
                with self.subTest(course=course_id, key=key):
                    self.assertEqual(getattr(course, key), getattr(private[course_id], key))

    def test_exported_course_files_leave_out_the_private_keys(self) -> None:
        """Validates `export_github.public_course_config`: an exported course file has none of the
        keys outside ``PUBLIC_COURSE_KEYS``, and none of the values of the private ones (the folders
        no step reads, the paths of private scripts, the exam sources, the recording settings)."""
        private_keys = set(TOP_KEYS) - set(export_github.PUBLIC_COURSE_KEYS)
        private_courses = carica_corsi(REPO_DIR)
        for path in sorted((self.export / ".studio" / "corsi").glob("*.toml")):
            text = path.read_text(encoding="utf-8")
            with self.subTest(course=path.stem):
                self.assertEqual(set(tomllib.loads(text)) & private_keys, set())
                course = private_courses[path.stem]
                private_values = [*course.ignora, *course.ancora_lettori]
                if course.fonte:
                    private_values.append(course.fonte)
                for value in private_values:
                    self.assertNotIn(value, text)

    def test_exported_scripts_list_their_material_in_a_clean_environment(self) -> None:
        """Validates `build.py` and `build_esami.py` in the export: both run with only the files the
        export ships, so a reader's ``cd latex && make`` finds the library and the configuration."""
        for script in ("build.py", "build_esami.py"):
            with self.subTest(script=script):
                finished = self.run_clean(script, "--list")
                self.assertEqual(finished.returncode, 0, finished.stderr)

    def test_exported_tests_pass_or_skip_in_the_export(self) -> None:
        """Validates this module in the export: the copy of the tests runs there, skipping what needs
        the private repository, and passes."""
        finished = self.run_clean("-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py")
        self.assertEqual(finished.returncode, 0, finished.stderr)
        self.assertIn("skipped", finished.stderr)

    def test_readme_tells_how_to_rebuild_with_the_shipped_configuration(self) -> None:
        """Validates `export_github.readme`: the text names the Python version the TOML needs and
        the folders that carry the configuration."""
        with tempfile.TemporaryDirectory() as scratch, \
                mock.patch.object(export_github, "OUT", Path(scratch)):
            (Path(scratch) / "obsidian").mkdir()
            text = export_github.readme()
        for expected in ("3.11", ".studio/", "plugin/studio/lib/studiolib/"):
            with self.subTest(expected=expected):
                self.assertIn(expected, text)


if __name__ == "__main__":
    unittest.main()
