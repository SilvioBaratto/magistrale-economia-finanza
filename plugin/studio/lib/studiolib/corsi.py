"""The course registry: one TOML file per course in ``.studio/corsi/``, and how a name finds its course."""

from __future__ import annotations

import fnmatch
import math
import re
import unicodedata
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path, PurePosixPath
from typing import Any, Collection, Dict, List, Mapping, Optional, Sequence, Tuple

from .repo import SUFFISSO_TOML, controlla_chiavi, leggi_toml, radice_effettiva
from .testo import normalize, stampabile

STUDIO_DIR = Path(".studio")
CORSI_DIR = STUDIO_DIR / "corsi"
GLOB_CORSI = f"*{SUFFISSO_TOML}"
# Syncthing renames the losing side of a concurrent edit to ``<name>.sync-conflict-<stamp>.<ext>``.
SYNC_CONFLICT = "*.sync-conflict-*"
LEADING_NUMBER = re.compile(r"\d+")

TOP_KEYS = ("id", "nome", "codice", "docente", "sigla", "alias", "aggiorna", "ignora",
            "ancora_lettori", "cartelle", "esame", "dispensa", "registrazioni", "stile",
            "pubblica", "estensioni", "studio")
CARTELLE_KEYS = ("moodle", "obsidian", "audio", "pdf")
ESAME_KEYS = ("modalita", "fonte", "punti", "prodotti", "data", "durata_minuti", "ammessi", "formato", "parti")
PARTE_CHIAVI_INTERE = ("quesiti", "a_scelta_tra", "alternative", "righe", "minuti")
PARTE_KEYS = ("forma", "punti", "punti_errata", *PARTE_CHIAVI_INTERE)
STUDIO_KEYS = ("banche", "riservati", "regole")
PRODOTTO_KEYS = ("tipo", "glob", "verifica", "domande", "generatore")
DISPENSA_KEYS = ("slide", "materiali", "pagine_testo", "parole_per_pagina", "no_sources", "fonte", "capitoli")
CAPITOLO_KEYS = ("id", "titolo", "note")
PAROLE_KEYS = ("seme", "metodo")
REGISTRAZIONI_KEYS = ("stato", "fonti", "sintesi")
STILE_KEYS = ("sigle_ue",)
PUBBLICA_KEYS = ("export",)

# Closed vocabularies of design §5.2. A typo in one of them would otherwise load as a value no
# consumer recognises and silently fall through every branch that tests for the real ones.
MODALITA_AMMESSE = ("scritto", "orale")
STATI_REGISTRAZIONE = ("attive", "archivio")
SIGLE_UE_AMMESSE = ("inglesi", "invariate")
# Where the exam format was learnt: only an official one, or a mock, can be imitated.
FORMATI_ESAME = ("ufficiale", "da-simulazione", "ignoto")
FORME_PROVA = ("orale", "scelta-multipla", "esercizio", "aperta", "progetto")
FONTE_SLIDE = "slide"
FONTE_APPUNTI = "appunti"
FONTI_DISPENSA = (FONTE_SLIDE, FONTE_APPUNTI)
MINIMO_POSITIVO = 1
# A chapter id ends up in the ``source`` header of a note, where ``:`` and spaces would be ambiguous.
IDENTIFICATIVO_CAPITOLO = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")

# What a name or a place is called in the message that refuses two files claiming it.
RUOLO_ID, RUOLO_SIGLA, RUOLO_ALIAS = "id", "sigla", "alias"
RUOLO_AUDIO, RUOLO_PDF, RUOLO_OBSIDIAN = "audio", "pdf", "obsidian"
# Names a user types (id, sigla, alias) compete with each other; each kind of place competes only with its own.
SPAZIO_DEI_NOMI = "nome"
MESSAGGIO_NOME_RIPETUTO = ("{secondo} e {primo}: «{valore}» compare in entrambi ({ruolo_primo} in {nome_primo}, "
                           "{ruolo_secondo} in {nome_secondo}): non puo' indicare due corsi")

# Words of a full course title that the name of its folder leaves out.
PAROLE_DEL_TITOLO_ASSENTI_NELLA_CARTELLA = frozenset({
    "di", "del", "dello", "della", "dei", "degli", "delle", "il", "lo", "la", "le", "e", "ed", "al", "ai", "alla",
    "in", "per", "a"})
FORMATO_NUMERO_CARTELLA = "{:02d}-"
SEPARATORE_ELENCO = ", "
MOTIVO_NESSUNA_CARTELLA = "nessuna cartella"
MOTIVO_PIU_CARTELLE = "più cartelle"
FORMA_UNICODE = "NFC"
# A part of a ``slide`` entry that holds one of these is a pattern; otherwise the entry is a folder.
CARATTERI_DI_MODELLO_DELLE_SLIDE = frozenset("*?[")

# Running-text words per built page of a handout, counted as the checker of the dispensa counts them
# (formulas left out). A generic start for a course with no measure of its own, and what a measure counted
# another way cannot stand in for.
PAROLE_PER_PAGINA_PREDEFINITE = 300
METODO_DI_CONTA_DEL_CONTROLLO = "prosa-senza-formule"


class CorsoNonTrovato(LookupError):
    """No course answers to the name the user gave."""


class CorsoAmbiguo(LookupError):
    """The name the user gave fits more than one course; the message lists them all."""


