"""When a file last changed: from git when the file is tracked and clean, else from its modification time.

A modification time says when this machine wrote the file, not when the content changed: Syncthing and
a fresh checkout give every file the moment they wrote it. The commit that last touched a tracked file is
the same on every copy of the repository, so it is the clock the stages compare; a file git does not know,
or one with changes git has not recorded, has only its modification time.
"""

from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Dict, FrozenSet, Optional, Tuple

from . import percorsi_della_shell, piattaforma
from .esiti import AVVISO, Esito
from .lettura import A_CAPO, nome_composto

ORIGINE_COMMIT = "commit git"
ORIGINE_MODIFICA = "data di modifica"
# A checkout of a hundred files takes seconds, and the PDF of a build is written seconds after its sources.
MARGINE_MODIFICA_SECONDI = 60
PROGRAMMA_GIT = "git"
# The whole history is read once per run; a repository that takes longer than this is not worth waiting for.
TIMEOUT_GIT_SECONDI = 120
# Marks the commit-time record in ``git log -z`` output; no file name starts with it.
MARCA_COMMIT = "\x01"
SEPARATORE_NUL = "\0"
CODIFICA_NOMI = "utf-8"
COMANDO_RADICE = ("rev-parse", "--show-toplevel")
FINI_RIGA = "\r\n"
# Rename detection is most of the cost of reading the whole history, and a renamed file gets the time of
# the commit that renamed it either way.
COMANDO_STORIA = ("log", "--no-renames", "--name-only", "-z", f"--format={MARCA_COMMIT}%ct")
COMANDO_MODIFICATI = ("status", "--porcelain=v1", "-z", "--untracked-files=no")
ERRORI_NOMI = "surrogateescape"
# ``git status --porcelain=v1`` writes ``XY <path>``; a rename or copy in either column is followed by the old path.
POSIZIONE_PERCORSO = 3
STATI_CON_PERCORSO_VECCHIO = "RC"
# The minutes tell two files of the same day apart, which a build and an edit often are.
FORMATO_DATA = "%Y-%m-%d %H:%M UTC"
SEDE_AVVISO_GIT = "git"
# A hook or a parent shell may point git at another repository through these.
VARIABILI_GIT_DA_TOGLIERE = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")
MOTIVO_SENZA_GIT = ("git non utilizzabile qui (programma assente o cartella non versionata): "
                    "le date dei file vengono dalla data di modifica, che non e' affidabile tra macchine")


class GitNonRisponde(Exception):
    """git could not be started, or did not finish within the time it was given."""


# ``esegui_git`` hides a git that does not answer; a caller that must not hide it passes a runner of this shape that raises.
EsecutoreGit = Callable[..., Optional[str]]


@dataclass(frozen=True)
class Momento:
    """The last time a file changed and which clock says so.

    Attributes:
        secondi: Seconds since the epoch.
        origine: ``ORIGINE_COMMIT`` or ``ORIGINE_MODIFICA``.
    """

    secondi: float
    origine: str

    def e_piu_recente_di(self, altro: Momento) -> bool:
        """Return whether this moment is later than ``altro``, by more than the margin when a modification time is involved.

        Commit times are exact. Modification times of files written by one checkout, one sync or one
        build run differ by fractions of a second in the order the files were written, which says
        nothing about which one was changed last.
        """
        entrambi_commit = self.origine == ORIGINE_COMMIT and altro.origine == ORIGINE_COMMIT
        margine = 0 if entrambi_commit else MARGINE_MODIFICA_SECONDI
        return self.secondi - altro.secondi > margine

    def descrizione(self) -> str:
        """Return the moment as a motive writes it, e.g. ``commit git del 2026-12-16 09:30 UTC``: clock, day, minute."""
        data = datetime.fromtimestamp(self.secondi, tz=timezone.utc).strftime(FORMATO_DATA)
        return f"{self.origine} del {data}"


@dataclass(frozen=True)
class FileDatato:
    """A file name and when the file last changed."""

    nome: str
    momento: Momento


