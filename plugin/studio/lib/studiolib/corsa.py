"""The folder of one run, ``.tmp-studio/run/<id>/``: its id, its lock, how far it got and the decisions queued for the user (design §5.3, §5.4).

The folder is on this machine only (not synced, not in git). Everything read from it is untrusted input: the
model can edit these files, so a run id is matched against its alphabet before it becomes a path, a lock
that names a dead process is replaced, and a progress file of the wrong shape is an error, not a crash.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, fields, replace
from datetime import datetime
from pathlib import Path
from typing import Optional, Tuple

from . import lettura
from .esiti import ERRORE
from .identificatori import e_id_passo, e_id_run, id_run_di
from .piano import FILE_PIANO, Passo
from .piattaforma import PRIMO_PID_VALIDO, processo_vivo
from .scrittura import accoda, apri_senza_seguire, scrivi_atomico

CARTELLA_RUN = Path(".tmp-studio") / "run"
FILE_LOCK = "lock"
FILE_AVANZAMENTO = "avanzamento.json"
FILE_DECISIONI = "decisioni.md"
# On Windows only the read-only bit of a mode exists: there the profile folder's access list keeps the lock private.
PERMESSI_LOCK = 0o600
PERMESSI_DECISIONI = 0o644
BYTE_MASSIMI_DEL_LOCK = 32
TENTATIVI_DI_LOCK = 2
INDENTAZIONE_JSON = 2
CODIFICA = "ascii"
ERRORI_DECODIFICA = "replace"
FORMATO_MOMENTO = "%Y-%m-%d %H:%M:%S"
RIGA_ABBANDONO = "- {momento} {id_run}: abbandonata, {motivo}\n"
MOTIVO_PROCESSO_NON_ESEGUE = "nessun processo vivo la esegue (il lock era del processo {pid})"
MOTIVO_LOCK_SENZA_PROCESSO = "il lock non nomina nessun processo"
CAMPO_PILOTI = "piloti"
CAMPO_CONSEGNATI = "consegnati"
CAMPO_ESEGUITI = "eseguiti"
CAMPO_IN_ATTESA = "in_attesa"
CAMPO_VIA_LIBERA = "via_libera"
CAMPO_DECISIONI = "decisioni"


class RunNonValida(ValueError):
    """The run id is not valid, the run does not exist or its state files cannot be used."""


class LockOccupato(RuntimeError):
    """Another ``esegui`` holds the lock of the run, or the lock cannot be replaced."""


@dataclass(frozen=True)
class Avanzamento:
    """How far a run got, by step id.

    Attributes:
        piloti: Steps after which ``esegui`` stops once for the user's go-ahead; fixed when the run is created.
        consegnati: Skill steps handed to the main session; only these may be marked done with ``segna``.
        eseguiti: Steps whose command ran but whose gate G3 is still waiting for the user.
        in_attesa: Pilot steps done, whose go-ahead has been asked for.
        via_libera: Pilot steps whose go-ahead was given, by running ``esegui --riprendi`` again.
        decisioni: Open decisions already written to ``decisioni.md``.
    """

    piloti: Tuple[str, ...] = ()
    consegnati: Tuple[str, ...] = ()
    eseguiti: Tuple[str, ...] = ()
    in_attesa: Tuple[str, ...] = ()
    via_libera: Tuple[str, ...] = ()
    decisioni: Tuple[str, ...] = ()

    def con(self, campo: str, id_passo: str) -> Avanzamento:
        """Return a copy with ``id_passo`` added to the list ``campo``; a step already there is not added twice."""
        presenti = getattr(self, campo)
        return self if id_passo in presenti else replace(self, **{campo: (*presenti, id_passo)})


CAMPI_AVANZAMENTO = tuple(campo.name for campo in fields(Avanzamento))


def percorso_run(root: Path, id_run: str) -> Path:
    """Return the folder of the run ``id_run`` under ``root``, after checking the id and that the folder stays inside.

    Raises:
        RunNonValida: If ``id_run`` is not a run id (``AAAAMMGG-OOMMSS``), so no ``..``, separator or other
            text ever reaches a path, or the folder leaves the repository through a link.
    """
    if not e_id_run(id_run):
        raise RunNonValida(f"id di esecuzione non valido: {id_run!r} (atteso AAAAMMGG-OOMMSS)")
    cartella = root / CARTELLA_RUN / id_run
    if not lettura.dentro(root, cartella):
        raise RunNonValida(f"{cartella}: la cartella dell'esecuzione esce dal repository")
    return cartella


def cartella_run_esistente(root: Path, id_run: str) -> Path:
    """Return the folder of the run ``id_run``, which must exist.

    Raises:
        RunNonValida: As ``percorso_run``, or if the run does not exist.
    """
    cartella = percorso_run(root, id_run)
    if not cartella.is_dir():
        raise RunNonValida(f"esecuzione {id_run} non trovata in {root / CARTELLA_RUN}")
    return cartella


def crea_run(root: Path, momento: datetime) -> Tuple[str, Path]:
    """Create the folder of a new run that starts at ``momento`` and return its id and path.

    Raises:
        RunNonValida: If a run with that id exists (two runs in the same second) or the folder leaves the repository.
        OSError: If the folder cannot be created.
    """
    id_run = id_run_di(momento)
    cartella = percorso_run(root, id_run)
    cartella.parent.mkdir(parents=True, exist_ok=True)
    try:
        cartella.mkdir()
    except FileExistsError:
        raise RunNonValida(f"esiste gia' un'esecuzione {id_run}: riprovare tra un secondo") from None
    return id_run, cartella


def ultima_run(root: Path) -> Optional[str]:
    """Return the id of the newest run that has a plan, ``None`` if there is none or the folder cannot be listed."""
    try:
        candidate = [voce.name for voce in (root / CARTELLA_RUN).iterdir()
                     if e_id_run(voce.name) and (voce / FILE_PIANO).is_file()]
    except OSError:
        return None
    return max(candidate, default=None)


def prendi_lock(cartella: Path) -> None:
    """Create the lock of the run holding this process's id, replacing one left by a process that is gone.

    Raises:
        LockOccupato: If the process named in the lock is alive, or a stale lock cannot be removed.
    """
    percorso = cartella / FILE_LOCK
    for _ in range(TENTATIVI_DI_LOCK):
        try:
            _crea_lock(percorso)
            return
        except FileExistsError:
            pid = _pid_del_lock(percorso)
            if pid is not None and _e_di_un_altro_processo_vivo(pid, percorso):
                raise LockOccupato(f"esecuzione gia' in corso (processo {pid}): {percorso}") from None
            _togli_lock(percorso)
    raise LockOccupato(f"{percorso}: lock non sostituibile")


def rilascia_lock(cartella: Path) -> None:
    """Remove the lock of the run if it is this process's own; a lock another process took is left alone."""
    percorso = cartella / FILE_LOCK
    if _pid_del_lock(percorso) == os.getpid():
        percorso.unlink(missing_ok=True)


