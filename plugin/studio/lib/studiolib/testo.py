"""Text helpers shared by the skills: name comparison, the frontmatter of Markdown notes, paths as text and canonical text.

This module imports nothing else from the package, so hooks, skill scripts and ``latex/`` can load it alone.
"""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path, PurePath, PurePosixPath
from typing import Dict, Tuple

# The closing fence is searched line by line (``^`` with MULTILINE), so a ``---`` inside a value
# or a longer run of dashes never ends the header early. The body starts right after the fence's
# own line break and is returned untouched: callers split it into sections by position. A leading
# byte-order mark is tolerated because text that reaches here may come from a reader that kept it.
FRONTMATTER = re.compile(r"\A\ufeff?---[ \t]*\r?\n(?P<head>.*?)^---[ \t]*(?:\r?\n|\Z)", re.DOTALL | re.MULTILINE)
# Same key shape as the checker of the dispensa skill. A line that starts with a space or a dash (a
# list item, a nested key) cannot match, which is what keeps nested YAML out of the mapping.
META_KEY = re.compile(r"[A-Za-z_][\w-]*")
QUOTES = "\"'"
MIN_QUOTED_LENGTH = 2
# Marks the place where a message cut a long line or expression short.
ELLISSI = "…"
FORMATO_CARATTERE_DI_CONTROLLO = "\\x{codice:02x}"
BOM = "\ufeff"
A_CAPO = "\n"
RITORNO_A_CAPO = "\r"
RITORNO_E_A_CAPO = RITORNO_A_CAPO + A_CAPO
CARATTERE_NUL = "\0"
FORMA_UNICODE = "NFC"
CODIFICA = "utf-8"
# Notepad and spreadsheet exports save a mark before the text; ``utf-8-sig`` drops it and otherwise reads
# exactly like ``utf-8``. ``CODIFICA`` is for a file that this same program wrote.
CODIFICA_IN_LETTURA = "utf-8-sig"
SEPARATORE_POSIX = "/"
SEPARATORE_WINDOWS = "\\"
SEGMENTO_SUPERIORE = ".."
# The empty segment of a doubled separator and ``.`` name nothing, so they are folded away.
SEGMENTI_NEUTRI = frozenset({"", "."})
# A drive letter makes the text absolute for Windows, and ``C:x`` even names a folder of another drive.
UNITA_DI_DISCO = re.compile(r"[A-Za-z]:")


def normalize(text: str) -> str:
    """Lower-case ``text``, drop accents and keep only letters, digits and single spaces.

    NFKD splits an accented letter into letter and mark whichever way it was typed, so the
    composed spelling of a name and the decomposed one that macOS gives to file names compare
    equal. Characters with no ASCII form (for example Greek letters) are dropped.
    """
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", plain.lower()).strip()


def stampabile(testo: str) -> str:
    """Return ``testo`` with every character that is not printable written out as ``\\xNN``.

    Text that does not come from this program is untrusted (a file or folder name, a field of a JSON file, the
    answer of a model, a command-line argument): one with a line break or an escape sequence in it would otherwise
    fake a line of output or move the cursor of the terminal that shows the message. Pass every such value through
    here before it is put into a message.
    """
    return "".join(
        carattere if carattere.isprintable() else FORMATO_CARATTERE_DI_CONTROLLO.format(codice=ord(carattere))
        for carattere in testo)


def split_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    """Split a Markdown file into its flat frontmatter and its body.

    Args:
        text: Full file content.

    Returns:
        A pair ``(meta, body)``. ``meta`` keeps only top-level ``key: value`` lines, with the
        value stripped and one pair of surrounding quotes removed; a key with no value (such as
        ``tags:`` before a list) maps to an empty string. Comment lines, list items and nested
        YAML are ignored. ``body`` is everything after the closing fence, unchanged. Without a
        complete header the result is ``({}, text)``.
    """
    found = FRONTMATTER.match(text)
    if not found:
        return {}, text
    meta: Dict[str, str] = {}
    for line in found["head"].splitlines():
        key, separator, value = line.partition(":")
        if separator and META_KEY.fullmatch(key):
            meta[key] = _unquote(value.strip())
    return meta, text[found.end():]