class Orologio:
    """Answers "when did this file last change" for the files of one repository, reading git once.

    The first question loads the commit time of every tracked path and the list of tracked files with
    uncommitted changes, so a run that asks about hundreds of files calls git twice, not once per file.
    """

    def __init__(self, root: Path) -> None:
        """Create the clock of the repository at ``root``; nothing is read until the first question."""
        self._root = root
        self._caricato = False
        self._commit: Dict[str, int] = {}
        self._modificati: FrozenSet[str] = frozenset()
        self._avvisi: Tuple[Esito, ...] = ()

    @property
    def avvisi(self) -> Tuple[Esito, ...]:
        """The finding that says dates fall back to modification times, empty while git answers or before the first question."""
        return self._avvisi

    def quando(self, percorso: Path) -> Optional[Momento]:
        """Return when ``percorso`` last changed, or ``None`` if it cannot be stat'ed.

        A tracked file with no uncommitted changes has the time of the commit that last touched it. Any
        other file, and every file when git is unusable (no program, not the root of a repository), has
        its modification time.
        """
        self._carica()
        chiave = self._chiave(percorso)
        if chiave is not None and chiave in self._commit and chiave not in self._modificati:
            return Momento(float(self._commit[chiave]), ORIGINE_COMMIT)
        return _dalla_modifica(percorso)

    def _carica(self) -> None:
        """Read the history and the working-tree changes once; leave a finding when git cannot answer."""
        if self._caricato:
            return
        self._caricato = True
        radice = esegui_git(self._root, *COMANDO_RADICE)
        # A scratch folder inside another repository would otherwise be dated by that repository's history.
        if radice is None or not stessa_cartella(radice, self._root):
            self._avvisi = (Esito(AVVISO, SEDE_AVVISO_GIT, MOTIVO_SENZA_GIT),)
            return
        storia = esegui_git(self._root, *COMANDO_STORIA)
        cambiati = esegui_git(self._root, *COMANDO_MODIFICATI)
        if storia is None or cambiati is None:
            self._avvisi = (Esito(AVVISO, SEDE_AVVISO_GIT, MOTIVO_SENZA_GIT),)
            return
        self._commit = _ultimi_commit(storia)
        self._modificati = percorsi_cambiati(cambiati)

    def _chiave(self, percorso: Path) -> Optional[str]:
        """Return the path as git writes it (relative to the root, ``/``, composed), ``None`` outside the root."""
        for radice, candidato in ((self._root, percorso), (self._root.resolve(), percorso.resolve())):
            try:
                return nome_composto(candidato.relative_to(radice).as_posix())
            except (ValueError, OSError):
                continue
        return None


def lancia_git(cartella: Path, *argomenti: str, timeout: float = TIMEOUT_GIT_SECONDI) -> Optional[str]:
    """Run git in ``cartella`` and return its output, ``None`` if git runs and exits with an error.

    The variables that point git at another repository are removed from the environment, so the answer
    is the one of ``cartella`` and never of a repository a parent shell or a hook selected.

    Args:
        cartella: Folder git runs in.
        argomenti: The git command and its arguments.
        timeout: Seconds git may take before it is killed.

    Raises:
        GitNonRisponde: If the program cannot be found or started (``ProgrammaAssente``,
            ``ProgrammaNonAvviabile``) or does not finish within ``timeout``. A caller that must not treat
            "git did not answer" like "git said no" uses this; ``esegui_git`` does not.
    """
    try:
        comando = [*piattaforma.risolvi_programma(PROGRAMMA_GIT), "-C", str(cartella), *argomenti]
        risultato = subprocess.run(comando, capture_output=True, timeout=timeout, check=False,
                                   env=piattaforma.ambiente_figlio(togli=VARIABILI_GIT_DA_TOGLIERE))
    except (OSError, subprocess.SubprocessError) as errore:
        raise GitNonRisponde(f"git non ha risposto: {errore}") from errore
    if risultato.returncode != 0:
        return None
    return risultato.stdout.decode(CODIFICA_NOMI, ERRORI_NOMI)


