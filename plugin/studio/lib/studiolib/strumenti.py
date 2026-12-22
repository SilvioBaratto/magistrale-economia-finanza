"""Command-line helpers shared by the skills: external tools, page counts and count options."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import Optional, Sequence

from . import piattaforma

ERROR_TAIL_CHARS = 300
PDFINFO_PAGES = re.compile(r"^Pages:\s+(\d+)", re.MULTILINE)
PDFINFO_PROGRAM = "pdfinfo"
DEFAULT_ENCODING = "utf-8"
DECODE_ERRORS = "replace"


def require_tools(tools: Sequence[str], *, hint: str = "") -> None:
    """Exit with the list of command-line tools that are not installed.

    Args:
        tools: Names looked up on ``PATH`` (or through ``STUDIO_PROGRAMMA_<NOME>``). A tool that exists
            but cannot be started here, such as a ``.cmd`` script on Windows, counts as missing.
        hint: What to tell the user about the missing tools, for example the package that
            provides them. Shown in parentheses after the list; omitted when empty.

    Raises:
        SystemExit: If at least one of ``tools`` is missing, with a message naming all of them.
    """
    missing = [tool for tool in tools if not piattaforma.programma_disponibile(tool)]
    if not missing:
        return
    suffix = f" ({hint})" if hint else ""
    sys.exit(f"mancano {', '.join(missing)}{suffix}")


def run_tool(cmd: Sequence[str], *, encoding: str = DEFAULT_ENCODING) -> str:
    """Run ``cmd`` and return its standard output.

    Args:
        cmd: Program and arguments.
        encoding: How to decode the output. Bytes that do not fit it become ``U+FFFD`` instead of
            raising, because a tool printing a stray byte should not abort a whole run.

    Raises:
        SystemExit: If the command exits with a non-zero status, with the tail of its stderr.
        FileNotFoundError: If the program is not installed (``ProgrammaAssente``). This is not turned
            into an exit: callers check their tools with ``require_tools`` at start-up, which is where
            a missing tool becomes a readable exit.
        ProgrammaNonAvviabile: If the program exists but cannot be started here, for example a
            ``.cmd`` script on Windows.
    """
    result = subprocess.run([*piattaforma.risolvi_programma(cmd[0]), *cmd[1:]], capture_output=True,
                            env=piattaforma.ambiente_figlio())
    if result.returncode != 0:
        tail = piattaforma.decodifica_uscita(result.stderr, encoding).strip()[-ERROR_TAIL_CHARS:]
        sys.exit(f"{cmd[0]} ha fallito ({' '.join(cmd[1:])}): {tail}")
    return piattaforma.decodifica_uscita(result.stdout, encoding)


def pdf_page_count(pdf: Path) -> Optional[int]:
    """Return the page count of ``pdf`` according to ``pdfinfo``.

    Returns:
        The number of pages, or ``None`` when ``pdfinfo`` fails or does not report it, so the
        caller can tell «unknown» from a real count.

    Raises:
        FileNotFoundError: If ``pdfinfo`` is not installed (``ProgrammaAssente``), which is not
            «unknown»: callers check their tools with ``require_tools`` at start-up.
        ProgrammaNonAvviabile: If ``pdfinfo`` exists but cannot be started here.
    """
    result = subprocess.run([*piattaforma.risolvi_programma(PDFINFO_PROGRAM), str(pdf)], capture_output=True,
                            text=True, encoding=DEFAULT_ENCODING, errors=DECODE_ERRORS,
                            env=piattaforma.ambiente_figlio())
    match = PDFINFO_PAGES.search(result.stdout)
    return int(match[1]) if result.returncode == 0 and match else None


def positive_int(text: str) -> int:
    """Parse a command-line count that must be at least 1.

    Args:
        text: The value as typed.

    Raises:
        argparse.ArgumentTypeError: If ``text`` is not an integer, or is below 1.
    """
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} non è un numero intero") from None
    if value < 1:
        raise argparse.ArgumentTypeError("deve essere almeno 1")
    return value
