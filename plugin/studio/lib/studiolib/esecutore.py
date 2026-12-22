"""Running a plan: walking the steps, stopping at the gates, running the commands and recording what was done (design §5.3, §5.4).

The runner stops, with an exit code, wherever the user or the main session has to act:

* ``4``: a gate blocks and the user has not approved it. ``CANCELLO <codice> <G2|G3> <motivo>`` names the
  code to approve, and the files that block follow. The approval is the file ``ok-<codice>`` that a hook
  creates from the user's own ``approvo <codice>`` message; the runner only looks for it (``approvazione``).
* ``10``: a step needs the main session (a ``skill`` step, to be marked done with ``studio.py segna``), or
  the pilot of a stage is done and the user must look at it before the rest of the stage runs.

Every other failure is a message in Italian and exit code 1. The gates are computed from the files and from
git each time a step is about to run; the ``cancelli`` field of the plan is never read. A command runs
only if it is one of the planner's templates, so a plan that was edited cannot make the runner execute anything else.
"""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

from . import lettura, piattaforma, registro
from .approvazione import (Cancello, StatoApprovazione, cancello_g2, cancello_g3, nuovo_codice, scrivi_cancello,
                           stato_approvazione)
from .cancelli import StatoGit, leggi_stato_git, percorso_nel_repository, sha256_del_file
from .corsa import (CAMPO_CONSEGNATI, CAMPO_DECISIONI, CAMPO_ESEGUITI, CAMPO_IN_ATTESA, CAMPO_VIA_LIBERA,
                    accoda_decisione, leggi_avanzamento, percorso_run, prendi_lock, rilascia_lock, salva_avanzamento)
from .piano import Passo, argv_del_comando, motivo_comando_non_ammesso, salva, script_del_comando
from .repo import ROOT_VARIABLE, RepoConfig
from .testo import percorso_come_testo, stampabile

EXIT_OK = 0
EXIT_ERRORE = 1
EXIT_USO = 2
EXIT_CANCELLO = 4
EXIT_AGENTE = 10
# A run stopped at a gate or at a hand-off is still in progress, so its lock stays. The hook of Claude Code
# creates ``ok-<codice>`` only while some run holds a lock, and the checks on tool calls that protect the
# files look for a lock too: without it nobody could approve a gate, and the main session would work unguarded.
USCITE_CHE_LASCIANO_IL_LOCK = (EXIT_CANCELLO, EXIT_AGENTE)
SECONDI_PER_ORA = 3600
ORE_MASSIME_DI_UN_COMANDO = 4
TIMEOUT_COMANDO_SECONDI = ORE_MASSIME_DI_UN_COMANDO * SECONDI_PER_ORA
CARATTERI_DELLA_CODA = 600
CODIFICA = "utf-8"
ERRORI_DECODIFICA = "replace"
SEPARATORE_CHIAVE = "/"
SUFFISSO_MISURA = "costo"
# A declared write with one of these in its path is a pattern for the files a step wrote, not one file.
CARATTERI_DI_MODELLO = frozenset("*?[")
FILE_NON_REGISTRABILE = "«{file}» non e' un file normale dentro il repository: non si puo' registrare"
INTESTAZIONE_CANCELLO = "CANCELLO {codice} {tipo} {motivo}"
RIGA_DI_PERCORSO = "  {percorso}"
SUGGERIMENTO_DI_APPROVAZIONE = "Per approvare scrivi: approvo {codice}. Poi riprendi con: {ripresa}"
RIPRESA_CON_ESEGUI = "studio.py esegui --riprendi {id_run}"
INTESTAZIONE_SKILL = "SKILL {id} {skill}: {descrizione}"
SUGGERIMENTO_DI_SEGNATURA = ("Esegui la skill nella sessione principale, poi: studio.py segna {id} --run {id_run} e "
                             "studio.py esegui --riprendi {id_run}")
INTESTAZIONE_VIA_LIBERA = ("VIA LIBERA {id}: primo passo della fase «{fase}» finito; controllalo, poi riprendi con: "
                           "studio.py esegui --riprendi {id_run}")


class SegnaturaRifiutata(ValueError):
    """``segna`` cannot mark the step done: it is unknown, not an agent step, not handed over or already done."""


@dataclass(frozen=True)
class _VersioneScritta:
    """A file the pipeline wrote: the ledger key (its path in the repository) and the hash of its content."""

    chiave: str
    sha: str


def chiave_del_passo(id_run: str, passo: Passo) -> str:
    """Return the ledger key that records ``passo`` as done in the run ``id_run``."""
    return f"{id_run}{SEPARATORE_CHIAVE}{passo.id}"


