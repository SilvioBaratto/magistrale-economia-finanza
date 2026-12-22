"""The two gates of the pipeline: overwriting notes edited by hand (G2) and publishing changes to the handout (G3) (design §5.4).

Both gates are computed from what is on disk and in git at the moment they are asked, never from what a
plan said earlier. G2 looks at the files a step is about to write; G3 looks at the paths of the export
that would reach the public repository. A gate that cannot find out (the folder is not a git repository,
git does not run) reports the files as blocked: a gate that passes because it could not look is not one.
"""

from __future__ import annotations

import fnmatch
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, FrozenSet, List, Mapping, Optional, Sequence

from . import impronte, lettura
from .lettura import nome_composto
from .registro import CAMPO_CHIAVE, CAMPO_SHA
from .tempi import COMANDO_RADICE, EsecutoreGit, esegui_git, percorsi_cambiati, stessa_cartella

TIPO_NUOVO = "nuovo"
TIPO_PATCH = "patch"
TIPO_RISCRITTURA = "riscrittura"
TIPI_SCRITTURA = (TIPO_NUOVO, TIPO_PATCH, TIPO_RISCRITTURA)
CANCELLO_G2 = "G2"
CANCELLO_G3 = "G3"
# One entry per file (``--untracked-files=all``): a new folder must not hide the notes inside it.
COMANDO_STATO = ("status", "--porcelain=v1", "-z", "--untracked-files=all")
OPZIONE_IGNORATI = "--ignored"
SEPARATORE_PERCORSO = "/"
SEGMENTO_VUOTO = ""
SEGMENTO_SUPERIORE = ".."
SEGMENTO_CORRENTE = "."
# A path of the public repository has none of these: an empty segment is a leading or doubled ``/``.
SEGMENTI_NON_AMMESSI = frozenset({SEGMENTO_VUOTO, SEGMENTO_SUPERIORE, SEGMENTO_CORRENTE})
CARATTERE_NUL = "\0"
MOTIVO_NON_GIT = "non e' un repository git: impossibile verificare le modifiche a mano"
MOTIVO_FUORI_DAL_REPOSITORY = "il percorso esce dal repository"
MOTIVO_NON_REGISTRATO_IN_GIT = "ha modifiche non registrate in git"
MOTIVO_SENZA_VERSIONE = "nessuna versione scritta dalla pipeline nel registro: nota da considerare modificata a mano"
MOTIVO_VERSIONE_DIVERSA = "non coincide con l'ultima versione scritta dalla pipeline"
MOTIVO_ILLEGGIBILE = "file illeggibile ({dettaglio}): non verificabile"


@dataclass(frozen=True)
class Scrittura:
    """A file a step is about to write, and how.

    Attributes:
        percorso: The file, relative to the repository root or absolute.
        tipo: ``nuovo`` (the file does not exist yet), ``patch`` (an edit of part of an existing file) or
            ``riscrittura`` (the file is written whole).
    """

    percorso: Path
    tipo: str

    def __post_init__(self) -> None:
        if not isinstance(self.percorso, Path):
            raise ValueError("scrittura: il percorso deve essere un percorso")
        if self.tipo not in TIPI_SCRITTURA:
            raise ValueError(f"scrittura: tipo «{self.tipo}» sconosciuto (ammessi: {', '.join(TIPI_SCRITTURA)})")


@dataclass(frozen=True)
class Blocco:
    """A file a gate keeps a step from writing, and why.

    Attributes:
        percorso: The file as the step named it.
        motivo: What stops the step, in a sentence.
    """

    percorso: Path
    motivo: str


@dataclass(frozen=True)
class StatoGit:
    """What git says about the working tree of one folder.

    Attributes:
        disponibile: ``False`` when git does not run or the folder is not the root of a repository.
        percorsi: Every path git lists as changed, untracked or (when asked for) ignored, composed form,
            ``/`` separators; a nested repository is one entry with a trailing ``/``.
    """

    disponibile: bool
    percorsi: FrozenSet[str] = frozenset()

    def tocca(self, relativo: str) -> bool:
        """Return whether git lists the file ``relativo`` or a folder above it."""
        parti = relativo.split(SEPARATORE_PERCORSO)
        cartelle = (SEPARATORE_PERCORSO.join(parti[:fino]) + SEPARATORE_PERCORSO for fino in range(1, len(parti)))
        return relativo in self.percorsi or any(cartella in self.percorsi for cartella in cartelle)


