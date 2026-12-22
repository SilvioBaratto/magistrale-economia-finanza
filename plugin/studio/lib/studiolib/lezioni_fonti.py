"""What the lecture scanner finds on disk: recordings, transcripts and the notes that cite them.

Everything read here is added by hand or by other machines, so a file name that says no date, a file
that cannot be read and a note with no header become warnings that name the file; the other files
are still read.
"""

from __future__ import annotations

import fnmatch
import re
import sys
from dataclasses import dataclass
from datetime import date
from functools import lru_cache
from pathlib import Path
from typing import FrozenSet, List, Optional, Pattern, Tuple

from . import lettura
from .corsi import SYNC_CONFLICT, Corso
from .esiti import AVVISO, Esito
from .impronte import impronta_del_testo
from .moduli import importa_da_file
from .posizioni import cartella_script
from .testo import A_CAPO, FRONTMATTER, QUOTES, split_frontmatter

AUDIO_DIR = "Audio"
MOODLE_DIR = "Moodle"
REGISTRAZIONI_DIR = "Registrazioni"
FONTE_RAW = "raw"
FONTE_PANOPTO = "panopto"
ORIGINE_AUDIO = "audio"
ORIGINE_GREZZO = "grezzo"
ORIGINE_PANOPTO = "panopto"
TIPO_LEZIONE = "lezione"
TIPO_ESERCITAZIONE = "esercitazione"
# Tutor sessions are filed as ``<corso>-eserc_<date>`` in ``Audio/`` and ``<SIGLA>-ESERC_Audio_<date>``
# on Panopto; both lower to the same marker.
MARCATORE_ESERCITAZIONE = "-eserc_"
SUFFISSO_TRASCRIZIONE = ".txt"
PREFISSO_NASCOSTO = "."
PRIMA_SEQUENZA = 1
CHIAVE_FONTE_SHA = "fonte_sha"
# The date ends the file stem; ``free_name`` of ``ingest.py`` appends ``-2``, ``-3`` for the next
# recordings of the same day.
GRUPPO_DATA = "data"
GRUPPO_SEQUENZA = "sequenza"
NOME_CON_DATA = re.compile(rf"(?P<{GRUPPO_DATA}>\d{{4}}-\d{{2}}-\d{{2}})(?:-(?P<{GRUPPO_SEQUENZA}>\d+))?$")
GRUPPO_INTESTAZIONE = "head"
SEPARATORE_SEQUENZA = "-"
SEPARATORE_TIPO = "/"
SEPARATORE_PREFISSO_CORSO = "_"
# ``# fonte:`` comment lines of the header count, as they do for ``ingest.py pending``: the note of a
# lecture recorded in two parts cites the second transcript that way.
CITAZIONE = re.compile(r"^#?[ \t]*fonte:[ \t]*(?P<percorso>\S.*?)[ \t]*$", re.MULTILINE)

# The scripts of the skills hold the vocabulary the scanner shares with them. Loaded from the scanned
# repository, by file path, under names of their own (design §5.5).
CARTELLA_SCRIPT_INGEST = cartella_script("lezione")
CARTELLA_SCRIPT_SEZIONI = cartella_script("integra")
FILE_INGEST = "ingest.py"
FILE_AUDIO_FORMAT = "audio_format.py"
FILE_SEZIONI = "sezioni.py"
# ``ingest.py`` imports this sibling by its bare name.
NOME_IMPORTATO_DA_INGEST = "audio_format"
PREFISSO_NOMI_MODULI = "studiolib_lezioni_"
NOME_MODULO_INGEST = f"{PREFISSO_NOMI_MODULI}ingest"
NOME_MODULO_SEZIONI = f"{PREFISSO_NOMI_MODULI}sezioni"
MODO_APPUNTI = "appunti"
MODO_SINTETICO = "sintetico"


@dataclass(frozen=True)
class RegoleSkill:
    """The names the skills ``lezione`` and ``integra`` give to their files and markers.

    Attributes:
        cartella_appunti: Folder of the vault holding the lecture notes.
        cartella_sintetici: Folder of the vault holding their summaries.
        cartella_grezzi: Folder of ``Audio/`` where recordings wait to be filed.
        estensioni_media: Suffixes of the files that are recordings.
        chiave_integrato: Header key that marks a note as merged into the handout.
        nome_lezione: Pattern of the note name that starts with the lecture date.
        stato_archivio: Value of ``registrazioni.stato`` of a course with no new recordings.
    """

    cartella_appunti: str
    cartella_sintetici: str
    cartella_grezzi: str
    estensioni_media: FrozenSet[str]
    chiave_integrato: str
    nome_lezione: Pattern[str]
    stato_archivio: str