def chiave_della_misura(id_run: str, passo: Passo) -> str:
    """Return the ledger key that holds what ``passo`` cost in the run ``id_run``.

    It differs from ``chiave_del_passo``: ``e_fatto`` looks that one up, and a cost logged before ``segna``
    must not make the step look done.
    """
    return f"{chiave_del_passo(id_run, passo)}{SEPARATORE_CHIAVE}{SUFFISSO_MISURA}"


def e_fatto(registro_voci: Sequence[Dict[str, Any]], id_run: str, passo: Passo) -> bool:
    """Return whether the ledger records ``passo`` as done in the run ``id_run``."""
    return registro.ultima(registro_voci, passo.corso, passo.fase, chiave_del_passo(id_run, passo)) is not None


def registra_passo(root: Path, id_run: str, passo: Passo, coda: str = "",
                   file_aggiunti: Sequence[Path] = ()) -> None:
    """Record in the ledger that ``passo`` is done, and the hash of each file it wrote.

    The hash of a file is what the gate G2 compares with the next time a step rewrites it: a note whose
    hash is not the last one written here counts as edited by hand. A file that is missing, not a plain file
    of the repository or unreadable is left unrecorded, so the gate keeps treating it as edited by hand.

    A declared write whose path has ``*``, ``?`` or ``[`` is a pattern, and stands for every file of the
    repository it matches now; a file the step wrote that no plan could name (a new note) is given in
    ``file_aggiunti``. A file named twice is recorded once.

    Args:
        root: Repository root.
        id_run: The run the step belongs to.
        passo: The step that finished.
        coda: Last characters of what its command printed, kept with the entry.
        file_aggiunti: Files the step wrote besides the declared ones, relative to ``root`` or absolute.

    Raises:
        ValueError: If the ledger refuses an entry.
        OSError: If the ledger cannot be written.
    """
    identita = {registro.CAMPO_CORSO: passo.corso, registro.CAMPO_FASE: passo.fase}
    voce = {**identita, registro.CAMPO_CHIAVE: chiave_del_passo(id_run, passo)}
    registro.scrivi(root, {**voce, registro.CAMPO_CODA: coda} if coda else voce)
    for versione in _versioni_scritte(root, passo, file_aggiunti):
        registro.scrivi(root, {**identita, registro.CAMPO_CHIAVE: versione.chiave, registro.CAMPO_SHA: versione.sha})


def _passo_della_run(passi: Sequence[Passo], id_run: str, id_passo: str, rifiuto: type = ValueError) -> Passo:
    """Return the step of the plan with that id, or raise ``rifiuto`` (a ``ValueError``) saying it is not there."""
    passo = next((candidato for candidato in passi if candidato.id == id_passo), None)
    if passo is None:
        raise rifiuto(f"nessun passo «{id_passo}» nell'esecuzione {id_run}")
    return passo


def segna_passo(root: Path, cartella: Path, id_run: str, passi: Sequence[Passo], id_passo: str,
                file_aggiunti: Sequence[Path] = ()) -> Passo:
    """Mark the agent step ``id_passo`` of the run as done, once ``esegui`` has handed it over.

    Args:
        root: Repository root.
        cartella: Folder of the run.
        id_run: Id of the run.
        passi: The plan of the run.
        id_passo: The step to mark done, already validated.
        file_aggiunti: Files the skill wrote that the plan did not name, relative to ``root`` or absolute; each
            is recorded with its hash.

    Returns:
        The step, now recorded.

    Raises:
        SegnaturaRifiutata: If no step has that id, it has a command (``esegui`` records those itself), or
            it is not a skill step ``esegui`` handed over, so a step whose gate was never checked cannot be
            recorded; or it is already recorded; or a file of ``file_aggiunti`` is not a plain file of the
            repository, so nothing is recorded.
        ValueError, OSError: If the ledger or the progress file cannot be used.
    """
    passo = _passo_della_run(passi, id_run, id_passo, SegnaturaRifiutata)
    if passo.skill is None:
        raise SegnaturaRifiutata(f"«{id_passo}» non e' un passo da agente: lo registra esegui")
    if id_passo not in leggi_avanzamento(cartella).consegnati:
        raise SegnaturaRifiutata(f"«{id_passo}» non e' stato consegnato da esegui: lancia prima studio.py esegui")
    if e_fatto(registro.leggi(root), id_run, passo):
        raise SegnaturaRifiutata(f"«{id_passo}» e' gia' segnato come fatto")
    for file in file_aggiunti:
        if _versione_scritta(root, _assoluto(root, file)) is None:
            raise SegnaturaRifiutata(FILE_NON_REGISTRABILE.format(file=stampabile(percorso_come_testo(file))))
    registra_passo(root, id_run, passo, file_aggiunti=file_aggiunti)
    return passo


