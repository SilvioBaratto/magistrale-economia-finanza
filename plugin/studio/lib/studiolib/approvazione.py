"""The approval of a gate: what the user was shown, and the check that an approval is for exactly that (design §5.4).

When ``esegui`` stops at a gate it writes ``cancello-<CODICE>.json`` with the files that block and a hash of
that list (``impronta``), and prints the code. The user approves by typing ``approvo <CODICE>``: a hook of
Claude Code, run from the user's own message, then creates the file ``ok-<CODICE>``. This module only reads
that file. Nothing in this package creates it, and no option, variable or argument can: the approval is
the existence of a file that only that hook writes.

An ``ok-`` file counts only for the list the user was shown. If the files that block change between the
display and the next run (another note was edited, a new path would be published), the code is retired and a
new one is issued, so an earlier approval never covers more than it saw. An ``ok-`` file that exists before
the list was ever shown does not count either.
"""

from __future__ import annotations

import hashlib
import json
import os
import stat
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Collection, Dict, Optional, Sequence, Tuple

from . import lettura
from .cancelli import (CANCELLO_G2, CANCELLO_G3, MOTIVO_NON_GIT, Blocco, StatoGit, blocchi_g2, g3, leggi_stato_git,
                       percorso_nel_repository)
from .esiti import ERRORE
from .identificatori import e_codice, genera_codice
from .piano import Passo
from .repo import RepoConfig
from .scrittura import scrivi_atomico
from .stato_corso import CARTELLA_EXPORT
from .tempi import EsecutoreGit

PREFISSO_APPROVAZIONE = "ok-"
PREFISSO_CANCELLO = "cancello-"
SUFFISSO_CANCELLO = ".json"
SENZA_SUFFISSO = ""
SEPARATORE_PERCORSI = "\n"
SEPARATORE_MOTIVI = "; "
CODIFICA = "utf-8"
INDENTAZIONE_JSON = 2
LUNGHEZZA_IMPRONTA = 64
CIFRE_ESADECIMALI = frozenset("0123456789abcdef")
GATE_AMMESSI = (CANCELLO_G2, CANCELLO_G3)
CAMPO_TIPO = "tipo"
CAMPO_MOTIVO = "motivo"
CAMPO_PERCORSI = "percorsi"
CAMPO_IMPRONTA = "impronta"
CAMPI_CANCELLO = (CAMPO_TIPO, CAMPO_MOTIVO, CAMPO_PERCORSI, CAMPO_IMPRONTA)
MOTIVO_EXPORT_FUORI_DAI_PERCORSI_AMMESSI = (
    "l'export cambia {quanti} file fuori da quelli ammessi per il repository pubblico"
)


class CancelloNonValido(ValueError):
    """``cancello-<CODICE>.json`` is not the file ``scrivi_cancello`` writes."""


class StatoApprovazione(Enum):
    """What ``stato_approvazione`` finds for a gate that blocks."""

    APPROVATO = "approvato"
    DA_MOSTRARE = "da_mostrare"
    GIA_MOSTRATO = "gia_mostrato"
    DA_RIEMETTERE = "da_riemettere"


@dataclass(frozen=True)
class Cancello:
    """A gate that blocks a step.

    Attributes:
        tipo: ``G2`` (overwriting notes) or ``G3`` (publishing).
        motivo: Why it blocks, in a sentence; the distinct reasons joined when files differ.
        percorsi: The files that block, sorted and without repetitions: repository-relative with ``/``
            when inside the repository, as written otherwise.
    """

    tipo: str
    motivo: str
    percorsi: Tuple[str, ...]

    @property
    def impronta(self) -> str:
        """SHA-256 of the sorted paths joined by newlines: what an approval is bound to."""
        elenco = SEPARATORE_PERCORSI.join(sorted(self.percorsi))
        return hashlib.sha256(elenco.encode(CODIFICA)).hexdigest()


@dataclass(frozen=True)
class CancelloRegistrato:
    """What ``cancello-<CODICE>.json`` says was shown to the user.

    Attributes:
        tipo: The gate.
        impronta: The hash of the list the user was shown.
    """

    tipo: str
    impronta: str