@dataclass(frozen=True)
class Lezione:
    """One lecture, or one tutor session: course (implied), date, sequence of the day and kind.

    Attributes:
        data: ``AAAA-MM-GG``.
        sequenza: 1 for the first recording of the day, 2 for the next one.
        tipo: ``lezione`` or ``esercitazione``; a tutor session of the day is not the lecture of the day.
    """

    data: str
    sequenza: int = PRIMA_SEQUENZA
    tipo: str = TIPO_LEZIONE

    @property
    def chiave(self) -> str:
        """The name of the lecture in the plan and in the ledger: ``2026-11-26``, ``2026-11-26-2``, ``esercitazione/2026-11-10``."""
        base = self.data if self.sequenza == PRIMA_SEQUENZA else f"{self.data}{SEPARATORE_SEQUENZA}{self.sequenza}"
        return base if self.tipo == TIPO_LEZIONE else f"{self.tipo}{SEPARATORE_TIPO}{base}"

    @property
    def ordine(self) -> Tuple[str, int, bool]:
        """Sort key: by date, then sequence, a lecture before the tutor session of its day."""
        return (self.data, self.sequenza, self.tipo != TIPO_LEZIONE)


@dataclass(frozen=True)
class Sorgente:
    """A recording or a transcript of a lecture.

    Attributes:
        percorso: Where the file is.
        relativo: Its path from the repository root with ``/`` separators, as a note cites it.
        lezione: The lecture its name says.
        origine: ``audio`` (``Audio/<corso>/``), ``grezzo`` (``Audio/raw/``) or ``panopto``.
        e_trascrizione: ``True`` for a ``.txt``, ``False`` for a recording.
    """

    percorso: Path
    relativo: str
    lezione: Lezione
    origine: str
    e_trascrizione: bool


@dataclass(frozen=True)
class Fonti:
    """The recordings and transcripts of a course, with the warnings met while listing them."""

    sorgenti: Tuple[Sorgente, ...]
    avvisi: Tuple[Esito, ...]


@dataclass(frozen=True)
class Trascrizione:
    """A transcript as read.

    Attributes:
        sorgente: The file.
        parole: Number of words, ``None`` when the file could not be used (unreadable, empty).
        sha: SHA-256 of its text with ``\\n`` line ends, ``None`` when it could not be used.
    """

    sorgente: Sorgente
    parole: Optional[int]
    sha: Optional[str]


@dataclass(frozen=True)
class Nota:
    """A lecture note or a summary, as read.

    Attributes:
        percorso: Where the file is.
        relativo: Its path from the repository root.
        citazioni: Paths its header cites as ``fonte:``, comment lines included.
        sha: SHA-256 of its text.
        integrato: Value of the integration marker; empty when absent or blank.
        fonte_sha: Value of ``fonte_sha`` in the header; empty when absent.
        lezioni: The lectures it covers: the ones whose transcripts it cites, else the one its name dates.
    """

    percorso: Path
    relativo: str
    citazioni: Tuple[str, ...]
    sha: str
    integrato: str
    fonte_sha: str
    lezioni: Tuple[Lezione, ...]


@dataclass(frozen=True)
class NoteLette:
    """The notes of one folder of the vault, with the warnings met while reading them."""

    note: Tuple[Nota, ...]
    avvisi: Tuple[Esito, ...]


@dataclass(frozen=True)
class _CartellaSorgente:
    """A folder to look for recordings and transcripts in."""

    percorso: Path
    origine: str
    con_sottocartelle: bool = False
    prefisso: Optional[str] = None


@dataclass(frozen=True)
class _Contenuto:
    """The entries of one folder: files, subfolders and the warnings met while listing."""

    file: Tuple[Path, ...]
    cartelle: Tuple[Path, ...]
    avvisi: Tuple[Esito, ...]