def togli_lock_abbandonati(root: Path, tranne: Path) -> None:
    """Remove the locks that dead processes left in the other runs, so an abandoned run stops counting as in progress.

    A run left waiting at a gate keeps its lock, with a process that is gone; it is taken up again with
    ``esegui --riprendi``, which creates the lock anew. A lock of a live process is never touched.
    """
    try:
        cartelle = [voce for voce in (root / CARTELLA_RUN).iterdir() if e_id_run(voce.name) and voce != tranne]
    except OSError:
        return
    for cartella in cartelle:
        lock = cartella / FILE_LOCK
        pid = _pid_del_lock(lock)
        if pid is not None and not _e_di_un_altro_processo_vivo(pid, lock):
            lock.unlink(missing_ok=True)


def ultima_run_con_lock(root: Path) -> Optional[str]:
    """Return the id of the newest run that holds a lock, ``None`` if none does or the folder cannot be listed."""
    try:
        con_lock = [voce.name for voce in (root / CARTELLA_RUN).iterdir()
                    if e_id_run(voce.name) and os.path.lexists(voce / FILE_LOCK)]
    except OSError:
        return None
    return max(con_lock, default=None)


def abbandona_run(cartella: Path, momento: datetime) -> Optional[str]:
    """Close a run nobody will take up: remove its lock and note it in the ``decisioni.md`` of the run.

    A run that stopped at a gate or at a hand-off keeps its lock, with a process that has ended, exactly as a
    run that crashed does, so the lock cannot say which of the two it is. The user decides; what this refuses
    is cutting off a process that is still running. The plan and the progress stay: ``esegui --riprendi``
    takes the run up again.

    Args:
        cartella: Folder of an existing run; its name is the id of the run.
        momento: When the run is abandoned, for the line in ``decisioni.md``.

    Returns:
        The reason written in ``decisioni.md``, or ``None`` when the run holds no lock.

    Raises:
        LockOccupato: If the process the lock names is alive, or the lock cannot be removed.
        OSError: If ``decisioni.md`` cannot be written; the lock is then already removed.
    """
    percorso = cartella / FILE_LOCK
    if not os.path.lexists(percorso):
        return None
    pid = _pid_del_lock(percorso)
    if pid is not None and _e_di_un_altro_processo_vivo(pid, percorso):
        raise LockOccupato(f"esecuzione {cartella.name} in corso (processo {pid}): non si abbandona; "
                           f"aspetta che finisca o chiudi quel processo")
    _togli_lock(percorso)
    motivo = MOTIVO_LOCK_SENZA_PROCESSO if pid is None else MOTIVO_PROCESSO_NON_ESEGUE.format(pid=pid)
    accoda(cartella / FILE_DECISIONI,
           RIGA_ABBANDONO.format(momento=momento.strftime(FORMATO_MOMENTO), id_run=cartella.name, motivo=motivo),
           PERMESSI_DECISIONI)
    return motivo