def registra_misura(root: Path, id_run: str, passi: Sequence[Passo], id_passo: str, token: int,
                    dollari: float) -> Passo:
    """Log in the ledger what the step ``id_passo`` of the run cost, for the estimates of later plans.

    Whether the step is done is not asked and not changed: a cost can be logged before or after ``segna``.
    Logging a step again replaces its figures for the estimates.

    Args:
        root: Repository root.
        id_run: Id of the run.
        passi: The plan of the run.
        id_passo: The step the figures belong to, already validated.
        token: Tokens the step used.
        dollari: What they cost.

    Returns:
        The step, whose course and stage the entry carries.

    Raises:
        ValueError: If no step has that id, the figures are not what the ledger accepts, or the ledger
            refuses the entry.
        OSError: If the ledger cannot be written.
    """
    passo = _passo_della_run(passi, id_run, id_passo)
    registro.scrivi(root, {registro.CAMPO_CORSO: passo.corso, registro.CAMPO_FASE: passo.fase,
                           registro.CAMPO_CHIAVE: chiave_della_misura(id_run, passo),
                           registro.CAMPO_TOKEN: token, registro.CAMPO_DOLLARI: dollari})
    return passo


def con_lock(cartella: Path, lavoro: Callable[[], int]) -> int:
    """Run ``lavoro`` holding the lock of the run and return its exit code.

    The lock is released unless the run stops waiting for someone (exit 4 or 10) or the work raises: a run
    that is waiting is still in progress, and one that crashed is not.

    Raises:
        LockOccupato: If another ``esegui`` holds the lock of the run.
    """
    prendi_lock(cartella)
    uscita = EXIT_ERRORE
    try:
        uscita = lavoro()
        return uscita
    finally:
        if uscita not in USCITE_CHE_LASCIANO_IL_LOCK:
            rilascia_lock(cartella)


