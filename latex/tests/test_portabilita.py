"""Guards for the portability of the Python tooling outside the plugin: it must behave the same on
Windows, macOS and Linux.

Each test names the section of the design it enforces (portabilita design A, B, D and E) and the
function it validates. The static rules read the source with ``ast`` and so run the same on every
operating system; the process tests reproduce a Windows pipe (a console code page) where it can be
reproduced. Run from the repo root:

    python3 -m unittest discover -s latex/tests -p 'test_*.py'
"""

import ast
import contextlib
import importlib.util
import io
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

# tests/ -> latex/ -> repository root
LATEX_LEVEL = 1
REPO_LEVEL = 2
THIS_FILE = Path(__file__).resolve()
LATEX_DIR = THIS_FILE.parents[LATEX_LEVEL]
REPO_DIR = THIS_FILE.parents[REPO_LEVEL]
LIBRARY_DIR = REPO_DIR / "plugin" / "studio" / "lib"
FIGURE_SRC_DIR = LATEX_DIR / "figure-src"
for entry in (LATEX_DIR, REPO_DIR, LIBRARY_DIR, FIGURE_SRC_DIR):
    sys.path.insert(0, str(entry))

import build  # noqa: E402
import build_esami  # noqa: E402
import verifica_orale  # noqa: E402
from studiolib import piattaforma, scrittura  # noqa: E402
from studiolib.impronte import impronta_del_testo  # noqa: E402

try:
    import export_github  # noqa: E402
except ModuleNotFoundError as missing:
    # The copy of this file inside the public export has no export script beside it.
    if missing.name != "export_github":
        raise
    export_github = None

try:
    import latin_modern  # noqa: E402
except ModuleNotFoundError as missing:
    if missing.name != "latin_modern":
        raise
    latin_modern = None

MOTIVO_SENZA_EXPORT = "export_github.py non e' nell'export pubblico: prova solo del repository privato"
MOTIVO_SENZA_FIGURE = "latex/figure-src non e' nella copia di prova dell'export"
MOTIVO_SENZA_TRACCE = "le tracce d'orale non sono nella copia di prova dell'export"
ORAL_TRACKS_DIR = LATEX_DIR / "esami" / "legislazione-bancaria-1" / "src"
needs_export_script = unittest.skipIf(export_github is None, MOTIVO_SENZA_EXPORT)
needs_figure_sources = unittest.skipIf(latin_modern is None, MOTIVO_SENZA_FIGURE)
needs_oral_tracks = unittest.skipUnless(ORAL_TRACKS_DIR.is_dir(), MOTIVO_SENZA_TRACCE)
# verifica_orale.py loads the branch map with PyYAML, which is not part of the standard library.
YAML_MODULE = "yaml"
MOTIVO_SENZA_YAML = "PyYAML non e' installato: verifica_orale.py non puo' leggere la mappa dei rami"
needs_pyyaml = unittest.skipIf(importlib.util.find_spec(YAML_MODULE) is None, MOTIVO_SENZA_YAML)

EXPORT_SCRIPT = "export_github.py"
THEORY_SCRIPT = LATEX_DIR / "esami" / "econometria" / "_teoria" / "estrai-figure-esame.py"
# Folders whose scripts are not production tooling of the export: the tests have their own rules below,
# and the scratch scripts of the theory folder are never exported.
NON_PRODUCTION_FOLDERS = frozenset({"tests", "_teoria", "__pycache__"})
TESTS_FOLDER = "tests"

# The names are spelled in pieces, so that this module, which states them, is not itself a violation.
FORBIDDEN_LITERALS = ("/" + "Volumes", "/" + "Users/", "/private" + "/tmp", "/usr/local/texlive" + "/20")
SHEBANG_PREFIX = "#" + "!"
TEMP_PREFIX = "/" + "tmp"
ARGV_PROGRAMS = frozenset({"python3", "python", "sh", "/bin/sh"})
EXECUTABLE_BITS = 0o111
EXECUTABLE_STAT_NAMES = ("S_IXUSR", "S_IXGRP", "S_IXOTH", "S_IEXEC")
CHMOD_MODE_POSITION = 1
FORBIDDEN_METHODS = frozenset({"symlink_to"})
FORBIDDEN_MODULE_CALLS = frozenset({("os", "symlink"), ("os", "mkfifo"), ("os", "getppid"),
                                    ("shutil", "rmtree")})
HOME_VARIABLE = "HOME"