def leggi_avanzamento(cartella: Path) -> Avanzamento:
    """Read ``avanzamento.json`` of the run; a run that has none yet has no progress.

    Raises:
        RunNonValida: If the file is not a JSON object whose keys are the known lists of valid step ids.
    """
    file = cartella / FILE_AVANZAMENTO
    if not os.path.lexists(file):
        return Avanzamento()
    righe, problema = lettura.leggi_righe_del_repo(cartella, file, ERRORE)
    if problema is not None:
        raise RunNonValida(f"{file}: {problema.message}")
    try:
        contenuto = json.loads(lettura.A_CAPO.join(righe))
    except (ValueError, RecursionError):
        raise RunNonValida(f"{file}: non e' JSON valido") from None
    return _avanzamento_da_json(contenuto, file)


def salva_avanzamento(cartella: Path, avanzamento: Avanzamento) -> None:
    """Write ``avanzamento.json`` of the run, whole or not at all.

    Raises:
        OSError: If the folder cannot be written.
    """
    contenuto = {campo: list(getattr(avanzamento, campo)) for campo in CAMPI_AVANZAMENTO}
    scrivi_atomico(cartella / FILE_AVANZAMENTO, json.dumps(contenuto, indent=INDENTAZIONE_JSON))


def accoda_decisione(cartella: Path, passo: Passo) -> None:
    """Append an open decision to ``decisioni.md`` of the run: the question and both options, for the user to read later.

    Raises:
        OSError: If the file cannot be written.
    """
    accoda(cartella / FILE_DECISIONI, f"## {passo.id}\n\n{passo.descrizione}\n\n", PERMESSI_DECISIONI)


def _avanzamento_da_json(contenuto: object, file: Path) -> Avanzamento:
    """Build the progress from parsed JSON, or raise ``RunNonValida`` naming ``file``."""
    if not isinstance(contenuto, dict) or not set(contenuto) <= set(CAMPI_AVANZAMENTO):
        raise RunNonValida(f"{file}: ci si aspetta un oggetto con le chiavi {', '.join(CAMPI_AVANZAMENTO)}")
    liste = {}
    for campo, valore in contenuto.items():
        if not isinstance(valore, list) or not all(e_id_passo(elemento) for elemento in valore):
            raise RunNonValida(f"{file}: «{campo}» deve essere un elenco di id di passi")
        liste[campo] = tuple(valore)
    return Avanzamento(**liste)


def _crea_lock(percorso: Path) -> None:
    """Create the lock file holding this process's id; it fails if the file, or a link in its place, exists."""
    descrittore = apri_senza_seguire(percorso, os.O_WRONLY | os.O_CREAT | os.O_EXCL, PERMESSI_LOCK)
    try:
        os.write(descrittore, f"{os.getpid()}\n".encode(CODIFICA))
    finally:
        os.close(descrittore)


def _pid_del_lock(percorso: Path) -> Optional[int]:
    """Return the process id a lock names, ``None`` if there is no lock or it holds anything else."""
    try:
        descrittore = apri_senza_seguire(percorso, os.O_RDONLY)
    except OSError:
        return None
    try:
        testo = os.read(descrittore, BYTE_MASSIMI_DEL_LOCK).decode(CODIFICA, errors=ERRORI_DECODIFICA)
    except OSError:
        return None
    finally:
        os.close(descrittore)
    try:
        pid = int(testo.strip())
    except ValueError:
        return None
    # Signalling process 0 or a negative id would reach a whole process group, never one process.
    return pid if pid >= PRIMO_PID_VALIDO else None


def _e_di_un_altro_processo_vivo(pid: int, lock: Path) -> bool:
    """Return whether the process ``pid``, named by the lock file ``lock``, exists and is not this one.

    A lock with this process's own id was left by an earlier ``esegui`` of this same process (a run waiting at
    a gate keeps its lock), and one process never runs two steps at once, so it is not a rival. A process that
    started after the lock was written cannot be its holder: the id was reused, which on Windows happens within
    minutes, and a run waiting at a gate keeps its lock with a dead id by design.
    """
    if pid == os.getpid():
        return False
    return processo_vivo(pid, nato_entro=_scritto_il(lock))


def _scritto_il(lock: Path) -> Optional[float]:
    """Return when the lock file was written, in seconds since the epoch, ``None`` if it cannot be read.

    The holder writes the lock once, after it started, so no process that started later can be the holder.
    """
    try:
        return os.lstat(lock).st_mtime
    except OSError:
        return None


def _togli_lock(percorso: Path) -> None:
    """Remove a stale lock, or raise ``LockOccupato`` if the system will not."""
    try:
        percorso.unlink(missing_ok=True)
    except OSError as errore:
        raise LockOccupato(f"{percorso}: lock vecchio non rimovibile ({lettura.motivo(errore)})") from None
