"""The ledger of the pipeline: one JSON line per stage run, one file for each machine.

``.studio/`` is synced, and two machines appending to one file would make Syncthing produce
conflicts, so each machine writes ``registro-<host>.jsonl`` and readers merge every file.
"""

from __future__ import annotations

import fnmatch
import json
import math
import re
import socket
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from . import lettura
from .corsi import STUDIO_DIR, SYNC_CONFLICT
from .esiti import AVVISO, Esito
from .repo import controlla_chiavi
from .scrittura import accoda

PREFISSO_REGISTRO = "registro-"
SUFFISSO_REGISTRO = ".jsonl"
GLOB_REGISTRO = f"{PREFISSO_REGISTRO}*{SUFFISSO_REGISTRO}"
CAMPO_TS = "ts"
CAMPO_SHA = "sha"
CAMPO_TOKEN = "token"
CAMPO_DOLLARI = "dollari"
CAMPO_CODA = "coda"
CAMPO_CORSO = "corso"
CAMPO_FASE = "fase"
CAMPO_CHIAVE = "chiave"
CAMPI_IDENTITA = (CAMPO_CORSO, CAMPO_FASE, CAMPO_CHIAVE)
CAMPI_VOCE = (CAMPO_TS, *CAMPI_IDENTITA, CAMPO_SHA, CAMPO_TOKEN, CAMPO_DOLLARI, CAMPO_CODA)
# Microseconds keep two entries of one second in the order they were written, and the fixed width
# makes the text sort as time does.
FORMATO_TS = "%Y-%m-%dT%H:%M:%S.%fZ"
# A host name is typed by the operating system or the user, and ends up in a file name: only these
# characters are kept so that no separator or control character can leave ``.studio/``.
CARATTERI_NON_AMMESSI_NEL_NOME_HOST = re.compile(r"[^A-Za-z0-9_.-]")
SOSTITUTO_DEL_CARATTERE = "_"
HOST_SCONOSCIUTO = "sconosciuto"
LUNGHEZZA_MASSIMA_NOME_HOST = 64
PERMESSI_FILE_REGISTRO = 0o644


@dataclass(frozen=True)
class Lettura:
    """The ledger as read: the entries in time order and the warnings met on the way.

    Attributes:
        voci: Every readable entry of every machine, ordered by ``ts``; entries with one ``ts`` keep
            the order of their file names and lines.
        avvisi: One warning for each file that could not be read and each line that is not an entry,
            naming the file (and the line, for a line).
    """

    voci: Tuple[Dict[str, Any], ...]
    avvisi: Tuple[Esito, ...]


def scrivi(root: Path, voce: Mapping[str, Any], host: Optional[str] = None) -> None:
    """Append one entry to the ledger file of this machine.

    The line is written with a single ``write`` of text that ends in a newline, so two processes of
    one machine never interleave their lines. Nothing but ``.studio/registro-<host>.jsonl`` is created.

    Args:
        root: Repository root.
        voce: Entry with ``corso``, ``fase`` and ``chiave`` (text) and, optionally, ``ts``, ``sha``
            and ``coda`` (text: the tail of what a command printed), ``token`` (whole number) and
            ``dollari`` (number). A missing ``ts`` is filled with the current UTC time. The mapping is
            not modified.
        host: Name of the machine; ``socket.gethostname()`` when omitted. Characters that are not
            letters, digits, ``_``, ``.`` or ``-`` become ``_``.

    Raises:
        ValueError: If ``voce`` has an unknown key, lacks an identity key or has a value of the wrong
            kind, or if ``.studio/`` is a link that leaves the repository.
        OSError: If the ledger file cannot be written or is a link (links are never followed).
    """
    completa = _voce_completa(voce)
    cartella = root / STUDIO_DIR
    if not lettura.dentro(root, cartella):
        raise ValueError(f"{STUDIO_DIR}: la cartella esce dal repository: registro non scritto")
    cartella.mkdir(exist_ok=True)
    accoda(cartella / _nome_file_registro(host), json.dumps(completa, sort_keys=True) + "\n", PERMESSI_FILE_REGISTRO)