SUBPROCESS_MODULE = "subprocess"
READ_METHOD = "read_text"
WRITE_METHOD = "write_text"
OPEN_FUNCTIONS = frozenset({"open", "fdopen"})
OPEN_RECEIVERS = frozenset({"io", "os"})
SUBPROCESS_FUNCTIONS = frozenset({"run", "check_output", "check_call", "call", "Popen"})
SUBPROCESS_TEXT_KEYWORDS = ("text", "universal_newlines")
MODE_POSITION = 1
DEFAULT_OPEN_MODE = "r"
WRITING_MODE_LETTERS = "wax+"
BINARY_MODE_LETTER = "b"
BOM_ENCODING = "utf-8-sig"
SNIPPET_BREACH_LINES = [3, 4, 5, 6, 7, 9, 11]
RULE_SNIPPET = (
    "from pathlib import Path\nimport subprocess, os, shutil\n"
    "Path('a').read_text()\nPath('a').write_text('x', encoding='utf-8')\n"
    "Path('a').write_text('x', encoding='utf-8-sig', newline='\\n')\n"
    "open('f')\nopen('f', 'w', encoding='utf-8')\nopen('f', 'rb')\n"
    "subprocess.run(['x'], text=True)\nsubprocess.run(['x'], text=True, encoding='utf-8')\n"
    "p = '/" + "Users/x'\n")

LEGACY_CONSOLE_ENCODING = "cp1252"
BAD_UTF8_BYTES = b"caf\xe9 \x9d"
FAKE_TOOL_SOURCE = (f"import sys\nsys.stdout.buffer.write({BAD_UTF8_BYTES!r})\n"
                    "sys.stderr.buffer.write(b'warning: caf\\xe9 \\x9d\\n')\n")
OUTDIR_OPTION = "-outdir="
SLUG = "prova"
SLUG_PDF = f"{SLUG}.pdf"
FOLLOWING_ARGUMENT = 1
COPERTURA_TEMPLATE = """# Copertura

## Nota 01 — Prova · sha256 {digest}

| riga | argomento | id | stato |
|---|---|---|---|
| 1 | tema | 01-D1 | coperta |
"""
SEDUTA_TEXT = "# Prova\n\n## D1 — Domanda\n"
NOTE_LF_TEXT = "Prima riga\nSeconda riga con accento: è\n"
NOTE_EDITED_TEXT = "Prima riga\nSeconda riga cambiata\n"
ALL_FONT_CUTS = ("regular", "bold", "italic", "bolditalic")
INCOMPLETE_FONT_CUTS = ("regular", "bold", "italic")
LOCATOR_NAME = "kpsewhich"


# ----------------------------------------------------------------------------- the static rules
def call_name(call: ast.Call) -> str | None:
    """Return the name of the function or method a call names, whatever it is called on."""
    if isinstance(call.func, ast.Name):
        return call.func.id
    return call.func.attr if isinstance(call.func, ast.Attribute) else None


def receiver_name(call: ast.Call) -> str | None:
    """Return ``subprocess`` for ``subprocess.run(...)``: the plain name a method is called on, if any."""
    func = call.func
    if isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name):
        return func.value.id
    return None


def keyword_value(call: ast.Call, name: str) -> ast.expr | None:
    """Return the expression given for the keyword ``name``, or ``None`` when it is not given."""
    return next((keyword.value for keyword in call.keywords if keyword.arg == name), None)


def open_mode(call: ast.Call) -> str | None:
    """Return the mode text of an ``open`` call, or ``None`` when it is not a literal."""
    value = keyword_value(call, "mode")
    if value is None and len(call.args) > MODE_POSITION:
        value = call.args[MODE_POSITION]
    if value is None:
        return DEFAULT_OPEN_MODE
    return value.value if isinstance(value, ast.Constant) and isinstance(value.value, str) else None


def read_findings(call: ast.Call) -> list[str]:
    """Return the findings of a ``read_text`` call: it names its encoding."""
    return [] if keyword_value(call, "encoding") is not None else ["read without encoding"]


def write_findings(call: ast.Call) -> list[str]:
    """Return the findings of a text write: encoding and ``newline`` named, and no byte-order mark."""
    findings = [f"write without {name}" for name in ("encoding", "newline") if keyword_value(call, name) is None]
    encoding = keyword_value(call, "encoding")
    if isinstance(encoding, ast.Constant) and encoding.value == BOM_ENCODING:
        findings.append("write with a byte-order mark")
    return findings


def open_findings(call: ast.Call) -> list[str]:
    """Return the findings of a text-mode ``open``: a read names its encoding, a write also ``newline``."""
    mode = open_mode(call)
    if mode is None or BINARY_MODE_LETTER in mode:
        return []
    writes = any(letter in mode for letter in WRITING_MODE_LETTERS)
    return write_findings(call) if writes else read_findings(call)


