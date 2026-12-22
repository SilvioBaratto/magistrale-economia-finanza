"""Reading files of the repository as untrusted input, for the checks that scan many of them."""

from __future__ import annotations

import fnmatch
import os
import stat
import unicodedata
from pathlib import Path, PurePath
from typing import Iterator, List, Optional, Sequence, Tuple

from .corsi import SYNC_CONFLICT, Corso
from .esiti import AVVISO, ERRORE, Esito
from .testo import A_CAPO, CARATTERE_NUL, FORMA_UNICODE, leggi_testo, percorso_come_testo

VAULT_DIR = "obsidian"
CARTELLA_LATEX = Path("latex")
ESAMI_DIR = CARTELLA_LATEX / "esami"
FILE_GITIGNORE = ".gitignore"
# The largest note in the repository is a few hundred kilobytes; a file this much bigger is not a
# note, and reading it whole into memory would stall a check that runs on every course.
DIMENSIONE_MASSIMA_BYTE = 4 * 1024 * 1024
SUFFISSO_MARKDOWN = ".md"
# Compiled caches and version-control data: no check reads them, and walking into them only costs time.
CARTELLE_SALTATE = frozenset({"__pycache__", ".git"})
SORGENTI_GLOB = "src*"
# Lecture notes are the raw material of the handout and hold the speaker's own working, so the checks
# on finished text leave their folders out.
PREFISSO_CARTELLE_APPUNTI = "appunti"
MOTIVO_CARTELLA_SUPERATA = "cartella superata («ignora» nella configurazione): non controllata"


def leggi_righe(root: Path, file: Path, livello: str = ERRORE) -> Tuple[List[str], Optional[Esito]]:
    """Return the lines of ``file``, or the finding that says it could not be read.

    Lines end at ``\\n`` only, as in the editors the files come from: ``str.splitlines`` would
    also split at characters such as U+2028 and report a line number the editor does not show.
    CRLF and a lone CR count as one line break each, and a leading byte-order mark is not part of
    the first line.

    Args:
        root: Repository root, so the finding can name the file relative to it.
        file: File to read.
        livello: Level of the finding returned when the file cannot be read.

    Returns:
        The lines and ``None``; or an empty list and a finding for a file that is missing,
        unreadable or not UTF-8. The caller carries on with the other files.
    """
    try:
        testo = leggi_testo(file)
    except UnicodeDecodeError:
        return [], Esito(livello, relativo(root, file), "il file non e' UTF-8: non letto")
    except OSError as errore:
        return [], Esito(livello, relativo(root, file), f"file illeggibile ({motivo(errore)}): non letto")
    return testo.split(A_CAPO), None


def leggi_righe_del_repo(root: Path, file: Path, livello: str = AVVISO) -> Tuple[List[str], Optional[Esito]]:
    """Return the lines of ``file`` if it is a plain file inside the repository, else the finding.

    A link that leaves ``root``, a file over ``DIMENSIONE_MASSIMA_BYTE`` and anything that is not a
    regular file (a named pipe would block the reader for good) are not opened.

    Args:
        root: Repository root; a file that resolves outside it is not read.
        file: File to read.
        livello: Level of the finding returned when the file cannot be read.

    Returns:
        As ``leggi_righe``: the lines and ``None``, or an empty list and a finding that names the file.
    """
    problema, informazioni = _esamina_file(root, file, livello)
    if problema is not None or informazioni is None:
        return [], problema
    if informazioni.st_size > DIMENSIONE_MASSIMA_BYTE:
        return [], Esito(livello, relativo(root, file), f"file troppo grande ({informazioni.st_size} byte): non letto")
    return leggi_righe(root, file, livello)