@lru_cache(maxsize=None)
def carica_regole(root: Path) -> RegoleSkill:
    """Read the vocabulary of the lecture skills from the scripts of the repository at ``root``.

    The scripts are loaded by file path, so a copy of the repository is scanned with its own skills.
    Loading ``ingest.py`` reads the repository configuration at import (``$STUDIO_ROOT`` or the
    nearest ``.studio/``), and not finding the recorder there is not an error.

    Args:
        root: Repository root, under which the skills' scripts sit where ``posizioni`` says.

    Raises:
        ImportError: If a script is missing.
        Exception: Whatever importing a script raises; the caller turns it into a warning.
    """
    cartella_ingest = root / CARTELLA_SCRIPT_INGEST
    try:
        ingest = importa_da_file(NOME_MODULO_INGEST, cartella_ingest / FILE_INGEST,
                                 {NOME_IMPORTATO_DA_INGEST: cartella_ingest / FILE_AUDIO_FORMAT})
        sezioni = importa_da_file(NOME_MODULO_SEZIONI, root / CARTELLA_SCRIPT_SEZIONI / FILE_SEZIONI)
        return RegoleSkill(
            cartella_appunti=ingest.NOTES_FOLDERS[MODO_APPUNTI],
            cartella_sintetici=ingest.NOTES_FOLDERS[MODO_SINTETICO],
            cartella_grezzi=ingest.RAW_FOLDER,
            estensioni_media=frozenset(ingest.MEDIA_EXT),
            chiave_integrato=sezioni.INTEGRATED_KEY,
            nome_lezione=sezioni.LECTURE_NAME,
            stato_archivio=ingest.ARCHIVED_STATE,
        )
    finally:
        # Only constants are kept, so the modules need not outlive the call.
        for nome in [nome for nome in sys.modules if nome.startswith(PREFISSO_NOMI_MODULI)]:
            sys.modules.pop(nome, None)


def riconosci_lezione(nome_file: str) -> Optional[Lezione]:
    """Return the lecture that a recording or transcript file name stands for.

    Args:
        nome_file: File name such as ``econometria_2026-11-26-2.txt`` or ``ECON-ESERC_Audio_2026-11-24.m4a``.

    Returns:
        The lecture, or ``None`` when the stem does not end in a real ``AAAA-MM-GG`` date. A name with
        ``-eserc_`` in it, in any case, is a tutor session.
    """
    trovato = NOME_CON_DATA.search(Path(nome_file).stem)
    if trovato is None or not _data_valida(trovato[GRUPPO_DATA]):
        return None
    tipo = TIPO_ESERCITAZIONE if MARCATORE_ESERCITAZIONE in nome_file.lower() else TIPO_LEZIONE
    return Lezione(trovato[GRUPPO_DATA], int(trovato[GRUPPO_SEQUENZA] or PRIMA_SEQUENZA), tipo)


def raccogli_sorgenti(root: Path, corso: Corso, regole: RegoleSkill) -> Fonti:
    """List the recordings and transcripts of ``corso``: its ``Audio/`` folder, the raw inbox and Panopto.

    Args:
        root: Repository root.
        corso: Course; the folders come from its ``audio``, ``moodle`` and ``registrazioni_fonti``.
        regole: Vocabulary of the skills.

    Returns:
        The files whose name says a date, and a warning for each folder that leaves the repository or
        cannot be listed, each name with no date and each Syncthing conflict copy (which is left out).
        Hidden files are left out without a word. A folder that is not there holds nothing.
    """
    sorgenti: List[Sorgente] = []
    avvisi: List[Esito] = []
    for cartella in _cartelle_delle_sorgenti(root, corso, regole):
        if not _e_cartella(root, cartella.percorso, avvisi):
            continue
        if not lettura.dentro(root, cartella.percorso):
            avvisi.append(_esce_dal_repository(root, cartella.percorso))
            continue
        contenuto = _file_della_cartella(root, cartella)
        avvisi.extend(contenuto.avvisi)
        for file in contenuto.file:
            sorgente, problema = _classifica(root, file, cartella, regole)
            if problema is not None:
                avvisi.append(problema)
            if sorgente is not None:
                sorgenti.append(sorgente)
    return Fonti(tuple(sorgenti), tuple(avvisi))


def leggi_trascrizione(root: Path, sorgente: Sorgente) -> Tuple[Trascrizione, Optional[Esito]]:
    """Read one transcript as untrusted input.

    Returns:
        The transcript with its word count and hash, or one without them and the warning that says why
        the file is not used: unreadable, not UTF-8, too large, a link out of the repository, not a plain
        file, or empty.
    """
    righe, problema = lettura.leggi_righe_del_repo(root, sorgente.percorso)
    if problema is not None:
        return Trascrizione(sorgente, None, None), problema
    parole = sum(len(riga.split()) for riga in righe)
    if parole == 0:
        return Trascrizione(sorgente, None, None), Esito(AVVISO, sorgente.relativo, "trascrizione vuota: non usata")
    return Trascrizione(sorgente, parole, impronta_del_testo(A_CAPO.join(righe))), None