def is_true(expression: ast.expr | None) -> bool:
    """Return whether ``expression`` is the literal ``True``."""
    return isinstance(expression, ast.Constant) and expression.value is True


def subprocess_findings(call: ast.Call) -> list[str]:
    """Return the findings of a child process read as text: ``text=True`` needs an explicit encoding."""
    wants_text = any(is_true(keyword_value(call, name)) for name in SUBPROCESS_TEXT_KEYWORDS)
    if wants_text and keyword_value(call, "encoding") is None:
        return ["child output read as text without encoding"]
    return []


def call_findings(call: ast.Call) -> list[str]:
    """Return the text-policy findings of one call, or none when it is not a file or process call."""
    name, receiver = call_name(call), receiver_name(call)
    if name == READ_METHOD:
        return read_findings(call)
    if name == WRITE_METHOD:
        return write_findings(call)
    if name in OPEN_FUNCTIONS and (receiver is None or receiver in OPEN_RECEIVERS):
        return open_findings(call)
    if name in SUBPROCESS_FUNCTIONS and receiver == SUBPROCESS_MODULE:
        return subprocess_findings(call)
    return []


def text_policy_findings(tree: ast.AST) -> list[str]:
    """Return ``line: message`` for every file or process call that does not state its text rules.

    The rules are those of portabilita design B "Enforcement" and design A (A-DEC): a read names its
    encoding, a write names encoding and ``newline`` and never writes a byte-order mark, and a child
    process whose output is text names the encoding it decodes with.
    """
    return [f"{node.lineno}: {problem}" for node in ast.walk(tree) if isinstance(node, ast.Call)
            for problem in call_findings(node)]


def docstring_ids(tree: ast.AST) -> set[int]:
    """Return the ``id`` of every string node that is a docstring."""
    ids = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            first = node.body[0] if node.body else None
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                ids.add(id(first.value))
    return ids


def string_constants(tree: ast.AST) -> list[ast.Constant]:
    """Return every string constant of ``tree``."""
    return [node for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, str)]


def literal_findings(tree: ast.AST) -> list[str]:
    """Return ``line: message`` for every string that holds a path of one person's machine."""
    return [f"{node.lineno}: path of one machine {forbidden!r}"
            for node in string_constants(tree) for forbidden in FORBIDDEN_LITERALS if forbidden in node.value]


def argv_finding(node: ast.AST) -> list[str]:
    """Return the R2 finding of a list or tuple whose first element is a bare interpreter or shell."""
    if not isinstance(node, (ast.List, ast.Tuple)) or not node.elts:
        return []
    first = node.elts[0]
    if isinstance(first, ast.Constant) and first.value in ARGV_PROGRAMS:
        return [f"{node.lineno}: R2 argv that starts with {first.value!r}"]
    return []


def string_findings(tree: ast.AST) -> list[str]:
    """Return the R1 and R2 findings about strings: a shebang, a first argv element, a ``/tmp`` path."""
    docstrings, findings = docstring_ids(tree), []
    for constant in string_constants(tree):
        if id(constant) in docstrings:
            continue
        if constant.value.startswith(SHEBANG_PREFIX):
            findings.append(f"{constant.lineno}: R1 a script written by the test (use the helper that makes fakes)")
        if constant.value.startswith(TEMP_PREFIX):
            findings.append(f"{constant.lineno}: R2 path under {TEMP_PREFIX}")
    for node in ast.walk(tree):
        findings += argv_finding(node)
    return findings


def exec_bit_findings(call: ast.Call) -> list[str]:
    """Return the R1 finding of a ``chmod`` that sets an execute bit."""
    if call_name(call) != "chmod":
        return []
    for argument in call.args[CHMOD_MODE_POSITION:]:
        for node in ast.walk(argument):
            numeric = isinstance(node, ast.Constant) and isinstance(node.value, int) and node.value & EXECUTABLE_BITS
            named = isinstance(node, ast.Attribute) and node.attr in EXECUTABLE_STAT_NAMES
            if numeric or named:
                return [f"{call.lineno}: R1 chmod with an execute bit"]
    return []


def forbidden_call_findings(call: ast.Call) -> list[str]:
    """Return the R4 and R6 findings: calls whose behaviour differs between systems."""
    name, receiver = call_name(call), receiver_name(call)
    if name in FORBIDDEN_METHODS or (receiver, name) in FORBIDDEN_MODULE_CALLS:
        return [f"{call.lineno}: R4 {name}"]
    if (receiver, name) == ("shutil", "which"):
        return [f"{call.lineno}: R6 shutil.which (use piattaforma.programma_disponibile)"]
    return []