def leggi(root: Path) -> List[Dict[str, Any]]:
    """Return the entries of every machine's ledger, ordered by ``ts``.

    Syncthing conflict copies are skipped. Lines and files that cannot be read are left out without a
    word: ``leggi_con_avvisi`` says which, and is what a command that prints warnings calls.
    """
    return list(leggi_con_avvisi(root).voci)


def leggi_con_avvisi(root: Path) -> Lettura:
    """Read every ``registro-*.jsonl`` of ``.studio/`` as untrusted input.

    Args:
        root: Repository root; a missing ``.studio/`` is an empty history.

    Returns:
        The entries merged by ``ts`` and a warning for each file that is unreadable, not UTF-8, too
        large, a link out of the repository or not a plain file, and for each line that is not JSON,
        not an object or has no text ``ts``. One bad file or line never hides the others.
    """
    voci: List[Dict[str, Any]] = []
    avvisi: List[Esito] = []
    for file in _file_di_registro(root, avvisi):
        trovate, problemi = _leggi_file(root, file)
        voci.extend(trovate)
        avvisi.extend(problemi)
    return Lettura(tuple(sorted(voci, key=lambda voce: voce[CAMPO_TS])), tuple(avvisi))


def ultima(voci: Sequence[Mapping[str, Any]], corso: str, fase: str, chiave: str) -> Optional[Dict[str, Any]]:
    """Return the latest entry of one stage of one lecture or unit, or ``None`` if it never ran.

    Args:
        voci: Entries in time order, as ``leggi`` returns them; the last match wins.
        corso: Course id.
        fase: Stage name.
        chiave: Lecture date and sequence, or the unit the stage worked on.
    """
    cercata = dict(zip(CAMPI_IDENTITA, (corso, fase, chiave)))
    corrispondenti = [dict(voce) for voce in voci
                      if all(voce.get(campo) == valore for campo, valore in cercata.items())]
    return corrispondenti[-1] if corrispondenti else None


def misure_della_fase(voci: Sequence[Mapping[str, Any]], fase: str) -> List[Dict[str, Any]]:
    """Return the costs measured for one stage, as ``studio.py registra`` logs them, oldest first.

    An entry is a measure when it is of ``fase`` and carries both a ``token`` count and a ``dollari`` cost
    that are what ``scrivi`` accepts, and a finite cost: the ledger is read as untrusted, so one hand-edited
    line cannot turn an estimate into nonsense. A step logged twice (same ``chiave``) counts once, with its
    latest figures, in the place of that latest entry.

    Args:
        voci: Entries in time order, as ``leggi`` returns them.
        fase: Stage name.
    """
    per_chiave: Dict[str, Dict[str, Any]] = {}
    for voce in voci:
        if voce.get(CAMPO_FASE) == fase and _e_una_misura(voce):
            chiave = voce[CAMPO_CHIAVE]
            per_chiave.pop(chiave, None)
            per_chiave[chiave] = dict(voce)
    return list(per_chiave.values())


def _e_una_misura(voce: Mapping[str, Any]) -> bool:
    """Return whether ``voce`` holds a whole ``token`` count and a finite ``dollari`` cost, both of at least zero."""
    dollari = voce.get(CAMPO_DOLLARI)
    return (_e_testo_pieno(voce.get(CAMPO_CHIAVE)) and _e_intero_non_negativo(voce.get(CAMPO_TOKEN))
            and _e_numero_non_negativo(dollari) and _e_finito(dollari))


def _e_finito(numero: float) -> bool:
    """Return whether ``numero`` is finite; a whole number too large for a float is not."""
    try:
        return math.isfinite(numero)
    except OverflowError:
        return False


def _voce_completa(voce: Mapping[str, Any]) -> Dict[str, Any]:
    """Return a copy of ``voce`` that is safe to write, with the time of writing when it has none."""
    controlla_chiavi(voce, CAMPI_VOCE, "voce del registro")
    for campo in CAMPI_IDENTITA:
        if not _e_testo_pieno(voce.get(campo)):
            raise ValueError(f"voce del registro: «{campo}» deve essere un testo non vuoto")
    _controlla_valori_facoltativi(voce)
    return {CAMPO_TS: datetime.now(timezone.utc).strftime(FORMATO_TS), **voce}


