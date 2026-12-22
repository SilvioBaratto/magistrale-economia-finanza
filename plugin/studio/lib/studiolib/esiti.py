"""The finding type that every check returns, and how a list of findings is printed."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

ERRORE = "errore"
AVVISO = "avviso"


@dataclass(frozen=True)
class Esito:
    """One finding of a check.

    Attributes:
        level: ``ERRORE`` blocks the work, ``AVVISO`` is left to the reader's judgement.
        where: File, exam or course the finding belongs to.
        message: What is wrong, in a sentence.
    """

    level: str
    where: str
    message: str

    def __str__(self) -> str:
        return f"{self.level.upper()}: {self.where}: {self.message}"


def ha_errori(esiti: Sequence[Esito]) -> bool:
    """Return whether any of ``esiti`` is an error (warnings alone do not block)."""
    return any(esito.level == ERRORE for esito in esiti)


def stampa(esiti: Sequence[Esito]) -> int:
    """Print the findings, errors first, then a count line.

    Returns:
        The process exit code: 1 if any finding is an error, else 0.
    """
    for esito in sorted(esiti, key=lambda e: e.level != ERRORE):
        print(esito)
    errori = sum(esito.level == ERRORE for esito in esiti)
    print(f"{errori} errori, {len(esiti) - errori} avvisi")
    return 1 if ha_errori(esiti) else 0