def cancello_g2(root: Path, passo: Passo, registro: Sequence[Dict[str, Any]], git: StatoGit) -> Optional[Cancello]:
    """Compute the gate G2 of ``passo`` from its files, git and the ledger as they are now; ``None`` if nothing blocks.

    The ``cancelli`` field of the step is not consulted: only ``scritture`` is.
    """
    blocchi = blocchi_g2(root, passo.scritture, registro, git=git)
    if not blocchi:
        return None
    percorsi = sorted({_percorso_mostrato(root, blocco) for blocco in blocchi})
    motivo = SEPARATORE_MOTIVI.join(sorted({blocco.motivo for blocco in blocchi}))
    return Cancello(CANCELLO_G2, motivo, tuple(percorsi))


def cancello_g3(root: Path, repo: RepoConfig, *, esegui: Optional[EsecutoreGit] = None) -> Optional[Cancello]:
    """Compute the gate G3 from what the export folder would publish now; ``None`` if every change is allowed.

    The paths are the changes git sees in ``github/`` against its last commit. A folder that is not its own
    git repository blocks: what would be published cannot be told.

    Args:
        root: Repository root.
        repo: The repository configuration; its ``pubblico_ammesso`` says what may be published.
        esegui: How git is run, as in ``leggi_stato_git``; ``esegui_git`` when omitted.
    """
    stato = leggi_stato_git(root / CARTELLA_EXPORT, con_ignorati=False, esegui=esegui)
    if not stato.disponibile:
        return Cancello(CANCELLO_G3, MOTIVO_NON_GIT, (CARTELLA_EXPORT,))
    non_ammessi = g3(sorted(stato.percorsi), repo.pubblico_ammesso)
    if not non_ammessi:
        return None
    motivo = MOTIVO_EXPORT_FUORI_DAI_PERCORSI_AMMESSI.format(quanti=len(non_ammessi))
    return Cancello(CANCELLO_G3, motivo, tuple(sorted(non_ammessi)))


def approvato(cartella: Path, codice: str) -> bool:
    """Return whether the user approved the code: ``ok-<codice>`` exists in the run folder as a plain file.

    A link, a folder or a pipe in its place does not count. This reads; it never creates the file.
    """
    try:
        return stat.S_ISREG(_file_del_codice(cartella, PREFISSO_APPROVAZIONE, SENZA_SUFFISSO, codice).lstat().st_mode)
    except OSError:
        return False


def stato_approvazione(cartella: Path, codice: str, cancello: Cancello) -> StatoApprovazione:
    """Decide what a gate that blocks needs, given what was shown for ``codice`` and the files now.

    Returns:
        ``APPROVATO`` if ``ok-<codice>`` exists and the list shown for the code is the one blocking now;
        ``GIA_MOSTRATO`` if that list was shown and nobody approved it yet; ``DA_MOSTRARE`` if nothing was
        shown for the code; ``DA_RIEMETTERE`` if what was shown is not what blocks now, if what was
        recorded cannot be read, or if an ``ok-`` file exists for a code that was never shown. In the
        last three the code must be retired and a new one shown, so no earlier approval carries over.
    """
    approvato_gia = approvato(cartella, codice)
    try:
        registrato = leggi_cancello(cartella, codice)
    except CancelloNonValido:
        return StatoApprovazione.DA_RIEMETTERE
    if registrato is None:
        return StatoApprovazione.DA_RIEMETTERE if approvato_gia else StatoApprovazione.DA_MOSTRARE
    if registrato.tipo != cancello.tipo or registrato.impronta != cancello.impronta:
        return StatoApprovazione.DA_RIEMETTERE
    return StatoApprovazione.APPROVATO if approvato_gia else StatoApprovazione.GIA_MOSTRATO


def scrivi_cancello(cartella: Path, codice: str, cancello: Cancello) -> None:
    """Record what the user is about to be shown for ``codice``, so a later approval can be checked against it.

    Raises:
        ValueError: If ``codice`` is not four characters of ``A-Z0-9``.
        OSError: If the folder cannot be written.
    """
    contenuto = {CAMPO_TIPO: cancello.tipo, CAMPO_MOTIVO: cancello.motivo, CAMPO_PERCORSI: list(cancello.percorsi),
                 CAMPO_IMPRONTA: cancello.impronta}
    percorso = _file_del_codice(cartella, PREFISSO_CANCELLO, SUFFISSO_CANCELLO, codice)
    scrivi_atomico(percorso, json.dumps(contenuto, ensure_ascii=False, indent=INDENTAZIONE_JSON))