def problema_del_file(root: Path, file: Path, livello: str = AVVISO) -> Optional[Esito]:
    """Return the finding that says ``file`` is not a plain file inside the repository, or ``None`` if it is.

    Meant for a caller that hands the file to another program (``pdfinfo``, a byte comparison) rather
    than reading it here: a link that leaves ``root`` and a named pipe, which would block the reader
    for good, are refused before anything opens them. There is no size limit: PDFs are legitimately large.

    Args:
        root: Repository root; a file that resolves outside it is refused.
        file: File to check.
        livello: Level of the finding returned.
    """
    return _esamina_file(root, file, livello)[0]


def _esamina_file(root: Path, file: Path, livello: str) -> Tuple[Optional[Esito], Optional[os.stat_result]]:
    """Return the finding that keeps ``file`` from being opened, or its ``stat`` when it may be."""
    nome = relativo(root, file)
    if not dentro(root, file):
        return Esito(livello, nome, "collegamento che esce dal repository: non letto"), None
    try:
        informazioni = file.stat()
    except OSError as errore:
        return Esito(livello, nome, f"file illeggibile ({motivo(errore)}): non letto"), None
    if not stat.S_ISREG(informazioni.st_mode):
        return Esito(livello, nome, "non e' un file regolare: non letto"), None
    return None, informazioni


def come_avvisi(problemi: Sequence[Esito]) -> List[Esito]:
    """Return ``problemi`` demoted to warnings: a scan that goes on without the file or folder is not an error."""
    return [Esito(AVVISO, problema.where, problema.message) for problema in problemi]


def cartella_vault(root: Path, corso: Corso) -> Tuple[Optional[Path], List[Esito]]:
    """Return the vault folder of ``corso``, or the finding that says why it cannot be read.

    Args:
        root: Repository root.
        corso: Course whose ``obsidian`` folder is wanted; one with no vault has nothing to read and
            gives no finding.

    Returns:
        The folder and no finding; or ``None`` and an error when the configured name leaves
        ``obsidian/`` or the folder is not there.
    """
    if not corso.obsidian:
        return None, []
    cartella = root / VAULT_DIR / corso.obsidian
    if not dentro(root / VAULT_DIR, cartella):
        return None, [Esito(ERRORE, corso.id, f"la cartella del vault «{corso.obsidian}» esce da {VAULT_DIR}/")]
    if not cartella.is_dir():
        return None, [Esito(ERRORE, relativo(root, cartella), "cartella del vault assente")]
    return cartella, []


def elenca_markdown(root: Path, cartella: Path, ricorsivo: bool,
                    prefisso_saltato: Optional[str] = None) -> Tuple[List[Path], List[Esito]]:
    """List the Markdown files of ``cartella`` in name order, with a warning for each folder it cannot enter.

    Args:
        root: Repository root, so a warning can name the folder relative to it.
        cartella: Folder to list.
        ricorsivo: Whether to descend into subfolders; links to folders are never followed.
        prefisso_saltato: When given, subfolders whose name starts with it are left out.

    Returns:
        The ``.md`` files, Syncthing conflict copies excluded, and the warnings met on the way.
    """
    return elenca_file(root, cartella, ricorsivo, (SUFFISSO_MARKDOWN,), prefisso_saltato)


def elenca_file(root: Path, cartella: Path, ricorsivo: bool, suffissi: Optional[Tuple[str, ...]] = None,
                prefisso_saltato: Optional[str] = None) -> Tuple[List[Path], List[Esito]]:
    """List the files of ``cartella`` in name order, with a warning for each folder it cannot enter.

    Args:
        root: Repository root, so a warning can name the folder relative to it.
        cartella: Folder to list.
        ricorsivo: Whether to descend into subfolders; links to folders are never followed.
        suffissi: Lower-case suffixes a file name must end with (compared without regard to case);
            every file when ``None``.
        prefisso_saltato: When given, subfolders whose name starts with it are left out.

    Returns:
        The files, Syncthing conflict copies excluded, and the warnings met on the way.
    """
    avvisi: List[Esito] = []
    trovati: List[Path] = []
    for corrente, sottocartelle, nomi in percorri(root, cartella, avvisi):
        sottocartelle[:] = sorted(nome for nome in sottocartelle
                                  if ricorsivo and not (prefisso_saltato and nome.startswith(prefisso_saltato)))
        trovati.extend(Path(corrente) / nome for nome in sorted(nomi)
                       if (suffissi is None or nome.lower().endswith(suffissi))
                       and not fnmatch.fnmatchcase(nome, SYNC_CONFLICT))
    return trovati, avvisi


