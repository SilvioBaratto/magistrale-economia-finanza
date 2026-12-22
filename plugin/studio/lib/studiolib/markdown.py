"""Reading Markdown line by line without its code: fenced blocks are skipped and inline code is lifted out.

The checks that look for numbers or links must not read what a note shows as code, and the checks
that look for file names in code spans need that code on its own. Both get it from here, in one pass
that stays linear in the length of the file.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterator, List, Optional, Sequence, Tuple

# A fence may sit inside a callout (``> ```python``), so quote markers and indentation are skipped.
APERTURA_RECINTO = re.compile(r"^[ \t>]*+(?P<marca>`{3,}|~{3,})")
CORSA_DI_APICI = re.compile(r"`+")
# Stands where an inline code span was, so the text around it cannot join into one number or link.
SEGNAPOSTO_CODICE = "¤"


@dataclass(frozen=True)
class RigaMarkdown:
    """One line of a Markdown file that is not inside a fenced block.

    Attributes:
        numero: Line number in the file, starting at 1.
        testo: The line as written.
        prosa: The line with every inline code span replaced by ``SEGNAPOSTO_CODICE``.
        codice: Content of each inline code span of the line, in order, without the backticks.
    """

    numero: int
    testo: str
    prosa: str
    codice: Tuple[str, ...]


def scorri_righe(righe: Sequence[str]) -> Iterator[RigaMarkdown]:
    """Yield the lines outside fenced code blocks, each split into prose and inline code.

    A fence opens with three or more backticks or tildes and closes with at least as many of the
    same character; one that never closes hides the rest of the file, as Markdown renders it.

    Args:
        righe: The lines of the file, without line terminators.

    Yields:
        One ``RigaMarkdown`` for every line that is not a fence line and not inside a fence.
    """
    recinto: Optional[str] = None
    for numero, riga in enumerate(righe, 1):
        if recinto is not None:
            if _chiude_recinto(riga, recinto):
                recinto = None
            continue
        apertura = APERTURA_RECINTO.match(riga)
        if apertura:
            recinto = apertura["marca"]
            continue
        prosa, codice = separa_codice(riga)
        yield RigaMarkdown(numero, riga, prosa, codice)


def separa_codice(riga: str) -> Tuple[str, Tuple[str, ...]]:
    """Split a line into its prose and the inline code spans it holds.

    A span opens with a run of backticks and closes with the next run of exactly the same length,
    as in CommonMark. A run with no partner is plain text.

    Returns:
        The line with each span replaced by ``SEGNAPOSTO_CODICE``, and the spans' contents.
    """
    if "`" not in riga:
        return riga, ()
    corse = [(trovata.start(), trovata.end()) for trovata in CORSA_DI_APICI.finditer(riga)]
    prosa: List[str] = []
    codice: List[str] = []
    cursore = 0
    indice = 0
    while indice < len(corse):
        chiusura = _prossima_corsa_uguale(corse, indice)
        if chiusura is None:
            indice += 1
            continue
        prosa.append(riga[cursore:corse[indice][0]])
        prosa.append(SEGNAPOSTO_CODICE)
        codice.append(riga[corse[indice][1]:corse[chiusura][0]].strip())
        cursore = corse[chiusura][1]
        indice = chiusura + 1
    prosa.append(riga[cursore:])
    return "".join(prosa), tuple(codice)


def _chiude_recinto(riga: str, marca: str) -> bool:
    """Return whether ``riga`` closes a fence opened with ``marca``."""
    contenuto = riga.lstrip(" \t>").rstrip()
    return len(contenuto) >= len(marca) and contenuto == marca[0] * len(contenuto)


def _prossima_corsa_uguale(corse: Sequence[Tuple[int, int]], indice: int) -> Optional[int]:
    """Return the index of the next run of backticks as long as the one at ``indice``, if any."""
    lunghezza = corse[indice][1] - corse[indice][0]
    for candidata in range(indice + 1, len(corse)):
        if corse[candidata][1] - corse[candidata][0] == lunghezza:
            return candidata
    return None