def _unquote(value: str) -> str:
    """Remove one pair of matching quotes around ``value``, leaving inner quotes alone."""
    if len(value) >= MIN_QUOTED_LENGTH and value[0] == value[-1] and value[0] in QUOTES:
        return value[1:-1]
    return value


def percorso_come_testo(percorso: PurePath) -> str:
    """Return ``percorso`` as the text that is stored, compared or shown: ``/`` separators, composed Unicode.

    This is the one form a path takes once it leaves the program (a finding, a ledger key, a manifest,
    a printed command), so that the same file reads the same on Windows, macOS and Linux.

    Args:
        percorso: Any path; a ``PureWindowsPath`` is accepted on every operating system.

    Returns:
        The POSIX spelling of ``percorso`` in NFC. It never raises.
    """
    return unicodedata.normalize(FORMA_UNICODE, percorso.as_posix())


def percorso_dal_testo(testo: str) -> PurePosixPath:
    """Read a repository-relative path back from text that any build or machine may have written.

    A backslash counts as a separator, so a manifest written by an older Windows build reads like one
    written anywhere else. The caller joins the result to the root with ``root.joinpath(*percorso.parts)``.

    Args:
        testo: Stored path text, untrusted.

    Returns:
        The path in NFC, without ``.`` segments or doubled separators.

    Raises:
        ValueError: If ``testo`` is empty or names only the current folder, holds a NUL character, is
            absolute (a leading separator, a drive letter, a UNC share) or has a ``..`` segment.
    """
    if not testo or CARATTERE_NUL in testo:
        raise _testo_non_valido(testo, "vuoto o con un carattere NUL")
    composto = unicodedata.normalize(FORMA_UNICODE, testo.replace(SEPARATORE_WINDOWS, SEPARATORE_POSIX))
    if composto.startswith(SEPARATORE_POSIX) or UNITA_DI_DISCO.match(composto):
        raise _testo_non_valido(testo, "assoluto")
    segmenti = [segmento for segmento in composto.split(SEPARATORE_POSIX) if segmento not in SEGMENTI_NEUTRI]
    if SEGMENTO_SUPERIORE in segmenti:
        raise _testo_non_valido(testo, "esce dalla cartella con «..»")
    if not segmenti:
        raise _testo_non_valido(testo, "non nomina nessun file")
    return PurePosixPath(*segmenti)


def _testo_non_valido(testo: str, motivo: str) -> ValueError:
    """Return the error for a stored path ``testo`` that cannot be read back, naming it safely."""
    return ValueError(f"percorso non valido «{stampabile(testo)}»: {motivo}")


def testo_canonico(testo: str) -> str:
    """Return ``testo`` as every reader of the plugin sees it: no leading mark, every line break a line feed.

    One leading U+FEFF is dropped, then CRLF and lone CR become LF. This is what ``utf-8-sig`` and
    universal newlines produce, so a file saved by any editor on any system has one canonical text.

    Args:
        testo: Text as read from a file or as typed.
    """
    senza_marca = testo[len(BOM):] if testo.startswith(BOM) else testo
    return senza_marca.replace(RITORNO_E_A_CAPO, A_CAPO).replace(RITORNO_A_CAPO, A_CAPO)


def leggi_testo(percorso: Path) -> str:
    """Read a text file that a person or another program may have written.

    A leading byte-order mark is dropped and every line break is returned as ``\\n``.

    Args:
        percorso: File to read.

    Raises:
        OSError: If the file cannot be opened or read.
        UnicodeDecodeError: If the file is not UTF-8.
    """
    return percorso.read_text(encoding=CODIFICA_IN_LETTURA)


def scrivi_testo(percorso: Path, testo: str) -> None:
    """Write ``testo`` to ``percorso`` as UTF-8 with no byte-order mark and no line-break translation.

    The bytes on disk are exactly ``testo.encode("utf-8")``, so a file written on Windows equals one
    written on macOS; the caller passes text whose line breaks are ``\\n`` only.

    Args:
        percorso: File to create or replace; its folder must exist.
        testo: Content to write.

    Raises:
        OSError: If the file cannot be written.
    """
    percorso.write_text(testo, encoding=CODIFICA, newline=A_CAPO)
