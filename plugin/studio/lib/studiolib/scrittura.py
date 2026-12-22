"""Writing the small state files of the pipeline so that a reader never sees half a file or half a line.

Every write sends the exact UTF-8 bytes of the text through a binary descriptor, so a file holds the same bytes on
every system: Windows would turn each ``\\n`` of a text-mode write into ``\\r\\n``.
"""

from __future__ import annotations

import errno
import os
import stat
import tempfile
import time
from pathlib import Path
from typing import Callable, Iterator, TypeVar

from . import piattaforma

T = TypeVar("T")

CODIFICA = "utf-8"
PREFISSO_TEMPORANEO = ".scrittura-"
# Text mode on Windows turns each "\n" into "\r\n", also through os.write, so the descriptor must be binary.
MODO_BINARIO = getattr(os, "O_BINARY", 0)
# Windows has no O_NOFOLLOW; apri_senza_seguire checks the path itself there.
NON_SEGUIRE = getattr(os, "O_NOFOLLOW", 0)
# The permissions os.open itself uses when it is given none.
PERMESSI_PREDEFINITI = 0o777
# A file that stays open (a PDF in a viewer) cannot be won by waiting, so the waits are bounded, 1.62 seconds in
# all, and the user is then told to close it.
TENTATIVI_SE_OCCUPATO = 8
PRIMA_ATTESA_SECONDI = 0.02
ATTESA_MASSIMA_SECONDI = 0.5
# Only name surrogates count, so OneDrive placeholder files, which are reparse points too, are not refused.
ETICHETTA_GIUNZIONE = getattr(stat, "IO_REPARSE_TAG_MOUNT_POINT", None)
MESSAGGIO_COLLEGAMENTO = "e' un collegamento o e' stato sostituito mentre lo aprivo: non lo seguo"
MESSAGGIO_OCCUPATO = "{nome}: e' in uso da un altro programma; chiudilo e riprova"
MESSAGGIO_SCRITTURA_INCOMPLETA = "{percorso}: scrittura incompleta"


class FileOccupato(PermissionError):
    """A file stayed in use by another program, so it could not be replaced or copied over."""


def e_un_collegamento(stato: os.stat_result) -> bool:
    """Return whether ``stato``, from ``os.lstat``, describes a symbolic link or a Windows junction.

    A junction is a folder on Windows that points to another place, and ``lstat`` reports it as a folder, not as
    a link: it is told apart by its reparse tag.
    """
    if stat.S_ISLNK(stato.st_mode):
        return True
    return ETICHETTA_GIUNZIONE is not None and getattr(stato, "st_reparse_tag", None) == ETICHETTA_GIUNZIONE


def apri_senza_seguire(percorso: Path, modo: int, permessi: int = PERMESSI_PREDEFINITI) -> int:
    """Open ``percorso`` as ``os.open`` does, in binary mode and never through a link at the last component.

    On Windows, where ``O_NOFOLLOW`` does not exist, the path is looked at before the open and again after it. A
    link swapped in between is caught after the open, so nothing is written through it; but an open that creates
    may already have made an empty file where the link points, and two quick swaps that end on a hard link to the
    same file are not seen, as with ``O_NOFOLLOW``.

    Args:
        percorso: The file to open.
        modo: The ``os.O_*`` flags, as for ``os.open``.
        permessi: Permissions of a file that is created, before the umask; on Windows only the read-only bit.

    Returns:
        The open descriptor, which the caller closes.

    Raises:
        FileExistsError: With ``O_EXCL``, if anything is at ``percorso``, a link or a folder included.
        OSError: With ``ELOOP`` if ``percorso`` is a link (symbolic link or junction), or the error of the system.
    """
    if NON_SEGUIRE:
        return os.open(percorso, modo | NON_SEGUIRE | MODO_BINARIO, permessi)
    return _apri_controllando(percorso, modo | MODO_BINARIO, permessi)