def leggi_stato_git(cartella: Path, *, con_ignorati: bool, esegui: Optional[EsecutoreGit] = None) -> StatoGit:
    """Ask git once what is changed, untracked or ignored in ``cartella``.

    Args:
        cartella: Root of a repository. A folder that sits inside another repository without being its
            root is not available: git would answer for the outer one, with paths from a different base.
        con_ignorati: Whether files git ignores are listed too. A write gate needs them, since a note in
            an ignored folder has no history to compare with; a publication gate does not, since an
            ignored file is never published.
        esegui: How git is run; ``esegui_git`` when omitted, which reports a git that does not answer as
            an unavailable state. A runner that raises (``GitNonRisponde``) lets the exception through.
    """
    esegui = esegui or esegui_git
    radice = esegui(cartella, *COMANDO_RADICE)
    if radice is None or not stessa_cartella(radice, cartella):
        return StatoGit(False)
    comando = (*COMANDO_STATO, OPZIONE_IGNORATI) if con_ignorati else COMANDO_STATO
    uscita = esegui(cartella, *comando)
    if uscita is None:
        return StatoGit(False)
    return StatoGit(True, percorsi_cambiati(uscita, con_origini=True))


def sha256_del_file(percorso: Path) -> str:
    """Return the SHA-256 the ledger keeps for a file the pipeline wrote.

    A text file gives the hash of its canonical content, which ignores the line endings and a leading
    byte-order mark, so a note that git checked out with CRLF has the hash of the LF text the pipeline wrote;
    any other file gives the hash of its bytes.

    Raises:
        OSError: If the file cannot be read.
    """
    return impronte.impronta_del_file(percorso)


def percorso_nel_repository(root: Path, percorso: Path) -> str:
    """Return ``percorso`` as git and the ledger write it: relative to ``root``, ``/`` separators, composed form.

    ``..`` is folded away without resolving links, because git lists a link under its own name.

    Raises:
        ValueError: If ``percorso`` is not under ``root`` once links are resolved.
    """
    normalizzato = Path(os.path.normpath(percorso))
    try:
        return nome_composto(normalizzato.relative_to(root).as_posix())
    except ValueError:
        return nome_composto(percorso.resolve().relative_to(root.resolve()).as_posix())


def g2(root: Path, scritture: Sequence[Scrittura], registro: Sequence[Mapping[str, object]], *,
       git: Optional[StatoGit] = None) -> List[Path]:
    """Return the files a step must not write without the user's approval.

    See ``blocchi_g2`` for the rules; this returns only the paths.
    """
    return [blocco.percorso for blocco in blocchi_g2(root, scritture, registro, git=git)]


def blocchi_g2(root: Path, scritture: Sequence[Scrittura], registro: Sequence[Mapping[str, object]], *,
               git: Optional[StatoGit] = None) -> List[Blocco]:
    """Return the files among ``scritture`` that need the user's approval before a step writes them, with why.

    A file blocks when it exists and: git lists it (uncommitted or untracked changes, whatever the kind
    of write, or an ignored file git has no history for) unless its hash is the last one the pipeline
    wrote, which is how the output of an earlier step passes; or the step rewrites it whole and its hash is
    not the one the pipeline last wrote (the ledger starts empty, so every existing note then counts as
    edited by hand). A file that does not exist yet never blocks, and a patch of a committed note that is
    unchanged passes. A path that leaves the repository (``..``, a link out of it) or that is not a plain
    file blocks, and so does every existing file when ``root`` is not a git repository.

    Args:
        root: Repository root.
        scritture: What the step is about to write.
        registro: Ledger entries in time order; the last entry whose ``chiave`` is the path of a file holds
            the hash of the last version the pipeline wrote (an entry without a hash vouches for nothing).
        git: What git says about ``root``, read once per run by the caller; read here when omitted.

    Returns:
        One block per file, in the order of ``scritture``.
    """
    stato_git = git if git is not None else leggi_stato_git(root, con_ignorati=True)
    versioni = _ultime_versioni(registro)
    blocchi: List[Blocco] = []
    for scrittura in scritture:
        blocco = _blocco_della_scrittura(root, scrittura, stato_git, versioni)
        if blocco is not None and blocco not in blocchi:
            blocchi.append(blocco)
    return blocchi


def g3(modificati: Sequence[str], ammessi: Sequence[str]) -> List[str]:
    """Return the changed paths that no pattern of ``ammessi`` allows to reach the public repository.

    Args:
        modificati: Paths the export would change, relative to the root of the public repository, ``/``
            separators.
        ammessi: ``fnmatch`` patterns (``RepoConfig.pubblico_ammesso``) matched segment by segment: a ``*``
            does not cross a ``/``. A pattern that ends in ``/`` stands for everything below the folder it
            names.

    Returns:
        The paths that match no pattern, in the order given and without repetitions. An absolute path, an
        empty one, one with a NUL character or with an empty, ``.`` or ``..`` segment is never allowed: it
        does not name a file of the public repository.
    """
    return [percorso for percorso in dict.fromkeys(modificati) if not _e_ammesso(percorso, ammessi)]