@dataclass(frozen=True)
class Prodotto:
    """One kind of exam material a course produces.

    Attributes:
        tipo: Kind of material, e.g. ``orale``, ``scritto``, ``simulato``.
        glob: Pattern of the source files, relative to the course's exam sources.
        verifica: Names of the checkers that vet the product, none when it has no checker.
        domande: Reference number of questions an oral volume must contain. A product of an
            oral course without it is a failure of the volume check, not of the loader, so an
            unfinished file still loads.
        generatore: Script that writes the sources, for a product that is generated.
    """

    tipo: str
    glob: str
    verifica: Tuple[str, ...] = ()
    domande: Optional[int] = None
    generatore: Optional[str] = None


@dataclass(frozen=True)
class ParolePerPagina:
    """A measure of how many words fill a page of the handout, with how it was counted.

    Attributes:
        seme: Words per page the first run starts from.
        metodo: What the count includes, because a count with formulas and one without differ
            by more than the margin the page target tolerates.
    """

    seme: int
    metodo: str


@dataclass(frozen=True)
class Capitolo:
    """One chapter of a handout written from lecture notes.

    Attributes:
        id: Stable name of the chapter, lowercase words joined by hyphens; the ``source`` header of the
            written chapter cites it.
        titolo: Title of the chapter.
        note: Patterns of the lecture-note file names (without ``.md``) the chapter is built from.
    """

    id: str
    titolo: str
    note: Tuple[str, ...]


@dataclass(frozen=True)
class ParteEsame:
    """One part of an exam, as an entry of ``[esame].parti`` declares it.

    Attributes:
        forma: How the part is answered, one of ``FORME_PROVA``.
        quesiti: Number of questions to answer.
        a_scelta_tra: Number of questions offered when the student picks ``quesiti`` of them.
        punti: Marks the professor gives to the part, ``None`` when not stated.
        punti_errata: Marks a wrong answer takes away, below zero; ``None`` when there is no penalty.
        alternative: Options of each multiple-choice question.
        righe: Lines an answer may take.
        minuti: Time the part is meant to take.
    """

    forma: str
    quesiti: Optional[int] = None
    a_scelta_tra: Optional[int] = None
    punti: Optional[float] = None
    punti_errata: Optional[float] = None
    alternative: Optional[int] = None
    righe: Optional[int] = None
    minuti: Optional[int] = None


@dataclass(frozen=True)
class Corso:
    """One course, as declared in ``.studio/corsi/<id>.toml``.

    The tables of the file are flattened into fields of the same name; a name that two tables
    share gets its table as a prefix (``registrazioni_stato``, ``stile_sigle_ue``,
    ``pubblica_export``). Keys the file does not set keep the default shown, and ``mancanti``
    names the ones a course cannot work without.

    Attributes:
        id: The slug of the course in ``esami/``; also the file name.
        nome: Full display name.
        codice: Exam code, e.g. ``EM0004``; empty for material that belongs to no exam.
        docente: Teacher's name as printed in the disclaimers.
        sigla: Acronym that prefixes the course's file names.
        alias: Alternative names a user types; matched exactly (case and accents aside).
        aggiorna: ``False`` freezes the course: still built and exported, never planned.
        ignora: Folders of the course that no step reads as content.
        ancora_lettori: The only files allowed to mention an ignored path.
        moodle: Moodle folders, the current edition first.
        obsidian: Vault folder.
        audio: Folder under ``Audio/``.
        pdf: Stem of the handout PDF in ``dispense/``.
        modalita: How the exam is held, ``scritto`` or ``orale``.
        fonte: File, relative to the root, that states the exam mode.
        punti: Points of the syllabus an oral exam covers, e.g. ``8-11``.
        prodotti: The exam material the course produces.
        slide: Where the slide decks are, when the inference from folder names is wrong. Each entry
            is relative to every Moodle folder of the course and is either a folder (all the PDFs
            under it) or, when it holds ``*``, ``?`` or ``[``, a pattern of PDFs; an entry that an
            edition does not have is skipped there.
        materiali: Extra source files of the handout.
        pagine_testo: Target pages of running text.
        parole_per_pagina: Words per page with the method it was measured with.
        no_sources: Whether the handout is built without source decks.
        dispensa_fonte: What the handout is written from, ``slide`` (the decks) or ``appunti`` (the lecture
            notes). It is the ``fonte`` key of ``[dispensa]``; ``fonte`` alone is the one of ``[esame]``.
        capitoli: The chapters of an ``appunti`` handout, in reading order; empty until the user groups the notes.
        registrazioni_stato: ``attive`` or ``archivio`` (no recording will ever belong to it).
        registrazioni_fonti: Where recordings come from, e.g. ``raw``, ``panopto``.
        registrazioni_sintesi: Whether each lecture also gets a summary.
        stile_sigle_ue: How the handout writes EU acronyms, ``inglesi`` or ``invariate``.
        pubblica_export: Whether the course goes into the public export.
        estensioni: Paths of data that only a course-specific extension reads, by name.
        data: Day of the next sitting of the exam.
        durata_minuti: Length of the exam.
        ammessi: What may be brought to the exam.
        formato: How the exam format is known, one of ``FORMATI_ESAME``.
        parti: The parts of the exam, in order.
        banche: Folders of question banks the study skills draw from, relative to the root.
        riservati: Bank files kept for a timed mock.
        regole: File of free-text rules the study skills follow for this course.
    """

    id: str
    nome: Optional[str] = None
    codice: Optional[str] = None
    docente: Optional[str] = None
    sigla: Optional[str] = None
    alias: Tuple[str, ...] = ()
    aggiorna: bool = True
    ignora: Tuple[str, ...] = ()
    ancora_lettori: Tuple[str, ...] = ()
    moodle: Tuple[str, ...] = ()
    obsidian: Optional[str] = None
    audio: Optional[str] = None
    pdf: Optional[str] = None
    modalita: Optional[str] = None
    fonte: Optional[str] = None
    punti: Optional[str] = None
    prodotti: Tuple[Prodotto, ...] = ()
    slide: Tuple[str, ...] = ()
    materiali: Tuple[str, ...] = ()
    pagine_testo: Optional[int] = None
    parole_per_pagina: Optional[ParolePerPagina] = None
    no_sources: bool = False
    dispensa_fonte: str = FONTE_SLIDE
    capitoli: Tuple[Capitolo, ...] = ()
    registrazioni_stato: Optional[str] = None
    registrazioni_fonti: Tuple[str, ...] = ()
    registrazioni_sintesi: bool = False
    stile_sigle_ue: Optional[str] = None
    pubblica_export: bool = False
    # Excluded from the hash: a dict cannot be hashed and no caller needs to hash a course.
    estensioni: Mapping[str, str] = field(default_factory=dict, hash=False)
    data: Optional[date] = None
    durata_minuti: Optional[int] = None
    ammessi: Tuple[str, ...] = ()
    formato: Optional[str] = None
    parti: Tuple[ParteEsame, ...] = ()
    banche: Tuple[str, ...] = ()
    riservati: Tuple[str, ...] = ()
    regole: Optional[str] = None

    def mancanti(self) -> List[str]:
        """Return the required keys this course does not set, as ``table.key`` names.

        ``cartelle.obsidian`` is required only while the course is planned: a frozen course may
        have no vault at all.
        """
        assenti = []
        if not self.sigla:
            assenti.append("sigla")
        if self.aggiorna and not self.obsidian:
            assenti.append("cartelle.obsidian")
        if not self.modalita:
            assenti.append("esame.modalita")
        return assenti


