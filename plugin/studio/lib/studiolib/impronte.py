"""Content fingerprints of files, the same on every operating system and under every git line-ending setting.

The fingerprint of a text file ignores how its lines end and a leading byte-order mark, so a note
checked out with CRLF on Windows and with LF on macOS has one fingerprint; a binary file is
fingerprinted byte for byte, since a PNG signature holds ``\\r\\n`` that must not be rewritten.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
from typing import BinaryIO, Optional, Tuple

from .testo import CODIFICA, CODIFICA_IN_LETTURA, testo_canonico

BYTE_PER_MEBIBYTE = 1024 * 1024
# A file over this size is hashed raw instead of being decoded: the largest tracked note is well under
# a megabyte, so the cap only keeps a stray huge file from being read whole into memory.
DIMENSIONE_MASSIMA_TESTO_BYTE = 64 * BYTE_PER_MEBIBYTE
ALGORITMO = "sha256"


def impronta_del_testo(testo: str) -> str:
    """Return the SHA-256 of ``testo`` in canonical form, as lower-case hex.

    Args:
        testo: Text whose line endings and leading byte-order mark do not matter.

    Returns:
        The digest of ``testo_canonico(testo)`` encoded as UTF-8.

    Raises:
        UnicodeEncodeError: If ``testo`` holds a lone surrogate, which no file decoded from UTF-8 does.
    """
    return hashlib.new(ALGORITMO, testo_canonico(testo).encode(CODIFICA)).hexdigest()


def impronta_del_file(percorso: Path) -> str:
    """Return the fingerprint of the file at ``percorso`` as lower-case hex.

    A text file (strict UTF-8, at most ``DIMENSIONE_MASSIMA_TESTO_BYTE``) gives the fingerprint of its
    canonical content, which equals ``impronta_del_testo(percorso.read_text(encoding="utf-8-sig"))``.
    Any other file gives the SHA-256 of its bytes.

    Args:
        percorso: File to fingerprint.

    Returns:
        The lower-case hex digest.

    Raises:
        OSError: If the file cannot be opened or read.
    """
    return _impronte(percorso)[0]


def impronta_coincide(percorso: Path, registrata: str) -> bool:
    """Return whether ``registrata`` is a fingerprint that the file at ``percorso`` currently has.

    Two spellings are accepted: the canonical one, which new records use, and the SHA-256 of the raw
    bytes, which records made before the canonical form existed hold. The raw one only matches a
    file that is byte for byte what was recorded, so accepting it never hides an edit.

    Args:
        percorso: File to compare.
        registrata: Hex digest taken from a ledger or a note.

    Returns:
        ``True`` when ``registrata`` equals the canonical or the raw digest of the file.

    Raises:
        OSError: If the file cannot be opened or read.
    """
    return registrata in _impronte(percorso)


def _impronte(percorso: Path) -> Tuple[str, str]:
    """Return ``(canonical, raw)`` fingerprints of the file from a single read; they are equal for a non-text file."""
    with open(percorso, "rb") as file:
        contenuto = _leggi_entro_il_limite(file)
        if contenuto is None:
            file.seek(0)
            grezza = hashlib.file_digest(file, ALGORITMO).hexdigest()
            return grezza, grezza
    grezza = hashlib.new(ALGORITMO, contenuto).hexdigest()
    try:
        # utf-8-sig, like the readers of the plugin, so a file that holds two marks hashes the way
        # ``read_text(encoding="utf-8-sig")`` of it does: the canonical form drops one more.
        testo = contenuto.decode(CODIFICA_IN_LETTURA)
    except UnicodeDecodeError:
        return grezza, grezza
    return impronta_del_testo(testo), grezza


def _leggi_entro_il_limite(file: BinaryIO) -> Optional[bytes]:
    """Return the whole content of ``file``, or ``None`` when it is over ``DIMENSIONE_MASSIMA_TESTO_BYTE``."""
    if os.fstat(file.fileno()).st_size > DIMENSIONE_MASSIMA_TESTO_BYTE:
        return None
    contenuto = file.read(DIMENSIONE_MASSIMA_TESTO_BYTE + 1)
    # The file may have grown after fstat: never decode a prefix of it.
    return None if len(contenuto) > DIMENSIONE_MASSIMA_TESTO_BYTE else contenuto