def raccogli_note(root: Path, cartella_vault: Path, nome_cartella: str, regole: RegoleSkill) -> NoteLette:
    """Read the notes of ``<cartella_vault>/<nome_cartella>/``, in file-name order.

    Args:
        root: Repository root.
        cartella_vault: Vault folder of the course.
        nome_cartella: Subfolder to read, such as the one of the lecture notes or of the summaries.
        regole: Vocabulary of the skills.

    Returns:
        The notes and a warning for each one that could not be read or has no complete header (such a
        note is still a note, citing nothing), for a subfolder that cannot be listed, and for a
        subfolder that leaves the repository. A subfolder that is not there holds no notes.
    """
    cartella = cartella_vault / nome_cartella
    avvisi: List[Esito] = []
    if not _e_cartella(root, cartella, avvisi):
        return NoteLette((), tuple(avvisi))
    if not lettura.dentro(root, cartella):
        return NoteLette((), (_esce_dal_repository(root, cartella),))
    file, problemi = lettura.elenca_markdown(root, cartella, ricorsivo=False)
    avvisi.extend(problemi)
    note: List[Nota] = []
    for percorso in file:
        nota, problema = _leggi_nota(root, percorso, regole)
        if problema is not None:
            avvisi.append(problema)
        if nota is not None:
            note.append(nota)
    return NoteLette(tuple(note), tuple(avvisi))


def _cartelle_delle_sorgenti(root: Path, corso: Corso, regole: RegoleSkill) -> List[_CartellaSorgente]:
    """Return the folders where ``corso`` keeps recordings and transcripts, as its configuration names them."""
    cartelle: List[_CartellaSorgente] = []
    if corso.audio:
        audio = root / AUDIO_DIR
        cartelle.append(_CartellaSorgente(audio / corso.audio, ORIGINE_AUDIO, con_sottocartelle=True))
        if FONTE_RAW in corso.registrazioni_fonti:
            # Only a raw file whose name starts with the course says that it belongs to it; the others
            # are given a course by ``ingest.py`` from their content.
            cartelle.append(_CartellaSorgente(audio / regole.cartella_grezzi, ORIGINE_GREZZO,
                                              prefisso=f"{corso.audio}{SEPARATORE_PREFISSO_CORSO}"))
    if FONTE_PANOPTO in corso.registrazioni_fonti:
        cartelle.extend(_CartellaSorgente(root / MOODLE_DIR / moodle / REGISTRAZIONI_DIR, ORIGINE_PANOPTO)
                        for moodle in corso.moodle)
    return cartelle


def _file_della_cartella(root: Path, cartella: _CartellaSorgente) -> _Contenuto:
    """List the files of a source folder and, when it asks for them, of its subfolders one level down."""
    contenuto = _elenca(root, cartella.percorso)
    if not cartella.con_sottocartelle:
        return contenuto
    file = list(contenuto.file)
    avvisi = list(contenuto.avvisi)
    for sotto in contenuto.cartelle:
        if not lettura.dentro(root, sotto):
            avvisi.append(_esce_dal_repository(root, sotto))
            continue
        dentro_la_sottocartella = _elenca(root, sotto)
        file.extend(dentro_la_sottocartella.file)
        avvisi.extend(dentro_la_sottocartella.avvisi)
    return _Contenuto(tuple(file), contenuto.cartelle, tuple(avvisi))


def _elenca(root: Path, cartella: Path) -> _Contenuto:
    """List one folder in name order: hidden entries are left out, Syncthing conflict copies are named and left out."""
    try:
        voci = sorted(cartella.iterdir())
    except OSError as errore:
        return _Contenuto((), (), (lettura.avviso_cartella_illeggibile(root, errore, cartella),))
    file: List[Path] = []
    cartelle: List[Path] = []
    avvisi: List[Esito] = []
    for voce in voci:
        if voce.name.startswith(PREFISSO_NASCOSTO):
            continue
        if fnmatch.fnmatchcase(voce.name, SYNC_CONFLICT):
            avvisi.append(Esito(AVVISO, lettura.relativo(root, voce), "copia di conflitto Syncthing: ignorata"))
        elif _e_cartella(root, voce, avvisi):
            cartelle.append(voce)
        else:
            file.append(voce)
    return _Contenuto(tuple(file), tuple(cartelle), tuple(avvisi))