def carica_corsi(root: Optional[Path] = None) -> Dict[str, Corso]:
    """Read every course file of the repository at ``root``.

    Args:
        root: Repository root; ``repo_root()`` when omitted.

    Returns:
        The courses by id, in file-name order. Syncthing conflict copies are skipped (list them
        with ``file_in_conflitto``). An unfinished file still loads: ``Corso.mancanti`` says what
        it lacks.

    Raises:
        ValueError: If a file is not valid UTF-8 TOML, has an unknown key, a value of the wrong
            kind, a mode, recording state or acronym style outside its accepted set, a page or
            question count below 1, no id or an id that differs from its file name; the message
            names the file and, for a value, the key and what is accepted. Also if two files
            claim one name (id, sigla or alias, case aside) or one audio, handout or vault
            folder: the message names both files and the value.
    """
    cartella = radice_effettiva(root) / CORSI_DIR
    letti = [(path, _leggi_corso(path)) for path in sorted(cartella.glob(GLOB_CORSI))
             if not fnmatch.fnmatch(path.name, SYNC_CONFLICT)]
    _rifiuta_nomi_ripetuti(letti)
    return {corso.id: corso for _, corso in letti}


def corsi_da_elaborare(root: Optional[Path], query: Optional[str]) -> List[Corso]:
    """Return the course ``query`` names, even a frozen one, or every planned course when there is no query.

    Args:
        root: Repository root; ``repo_root()`` when omitted.
        query: What the user typed, or ``None`` for every course with ``aggiorna = true``.

    Raises:
        CorsoNonTrovato: If ``query`` matches no course.
        CorsoAmbiguo: If ``query`` matches several courses.
        ValueError: If a course file cannot be loaded (see ``carica_corsi``).
    """
    registro = carica_corsi(root)
    if query is not None:
        return [risolvi(query, registro)]
    return [corso for corso in registro.values() if corso.aggiorna]


def file_in_conflitto(root: Optional[Path] = None) -> List[Path]:
    """Return the Syncthing conflict copies under ``.studio/`` of the repository at ``root``.

    Args:
        root: Repository root; ``repo_root()`` when omitted.

    Returns:
        The paths, sorted; empty when there are none or ``.studio/`` is missing.
    """
    return sorted((radice_effettiva(root) / STUDIO_DIR).rglob(SYNC_CONFLICT))


def risolvi(query: str, corsi: Optional[Mapping[str, Corso]] = None) -> Corso:
    """Return the course that ``query`` names.

    An exact alias wins (compared in NFC and lower case only, so ``legislazione_bancaria`` finds
    the module it was reserved for). Otherwise the query, folded to lower-case words, is matched
    against the ids, sigle and Moodle and vault folder names: a query of digits only is a course
    number, a name matches when it equals the query or holds all its words.

    Args:
        query: What the user typed.
        corsi: Courses to search; those of the repository when omitted.

    Raises:
        CorsoNonTrovato: If no course matches.
        CorsoAmbiguo: If several courses match; the message names them all. A course with two
            Moodle folders is still one course.

    Both messages quote ``query`` with its control characters written out as ``\\xNN``, so the text
    is safe to print as it is.
    """
    registro = carica_corsi() if corsi is None else corsi
    trovati = _per_alias(query, registro) or _per_nome(query, registro)
    if not trovati:
        raise CorsoNonTrovato(
            f"nessun corso corrisponde a «{stampabile(query)}» (corsi: {', '.join(sorted(registro))})")
    if len(trovati) > 1:
        raise CorsoAmbiguo(
            f"«{stampabile(query)}» e' ambiguo, puo' essere: {', '.join(sorted(c.id for c in trovati))}")
    return trovati[0]