def home_assignment_findings(node: ast.AST) -> list[str]:
    """Return the R5 finding of ``os.environ["HOME"] = ...``."""
    if not isinstance(node, ast.Assign):
        return []
    for target in node.targets:
        if isinstance(target, ast.Subscript) and isinstance(target.value, ast.Attribute) \
                and target.value.attr == "environ" and isinstance(target.slice, ast.Constant) \
                and target.slice.value == HOME_VARIABLE:
            return [f"{node.lineno}: R5 os.environ[{HOME_VARIABLE!r}] assigned"]
    return []


def portability_rule_findings(tree: ast.AST) -> list[str]:
    """Return the findings of rules R1 to R6 of portabilita design D N1 for one test file."""
    findings = text_policy_findings(tree) + string_findings(tree)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            findings += exec_bit_findings(node) + forbidden_call_findings(node)
        findings += home_assignment_findings(node)
    return findings


def parse(path: Path) -> ast.Module:
    """Return the syntax tree of the file ``path``, read as UTF-8."""
    return ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))


def production_files() -> list[Path]:
    """Return the Python files of the tooling that the export ships, minus tests and scratch scripts."""
    files = [path for path in LATEX_DIR.rglob("*.py")
             if not NON_PRODUCTION_FOLDERS & set(path.relative_to(LATEX_DIR).parts)]
    if (REPO_DIR / EXPORT_SCRIPT).is_file():
        files.append(REPO_DIR / EXPORT_SCRIPT)
    return sorted(files)


def latex_test_files() -> list[Path]:
    """Return the test modules of ``latex/``, this one excluded because it states the rules."""
    return sorted(path for path in LATEX_DIR.rglob("*.py")
                  if TESTS_FOLDER in path.relative_to(LATEX_DIR).parts and path != THIS_FILE)


def file_findings(files: list[Path], finder) -> list[str]:
    """Return ``file:line: message`` for every finding of ``finder`` over ``files``."""
    return [f"{path.relative_to(REPO_DIR).as_posix()}:{finding}" for path in files
            for finding in finder(parse(path))]


class StaticPolicyTest(unittest.TestCase):
    """The tooling states how it reads, writes and starts things, so no system default decides."""

    maxDiff = None

    def test_production_files_state_their_encoding_and_line_ends(self) -> None:
        """Validates portabilita design E s.2 "Guard test" 1 and design B "Enforcement": no ``read_text``,
        ``write_text`` or text-mode ``open`` without ``encoding`` (and ``newline`` for writes), no
        byte-order mark on a write, no child process read as text without ``encoding``."""
        files = production_files()
        self.assertIn(LATEX_DIR / "build.py", files)
        self.assertEqual(file_findings(files, text_policy_findings), [])

    def test_no_file_names_a_path_of_one_machine(self) -> None:
        """Validates portabilita design E s.2 "Guard test" 1: no ``/Volumes``, ``/Users/``,
        ``/private/tmp`` or ``/usr/local/texlive/20`` string in the tooling, scratch script included."""
        scratch = [THEORY_SCRIPT] if THEORY_SCRIPT.is_file() else []
        self.assertEqual(file_findings(production_files() + scratch, literal_findings), [])

    def test_test_files_follow_the_portability_rules(self) -> None:
        """Validates portabilita design D N2: the rules R1 to R6 of N1 over the tests of ``latex/``
        (no written script, no ``python3`` argv, no ``/tmp`` path, text policy, no raw symlink,
        fifo, parent id or ``rmtree``, no ``HOME`` assignment, no ``shutil.which``)."""
        files = latex_test_files()
        self.assertIn(LATEX_DIR / "tests" / "test_config_build.py", files)
        self.assertEqual(file_findings(files, portability_rule_findings), [])

    def test_the_rules_catch_what_they_describe(self) -> None:
        """Validates the rule functions of this module: each breach of a snippet is reported, and
        the allowed spellings are not."""
        snippet = ast.parse(RULE_SNIPPET)
        reported = text_policy_findings(snippet) + literal_findings(snippet)
        self.assertEqual(sorted({int(finding.split(":")[0]) for finding in reported}), SNIPPET_BREACH_LINES)


