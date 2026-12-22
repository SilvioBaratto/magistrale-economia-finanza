"""Locate the Latin Modern Roman OpenType fonts of the local TeX installation.

Shared by ``style.py`` (the dispense charts) and ``esami/econometria/figure/econstyle.py`` (the exam
figures), so that both find the fonts on macOS, Linux and Windows, and both say so when they cannot.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path

FONT_CUTS = ("regular", "bold", "italic", "bolditalic")
FONT_FILE = "lmroman10-{cut}.otf"
LOCATOR_PROGRAM = "kpsewhich"
LOCATOR_TIMEOUT_SECONDS = 30

FONT_SUBPATH = Path("fonts") / "opentype" / "public" / "lm"
TEXMF_DIST = "texmf-dist"
YEAR_FOLDER_GLOB = "*"
MACOS_TEXLIVE = Path("/Library/TeX/Root") / TEXMF_DIST / FONT_SUBPATH
UNIX_TEXLIVE_ROOT = Path("/usr/local/texlive")
LINUX_FOLDERS = (Path("/usr/share/texmf") / FONT_SUBPATH, Path("/usr/share/texlive") / TEXMF_DIST / FONT_SUBPATH)
WINDOWS_TEXLIVE_ROOT = Path("C:/texlive")
# MiKTeX installs a package on first use, so its locator may answer nothing for fonts that are not
# there yet; the folders of a full install are listed here instead.
LOCAL_APP_DATA_VARIABLE = "LOCALAPPDATA"
PROGRAM_FILES_VARIABLE = "ProgramFiles"
MIKTEX_FOLDER = "MiKTeX"
MIKTEX_USER_PARENT = Path("Programs")

MISSING_MESSAGE = ("! Latin Modern Roman non trovato nell'installazione di TeX: le figure useranno un altro "
                   "carattere. Installa TeX Live o MiKTeX con il pacchetto «lm».")


def latin_modern_dir() -> Path | None:
    """Return the folder holding the four Latin Modern Roman cuts, or ``None`` after warning on stderr.

    The places are tried in this order, and the first one that has all four files wins: the answer of
    ``kpsewhich``, the macOS TeX Live, the newest TeX Live under ``/usr/local``, the Linux distribution
    folders, the MiKTeX of the user, the MiKTeX of the machine, the newest TeX Live under ``C:/texlive``.
    """
    for folder in _candidates():
        if _has_every_cut(folder):
            return folder
    print(MISSING_MESSAGE, file=sys.stderr)
    return None


def font_files(folder: Path) -> list[Path]:
    """Return the Latin Modern Roman files of ``folder`` that exist, among the four cuts."""
    return [path for path in (folder / FONT_FILE.format(cut=cut) for cut in FONT_CUTS) if path.is_file()]


def _has_every_cut(folder: Path) -> bool:
    """Return whether ``folder`` holds the regular, bold, italic and bold italic files."""
    return len(font_files(folder)) == len(FONT_CUTS)


def _candidates() -> Iterator[Path]:
    """Yield the folders that may hold the fonts, most reliable first."""
    yield from _folder_from_locator()
    yield MACOS_TEXLIVE
    yield from _newest_first(UNIX_TEXLIVE_ROOT)
    yield from LINUX_FOLDERS
    yield from _miktex_folders()
    yield from _newest_first(WINDOWS_TEXLIVE_ROOT)


def _folder_from_locator() -> Iterator[Path]:
    """Yield the folder of the regular cut as ``kpsewhich`` finds it, if the program is installed."""
    program = shutil.which(LOCATOR_PROGRAM)
    if program is None:
        return
    try:
        answer = subprocess.run([program, FONT_FILE.format(cut=FONT_CUTS[0])], capture_output=True,
                                encoding="utf-8", errors="replace", timeout=LOCATOR_TIMEOUT_SECONDS,
                                check=False).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return
    if answer:
        yield Path(answer).parent


def _newest_first(texlive_root: Path) -> Iterator[Path]:
    """Yield the font folder of every TeX Live year under ``texlive_root``, the latest year first."""
    pattern = (Path(YEAR_FOLDER_GLOB) / TEXMF_DIST / FONT_SUBPATH).as_posix()
    yield from sorted(texlive_root.glob(pattern), reverse=True)


def _miktex_folders() -> Iterator[Path]:
    """Yield the MiKTeX font folders of the user and of the machine, when Windows names them."""
    user_root = os.environ.get(LOCAL_APP_DATA_VARIABLE)
    if user_root:
        yield Path(user_root) / MIKTEX_USER_PARENT / MIKTEX_FOLDER / FONT_SUBPATH
    machine_root = os.environ.get(PROGRAM_FILES_VARIABLE)
    if machine_root:
        yield Path(machine_root) / MIKTEX_FOLDER / FONT_SUBPATH