def cartella_moodle(query: str, moodle: Path, root: Optional[Path] = None, *, come_il_vault: bool = False) -> Path:
    """Return the folder of ``moodle`` that ``query`` names.

    A folder whose name equals ``query`` is taken as typed: ``01-Econometria`` is the earlier download
    of a course whose current edition sits in another folder. Otherwise the courses of ``.studio/corsi``
    answer (``risolvi``: id, acronym, alias, number or words of a folder name) with the first of their
    Moodle folders that exists, so two editions of one course are one course. Folders that no course
    lists are matched by number or name too, and one of them that fits ``query`` as well makes the
    answer ambiguous: a folder without a config file must not be passed over in silence.

    The course files are read only when the exact name does not settle the lookup.

    Args:
        query: Exact folder name, its leading number, words of its name, or a name from the course files.
        moodle: Folder that holds the course folders.
        root: Repository root of the course files; ``repo_root()`` when omitted.
        come_il_vault: Prefer, among the folders of a course, the one named like its vault. The exam
            scripts need it because they take the vault and the exam slug from the folder name, and the
            folder of the current edition would look for a vault that does not exist.

    Raises:
        CorsoNonTrovato: If no folder fits; the message lists the folders that exist.
        CorsoAmbiguo: If several folders, or several courses, fit; the message names them.
        ValueError: If a course file cannot be loaded (see ``carica_corsi``).
        OSError: If ``moodle`` cannot be listed.
    """
    cartelle = sorted(voce for voce in moodle.iterdir() if voce.is_dir())
    chiamate = cartelle_chiamate(query, cartelle)
    esatte = [cartella for cartella in chiamate if normalize(cartella.name) == normalize(query)]
    if len(esatte) == 1:
        return esatte[0]
    registro = carica_corsi(root)
    corso = _corso_o_nessuno(query, registro)
    corrente = _cartella_del_corso(corso, cartelle, come_il_vault) if corso else None
    if corrente is None:
        return _la_sola(query, chiamate, cartelle)
    elencate = {_composto(nome) for noto in registro.values() for nome in noto.moodle}
    non_elencate = [cartella for cartella in chiamate if _composto(cartella.name) not in elencate]
    return _la_sola(query, sorted([corrente, *non_elencate]), cartelle)


def corso_della_cartella(nome: str, corsi: Mapping[str, Corso]) -> Optional[Corso]:
    """Return the course that lists the Moodle folder ``nome``, ``None`` if no course does.

    Args:
        nome: Name of a folder of ``Moodle/``, in either Unicode form.
        corsi: Courses to search, as ``carica_corsi`` returns them.
    """
    composto = _composto(nome)
    return next((corso for corso in corsi.values() if composto in map(_composto, corso.moodle)), None)


def slide_elencata(relativo: PurePosixPath, voci: Sequence[str]) -> bool:
    """Return whether one entry of ``Corso.slide`` names the file at ``relativo``.

    An entry with ``*``, ``?`` or ``[`` in a part is a pattern, matched part by part and as long as the
    path; any other entry is a folder and names every file below it. Names are compared in composed
    Unicode, so the form macOS gives a file name does not matter.

    Args:
        relativo: Path of the file from the Moodle folder of the course.
        voci: The ``slide`` entries of the course; none or an empty one names nothing.
    """
    parti = tuple(_composto(parte) for parte in relativo.parts)
    return any(_corrisponde_alla_voce(parti, PurePosixPath(_composto(voce)).parts) for voce in voci)


def parole_per_pagina_di_partenza(corso: Optional[Corso]) -> int:
    """Return the words per page a handout run starts from.

    The seed measured for the course is used when it was counted as the checker counts, with formulas
    left out. A seed counted with formulas is about half as large again, and set as the target it would
    make every chapter too long, so it gives way to the generic default, as does a course with no measure.

    Args:
        corso: The course the handout belongs to, ``None`` for a folder no course lists.
    """
    misura = corso.parole_per_pagina if corso is not None else None
    if misura is not None and misura.metodo == METODO_DI_CONTA_DEL_CONTROLLO:
        return misura.seme
    return PAROLE_PER_PAGINA_PREDEFINITE


def _leggi_corso(path: Path) -> Corso:
    """Parse one course file into a ``Corso``, rejecting what the schema does not know."""
    documento_corso = leggi_toml(path)
    dove = str(path)
    controlla_chiavi(documento_corso, TOP_KEYS, dove)
    identificativo = _testo(documento_corso, "id", dove)
    if identificativo is None:
        raise ValueError(f"{dove}: manca la chiave «id»")
    if identificativo != path.stem:
        raise ValueError(f"{dove}: l'id {identificativo!r} deve coincidere con il nome del file")
    campi: Dict[str, Any] = {}
    for leggi in _LETTORI_DI_TABELLA:
        campi.update(leggi(documento_corso, dove))
    return Corso(
        id=identificativo,
        nome=_testo(documento_corso, "nome", dove), codice=_testo(documento_corso, "codice", dove),
        docente=_testo(documento_corso, "docente", dove), sigla=_testo(documento_corso, "sigla", dove),
        alias=_testi(documento_corso, "alias", dove),
        aggiorna=_booleano(documento_corso, "aggiorna", True, dove),
        ignora=_testi(documento_corso, "ignora", dove),
        ancora_lettori=_testi(documento_corso, "ancora_lettori", dove),
        **campi,
    )