# ---------------------------------------------------------------------------- the piped console
class PipedConsoleTest(unittest.TestCase):
    """A Windows pipe uses the console code page; the tools must still write what they mean."""

    @needs_oral_tracks
    @needs_pyyaml
    def test_verifica_orale_does_not_raise_on_a_cp1252_pipe(self) -> None:
        """Validates portabilita design E s.2 "Guard test" 2 and design A s.3 (A-OUT): ``verifica_orale.py``
        run with ``PYTHONIOENCODING=cp1252``, as the Windows pipe of the Bash tool, writes its marks and
        ends without an exception, both with ``--quiet`` and with the ticks of a full run."""
        environment = piattaforma.ambiente_figlio(
            aggiunte={piattaforma.VARIABILE_CODIFICA_PYTHON: LEGACY_CONSOLE_ENCODING})
        for arguments in (["--quiet"], []):
            with self.subTest(arguments=arguments):
                finished = subprocess.run([sys.executable, str(LATEX_DIR / "verifica_orale.py"), *arguments],
                                          cwd=REPO_DIR, env=environment, capture_output=True,
                                          encoding="utf-8", errors="replace", check=False)
                self.assertNotIn("Traceback", finished.stderr)
                self.assertIn("tracce integre", finished.stdout)


# ---------------------------------------------------------------------- the build scripts' tools
def run_captured(module, command: list[str], cwd: Path) -> str:
    """Run ``module.run(command)`` and return what it wrote to standard error."""
    captured = io.StringIO()
    with contextlib.redirect_stderr(captured):
        module.run(command, cwd=cwd)
    return captured.getvalue()


class BuildRunTest(unittest.TestCase):
    """``run`` of the two build scripts starts programs through ``piattaforma`` and decodes UTF-8."""

    def test_tool_output_that_is_not_valid_in_any_code_page_does_not_raise(self) -> None:
        """Validates portabilita design A s.3 "Repository tools": ``build.run`` and ``build_esami.run``
        read the output of a tool as UTF-8 with replacement. The byte 0x9d, the end of a closing curly
        quote cut in two, is invalid in UTF-8 and undefined in cp1252: with ``text=True`` it raised."""
        with tempfile.TemporaryDirectory() as scratch:
            tool = Path(scratch) / "strumento.py"
            tool.write_text(FAKE_TOOL_SOURCE, encoding="utf-8", newline="\n")
            for module in (build, build_esami):
                with self.subTest(module=module.__name__):
                    self.assertIn("warning", run_captured(module, [str(tool)], Path(scratch)))

    def test_a_program_that_is_not_installed_stops_with_a_message(self) -> None:
        """Validates portabilita design A s.3: ``run`` resolves the program and, when it is absent,
        stops with the message of ``piattaforma`` naming the variable that points to it."""
        missing = "programma-che-non-esiste-per-prova"
        for module in (build, build_esami):
            with self.subTest(module=module.__name__):
                with self.assertRaises(SystemExit) as stopped:
                    module.run([missing])
                self.assertIn(piattaforma.PREFISSO_VARIABILE_PROGRAMMA, str(stopped.exception))


class LatexmkOutdirTest(unittest.TestCase):
    """XeLaTeX is given an output folder relative to where it runs, never the path of the repository."""

    def record_latexmk(self, module, call_render) -> tuple[list[str], Path]:
        """Run ``call_render`` with ``module.run`` replaced; return the latexmk command and its folder.

        The stand-in writes the PDF that latexmk would have produced in the folder the command names.
        """
        seen: dict[str, object] = {}

        def fake_run(cmd: list[str], cwd: Path | None = None) -> None:
            if cmd[0] != "latexmk":
                return
            seen["cmd"], seen["cwd"] = cmd, Path(cwd)
            outdir = next(arg.removeprefix(OUTDIR_OPTION) for arg in cmd if arg.startswith(OUTDIR_OPTION))
            produced = Path(cwd) / outdir
            produced.mkdir(parents=True, exist_ok=True)
            (produced / SLUG_PDF).write_bytes(b"%PDF")

        with mock.patch.object(module, "run", fake_run):
            call_render()
        return seen["cmd"], seen["cwd"]

    def test_build_passes_a_relative_outdir(self) -> None:
        """Validates portabilita design E s.2 (``build.py``): ``-outdir`` is the folder name beside the
        ``.tex``, so that the repository path, with its spaces or non-ASCII user, stays out of XeLaTeX."""
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            (root / "build").mkdir()
            (root / "tex").mkdir()
            with mock.patch.object(build, "BUILD", root / "build"), mock.patch.object(build, "TEXDIR", root / "tex"):
                command, folder = self.record_latexmk(
                    build, lambda: build.render(SLUG, "# Prova\n", {}, 1, True, pdf_dir=root / "pdf"))
            self.assertIn(f"{OUTDIR_OPTION}.aux-{SLUG}", command)
            self.assertEqual(folder, root / "tex")
            self.assertTrue((root / "pdf" / SLUG_PDF).is_file())

    def test_build_esami_builds_in_place(self) -> None:
        """Validates portabilita design E s.2 (``build_esami.py``): latexmk runs in the folder of the
        ``.tex`` with ``-outdir=.``, and the PDF is copied to the output folder of the course."""
        course = build_esami.COURSES["econometria"]
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            build_dir = property(lambda self: root / "build")
            out_dir = property(lambda self: root / "out")
            with mock.patch.object(build_esami.Course, "build_dir", build_dir), \
                    mock.patch.object(build_esami.Course, "outdir", out_dir):
                command, folder = self.record_latexmk(
                    build_esami, lambda: build_esami.render(course, SLUG, "# Prova\n", {}, 1, keep=True))
            self.assertIn(f"{OUTDIR_OPTION}.", command)
            self.assertEqual(folder, root / "build" / SLUG)
            self.assertTrue((root / "out" / SLUG_PDF).is_file())