class Esecutore:
    """Walks the steps of one run in order and stops where the user or the main session has to act."""

    def __init__(self, root: Path, repo: RepoConfig, id_run: str, passi: Sequence[Passo], *,
                 ripresa: str = RIPRESA_CON_ESEGUI) -> None:
        """Prepare the run ``id_run`` of the repository at ``root``.

        Args:
            root: Repository root.
            repo: The repository configuration.
            id_run: The run to walk.
            passi: The steps of the run.
            ripresa: The command line the user is told to type to take the run up after a gate; ``{id_run}`` is
                filled in. A run that another command started names that command here.

        Raises:
            RunNonValida: If the run id or its progress file is not valid.
        """
        self._root = root
        self._repo = repo
        self._id_run = id_run
        self._ripresa = ripresa
        self._cartella = percorso_run(root, id_run)
        self._passi: List[Passo] = list(passi)
        self._avanzamento = leggi_avanzamento(self._cartella)
        self._registro = registro.leggi(root)
        self._git: Optional[StatoGit] = None

    def cammina(self) -> int:
        """Go through the steps, skipping the ones the ledger records as done, until one needs someone.

        Git is read once, the first time a gate needs it. Open decisions are written to ``decisioni.md``
        with the safe default and the run goes on.

        Returns:
            0 when every step is done; 4 when a gate blocks and is not approved; 10 when a step needs the
            main session or the pilot of a stage waits for the user's go-ahead; 1 when a step failed.
        """
        for indice in range(len(self._passi)):
            uscita = self._passo(indice)
            if uscita is not None:
                return uscita
        print("Piano completato.")
        return EXIT_OK

    def _passo(self, indice: int) -> Optional[int]:
        """Run the step at ``indice``; return an exit code to stop with, or ``None`` to go on."""
        passo = self._passi[indice]
        if e_fatto(self._registro, self._id_run, passo):
            print(f"== {passo.id}: gia' fatto")
            return self._via_libera(passo)
        if passo.e_decisione:
            return self._decisione(passo)
        if passo.comando is not None:
            return self._con_comando(indice)
        return self._con_skill(indice)

    def _decisione(self, passo: Passo) -> None:
        """Write an open decision to ``decisioni.md`` once, with both options, and go on with the safe default."""
        if passo.id not in self._avanzamento.decisioni:
            accoda_decisione(self._cartella, passo)
            self._ricorda(CAMPO_DECISIONI, passo.id)
            print(f"DECISIONE {passo.id}: presa la scelta predefinita, le opzioni sono in decisioni.md")

    def _con_comando(self, indice: int) -> Optional[int]:
        """Run a step that is a command, after its gate G2; the export has its gate G3 after the build instead."""
        passo = self._passi[indice]
        motivo = motivo_comando_non_ammesso(passo.comando or ())
        if motivo is not None:
            return self._errore(f"passo {passo.id}: {motivo}: il comando non e' tra quelli del piano, non eseguito")
        if passo.e_export:
            return self._esporta(indice)
        uscita = self._cancello_g2(indice)
        if uscita is not None:
            return uscita
        coda, uscita = self._lancia(passo)
        return uscita if uscita is not None else self._concludi(passo, coda)

    def _esporta(self, indice: int) -> Optional[int]:
        """Build the export, then stop at the gate G3 if it would publish anything the repository does not allow.

        The build only writes the local export folder, so it runs first and the gate looks at what it
        produced; the build is not repeated when the run is taken up again after an approval.
        """
        passo = self._passi[indice]
        coda = ""
        if passo.id not in self._avanzamento.eseguiti:
            coda, uscita = self._lancia(passo)
            if uscita is not None:
                return uscita
            self._ricorda(CAMPO_ESEGUITI, passo.id)
        uscita = self._ferma_se_non_approvato(indice, cancello_g3(self._root, self._repo))
        return uscita if uscita is not None else self._concludi(passo, coda)

    def _concludi(self, passo: Passo, coda: str) -> Optional[int]:
        """Record the step as done and give the user the go-ahead stop if it was the pilot of its stage."""
        self._registra(passo, coda)
        return self._via_libera(passo)

    def _con_skill(self, indice: int) -> int:
        """Hand a skill step to the main session after its gate G2; a step handed over already is not checked again."""
        passo = self._passi[indice]
        if passo.id not in self._avanzamento.consegnati:
            uscita = self._cancello_g2(indice)
            if uscita is not None:
                return uscita
            self._ricorda(CAMPO_CONSEGNATI, passo.id)
        print(INTESTAZIONE_SKILL.format(id=passo.id, skill=passo.skill, descrizione=passo.descrizione))
        print(SUGGERIMENTO_DI_SEGNATURA.format(id=passo.id, id_run=self._id_run))
        return EXIT_AGENTE

    def _via_libera(self, passo: Passo) -> Optional[int]:
        """Stop once after the pilot of a stage, so the user looks at it; the next ``--riprendi`` is the go-ahead.

        The go-ahead is not a gate: it asks nothing to be approved, it only makes the main session stop and show
        the first result of a stage that has never run before.
        """
        if passo.id not in self._avanzamento.piloti or passo.id in self._avanzamento.via_libera:
            return None
        if passo.id in self._avanzamento.in_attesa:
            self._ricorda(CAMPO_VIA_LIBERA, passo.id)
            print(f"== {passo.id}: via libera ricevuto")
            return None
        self._ricorda(CAMPO_IN_ATTESA, passo.id)
        print(INTESTAZIONE_VIA_LIBERA.format(id=passo.id, fase=passo.fase, id_run=self._id_run))
        return EXIT_AGENTE

    def _cancello_g2(self, indice: int) -> Optional[int]:
        """Stop at the gate G2 of the step if a file it may write is not safe to overwrite and nobody approved."""
        passo = self._passi[indice]
        if not passo.scritture:
            return None
        if self._git is None:
            self._git = leggi_stato_git(self._root, con_ignorati=True)
        return self._ferma_se_non_approvato(indice, cancello_g2(self._root, passo, self._registro, self._git))

    def _ferma_se_non_approvato(self, indice: int, cancello: Optional[Cancello]) -> Optional[int]:
        """Return 4 and print the gate when it blocks without an approval of exactly what blocks now."""
        if cancello is None:
            return None
        passo = self._passi[indice]
        stato = stato_approvazione(self._cartella, passo.codice, cancello)
        if stato is StatoApprovazione.APPROVATO:
            return None
        if stato is StatoApprovazione.DA_RIEMETTERE:
            passo = self._riemetti_il_codice(indice)
        if stato is not StatoApprovazione.GIA_MOSTRATO:
            scrivi_cancello(self._cartella, passo.codice, cancello)
        self._stampa_cancello(passo, cancello)
        return EXIT_CANCELLO

    def _riemetti_il_codice(self, indice: int) -> Passo:
        """Give the step a new code and save the plan with it, so an approval of the old code covers nothing."""
        usati = {passo.codice for passo in self._passi}
        passo = replace(self._passi[indice], codice=nuovo_codice(self._cartella, usati))
        self._passi[indice] = passo
        salva(self._passi, self._cartella)
        return passo

    def _stampa_cancello(self, passo: Passo, cancello: Cancello) -> None:
        """Print the gate: the line that names the code, the files that block and how to approve."""
        print(INTESTAZIONE_CANCELLO.format(codice=passo.codice, tipo=cancello.tipo, motivo=stampabile(cancello.motivo)))
        for percorso in cancello.percorsi:
            print(RIGA_DI_PERCORSO.format(percorso=stampabile(percorso)))
        ripresa = self._ripresa.format(id_run=self._id_run)
        print(SUGGERIMENTO_DI_APPROVAZIONE.format(codice=passo.codice, ripresa=ripresa))

    def _lancia(self, passo: Passo) -> Tuple[str, Optional[int]]:
        """Run the command of ``passo``; return the tail of its output, or an exit code if it failed."""
        script = self._root / (script_del_comando(passo.comando or ()) or "")
        if lettura.problema_del_file(self._root, script) is not None:
            return "", self._errore(f"passo {passo.id}: lo script {script.name} non e' un file del repository")
        print(f"==> {passo.id}: {passo.descrizione}", flush=True)
        ambiente = piattaforma.ambiente_figlio(aggiunte={ROOT_VARIABLE: str(self._root)})
        try:
            risultato = subprocess.run(
                argv_del_comando(self._root, passo.comando or ()), cwd=self._root, stdin=subprocess.DEVNULL,
                env=ambiente, capture_output=True, text=True,
                encoding=CODIFICA, errors=ERRORI_DECODIFICA, timeout=TIMEOUT_COMANDO_SECONDI, check=False)
        except subprocess.TimeoutExpired:
            return "", self._errore(f"passo {passo.id}: il comando ha superato le {ORE_MASSIME_DI_UN_COMANDO} ore")
        except OSError as errore:
            return "", self._errore(f"passo {passo.id}: il comando non parte ({lettura.motivo(errore)})")
        coda = f"{risultato.stdout}{risultato.stderr}".strip()[-CARATTERI_DELLA_CODA:]
        if risultato.returncode != 0:
            return "", self._errore(f"passo {passo.id}: il comando e' terminato con codice {risultato.returncode}\n{coda}")
        return coda, None

    def _registra(self, passo: Passo, coda: str) -> None:
        """Record the step as done in the ledger and read the ledger again."""
        registra_passo(self._root, self._id_run, passo, coda)
        self._registro = registro.leggi(self._root)

    def _ricorda(self, campo: str, id_passo: str) -> None:
        """Note in the progress file of the run that the step reached ``campo``."""
        self._avanzamento = self._avanzamento.con(campo, id_passo)
        salva_avanzamento(self._cartella, self._avanzamento)

    @staticmethod
    def _errore(messaggio: str) -> int:
        """Print an error on standard error and return the exit code of a failure."""
        print(messaggio, file=sys.stderr)
        return EXIT_ERRORE