def _campi_cartelle(documento_corso: Mapping[str, Any], dove: str) -> Dict[str, Any]:
    """Return the ``Corso`` fields that come from the ``[cartelle]`` table."""
    tabella = _tabella(documento_corso, "cartelle", CARTELLE_KEYS, dove)
    dove = f"{dove} [cartelle]"
    return {"moodle": _testi(tabella, "moodle", dove), "obsidian": _testo(tabella, "obsidian", dove),
            "audio": _testo(tabella, "audio", dove), "pdf": _testo(tabella, "pdf", dove)}


def _campi_esame(documento_corso: Mapping[str, Any], dove: str) -> Dict[str, Any]:
    """Return the ``Corso`` fields that come from the ``[esame]`` table."""
    tabella = _tabella(documento_corso, "esame", ESAME_KEYS, dove)
    dove = f"{dove} [esame]"
    prodotti = tabella.get("prodotti", [])
    if not isinstance(prodotti, list):
        raise ValueError(f"{dove}: «prodotti» deve essere un elenco di tabelle")
    return {"modalita": _scelta(tabella, "modalita", MODALITA_AMMESSE, dove),
            "fonte": _testo(tabella, "fonte", dove), "punti": _testo(tabella, "punti", dove),
            "prodotti": tuple(_prodotto(voce, dove) for voce in prodotti),
            "data": _giorno(tabella, "data", dove),
            "durata_minuti": _intero_positivo(tabella, "durata_minuti", dove),
            "ammessi": _testi(tabella, "ammessi", dove),
            "formato": _scelta(tabella, "formato", FORMATI_ESAME, dove),
            "parti": _parti(tabella, dove)}


def _campi_dispensa(documento_corso: Mapping[str, Any], dove: str) -> Dict[str, Any]:
    """Return the ``Corso`` fields that come from the ``[dispensa]`` table."""
    tabella = _tabella(documento_corso, "dispensa", DISPENSA_KEYS, dove)
    dove = f"{dove} [dispensa]"
    parole = tabella.get("parole_per_pagina")
    slide = _testi(tabella, "slide", dove)
    fonte = _scelta(tabella, "fonte", FONTI_DISPENSA, dove) or FONTE_SLIDE
    capitoli = _capitoli(tabella, dove)
    if fonte == FONTE_APPUNTI and slide:
        raise ValueError(f"{dove}: con fonte = {FONTE_APPUNTI!r} «slide» deve essere vuoto")
    if capitoli and fonte != FONTE_APPUNTI:
        raise ValueError(f"{dove}: «capitoli» richiede fonte = {FONTE_APPUNTI!r}")
    return {"slide": slide, "materiali": _testi(tabella, "materiali", dove),
            "pagine_testo": _intero_positivo(tabella, "pagine_testo", dove),
            "parole_per_pagina": None if parole is None else _parole(parole, dove),
            "no_sources": _booleano(tabella, "no_sources", False, dove),
            "dispensa_fonte": fonte, "capitoli": capitoli}


def _capitoli(tabella: Mapping[str, Any], dove: str) -> Tuple[Capitolo, ...]:
    """Parse ``capitoli``: a list of chapter tables whose ids are all different."""
    voci = tabella.get("capitoli", [])
    if not isinstance(voci, list):
        raise ValueError(f"{dove}: «capitoli» deve essere un elenco di tabelle")
    capitoli = tuple(_capitolo(voce, dove) for voce in voci)
    identificativi = [capitolo.id for capitolo in capitoli]
    ripetuti = sorted({voce for voce in identificativi if identificativi.count(voce) > 1})
    if ripetuti:
        raise ValueError(f"{dove}: «id» ripetuto tra i capitoli: {SEPARATORE_ELENCO.join(ripetuti)}")
    return capitoli


def _capitolo(voce: Any, dove: str) -> Capitolo:
    """Parse one entry of ``capitoli``; its id, title and at least one note pattern are required."""
    if not isinstance(voce, dict):
        raise ValueError(f"{dove}: ogni capitolo deve essere una tabella")
    controlla_chiavi(voce, CAPITOLO_KEYS, f"{dove} capitoli")
    identificativo, titolo, note = _testo(voce, "id", dove), _testo(voce, "titolo", dove), _testi(voce, "note", dove)
    if identificativo is None or IDENTIFICATIVO_CAPITOLO.fullmatch(identificativo) is None:
        raise ValueError(f"{dove}: «id» {identificativo!r} non valido: servono minuscole, cifre e trattini")
    if not titolo:
        raise ValueError(f"{dove}: il capitolo {identificativo!r} vuole un «titolo»")
    if not note:
        raise ValueError(f"{dove}: il capitolo {identificativo!r} vuole almeno un modello in «note»")
    return Capitolo(id=identificativo, titolo=titolo, note=note)


def _campi_registrazioni(documento_corso: Mapping[str, Any], dove: str) -> Dict[str, Any]:
    """Return the ``Corso`` fields that come from the ``[registrazioni]`` table."""
    tabella = _tabella(documento_corso, "registrazioni", REGISTRAZIONI_KEYS, dove)
    dove = f"{dove} [registrazioni]"
    return {"registrazioni_stato": _scelta(tabella, "stato", STATI_REGISTRAZIONE, dove),
            "registrazioni_fonti": _testi(tabella, "fonti", dove),
            "registrazioni_sintesi": _booleano(tabella, "sintesi", False, dove)}


