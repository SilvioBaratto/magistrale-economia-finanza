"""What a step of the plan reads and may write: words and minutes for its cost, notes on disk for its gates (design §5.3, §5.4).

Everything here is read from files that people and other machines edit, so a recording that ffprobe cannot
measure or a note that cannot be read counts as zero and is reported, and never stops the plan.
"""

from __future__ import annotations

import math
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from . import lettura, piattaforma
from .corsi import Corso
from .lettura import nome_composto
from .lezioni_fonti import RegoleSkill, Sorgente, leggi_trascrizione, raccogli_sorgenti
from .piattaforma import CODIFICA_DEI_PROGRAMMI, ERRORI_DEI_PROGRAMMI
from .stato import ORIGINI_PROPRIE

PROGRAMMA_DURATA = "ffprobe"
ARGOMENTI_DURATA = ("-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1")
# A probe reads the header of the file; one that takes longer than this is stuck on a damaged recording.
TIMEOUT_DURATA_SECONDI = 60
SECONDI_PER_MINUTO = 60
LUNGHEZZA_DATA = len("2026-11-26")
SEPARATORE_SIGLA = " "


@dataclass(frozen=True)
class Registrazioni:
    """The recordings a transcription would cost, measured.

    Attributes:
        minuti: Total duration of the recordings ffprobe could measure.
        non_misurate: How many recordings it could not measure, so the estimate is a floor.
    """

    minuti: float
    non_misurate: int


class Misuratore:
    """Measures and lists the files of one course for the steps that touch them.

    The recordings and transcripts are listed on the first question that needs them and kept, so a
    course with four stages to plan is listed once.
    """

    def __init__(self, root: Path, corso: Corso, regole: RegoleSkill) -> None:
        """Create the measurer of ``corso`` for the repository at ``root``; nothing is read yet."""
        self._root = root
        self._corso = corso
        self._regole = regole
        self._sorgenti: Optional[Tuple[Sorgente, ...]] = None

    def registrazioni(self, chiavi: Iterable[str]) -> Registrazioni:
        """Measure the user's own recordings of the lectures ``chiavi``, the ones ``ingest.py`` transcribes."""
        richieste = set(chiavi)
        durate = [self._durata(sorgente.percorso) for sorgente in self._elenco()
                  if not sorgente.e_trascrizione and sorgente.origine in ORIGINI_PROPRIE
                  and sorgente.lezione.chiave in richieste]
        misurate = [durata for durata in durate if durata is not None]
        return Registrazioni(sum(misurate), len(durate) - len(misurate))

    def ha_registrazioni_proprie(self, chiave: str) -> bool:
        """Return whether the user's own recording of the lecture ``chiave`` is on disk, waiting for a transcript."""
        return any(not sorgente.e_trascrizione and sorgente.origine in ORIGINI_PROPRIE
                   and sorgente.lezione.chiave == chiave for sorgente in self._elenco())

    def parole_trascrizioni(self, chiavi: Iterable[str]) -> int:
        """Return the words of the transcripts of the lectures ``chiavi``; the longest copy counts for a lecture."""
        richieste = set(chiavi)
        per_lezione: Dict[str, int] = {}
        for sorgente in self._elenco():
            if sorgente.e_trascrizione and sorgente.lezione.chiave in richieste:
                parole = leggi_trascrizione(self._root, sorgente)[0].parole or 0
                chiave = sorgente.lezione.chiave
                per_lezione[chiave] = max(per_lezione.get(chiave, 0), parole)
        return sum(per_lezione.values())

    def note_della_data(self, nome_cartella: str, chiavi: Iterable[str]) -> List[Path]:
        """List the notes of the folder ``nome_cartella`` of the vault whose name starts with the date of one of ``chiavi``."""
        date = {chiave[:LUNGHEZZA_DATA] for chiave in chiavi}
        return [nota for nota in self._markdown(nome_cartella) if nota.name[:LUNGHEZZA_DATA] in date]

    def parole_note(self, nome_cartella: str, chiavi: Iterable[str]) -> int:
        """Return the words of the notes ``note_della_data`` lists."""
        return sum(self._parole(nota) for nota in self.note_della_data(nome_cartella, chiavi))

    def capitoli(self) -> List[Path]:
        """List the chapters of the handout: the notes directly in the vault folder named after the course's sigla."""
        if not self._corso.sigla:
            return []
        inizio = f"{nome_composto(self._corso.sigla)}{SEPARATORE_SIGLA}"
        return [nota for nota in self._markdown(None) if nome_composto(nota.name).startswith(inizio)]

    def _elenco(self) -> Tuple[Sorgente, ...]:
        """Return the recordings and transcripts of the course, listing them the first time."""
        if self._sorgenti is None:
            self._sorgenti = raccogli_sorgenti(self._root, self._corso, self._regole).sorgenti
        return self._sorgenti

    def _markdown(self, nome_cartella: Optional[str]) -> List[Path]:
        """List the Markdown files of a folder of the vault (the vault folder itself for ``None``), none if it is not there."""
        vault, _ = lettura.cartella_vault(self._root, self._corso)
        if vault is None:
            return []
        cartella = vault if nome_cartella is None else vault / nome_cartella
        if not lettura.dentro(self._root, cartella):
            return []
        return lettura.elenca_markdown(self._root, cartella, ricorsivo=False)[0]

    def _parole(self, nota: Path) -> int:
        """Return the words of a note, zero if it cannot be read."""
        righe, problema = lettura.leggi_righe_del_repo(self._root, nota)
        return 0 if problema is not None else sum(len(riga.split()) for riga in righe)

    def _durata(self, file: Path) -> Optional[float]:
        """Return the duration of a recording in minutes, ``None`` if it is not a plain file here or ffprobe cannot read it."""
        if lettura.problema_del_file(self._root, file) is not None:
            return None
        try:
            comando = [*piattaforma.risolvi_programma(PROGRAMMA_DURATA), *ARGOMENTI_DURATA, str(file)]
            risultato = subprocess.run(comando, capture_output=True, text=True, encoding=CODIFICA_DEI_PROGRAMMI,
                                       errors=ERRORI_DEI_PROGRAMMI, env=piattaforma.ambiente_figlio(),
                                       timeout=TIMEOUT_DURATA_SECONDI, check=False)
        except (OSError, subprocess.SubprocessError):
            return None
        return _minuti_da_secondi(risultato.stdout) if risultato.returncode == 0 else None


def _minuti_da_secondi(uscita: str) -> Optional[float]:
    """Turn what ffprobe printed (seconds) into minutes, ``None`` if it is not a finite number of at least zero."""
    try:
        secondi = float(uscita.strip())
    except ValueError:
        return None
    return secondi / SECONDI_PER_MINUTO if math.isfinite(secondi) and secondi >= 0 else None