def _assoluto(root: Path, percorso: Path) -> Path:
    """Return ``percorso`` as an absolute path, a relative one being read from ``root``."""
    return percorso if percorso.is_absolute() else root / percorso


def _versioni_scritte(root: Path, passo: Passo, file_aggiunti: Sequence[Path]) -> List[_VersioneScritta]:
    """Return the version of each file the step wrote, the declared ones first, each file once."""
    candidati = [percorso for scrittura in passo.scritture for percorso in _espandi(root, scrittura.percorso)]
    candidati.extend(_assoluto(root, file) for file in file_aggiunti)
    versioni = (_versione_scritta(root, percorso) for percorso in candidati)
    return list({versione.chiave: versione for versione in versioni if versione is not None}.values())


def _espandi(root: Path, percorso: Path) -> List[Path]:
    """Return the files ``percorso`` names: itself, or those it matches in the repository when it is a pattern.

    A pattern is looked up from ``root`` only, so an absolute one matches nothing. What it finds is not
    trusted: ``_versione_scritta`` still decides whether each match can be recorded.
    """
    if CARATTERI_DI_MODELLO.isdisjoint(str(percorso)):
        return [_assoluto(root, percorso)]
    if percorso.is_absolute():
        return []
    try:
        return sorted(root.glob(percorso.as_posix()))
    except (ValueError, NotImplementedError, OSError):
        return []


def _versione_scritta(root: Path, percorso: Path) -> Optional[_VersioneScritta]:
    """Return the ledger key and the hash of the file ``percorso``, or ``None`` if it cannot be recorded."""
    if not lettura.dentro(root, percorso) or lettura.problema_del_file(root, percorso) is not None:
        return None
    try:
        return _VersioneScritta(percorso_nel_repository(root, percorso), sha256_del_file(percorso))
    except (OSError, ValueError):
        return None