def leggi_cancello(cartella: Path, codice: str) -> Optional[CancelloRegistrato]:
    """Read ``cancello-<codice>.json`` as untrusted input; ``None`` if there is none.

    Raises:
        CancelloNonValido: If it is not a plain file inside the run folder, not UTF-8 JSON, or an object
            without exactly the keys ``scrivi_cancello`` writes; ``tipo`` must be a gate and ``impronta``
            a SHA-256 in hexadecimal.
    """
    file = _file_del_codice(cartella, PREFISSO_CANCELLO, SUFFISSO_CANCELLO, codice)
    if not os.path.lexists(file):
        return None
    righe, problema = lettura.leggi_righe_del_repo(cartella, file, ERRORE)
    if problema is not None:
        raise CancelloNonValido(f"{file}: {problema.message}")
    try:
        contenuto = json.loads(lettura.A_CAPO.join(righe))
    except (ValueError, RecursionError):
        raise CancelloNonValido(f"{file}: non e' JSON valido") from None
    return _registrato_da_json(contenuto, file)


def nuovo_codice(cartella: Path, usati: Collection[str]) -> str:
    """Return a code that is not in ``usati`` and has left no ``ok-`` or ``cancello-`` file in the run folder.

    A retired code keeps its files, so a new draw that hit one would be approved before it was shown.
    """
    esclusi = set(usati)
    while True:
        codice = genera_codice(esclusi)
        if not _ha_tracce(cartella, codice):
            return codice
        esclusi.add(codice)


def _file_del_codice(cartella: Path, prefisso: str, suffisso: str, codice: str) -> Path:
    """Return the file ``<prefisso><codice><suffisso>`` of the run folder, after checking the code against its alphabet."""
    if not e_codice(codice):
        raise ValueError(f"codice non valido: {codice!r}")
    return cartella / f"{prefisso}{codice}{suffisso}"


def _ha_tracce(cartella: Path, codice: str) -> bool:
    """Return whether the run folder holds a file of any kind for ``codice``."""
    return any(os.path.lexists(_file_del_codice(cartella, prefisso, suffisso, codice))
               for prefisso, suffisso in ((PREFISSO_APPROVAZIONE, SENZA_SUFFISSO), (PREFISSO_CANCELLO, SUFFISSO_CANCELLO)))


def _percorso_mostrato(root: Path, blocco: Blocco) -> str:
    """Return the path of a block as it is shown: relative to the repository, or as written when it is not inside."""
    assoluto = blocco.percorso if blocco.percorso.is_absolute() else root / blocco.percorso
    try:
        return percorso_nel_repository(root, assoluto)
    except ValueError:
        return blocco.percorso.as_posix()


def _registrato_da_json(contenuto: Any, file: Path) -> CancelloRegistrato:
    """Check the parsed ``cancello-<codice>.json`` and return what it records, or raise ``CancelloNonValido``."""
    if not isinstance(contenuto, dict) or set(contenuto) != set(CAMPI_CANCELLO):
        raise CancelloNonValido(f"{file}: chiavi attese: {', '.join(CAMPI_CANCELLO)}")
    tipo, impronta, percorsi = contenuto[CAMPO_TIPO], contenuto[CAMPO_IMPRONTA], contenuto[CAMPO_PERCORSI]
    if tipo not in GATE_AMMESSI or not isinstance(contenuto[CAMPO_MOTIVO], str):
        raise CancelloNonValido(f"{file}: «{CAMPO_TIPO}» o «{CAMPO_MOTIVO}» non validi")
    if not isinstance(percorsi, list) or not all(isinstance(percorso, str) for percorso in percorsi):
        raise CancelloNonValido(f"{file}: «{CAMPO_PERCORSI}» deve essere un elenco di testi")
    if not _e_impronta(impronta):
        raise CancelloNonValido(f"{file}: «{CAMPO_IMPRONTA}» non e' un SHA-256")
    return CancelloRegistrato(tipo, impronta)


def _e_impronta(valore: Any) -> bool:
    """Return whether ``valore`` is a SHA-256 written in lower-case hexadecimal."""
    return (isinstance(valore, str) and len(valore) == LUNGHEZZA_IMPRONTA
            and all(carattere in CIFRE_ESADECIMALI for carattere in valore))