def _campi_stile_e_pubblica(documento_corso: Mapping[str, Any], dove: str) -> Dict[str, Any]:
    """Return the ``Corso`` fields that come from the ``[stile]`` and ``[pubblica]`` tables."""
    stile = _tabella(documento_corso, "stile", STILE_KEYS, dove)
    pubblica = _tabella(documento_corso, "pubblica", PUBBLICA_KEYS, dove)
    return {"stile_sigle_ue": _scelta(stile, "sigle_ue", SIGLE_UE_AMMESSE, f"{dove} [stile]"),
            "pubblica_export": _booleano(pubblica, "export", False, f"{dove} [pubblica]")}


def _campi_estensioni(documento_corso: Mapping[str, Any], dove: str) -> Dict[str, Any]:
    """Return the ``estensioni`` field: free names, each one a path."""
    tabella = _tabella(documento_corso, "estensioni", None, dove)
    for nome in tabella:
        _testo(tabella, nome, f"{dove} [estensioni]")
    return {"estensioni": dict(tabella)}


def _campi_studio(documento_corso: Mapping[str, Any], dove: str) -> Dict[str, Any]:
    """Return the ``Corso`` fields that come from the ``[studio]`` table."""
    tabella = _tabella(documento_corso, "studio", STUDIO_KEYS, dove)
    dove = f"{dove} [studio]"
    return {"banche": _testi(tabella, "banche", dove), "riservati": _testi(tabella, "riservati", dove),
            "regole": _testo(tabella, "regole", dove)}


_LETTORI_DI_TABELLA = (_campi_cartelle, _campi_esame, _campi_dispensa, _campi_registrazioni,
                       _campi_stile_e_pubblica, _campi_estensioni, _campi_studio)


def _parti(tabella: Mapping[str, Any], dove: str) -> Tuple[ParteEsame, ...]:
    """Parse ``parti``: a list of tables, one for each part of the exam."""
    voci = tabella.get("parti", [])
    if not isinstance(voci, list):
        raise ValueError(f"{dove}: «parti» deve essere un elenco di tabelle")
    return tuple(_parte(voce, dove) for voce in voci)


def _parte(voce: Any, dove: str) -> ParteEsame:
    """Parse one entry of ``parti``; how it is answered is required."""
    if not isinstance(voce, dict):
        raise ValueError(f"{dove}: ogni parte deve essere una tabella")
    controlla_chiavi(voce, PARTE_KEYS, f"{dove} parti")
    forma = _scelta(voce, "forma", FORME_PROVA, dove)
    if forma is None:
        raise ValueError(f"{dove}: una parte vuole «forma», tra: {', '.join(FORME_PROVA)}")
    interi = {chiave: _intero_positivo(voce, chiave, dove) for chiave in PARTE_CHIAVI_INTERE}
    return ParteEsame(forma=forma, punti=_punteggio(voce, "punti", dove),
                      punti_errata=_punteggio(voce, "punti_errata", dove, negativo=True), **interi)


def _prodotto(voce: Any, dove: str) -> Prodotto:
    """Parse one entry of ``prodotti``; its kind and glob are required."""
    if not isinstance(voce, dict):
        raise ValueError(f"{dove}: ogni prodotto deve essere una tabella")
    controlla_chiavi(voce, PRODOTTO_KEYS, f"{dove} prodotti")
    tipo, glob = _testo(voce, "tipo", dove), _testo(voce, "glob", dove)
    if tipo is None or glob is None:
        raise ValueError(f"{dove}: un prodotto vuole «tipo» e «glob»")
    verifica = voce.get("verifica", [])
    return Prodotto(
        tipo=tipo, glob=glob,
        verifica=(verifica,) if isinstance(verifica, str) else _testi(voce, "verifica", dove),
        domande=_intero_positivo(voce, "domande", dove), generatore=_testo(voce, "generatore", dove),
    )


def _parole(valore: Any, dove: str) -> ParolePerPagina:
    """Parse the inline table ``parole_per_pagina``; both of its keys are required."""
    if not isinstance(valore, dict):
        raise ValueError(f"{dove}: «parole_per_pagina» deve essere una tabella")
    controlla_chiavi(valore, PAROLE_KEYS, f"{dove} parole_per_pagina")
    seme, metodo = _intero_positivo(valore, "seme", dove), _testo(valore, "metodo", dove)
    if seme is None or metodo is None:
        raise ValueError(f"{dove}: «parole_per_pagina» vuole «seme» e «metodo»")
    return ParolePerPagina(seme=seme, metodo=metodo)


def _tabella(genitore: Mapping[str, Any], chiave: str, ammesse: Optional[Collection[str]],
             dove: str) -> Mapping[str, Any]:
    """Return the sub-table ``chiave`` of ``genitore`` (empty when absent), keys checked if given."""
    tabella = genitore.get(chiave, {})
    if not isinstance(tabella, dict):
        raise ValueError(f"{dove}: «{chiave}» deve essere una tabella")
    if ammesse is not None:
        controlla_chiavi(tabella, ammesse, f"{dove} [{chiave}]")
    return tabella