def percorri(root: Path, cartella: Path, avvisi: List[Esito]) -> Iterator[Tuple[str, List[str], List[str]]]:
    """Walk ``cartella`` like ``os.walk``, adding a warning to ``avvisi`` for each folder it cannot list.

    Links to folders are never followed. As with ``os.walk``, the caller prunes the walk by editing
    the list of subfolders in place.

    Args:
        root: Repository root, so a warning can name the folder relative to it.
        cartella: Folder to walk.
        avvisi: List the warnings are appended to while the walk is consumed.

    Returns:
        The ``(folder, subfolders, file names)`` triples of ``os.walk``.
    """
    def segnala(errore: OSError) -> None:
        avvisi.append(avviso_cartella_illeggibile(root, errore, cartella))

    return os.walk(cartella, onerror=segnala)


def note_e_sorgenti(root: Path, corso: Corso) -> Tuple[List[Path], List[Esito]]:
    """Return the Markdown files that hold the finished text of a course, with the findings met while listing them.

    These are the top-level notes of the course's vault and the Markdown under its ``src*`` exam
    source folders, outside any ``appunti*`` folder and outside the folders the course lists in
    ``ignora``.

    Args:
        root: Repository root.
        corso: Course to list; one with no vault contributes only its sources.

    Returns:
        The files, vault first, and the findings: an error for a vault that is missing or leaves
        ``obsidian/``, a warning for a superseded or unreadable folder.
    """
    cartella, esiti = cartella_vault(root, corso)
    note: List[Path] = []
    if cartella is not None:
        note, problemi = elenca_markdown(root, cartella, ricorsivo=False)
        esiti.extend(problemi)
    sorgenti, problemi = cartelle_sorgenti(root, corso)
    esiti.extend(problemi)
    for sorgente in sorgenti:
        trovate, problemi = elenca_markdown(root, sorgente, ricorsivo=True, prefisso_saltato=PREFISSO_CARTELLE_APPUNTI)
        note.extend(trovate)
        esiti.extend(problemi)
    return note, esiti


def cartelle_sorgenti(root: Path, corso: Corso) -> Tuple[List[Path], List[Esito]]:
    """Return the ``src*`` folders of the course's exam sources that are to be read.

    A folder named in ``ignora`` is superseded material that repeats known errors; it is reported
    once rather than skipped without a word, so nobody mistakes it for checked.

    Args:
        root: Repository root.
        corso: Course whose ``latex/esami/<id>/`` folder is listed.

    Returns:
        The folders to read, in name order, and a warning for each superseded one; a warning
        instead of the folders when ``latex/esami/<id>/`` cannot be listed.
    """
    base = root / ESAMI_DIR / corso.id
    try:
        candidate = sorted(cartella for cartella in base.glob(SORGENTI_GLOB) if cartella.is_dir())
    except OSError as errore:
        return [], [avviso_cartella_illeggibile(root, errore, base)]
    cartelle, avvisi = [], []
    for cartella in candidate:
        if cartella.name in corso.ignora:
            avvisi.append(cartella_superata(relativo(root, cartella)))
        else:
            cartelle.append(cartella)
    return cartelle, avvisi


def cartella_superata(dove: str) -> Esito:
    """Return the warning that the folder ``dove``, which the course lists in ``ignora``, was not checked."""
    return Esito(AVVISO, dove, MOTIVO_CARTELLA_SUPERATA)