# ------------------------------------------------------------------------ the oral-track digests
class NoteFingerprintTest(unittest.TestCase):
    """A note checked out with CRLF has the same fingerprint as its LF blob (portabilita design B)."""

    def check_coverage(self, note_bytes: bytes, recorded_digest: str) -> tuple[list[str], list[str]]:
        """Return the ``(problems, warnings)`` of ``controlla_copertura`` for one note and its audit digest."""
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            for folder in ("src", "note"):
                (root / folder).mkdir()
            (root / "src" / "LEGB2_Orale_01_prova.md").write_text(SEDUTA_TEXT, encoding="utf-8", newline="\n")
            (root / "note" / "LEGB2 01 Prova.md").write_bytes(note_bytes)
            coverage = root / "copertura.md"
            coverage.write_text(COPERTURA_TEMPLATE.format(digest=recorded_digest), encoding="utf-8", newline="\n")
            return verifica_orale.controlla_copertura(coverage, root / "src", root / "note")

    def test_crlf_note_with_the_digest_of_its_lf_text_gives_no_warning(self) -> None:
        """Validates portabilita design B "Tests" (``latex/tests``): ``verifica_orale.controlla_copertura``
        compares with ``impronta_coincide``, so a CRLF checkout does not look like an edited note."""
        crlf_bytes = NOTE_LF_TEXT.replace("\n", "\r\n").encode("utf-8")
        self.assertEqual(self.check_coverage(crlf_bytes, impronta_del_testo(NOTE_LF_TEXT)), ([], []))

    def test_a_real_edit_is_still_reported(self) -> None:
        """Validates the same function: a note whose text changed after the audit warns, CRLF or not."""
        edited = NOTE_EDITED_TEXT.replace("\n", "\r\n").encode("utf-8")
        problems, warnings = self.check_coverage(edited, impronta_del_testo(NOTE_LF_TEXT))
        self.assertEqual(problems, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("cambiata", warnings[0])


# ------------------------------------------------------------------------------- the font lookup
@needs_figure_sources
class LatinModernTest(unittest.TestCase):
    """The Latin Modern fonts are found in the places of each system, and a miss is announced."""

    def make_fonts(self, folder: Path, cuts: tuple[str, ...] = ALL_FONT_CUTS) -> Path:
        """Create the font files of ``cuts`` in ``folder`` and return it."""
        folder.mkdir(parents=True)
        for cut in cuts:
            (folder / latin_modern.FONT_FILE.format(cut=cut)).write_bytes(b"")
        return folder

    def miktex_folder(self, root: Path) -> Path:
        """Return where MiKTeX puts the fonts of the user, under the fake local application data."""
        return (root / "local" / latin_modern.MIKTEX_USER_PARENT / latin_modern.MIKTEX_FOLDER
                / latin_modern.FONT_SUBPATH)

    def isolated_places(self, root: Path, locator_answer: str | None = None) -> contextlib.ExitStack:
        """Return a context in which only the fake local application data and the locator can hold fonts.

        Args:
            root: Scratch folder; the system folders are pointed at a folder that does not exist in it.
            locator_answer: What ``kpsewhich`` prints; ``None`` means the program is not installed.
        """
        nowhere = root / "nowhere"
        shutil_stand_in = mock.Mock(which=mock.Mock(return_value=LOCATOR_NAME if locator_answer else None))
        subprocess_stand_in = mock.Mock(run=mock.Mock(return_value=mock.Mock(stdout=locator_answer or "")),
                                        TimeoutExpired=subprocess.TimeoutExpired)
        stack = contextlib.ExitStack()
        for patch in (mock.patch.object(latin_modern, "shutil", shutil_stand_in),
                      mock.patch.object(latin_modern, "subprocess", subprocess_stand_in),
                      mock.patch.object(latin_modern, "MACOS_TEXLIVE", nowhere),
                      mock.patch.object(latin_modern, "UNIX_TEXLIVE_ROOT", nowhere),
                      mock.patch.object(latin_modern, "LINUX_FOLDERS", ()),
                      mock.patch.object(latin_modern, "WINDOWS_TEXLIVE_ROOT", nowhere),
                      mock.patch.dict(os.environ, {latin_modern.LOCAL_APP_DATA_VARIABLE: str(root / "local")})):
            stack.enter_context(patch)
        return stack

    def test_finds_the_miktex_folder_of_the_user(self) -> None:
        """Validates portabilita design E s.2 (``latin_modern.latin_modern_dir``): on Windows, where
        MiKTeX installs fonts on demand and ``kpsewhich`` can answer nothing, the folder under
        ``%LOCALAPPDATA%`` is found."""
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            fonts = self.make_fonts(self.miktex_folder(root))
            with self.isolated_places(root):
                self.assertEqual(latin_modern.latin_modern_dir(), fonts)

    def test_the_answer_of_kpsewhich_wins_over_the_fixed_folders(self) -> None:
        """Validates the same function: the folder ``kpsewhich`` names is tried first."""
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            self.make_fonts(self.miktex_folder(root))
            asked = self.make_fonts(root / "asked")
            answer = str(asked / latin_modern.FONT_FILE.format(cut=ALL_FONT_CUTS[0])) + "\n"
            with self.isolated_places(root, locator_answer=answer):
                self.assertEqual(latin_modern.latin_modern_dir(), asked)

    def test_a_folder_with_three_of_the_four_cuts_is_refused_with_a_warning(self) -> None:
        """Validates the same function: with no folder that has all four files it returns ``None``
        and says so on standard error, instead of letting the charts fall back to another font."""
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            self.make_fonts(self.miktex_folder(root), cuts=INCOMPLETE_FONT_CUTS)
            captured = io.StringIO()
            with self.isolated_places(root), contextlib.redirect_stderr(captured):
                self.assertIsNone(latin_modern.latin_modern_dir())
            self.assertIn("Latin Modern", captured.getvalue())


# ------------------------------------------------------------------------------ the export script
@needs_export_script
class ExportPortabilityTest(unittest.TestCase):
    """``export_github`` publishes no junk, damages no file, and tells why a step failed."""

    def with_output(self, scratch: str):
        """Return a context that points ``export_github.OUT`` at ``scratch``."""
        return mock.patch.object(export_github, "OUT", Path(scratch))

    def test_system_and_sync_junk_is_neither_copied_nor_published(self) -> None:
        """Validates portabilita design E s.2 (``export_github.IGNORE`` and ``GITIGNORE``): Thumbs.db,
        desktop.ini, Office and LibreOffice lock files, AppleDouble files and Syncthing conflict
        copies stay out of the copy and out of the public repository."""
        junk = ("Thumbs.db", "desktop.ini", "~$Nota.docx", ".~lock.Nota.odt#", "._Nota.md",
                "Nota.sync-conflict-20260101-000000-ABCDEFG.md")
        with tempfile.TemporaryDirectory() as scratch:
            source, copy = Path(scratch) / "sorgente", Path(scratch) / "copia"
            source.mkdir()
            for name in ("Nota.md", *junk):
                (source / name).write_text("x", encoding="utf-8", newline="\n")
            shutil.copytree(source, copy, ignore=export_github.IGNORE)
            self.assertEqual([path.name for path in copy.iterdir()], ["Nota.md"])
        for pattern in export_github.SYSTEM_AND_SYNC_JUNK:
            with self.subTest(pattern=pattern):
                self.assertIn(f"\n{pattern}\n", export_github.GITIGNORE)

    def test_text_that_is_not_utf8_is_left_alone_with_a_warning(self) -> None:
        """Validates portabilita design E s.2 (``export_github.redact_emails``) and design B: a file
        that is not UTF-8 is skipped with a warning instead of being read with its bad bytes dropped
        and written back; a UTF-8 file is redacted and written with LF line ends."""
        address = "[indirizzo rimosso]"
        legacy_bytes = b"\xe8 " + address.encode("ascii") + b"\n"
        with tempfile.TemporaryDirectory() as scratch, self.with_output(scratch):
            vault = Path(scratch) / "obsidian" / "01-Prova"
            vault.mkdir(parents=True)
            (vault / "vecchia.md").write_bytes(legacy_bytes)
            (vault / "nuova.md").write_bytes(f"Scrivi a {address} per info\r\n".encode("utf-8"))
            captured = io.StringIO()
            with contextlib.redirect_stderr(captured):
                courses, _lectures = export_github.redact_emails()
            self.assertEqual((vault / "vecchia.md").read_bytes(), legacy_bytes)
            self.assertIn("obsidian/01-Prova/vecchia.md", captured.getvalue())
            self.assertEqual((vault / "nuova.md").read_bytes(), b"Scrivi a [indirizzo rimosso] per info\n")
            self.assertEqual(courses, {"01-Prova"})

    def test_read_only_copies_are_removed_and_the_git_folder_stays(self) -> None:
        """Validates portabilita design E s.2 (``export_github.clean_output``): a read-only file, at the
        top or inside a folder, which Windows refuses to delete, does not stop the cleaning; ``.git`` stays."""
        with tempfile.TemporaryDirectory() as scratch, self.with_output(scratch):
            output = Path(scratch)
            (output / ".git").mkdir()
            nested = output / "dispense" / "appunti"
            nested.mkdir(parents=True)
            for path in (nested / "corso.pdf", output / "README.md"):
                path.write_bytes(b"x")
                os.chmod(path, stat.S_IREAD)
            export_github.clean_output()
            self.assertEqual([path.name for path in output.iterdir()], [".git"])

    def test_a_file_held_open_stops_the_cleaning_and_is_named(self) -> None:
        """Validates portabilita design A s.3 (A-RETRY, ``export_github.clean_output``): when a file of the
        previous export stays in use, the run stops with a message that names it."""
        busy = scrittura.FileOccupato(scrittura.MESSAGGIO_OCCUPATO.format(nome="README.md"))
        with tempfile.TemporaryDirectory() as scratch, self.with_output(scratch):
            (Path(scratch) / "README.md").write_text("x", encoding="utf-8", newline="\n")
            with mock.patch.object(export_github.scrittura, "ripeti_se_occupato", side_effect=busy), \
                    self.assertRaises(SystemExit) as stopped:
                export_github.clean_output()
        self.assertIn("README.md", str(stopped.exception))

    def test_a_failed_rebuild_shows_the_error_of_the_script(self) -> None:
        """Validates portabilita design E s.2 (``export_github.run_rebuild_script``): the decoded standard
        error of a script that fails is printed before the run stops, because ``capture_output`` hides it."""
        message = "errore: chiusura \u201d non valida"
        failure = subprocess.CalledProcessError(3, ["build.py"], output=b"", stderr=message.encode("utf-8"))
        with tempfile.TemporaryDirectory() as scratch, self.with_output(scratch):
            captured = io.StringIO()
            with mock.patch.object(export_github.subprocess, "run", side_effect=failure), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(captured), \
                    self.assertRaises(SystemExit):
                export_github.rebuild_dispense({"01-Prova"})
        self.assertIn(message, captured.getvalue())

    def test_the_email_scan_reads_utf8_and_names_files_with_forward_slashes(self) -> None:
        """Validates portabilita design A s.3 and design B (``export_github.pdfs_with_emails``): pdftotext
        is started with ``-enc UTF-8 -eol unix``, and a leak is reported as ``esami/econometria/x.pdf``
        on every system."""
        answer = mock.Mock(stdout="contatto [indirizzo rimosso]\n")
        with tempfile.TemporaryDirectory() as scratch, self.with_output(scratch):
            pdf = Path(scratch) / "esami" / "econometria" / "x.pdf"
            pdf.parent.mkdir(parents=True)
            pdf.write_bytes(b"%PDF")
            with mock.patch.object(export_github.piattaforma, "risolvi_programma", return_value=("pdftotext",)), \
                    mock.patch.object(export_github.subprocess, "run", return_value=answer) as run:
                leaks = export_github.pdfs_with_emails()
        self.assertEqual(leaks, ["esami/econometria/x.pdf"])
        command = run.call_args.args[0]
        for flag, value in (("-enc", "UTF-8"), ("-eol", "unix")):
            with self.subTest(flag=flag):
                self.assertEqual(command[command.index(flag) + FOLLOWING_ARGUMENT], value)


if __name__ == "__main__":
    unittest.main()