def _testo(tabella: Mapping[str, Any], chiave: str, dove: str) -> Optional[str]:
    """Return the text at ``chiave``, ``None`` when absent."""
    valore = tabella.get(chiave)
    if valore is not None and not isinstance(valore, str):
        raise ValueError(f"{dove}: «{chiave}» deve essere un testo")
    return valore


def _testi(tabella: Mapping[str, Any], chiave: str, dove: str) -> Tuple[str, ...]:
    """Return the list of texts at ``chiave``, empty when absent."""
    valore = tabella.get(chiave, [])
    if not isinstance(valore, list) or not all(isinstance(voce, str) for voce in valore):
        raise ValueError(f"{dove}: «{chiave}» deve essere un elenco di testi")
    return tuple(valore)


def _scelta(tabella: Mapping[str, Any], chiave: str, ammessi: Sequence[str], dove: str) -> Optional[str]:
    """Return the text at ``chiave``, ``None`` when absent, which must be one of ``ammessi``."""
    valore = _testo(tabella, chiave, dove)
    if valore is not None and valore not in ammessi:
        raise ValueError(f"{dove}: «{chiave}» vale {valore!r}, valori ammessi: {', '.join(ammessi)}")
    return valore


def _intero_positivo(tabella: Mapping[str, Any], chiave: str, dove: str) -> Optional[int]:
    """Return the integer at ``chiave``, ``None`` when absent, which must be at least 1."""
    valore = tabella.get(chiave)
    if valore is None:
        return None
    if not isinstance(valore, int) or isinstance(valore, bool) or valore < MINIMO_POSITIVO:
        raise ValueError(f"{dove}: «{chiave}» deve essere un intero positivo")
    return valore


def _giorno(tabella: Mapping[str, Any], chiave: str, dove: str) -> Optional[date]:
    """Return the calendar day at ``chiave``, ``None`` when absent."""
    valore = tabella.get(chiave)
    # A TOML value with a time loads as a ``datetime``, a subclass of ``date`` that does not compare with one.
    if valore is not None and type(valore) is not date:
        raise ValueError(f"{dove}: «{chiave}» deve essere una data AAAA-MM-GG, senza virgolette e senza ora")
    return valore


def _punteggio(tabella: Mapping[str, Any], chiave: str, dove: str, negativo: bool = False) -> Optional[float]:
    """Return the marks at ``chiave``, ``None`` when absent: above zero, or below it for a penalty."""
    valore = tabella.get(chiave)
    if valore is None:
        return None
    numero = isinstance(valore, (int, float)) and not isinstance(valore, bool)
    if not numero or not math.isfinite(valore) or valore == 0 or (valore < 0) != negativo:
        raise ValueError(f"{dove}: «{chiave}» deve essere un numero {'negativo' if negativo else 'positivo'}")
    return float(valore)


def _booleano(tabella: Mapping[str, Any], chiave: str, predefinito: bool, dove: str) -> bool:
    """Return the boolean at ``chiave``, ``predefinito`` when absent."""
    valore = tabella.get(chiave, predefinito)
    if not isinstance(valore, bool):
        raise ValueError(f"{dove}: «{chiave}» deve essere vero o falso")
    return valore


def _composto(text: str) -> str:
    """Return ``text`` in composed Unicode form, the one a file of the configuration is typed in."""
    return unicodedata.normalize(FORMA_UNICODE, text)


def _alias_key(text: str) -> str:
    """Return ``text`` in NFC and lower case, the only folding an alias gets."""
    return _composto(text).lower()


def _corrisponde_alla_voce(parti: Tuple[str, ...], voce: Tuple[str, ...]) -> bool:
    """Return whether the path ``parti`` matches the entry ``voce``: part by part, with a pattern in a part.

    An empty entry matches nothing; read as a folder it would be every folder.
    """
    if not voce:
        return False
    if not any(CARATTERI_DI_MODELLO_DELLE_SLIDE & set(parte) for parte in voce):
        return parti[:len(voce)] == voce
    if len(parti) != len(voce):
        return False
    return all(PurePosixPath(parte).match(modello) for parte, modello in zip(parti, voce))


def _per_alias(query: str, registro: Mapping[str, Corso]) -> List[Corso]:
    """Return the courses that list ``query`` as an alias, exactly."""
    wanted = _alias_key(query)
    return [corso for corso in registro.values() if wanted in map(_alias_key, corso.alias)]


def _per_nome(query: str, registro: Mapping[str, Corso]) -> List[Corso]:
    """Return the courses whose id, sigla or folder names fit ``query`` once folded.

    Equality is tried before containment, so ``finanza`` would not be ambiguous with
    ``finanza-strategica`` if a course of that name existed.
    """
    wanted = normalize(query)
    if not wanted:
        return []
    if wanted.isdigit():
        return [corso for corso in registro.values() if int(wanted) in _numeri(corso)]
    equal = [corso for corso in registro.values() if wanted in map(normalize, _nomi(corso))]
    if equal:
        return equal
    words = set(wanted.split())
    return [corso for corso in registro.values()
            if any(words <= set(normalize(nome).split()) for nome in _nomi(corso))]


def _nomi(corso: Corso) -> Sequence[str]:
    """Return the names a course answers to besides its aliases."""
    candidati = [corso.id, corso.sigla, *corso.moodle, corso.obsidian]
    return [nome for nome in candidati if nome]


def _numeri(corso: Corso) -> List[int]:
    """Return the numbers that start the course's Moodle and vault folder names."""
    cartelle = [*corso.moodle, corso.obsidian or ""]
    return [int(found[0]) for nome in cartelle if (found := LEADING_NUMBER.match(nome))]