def _e_ammesso(percorso: str, ammessi: Sequence[str]) -> bool:
    """Return whether ``percorso`` is a path of the repository that some pattern allows."""
    segmenti = percorso.split(SEPARATORE_PERCORSO)
    if CARATTERE_NUL in percorso or not SEGMENTI_NON_AMMESSI.isdisjoint(segmenti):
        return False
    composto = nome_composto(percorso).split(SEPARATORE_PERCORSO)
    return any(_corrisponde(composto, nome_composto(modello).split(SEPARATORE_PERCORSO)) for modello in ammessi)


def _corrisponde(segmenti: Sequence[str], modello: Sequence[str]) -> bool:
    """Match the segments of a path against those of a pattern, case-sensitively, one segment at a time.

    A ``*`` stays inside its segment, so ``obsidian/*/appunti*/`` allows the lecture folders of a vault
    and not a deeper folder that merely has such a name. A pattern that ends in ``/`` (an empty last
    segment) stands for everything below the folder it names.
    """
    if modello[-1] == SEGMENTO_VUOTO:
        cartella = modello[:-1]
        return len(segmenti) > len(cartella) and _segmenti_corrispondono(segmenti[:len(cartella)], cartella)
    return len(segmenti) == len(modello) and _segmenti_corrispondono(segmenti, modello)


def _segmenti_corrispondono(segmenti: Sequence[str], modello: Sequence[str]) -> bool:
    """Return whether each segment matches the pattern segment at its position."""
    return all(fnmatch.fnmatchcase(segmento, parte) for segmento, parte in zip(segmenti, modello))


def _ultime_versioni(registro: Sequence[Mapping[str, object]]) -> Dict[str, Optional[str]]:
    """Map each ``chiave`` of the ledger to the hash of its latest entry, ``None`` if that entry has no hash."""
    versioni: Dict[str, Optional[str]] = {}
    for voce in registro:
        chiave = voce.get(CAMPO_CHIAVE)
        sha = voce.get(CAMPO_SHA)
        if isinstance(chiave, str):
            versioni[nome_composto(chiave)] = sha if isinstance(sha, str) else None
    return versioni


def _blocco_della_scrittura(root: Path, scrittura: Scrittura, git: StatoGit,
                            versioni: Mapping[str, Optional[str]]) -> Optional[Blocco]:
    """Return why ``scrittura`` is blocked, or ``None`` when the step may write it."""
    percorso = scrittura.percorso if scrittura.percorso.is_absolute() else root / scrittura.percorso
    motivo = _motivo_del_blocco(root, percorso, scrittura.tipo, git, versioni)
    return None if motivo is None else Blocco(scrittura.percorso, motivo)


def _motivo_del_blocco(root: Path, percorso: Path, tipo: str, git: StatoGit,
                       versioni: Mapping[str, Optional[str]]) -> Optional[str]:
    """Return why the file at ``percorso`` may not be written, or ``None`` when it may."""
    if not lettura.dentro(root, percorso):
        return MOTIVO_FUORI_DAL_REPOSITORY
    if not os.path.lexists(percorso):
        return None
    problema = lettura.problema_del_file(root, percorso)
    if problema is not None:
        return problema.message
    if not git.disponibile:
        return MOTIVO_NON_GIT
    relativo = percorso_nel_repository(root, percorso)
    registrata = versioni.get(relativo)
    if git.tocca(relativo):
        return None if _e_ancora_della_pipeline(percorso, registrata) else MOTIVO_NON_REGISTRATO_IN_GIT
    return _motivo_della_versione(percorso, registrata) if tipo == TIPO_RISCRITTURA else None


def _e_ancora_della_pipeline(percorso: Path, registrata: Optional[str]) -> bool:
    """Return whether the file is still the last version the pipeline wrote, so no hand edit can be in it.

    Git lists the output of an earlier step as uncommitted until the user commits it; its hash in the ledger
    is what tells that output from an edit made afterwards. A file with no hash in the ledger, or one that
    cannot be read, is not the pipeline's. A hash taken of the raw bytes, as older ledgers hold, still matches
    a file that has not changed since.
    """
    if registrata is None:
        return False
    try:
        return impronte.impronta_coincide(percorso, registrata)
    except OSError:
        return False


def _motivo_della_versione(percorso: Path, registrata: Optional[str]) -> Optional[str]:
    """Return why a whole rewrite is blocked: the file's hash is not the one the pipeline last wrote, or none was."""
    if registrata is None:
        return MOTIVO_SENZA_VERSIONE
    try:
        coincide = impronte.impronta_coincide(percorso, registrata)
    except OSError as errore:
        return MOTIVO_ILLEGGIBILE.format(dettaglio=lettura.motivo(errore))
    return None if coincide else MOTIVO_VERSIONE_DIVERSA