def accoda(percorso: Path, testo: str, permessi: int) -> None:
    """Append ``testo`` to ``percorso`` with one ``write``, creating the file with ``permessi``; a link is never followed.

    Two processes appending whole lines never interleave them, because the text goes out in one call. On Windows
    the C runtime emulates ``O_APPEND`` by moving to the end before each write, so two processes appending at the
    same instant can overwrite one line; ``registro`` reports such a line as unreadable.

    Raises:
        OSError: If the file cannot be written or is a link, or the write is cut short.
    """
    # O_APPEND makes the kernel place the text at the end whatever another process wrote meanwhile.
    descrittore = apri_senza_seguire(percorso, os.O_WRONLY | os.O_APPEND | os.O_CREAT, permessi)
    try:
        _scrivi_tutto(descrittore, percorso, testo)
    finally:
        os.close(descrittore)


def scrivi_nuovo(percorso: Path, testo: str, permessi: int) -> None:
    """Write ``testo`` to ``percorso`` only if nothing is there, so an existing file is never overwritten.

    The check and the creation are one step (``O_EXCL``), so two writers that decide on the same name at the same
    moment do not both succeed. A link at ``percorso``, even a dangling one, counts as something that is there.

    Args:
        percorso: The file to create; its folder must exist.
        testo: What to write, as UTF-8.
        permessi: Permissions of the new file, before the umask.

    Raises:
        FileExistsError: If anything exists at ``percorso``; it is left as it was.
        OSError: If the file cannot be written; a part of it is not left behind.
    """
    descrittore = apri_senza_seguire(percorso, os.O_WRONLY | os.O_CREAT | os.O_EXCL, permessi)
    try:
        _scrivi_tutto(descrittore, percorso, testo)
    except BaseException:
        # Windows refuses to delete a file that is still open, so the descriptor goes first.
        os.close(descrittore)
        percorso.unlink(missing_ok=True)
        raise
    os.close(descrittore)


def scrivi_atomico(percorso: Path, testo: str) -> None:
    """Write ``testo`` to ``percorso`` so that the file holds either its old content or the new one, never a part.

    The text goes to a temporary file in the same folder, which is flushed to disk and then renamed over the
    target: the rename is atomic on one volume, and a reader that opens the file while a run saves it sees a whole
    plan, also after a crash. A link at ``percorso`` is replaced, never followed. On Windows a target that another
    program holds open is retried for a short while (see ``sostituisci``).

    Raises:
        FileOccupato: On Windows, if the target stays open in another program.
        OSError: If the folder cannot be written; no temporary file is left behind.
    """
    descrittore, temporaneo = tempfile.mkstemp(dir=percorso.parent, prefix=PREFISSO_TEMPORANEO)
    try:
        with os.fdopen(descrittore, "wb") as file:
            file.write(testo.encode(CODIFICA))
            file.flush()
            os.fsync(file.fileno())
        sostituisci(Path(temporaneo), percorso)
    except BaseException:
        Path(temporaneo).unlink(missing_ok=True)
        raise


def sostituisci(sorgente: Path, destinazione: Path) -> None:
    """Rename ``sorgente`` over ``destinazione``, atomically on one volume, retrying on Windows while it is in use.

    Raises:
        FileOccupato: On Windows, if ``destinazione`` stays open in another program.
        OSError: If the rename fails for any other reason.
    """
    ripeti_se_occupato(lambda: os.replace(sorgente, destinazione), destinazione)