def esegui_git(cartella: Path, *argomenti: str) -> Optional[str]:
    """Run git in ``cartella`` and return its output, ``None`` if git cannot run, does not finish in time or fails.

    See ``lancia_git`` for the environment git runs in. This is what the command line uses: a git that
    does not answer is a finding, never a crash.
    """
    try:
        return lancia_git(cartella, *argomenti)
    except GitNonRisponde:
        return None


def stessa_cartella(riportata: str, cartella: Path) -> bool:
    """Return whether ``riportata``, the folder git printed for ``rev-parse --show-toplevel``, is ``cartella``.

    git for Windows may print the folder in the MSYS form (``/c/Users/x``), and macOS lists a name decomposed
    that a repository path spells composed; both name the same folder. The two sides are compared after the
    links are resolved, in composed Unicode and without regard to case: folding case can only join two
    folders that Windows and macOS would not tell apart anyway, and git's top-level is the folder itself or
    one above it, so on Linux it never makes two different folders equal.

    Args:
        riportata: The output of git as it was written; the line end is ignored.
        cartella: The folder git was asked about.

    Returns:
        ``False`` also when ``riportata`` cannot name a folder here (empty text, an MSYS path that is not a
        drive, a NUL).
    """
    nativa = percorsi_della_shell.percorso_nativo(riportata.rstrip(FINI_RIGA), piattaforma.SU_WINDOWS)
    if nativa is None:
        return False
    return _chiave_della_cartella(str(nativa)) == _chiave_della_cartella(str(cartella))


def _chiave_della_cartella(percorso: str) -> str:
    """Return the form in which two spellings of one folder are equal."""
    reale = percorsi_della_shell.senza_prefisso_esteso(os.path.realpath(percorso))
    return nome_composto(reale).casefold()


def _dalla_modifica(percorso: Path) -> Optional[Momento]:
    """Return the modification time of ``percorso``, ``None`` if it cannot be stat'ed."""
    try:
        return Momento(percorso.stat().st_mtime, ORIGINE_MODIFICA)
    except OSError:
        return None


def _ultimi_commit(storia: str) -> Dict[str, int]:
    """Map each path of ``git log --name-only -z`` to the time of the newest commit that touched it."""
    ultimi: Dict[str, int] = {}
    ora: Optional[int] = None
    for voce in storia.split(SEPARATORE_NUL):
        if voce.startswith(MARCA_COMMIT):
            ora = _secondi(voce[len(MARCA_COMMIT):])
            continue
        nome = voce[len(A_CAPO):] if voce.startswith(A_CAPO) else voce
        if nome and ora is not None:
            ultimi.setdefault(nome_composto(nome), ora)
    return ultimi


def _secondi(testo: str) -> Optional[int]:
    """Return ``testo`` as a commit time, ``None`` when it is not a whole number."""
    try:
        return int(testo)
    except ValueError:
        return None


def percorsi_cambiati(stato: str, *, con_origini: bool = False) -> FrozenSet[str]:
    """Return the paths ``git status --porcelain=v1 -z`` lists as changed, renames and copies included.

    Args:
        stato: Output of ``git status --porcelain=v1 -z``, with the untracked and ignored entries the
            caller asked git for.
        con_origini: Also return the path a rename or copy came from. A date lookup leaves it out
            because the file no longer sits there; a check of what a change touches needs it, since a
            rename away is a change to the old path too.
    """
    cambiati = set()
    voci = iter(stato.split(SEPARATORE_NUL))
    for voce in voci:
        if len(voce) <= POSIZIONE_PERCORSO:
            continue
        cambiati.add(nome_composto(voce[POSIZIONE_PERCORSO:]))
        if voce[0] in STATI_CON_PERCORSO_VECCHIO or voce[1] in STATI_CON_PERCORSO_VECCHIO:
            origine = next(voci, "")
            if con_origini and origine:
                cambiati.add(nome_composto(origine))
    return frozenset(cambiati)
