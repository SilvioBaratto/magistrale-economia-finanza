"""From the state of the courses to the plan that ``studio.py piano`` prints and ``esegui`` runs (design §5.3)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

from . import registro
from .corsi import Corso, corsi_da_elaborare
from .esiti import AVVISO, Esito
from .piano import Passo, costruisci
from .repo import RepoConfig
from .stato import Voce, scansiona_lezioni
from .stato_corso import scansiona_corso
from .tempi import Orologio


@dataclass(frozen=True)
class Pianificazione:
    """A plan and what it was made from.

    Attributes:
        passi: The steps, in the order they run.
        avvisi: Findings of the scan that belong to no step: a damaged ledger line, a conflict copy, a course
            whose configuration is incomplete and was left out.
        registro: The ledger the plan was made against, which tells the pilot steps from the others.
    """

    passi: Tuple[Passo, ...]
    avvisi: Tuple[Esito, ...]
    registro: Tuple[Dict[str, Any], ...]


def corsi_richiesti(root: Path, nomi: Sequence[str]) -> List[Corso]:
    """Return the courses the user named, each once, or every course with ``aggiorna = true`` when none is named.

    Raises:
        CorsoNonTrovato: If a name matches no course.
        CorsoAmbiguo: If a name matches several courses.
        ValueError: If a course file cannot be loaded.
    """
    if not nomi:
        return corsi_da_elaborare(root, None)
    trovati: Dict[str, Corso] = {}
    for nome in nomi:
        for corso in corsi_da_elaborare(root, nome):
            trovati.setdefault(corso.id, corso)
    return list(trovati.values())


def pianifica(root: Path, corsi: Sequence[Corso], repo: RepoConfig) -> Pianificazione:
    """Scan ``corsi`` and plan what is missing or stale in them. Nothing is written.

    A course whose configuration is incomplete is named in the findings and left out, as ``studio.py stato``
    does. One clock serves every course, so git is read once for the dates.

    Raises:
        ValueError: If the plan cannot be built (see ``piano.costruisci``).
    """
    storico = registro.leggi_con_avvisi(root)
    orologio = Orologio(root)
    voci: List[Voce] = []
    avvisi: List[Esito] = list(storico.avvisi)
    completi: List[Corso] = []
    for corso in corsi:
        mancanti = corso.mancanti()
        if mancanti:
            avvisi.append(Esito(AVVISO, corso.id, f"configurazione incompleta (mancano: {', '.join(mancanti)}): corso saltato"))
            continue
        completi.append(corso)
        lezioni = scansiona_lezioni(root, corso, storico.voci)
        del_corso = scansiona_corso(root, corso, orologio)
        voci.extend((*lezioni.voci, *del_corso.voci))
        avvisi.extend((*lezioni.avvisi, *del_corso.avvisi))
    passi = costruisci(root, completi, voci, repo)
    return Pianificazione(tuple(passi), tuple(dict.fromkeys(avvisi)), storico.voci)