def ripeti_se_occupato(azione: Callable[[], T], percorso: Path) -> T:
    """Run ``azione``, and on Windows run it again a few times if the file ``percorso`` is in use by another program.

    Windows reports a file held open by a viewer, an indexer or a virus scanner as "access denied", which usually
    passes within a moment. Elsewhere the action runs once and its errors are raised as they are. A target that is
    really read-only waits the whole time before the error, about a second and a half.

    Args:
        azione: What to do, which may be run more than once: a rename, a copy, a delete.
        percorso: The file that is in use, for the message; only its name is shown.

    Returns:
        What ``azione`` returns.

    Raises:
        FileOccupato: If the file stayed in use through every attempt.
        OSError: Whatever else ``azione`` raises.
    """
    attese = _attese()
    while True:
        try:
            return azione()
        except OSError as errore:
            if not _e_un_file_occupato(errore):
                raise
            attesa = next(attese, None)
            if attesa is None:
                raise FileOccupato(MESSAGGIO_OCCUPATO.format(nome=percorso.name)) from errore
        time.sleep(attesa)


def _attese() -> Iterator[float]:
    """Yield the waits between attempts: doubling from ``PRIMA_ATTESA_SECONDI`` up to ``ATTESA_MASSIMA_SECONDI``."""
    attesa = PRIMA_ATTESA_SECONDI
    for _ in range(TENTATIVI_SE_OCCUPATO - 1):
        yield attesa
        attesa = min(attesa * 2, ATTESA_MASSIMA_SECONDI)


def _e_un_file_occupato(errore: OSError) -> bool:
    """Return whether ``errore`` is Windows saying a file is in use; it maps its errors 5, 32 and 33 to ``EACCES``."""
    return piattaforma.SU_WINDOWS and errore.errno == errno.EACCES


def _scrivi_tutto(descrittore: int, percorso: Path, testo: str) -> None:
    """Write ``testo`` as UTF-8 to ``descrittore`` in one call, or raise ``OSError`` if the call wrote less."""
    testo_in_byte = testo.encode(CODIFICA)
    if os.write(descrittore, testo_in_byte) != len(testo_in_byte):
        raise OSError(MESSAGGIO_SCRITTURA_INCOMPLETA.format(percorso=percorso))


def _apri_controllando(percorso: Path, modo: int, permessi: int) -> int:
    """Open ``percorso`` after checking that it is not a link, and check it again once it is open."""
    _rifiuta_quello_che_c_e_gia(percorso, modo)
    try:
        descrittore = os.open(percorso, modo, permessi)
    except PermissionError:
        # With O_EXCL a folder is refused as "access denied", which would read as a problem with permissions.
        if modo & os.O_EXCL and os.path.lexists(percorso):
            raise _errore_gia_presente(percorso) from None
        raise
    try:
        _verifica_stesso_file(descrittore, percorso)
    except BaseException:
        os.close(descrittore)
        raise
    return descrittore


def _rifiuta_quello_che_c_e_gia(percorso: Path, modo: int) -> None:
    """Raise if ``percorso`` is a link, or, when the file must be new (``O_EXCL``), if it is anything at all."""
    try:
        prima = os.lstat(percorso)
    except OSError:
        return
    if modo & os.O_EXCL:
        raise _errore_gia_presente(percorso)
    if e_un_collegamento(prima):
        raise _errore_collegamento(percorso)


def _verifica_stesso_file(descrittore: int, percorso: Path) -> None:
    """Raise ``OSError`` if the open ``descrittore`` is not the file that ``percorso`` names now, or that is a link.

    Raises:
        OSError: With ``ELOOP`` if ``percorso`` is a link or was swapped for another file since it was opened.
    """
    adesso = os.lstat(percorso)
    aperto = os.fstat(descrittore)
    if e_un_collegamento(adesso) or (adesso.st_dev, adesso.st_ino) != (aperto.st_dev, aperto.st_ino):
        raise _errore_collegamento(percorso)


def _errore_collegamento(percorso: Path) -> OSError:
    """Return the error for a path that is, or has become, a link."""
    return OSError(errno.ELOOP, MESSAGGIO_COLLEGAMENTO, str(percorso))


def _errore_gia_presente(percorso: Path) -> FileExistsError:
    """Return the error for a path where a new file was wanted and something already is."""
    return FileExistsError(errno.EEXIST, os.strerror(errno.EEXIST), str(percorso))