def _controlla_valori_facoltativi(voce: Mapping[str, Any]) -> None:
    """Raise ``ValueError`` naming the first optional field of ``voce`` that has the wrong kind."""
    if CAMPO_TS in voce and not _e_testo_pieno(voce[CAMPO_TS]):
        raise ValueError(f"voce del registro: «{CAMPO_TS}» deve essere un testo non vuoto")
    if CAMPO_SHA in voce and not isinstance(voce[CAMPO_SHA], str):
        raise ValueError(f"voce del registro: «{CAMPO_SHA}» deve essere un testo")
    if CAMPO_CODA in voce and not isinstance(voce[CAMPO_CODA], str):
        raise ValueError(f"voce del registro: «{CAMPO_CODA}» deve essere un testo")
    if CAMPO_TOKEN in voce and not _e_intero_non_negativo(voce[CAMPO_TOKEN]):
        raise ValueError(f"voce del registro: «{CAMPO_TOKEN}» deve essere un intero non negativo")
    if CAMPO_DOLLARI in voce and not _e_numero_non_negativo(voce[CAMPO_DOLLARI]):
        raise ValueError(f"voce del registro: «{CAMPO_DOLLARI}» deve essere un numero non negativo")


def _e_testo_pieno(valore: Any) -> bool:
    """Return whether ``valore`` is text with something in it."""
    return isinstance(valore, str) and bool(valore)


def _e_intero_non_negativo(valore: Any) -> bool:
    """Return whether ``valore`` is a whole number of at least zero; a boolean is not one."""
    return isinstance(valore, int) and not isinstance(valore, bool) and valore >= 0


def _e_numero_non_negativo(valore: Any) -> bool:
    """Return whether ``valore`` is a number of at least zero; a boolean is not one."""
    return isinstance(valore, (int, float)) and not isinstance(valore, bool) and valore >= 0


def nome_host(host: Optional[str] = None) -> str:
    """Return ``host``, or the name of this machine, with only the characters a file name may safely carry."""
    nome = host if host is not None else socket.gethostname()
    pulito = CARATTERI_NON_AMMESSI_NEL_NOME_HOST.sub(SOSTITUTO_DEL_CARATTERE, nome)[:LUNGHEZZA_MASSIMA_NOME_HOST]
    return pulito or HOST_SCONOSCIUTO


def _nome_file_registro(host: Optional[str]) -> str:
    """Return the file name of the ledger of ``host``."""
    return f"{PREFISSO_REGISTRO}{nome_host(host)}{SUFFISSO_REGISTRO}"


def _file_di_registro(root: Path, avvisi: List[Esito]) -> List[Path]:
    """List the ledger files of ``.studio/`` in name order, conflict copies left out; a folder that cannot be listed adds a warning."""
    cartella = root / STUDIO_DIR
    try:
        candidati = sorted(cartella.glob(GLOB_REGISTRO))
    except OSError as errore:
        avvisi.append(lettura.avviso_cartella_illeggibile(root, errore, cartella))
        return []
    return [file for file in candidati if not fnmatch.fnmatchcase(file.name, SYNC_CONFLICT)]


def _leggi_file(root: Path, file: Path) -> Tuple[List[Dict[str, Any]], List[Esito]]:
    """Return the entries of one ledger file and a warning for the file or for each line that is not an entry."""
    righe, problema = lettura.leggi_righe_del_repo(root, file)
    if problema is not None:
        return [], [problema]
    voci: List[Dict[str, Any]] = []
    avvisi: List[Esito] = []
    for numero, riga in enumerate(righe, start=1):
        if not riga.strip():
            continue
        voce, motivo = _interpreta_riga(riga)
        if voce is not None:
            voci.append(voce)
        else:
            avvisi.append(Esito(AVVISO, f"{lettura.relativo(root, file)}:{numero}", motivo))
    return voci, avvisi


def _interpreta_riga(riga: str) -> Tuple[Optional[Dict[str, Any]], str]:
    """Parse one ledger line; return the entry, or ``None`` and why the line was skipped."""
    try:
        voce = json.loads(riga)
    except (ValueError, RecursionError):
        return None, "la riga non e' JSON: saltata"
    if not isinstance(voce, dict):
        return None, "la riga non e' un oggetto: saltata"
    if not isinstance(voce.get(CAMPO_TS), str):
        return None, f"manca «{CAMPO_TS}» (testo): riga saltata"
    return voce, ""