def _e_cartella(root: Path, voce: Path, avvisi: List[Esito]) -> bool:
    """Return whether ``voce`` is a folder; a refusal of the operating system is a warning and counts as a file."""
    try:
        return voce.is_dir()
    except OSError as errore:
        avvisi.append(lettura.avviso_cartella_illeggibile(root, errore, voce))
        return False


def _classifica(root: Path, file: Path, cartella: _CartellaSorgente,
                regole: RegoleSkill) -> Tuple[Optional[Sorgente], Optional[Esito]]:
    """Return the recording or transcript ``file`` is, or ``None``; a name with no date comes with a warning."""
    suffisso = file.suffix.lower()
    e_trascrizione = suffisso == SUFFISSO_TRASCRIZIONE
    if not e_trascrizione and suffisso not in regole.estensioni_media:
        return None, None
    if cartella.prefisso is not None and not file.name.startswith(cartella.prefisso):
        return None, None
    percorso_relativo = lettura.relativo(root, file)
    lezione = riconosci_lezione(file.name)
    if lezione is None:
        return None, Esito(AVVISO, percorso_relativo, "il nome non riporta una data AAAA-MM-GG: file non riconosciuto")
    return Sorgente(file, percorso_relativo, lezione, cartella.origine, e_trascrizione), None


def _leggi_nota(root: Path, percorso: Path, regole: RegoleSkill) -> Tuple[Optional[Nota], Optional[Esito]]:
    """Read one note; ``None`` and the warning if it cannot be read, a note and a warning if its header is incomplete."""
    righe, problema = lettura.leggi_righe_del_repo(root, percorso)
    if problema is not None:
        return None, problema
    testo = "\n".join(righe)
    meta, _ = split_frontmatter(testo)
    intestazione = FRONTMATTER.match(testo)
    citazioni = _citazioni(intestazione[GRUPPO_INTESTAZIONE]) if intestazione is not None else ()
    nota = Nota(percorso=percorso, relativo=lettura.relativo(root, percorso), citazioni=citazioni,
                sha=impronta_del_testo(testo), integrato=meta.get(regole.chiave_integrato, "").strip(),
                fonte_sha=meta.get(CHIAVE_FONTE_SHA, "").strip(), lezioni=_lezioni_della_nota(percorso, citazioni, regole))
    if intestazione is None:
        return nota, Esito(AVVISO, nota.relativo, "front matter assente o incompleto: la nota non cita nessuna fonte")
    return nota, None


def _citazioni(intestazione: str) -> Tuple[str, ...]:
    """Return the paths the header ``intestazione`` cites as ``fonte:``, quotes removed and in composed Unicode.

    ``Sorgente.relativo`` is composed too, so a citation typed on one system matches a file listed on another.
    """
    return tuple(lettura.nome_composto(percorso.strip(QUOTES)) for percorso in CITAZIONE.findall(intestazione))


def _lezioni_della_nota(percorso: Path, citazioni: Tuple[str, ...], regole: RegoleSkill) -> Tuple[Lezione, ...]:
    """Return the lectures a note covers: those of the transcripts it cites, else the one its name dates.

    ``integra.py`` knows a lecture only by the date that starts the name of its note, so a note that
    cites nothing is still the lecture of that date.
    """
    lezioni: List[Lezione] = []
    for citazione in citazioni:
        lezione = riconosci_lezione(Path(citazione).name) if citazione.lower().endswith(SUFFISSO_TRASCRIZIONE) else None
        if lezione is not None and lezione not in lezioni:
            lezioni.append(lezione)
    if lezioni:
        return tuple(lezioni)
    nome = regole.nome_lezione.match(percorso.name)
    if nome is not None and _data_valida(nome.group(1)):
        return (Lezione(nome.group(1)),)
    return ()


def _data_valida(testo: str) -> bool:
    """Return whether ``testo`` (``AAAA-MM-GG``) is a real calendar date."""
    try:
        date.fromisoformat(testo)
    except ValueError:
        return False
    return True


def _esce_dal_repository(root: Path, cartella: Path) -> Esito:
    """Return the warning for a folder that resolves outside the repository."""
    return Esito(AVVISO, lettura.relativo(root, cartella), "collegamento che esce dal repository: cartella non letta")