def avviso_cartella_illeggibile(root: Path, errore: OSError, cartella: Path) -> Esito:
    """Return the warning for a folder the operating system refused to list.

    Args:
        root: Repository root, so the warning can name the folder relative to it.
        errore: The error of the failed listing; its ``filename`` is the folder that failed.
        cartella: The folder to name when the error does not say which one failed.
    """
    dove = relativo(root, Path(errore.filename or cartella))
    return Esito(AVVISO, dove, f"cartella illeggibile ({motivo(errore)}): non letta")


def dentro(contenitore: Path, percorso: Path) -> bool:
    """Return whether ``percorso`` stays inside ``contenitore`` once ``..`` and links are resolved.

    A path whose resolution fails, or that holds a NUL character, counts as outside: it is not read.
    """
    # ``resolve()`` raises on a NUL character only on POSIX; Windows resolves the text unchanged, so the
    # verdict would depend on the operating system without this check.
    if CARATTERE_NUL in str(percorso) or CARATTERE_NUL in str(contenitore):
        return False
    try:
        return percorso.resolve().is_relative_to(contenitore.resolve())
    except (OSError, ValueError):
        return False


def motivo(errore: OSError) -> str:
    """Return why the operating system refused, in its own words when it gives them."""
    return errore.strerror or str(errore)


def nome_composto(nome: str) -> str:
    """Return ``nome`` in composed Unicode form, the one a note is typed in, so it equals the decomposed name macOS gives the file."""
    return unicodedata.normalize(FORMA_UNICODE, nome)


def voce_sul_disco(cartella: Path, nome: str, *, ignora_maiuscole: bool = False) -> Optional[str]:
    """Return the name under which ``cartella`` lists the entry called ``nome``, or ``None``.

    The entry is found by comparing ``nome`` with the names the folder lists, never by opening the
    joined path: ``exists()`` inherits the folding of the file system (case-insensitive on macOS and
    Windows, normalisation-insensitive on APFS) and would accept a spelling that GitHub and Linux reject.

    Args:
        cartella: Folder to list.
        nome: Name wanted; composed and decomposed spellings of it are the same name.
        ignora_maiuscole: Whether a name that differs only in case also matches. An exact match, if
            there is one, always wins over a case-folded one.

    Returns:
        The entry's name as the folder lists it, or ``None`` when there is none or the folder cannot be
        listed.
    """
    try:
        nomi = sorted(os.listdir(cartella))
    except (OSError, ValueError):
        return None
    trovato = _voce_uguale(nomi, nome, ignora_maiuscole=False)
    if trovato is None and ignora_maiuscole:
        trovato = _voce_uguale(nomi, nome, ignora_maiuscole=True)
    return trovato


def _voce_uguale(nomi: Sequence[str], nome: str, ignora_maiuscole: bool) -> Optional[str]:
    """Return the first of ``nomi`` that is the same name as ``nome`` in the form two names are compared in."""
    voluto = _forma_di_confronto(nome, ignora_maiuscole)
    return next((voce for voce in nomi if _forma_di_confronto(voce, ignora_maiuscole) == voluto), None)


def _forma_di_confronto(nome: str, ignora_maiuscole: bool) -> str:
    """Return ``nome`` composed and, when asked, case-folded: the form two names are compared in."""
    composto = nome_composto(nome)
    return nome_composto(composto.casefold()) if ignora_maiuscole else composto


def relativo(root: PurePath, percorso: PurePath) -> str:
    """Return ``percorso`` as the text that names it in a message, a ledger or a report.

    The text uses ``/`` separators and composed Unicode on every operating system, and is relative to
    ``root`` when ``percorso`` lies under it, the absolute path otherwise. Pure paths are accepted, so a
    Windows path can be written down on POSIX.
    """
    try:
        return percorso_come_testo(percorso.relative_to(root))
    except ValueError:
        return percorso_come_testo(percorso)