def cartelle_chiamate(query: str, cartelle: Sequence[Path]) -> List[Path]:
    """Return the ``cartelle`` that ``query`` names by number or by name, with no help from the course files.

    A number matches the folders that start with it. A name matches the folders that equal it once
    folded and, only when there are none, the folders that hold all its words.

    Args:
        query: What the user typed.
        cartelle: Folders to choose from; only their names are read.
    """
    voluta = normalize(query)
    if voluta.isdecimal():
        prefisso = FORMATO_NUMERO_CARTELLA.format(int(voluta))
        return [cartella for cartella in cartelle if cartella.name.startswith(prefisso)]
    uguali = [cartella for cartella in cartelle if normalize(cartella.name) == voluta]
    if uguali:
        return uguali
    parole = [parola for parola in voluta.split() if parola not in PAROLE_DEL_TITOLO_ASSENTI_NELLA_CARTELLA]
    return [cartella for cartella in cartelle if parole and all(parola in normalize(cartella.name) for parola in parole)]


def _corso_o_nessuno(query: str, registro: Mapping[str, Corso]) -> Optional[Corso]:
    """Return the course ``query`` names, ``None`` when none does; several courses still raise ``CorsoAmbiguo``."""
    try:
        return risolvi(query, registro)
    except CorsoNonTrovato:
        return None


def _cartella_del_corso(corso: Corso, cartelle: Sequence[Path], come_il_vault: bool) -> Optional[Path]:
    """Return the folder of ``corso`` a run works on, ``None`` if none of its Moodle folders is in ``cartelle``.

    The first listed folder that exists is the current edition. With ``come_il_vault`` the folder that
    carries the vault's name comes before it. Names are compared as the listing spells them, in composed
    Unicode and case-sensitively, never by asking the file system whether a joined path exists: macOS and
    Windows answer yes for a name in another case, and Linux and GitHub do not.

    Args:
        corso: The course.
        cartelle: The course folders of ``Moodle/`` as listed on disk; the answer is one of them.
        come_il_vault: Prefer the folder named like the vault.
    """
    per_nome = {_composto(cartella.name): cartella for cartella in cartelle}
    presenti = [per_nome[chiave] for chiave in map(_composto, corso.moodle) if chiave in per_nome]
    nome_del_vault = _composto(corso.obsidian) if corso.obsidian else None
    come_il_vault_del_corso = [cartella for cartella in presenti if _composto(cartella.name) == nome_del_vault]
    scelte = (come_il_vault_del_corso or presenti) if come_il_vault else presenti
    return scelte[0] if scelte else None


def _la_sola(query: str, trovate: Sequence[Path], tutte: Sequence[Path]) -> Path:
    """Return the single folder of ``trovate``, or raise naming the candidates (all ``tutte`` if none)."""
    if len(trovate) == 1:
        return trovate[0]
    nomi = SEPARATORE_ELENCO.join(cartella.name for cartella in (trovate or tutte))
    if not trovate:
        raise CorsoNonTrovato(f"{MOTIVO_NESSUNA_CARTELLA} per {query!r}: {nomi}")
    raise CorsoAmbiguo(f"{MOTIVO_PIU_CARTELLE} per {query!r}: {nomi}")


@dataclass(frozen=True)
class _Uso:
    """A name or a place one course file claims.

    Attributes:
        spazio: The set of values it competes in: names compete with names, an audio folder with audio folders.
        ruolo: What the file calls it, for the message.
        valore: The value as written.
        file: The course file that claims it.
    """

    spazio: str
    ruolo: str
    valore: str
    file: Path


def _usi_del_corso(corso: Corso, file: Path) -> List[_Uso]:
    """Return the names and the places ``corso`` claims, as the file writes them."""
    nomi = [(RUOLO_ID, corso.id), (RUOLO_SIGLA, corso.sigla), *((RUOLO_ALIAS, alias) for alias in corso.alias)]
    luoghi = [(RUOLO_AUDIO, corso.audio), (RUOLO_PDF, corso.pdf), (RUOLO_OBSIDIAN, corso.obsidian)]
    usi = [_Uso(SPAZIO_DEI_NOMI, ruolo, valore, file) for ruolo, valore in nomi if valore]
    return usi + [_Uso(ruolo, ruolo, valore, file) for ruolo, valore in luoghi if valore]


def _rifiuta_nomi_ripetuti(letti: Sequence[Tuple[Path, Corso]]) -> None:
    """Raise ``ValueError`` naming both files when two courses claim one name or one place.

    A name that reaches two courses could never be typed, and an alias that repeats another course's
    sigla would hide that course; two courses on one audio, handout or vault folder would overwrite
    each other. Values are compared as an alias is, in NFC and lower case. A course repeating a value
    of its own is no clash.
    """
    visti: Dict[Tuple[str, str], _Uso] = {}
    for file, corso in letti:
        for uso in _usi_del_corso(corso, file):
            prima = visti.setdefault((uso.spazio, _alias_key(uso.valore)), uso)
            if prima.file != uso.file:
                raise ValueError(MESSAGGIO_NOME_RIPETUTO.format(
                    secondo=uso.file, primo=prima.file, valore=prima.valore, ruolo_primo=prima.ruolo,
                    nome_primo=prima.file.name, ruolo_secondo=uso.ruolo, nome_secondo=uso.file.name))
