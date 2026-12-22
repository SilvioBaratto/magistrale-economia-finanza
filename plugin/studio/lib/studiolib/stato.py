"""The state of the lecture stages of a course: what is done, stale or missing (design §5.3).

A lecture is a course, a date and the sequence of the recording within the day. Its stages are
``ingest`` (a transcript sits next to the recording), ``appunti`` (a note cites the transcript),
``sintesi`` (a summary cites it too) and ``integra`` (the note is merged into the handout). The rules
are those of the skills' own scripts: ``ingest.py pending`` and ``integra.py piano`` list the same
lectures as missing.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any, List, Mapping, Optional, Sequence, Tuple

from . import lettura, registro
from .corsi import Corso
from .esiti import AVVISO, Esito
from .lezioni_fonti import (ORIGINE_AUDIO, ORIGINE_GREZZO, ORIGINE_PANOPTO, TIPO_ESERCITAZIONE, TIPO_LEZIONE, Lezione,
                            Nota, RegoleSkill, Sorgente, Trascrizione, carica_regole, leggi_trascrizione,
                            raccogli_note, raccogli_sorgenti)

FATTO = "fatto"
STANTIO = "stantio"
MANCANTE = "mancante"

FASE_INGEST = "ingest"
FASE_APPUNTI = "appunti"
FASE_SINTESI = "sintesi"
FASE_INTEGRA = "integra"
FASI_LEZIONE = (FASE_INGEST, FASE_APPUNTI, FASE_SINTESI, FASE_INTEGRA)
FASE_DISPENSA = "dispensa"
FASE_CALIBRA = "calibra"
FASE_FIGURE = "figure"
FASE_ESAMI = "esami"
FASE_BUILD = "build"
FASE_EXPORT = "export"
FASI_CORSO = (FASE_DISPENSA, FASE_CALIBRA, FASE_FIGURE, FASE_ESAMI, FASE_BUILD, FASE_EXPORT)
# Key of a stage that belongs to the whole course; the exam stages are keyed by the product's kind.
CHIAVE_CORSO = "corso"
# How many names a motive lists before it says how many more there are.
ELENCO_MASSIMO = 5

# Two transcripts of one recording that differ by more than this share of the longer one are not the
# same text (the case of ``Audio/econometria/completi/``), and no script can tell which to keep.
SOGLIA_DIFFERENZA_PERCENTUALE = 20
SOGLIA_DIFFERENZA = SOGLIA_DIFFERENZA_PERCENTUALE / 100
AVVISO_ARCHIVIO = "corso in archivio: nessuna nuova registrazione, fase da non pianificare"
# The user's own transcripts rank above Panopto's, and the one in the course folder above an
# alternative copy in a subfolder.
PRECEDENZA_ORIGINE = {ORIGINE_AUDIO: 0, ORIGINE_GREZZO: 1, ORIGINE_PANOPTO: 2}
ORIGINI_PROPRIE = (ORIGINE_AUDIO, ORIGINE_GREZZO)
SEPARATORE_ELENCO = ", "
SEPARATORE_PROBLEMI = "; "
SOGGETTO_NOTA = "nessuna nota"
SOGGETTO_SINTETICO = "nessun sintetico"
MOTIVO_TRASCRIZIONI_IN_DISACCORDO = (
    "due trascrizioni della stessa registrazione non concordano: decide l'utente quale tenere"
)
MOTIVO_MANCA_LA_TRASCRIZIONE = "manca la trascrizione"
CODA_SENZA_APPUNTI = " (mancano anche gli appunti)"
MOTIVO_FONTE_SHA_DIVERSO = "la trascrizione e' cambiata dopo la nota (fonte_sha diverso)"
MOTIVO_SHA_REGISTRATO_DIVERSO = "la trascrizione e' cambiata dopo l'ultima esecuzione registrata"
MOTIVO_APPUNTI_CAMBIATI = "gli appunti sono cambiati dopo l'ultima sintesi registrata"


@dataclass(frozen=True)
class Voce:
    """The state of one stage of one lecture.

    Attributes:
        corso: Course id.
        fase: Stage name, one of ``FASI_LEZIONE``.
        chiave: The lecture: ``2026-11-26``, ``2026-11-26-2`` for the second recording of the day,
            ``esercitazione/2026-11-10`` for a tutor session.
        stato: ``fatto``, ``stantio`` or ``mancante``.
        motivo: Why, naming the file the state rests on.
        avvisi: Facts the reader must weigh before acting: the lengths of two transcripts that disagree,
            or the notice that the course is an archive.
    """

    corso: str
    fase: str
    chiave: str
    stato: str
    motivo: str
    avvisi: Tuple[str, ...] = ()


@dataclass(frozen=True)
class Scansione:
    """The result of scanning one course, or one stage of it.

    Attributes:
        voci: One entry per stage per lecture, lectures from the oldest to the newest; for the course
            stages, one entry per stage or per product.
        avvisi: Findings that belong to a file, not to one stage: an unreadable note, a name with no
            date, a conflict copy, a skill script that could not be loaded.
    """

    voci: Tuple[Voce, ...]
    avvisi: Tuple[Esito, ...]


NESSUNA_SCANSIONE = Scansione((), ())


@dataclass(frozen=True)
class _Scheda:
    """Everything the scan found about one lecture."""

    lezione: Lezione
    registrazioni: Tuple[Sorgente, ...]
    trascrizioni: Tuple[Trascrizione, ...]
    appunti: Tuple[Nota, ...]
    sintetici: Tuple[Nota, ...]


@dataclass(frozen=True)
class _Scelta:
    """Which transcript of a lecture counts.

    Attributes:
        trascrizione: The transcript chosen, ``None`` when there is none or when two disagree.
        irrisolta: ``True`` when two transcripts differ by more than ``SOGLIA_DIFFERENZA``.
        avvisi: For an unresolved choice, the sentence with the length of each transcript.
        candidate: Every transcript in the running.
    """

    trascrizione: Optional[Trascrizione]
    irrisolta: bool = False
    avvisi: Tuple[str, ...] = ()
    candidate: Tuple[Trascrizione, ...] = ()


@dataclass(frozen=True)
class _Contesto:
    """What the stage rules need besides the lecture."""

    corso: Corso
    registro: Sequence[Mapping[str, Any]]
    regole: RegoleSkill


@dataclass(frozen=True)
class _NoteDelCorso:
    """The two folders of notes of a course and the warnings met while reading them."""

    appunti: Tuple[Nota, ...]
    sintetici: Tuple[Nota, ...]
    avvisi: Tuple[Esito, ...]


def elenca(nomi: Sequence[str]) -> str:
    """Join the first ``ELENCO_MASSIMO`` of ``nomi`` with commas and say how many more there are."""
    mostrati = SEPARATORE_ELENCO.join(nomi[:ELENCO_MASSIMO])
    altri = len(nomi) - ELENCO_MASSIMO
    return f"{mostrati} e altri {altri}" if altri > 0 else mostrati


def voce_del_corso(corso: Corso, fase: str, stato: str, motivo: str, avvisi: Sequence[str] = (),
                   chiave: str = CHIAVE_CORSO) -> Voce:
    """Return the entry of a course-level stage; ``chiave`` names the product or the handout when the stage has several."""
    return Voce(corso.id, fase, chiave, stato, motivo, tuple(avvisi))


def avviso_script(cartella: Path, errore: BaseException, conseguenza: str) -> Esito:
    """Return the finding for a skill script that could not be loaded.

    Args:
        cartella: Folder of the scripts, relative to the root; it names the finding, so every course
            that meets the same failure gives the same finding and it is printed once.
        errore: What the import raised.
        conseguenza: What the scan leaves out because of it.
    """
    return Esito(AVVISO, cartella.as_posix(), f"script non caricabili ({type(errore).__name__}: {errore}): {conseguenza}")


def lezioni(root: Path, corso: Corso, registro_voci: Sequence[Mapping[str, Any]]) -> List[Voce]:
    """Return the stage entries of every lecture of ``corso``.

    Same as ``scansiona_lezioni``, without the findings that belong to no single stage.

    Args:
        root: Repository root.
        corso: Course to scan.
        registro_voci: Ledger entries, as ``registro.leggi`` returns them.
    """
    return list(scansiona_lezioni(root, corso, registro_voci).voci)


def scansiona_lezioni(root: Path, corso: Corso, registro_voci: Sequence[Mapping[str, Any]]) -> Scansione:
    """Compute the stages of every lecture of ``corso`` from the files on disk and the ledger.

    Every file is read as untrusted input: a missing, unreadable, empty or non-UTF-8 file, a link out of
    the repository, a named pipe, an oversized file and a note with a broken header become warnings that
    name the file, and the other files are still read. Lecture notes and transcripts are found as the
    skills find them: a transcript is cited by a note whose header says ``fonte: <path of the .txt>``.

    Args:
        root: Repository root.
        corso: Course to scan. A course with ``registrazioni_stato == "archivio"`` is scanned like any
            other, and each stage that is not done carries ``AVVISO_ARCHIVIO``.
        registro_voci: Ledger entries in time order. The hash logged for a stage is what the stage was
            made from, so a stage whose input has another hash since is stale.

    Returns:
        The entries and the findings. If the skills' scripts cannot be loaded from ``root`` the entries
        are empty and one finding says why.
    """
    try:
        regole = carica_regole(root)
    except Exception as errore:  # noqa: BLE001 - the scripts are other tasks' code, any failure to load is a finding
        motivo = f"script delle skill non caricabili ({type(errore).__name__}: {errore}): fasi delle lezioni non calcolate"
        return Scansione((), (Esito(AVVISO, corso.id, motivo),))
    fonti = raccogli_sorgenti(root, corso, regole)
    note = _note_del_corso(root, corso, regole)
    trascrizioni, avvisi_trascrizioni = _leggi_le_trascrizioni(root, fonti.sorgenti)
    schede = _schede(fonti.sorgenti, trascrizioni, note.appunti, note.sintetici)
    contesto = _Contesto(corso, registro_voci, regole)
    voci = tuple(voce for scheda in schede for voce in _voci_della_scheda(scheda, contesto))
    avvisi = dict.fromkeys((*fonti.avvisi, *note.avvisi, *avvisi_trascrizioni))
    return Scansione(voci, tuple(avvisi))


def _note_del_corso(root: Path, corso: Corso, regole: RegoleSkill) -> _NoteDelCorso:
    """Read the lecture notes and the summaries of the vault of ``corso``; a vault that cannot be read is a warning."""
    cartella, problemi = lettura.cartella_vault(root, corso)
    avvisi = lettura.come_avvisi(problemi)
    if cartella is None:
        return _NoteDelCorso((), (), tuple(avvisi))
    appunti = raccogli_note(root, cartella, regole.cartella_appunti, regole)
    sintetici = raccogli_note(root, cartella, regole.cartella_sintetici, regole)
    return _NoteDelCorso(appunti.note, sintetici.note, tuple((*avvisi, *appunti.avvisi, *sintetici.avvisi)))


def _leggi_le_trascrizioni(root: Path, sorgenti: Sequence[Sorgente]) -> Tuple[List[Trascrizione], List[Esito]]:
    """Read every transcript among ``sorgenti``; the ones that cannot be used come back with their warning."""
    lette: List[Trascrizione] = []
    avvisi: List[Esito] = []
    for sorgente in sorgenti:
        if not sorgente.e_trascrizione:
            continue
        trascrizione, problema = leggi_trascrizione(root, sorgente)
        lette.append(trascrizione)
        if problema is not None:
            avvisi.append(problema)
    return lette, avvisi


def _schede(sorgenti: Sequence[Sorgente], trascrizioni: Sequence[Trascrizione], appunti: Sequence[Nota],
            sintetici: Sequence[Nota]) -> List[_Scheda]:
    """Group everything found by lecture, oldest first; a lecture exists if a file or a note names it."""
    esistenti = {sorgente.lezione for sorgente in sorgenti}
    esistenti.update(lezione for nota in (*appunti, *sintetici) for lezione in nota.lezioni)
    return [_Scheda(lezione=lezione,
                    registrazioni=tuple(s for s in sorgenti if s.lezione == lezione and not s.e_trascrizione),
                    trascrizioni=tuple(t for t in trascrizioni if t.sorgente.lezione == lezione),
                    appunti=tuple(n for n in appunti if lezione in n.lezioni),
                    sintetici=tuple(n for n in sintetici if lezione in n.lezioni))
            for lezione in sorted(esistenti, key=lambda candidata: candidata.ordine)]


def _voci_della_scheda(scheda: _Scheda, contesto: _Contesto) -> List[Voce]:
    """Return the stages of one lecture; a tutor session has only ``ingest``: its transcript is kept, never planned as appunti."""
    scelta = _scegli(scheda.trascrizioni)
    voci = [_fase_ingest(scheda, scelta, contesto)]
    if scheda.lezione.tipo != TIPO_LEZIONE:
        return voci
    voci.append(_fase_appunti(scheda, scelta, contesto))
    if contesto.corso.registrazioni_sintesi:
        voci.append(_fase_sintesi(scheda, scelta, contesto))
    voci.append(_fase_integra(scheda, contesto))
    return voci


def _scegli(trascrizioni: Sequence[Trascrizione]) -> _Scelta:
    """Pick the transcript of a lecture, or say that two disagree too much to pick.

    The user's own transcripts are the only ones in the running when there are any: Panopto's serve only
    the dates where the user has none. Among them the one in the course folder wins over a copy in a
    subfolder when their lengths are alike.
    """
    utilizzabili = [t for t in trascrizioni if t.parole is not None]
    proprie = [t for t in utilizzabili if t.sorgente.origine in ORIGINI_PROPRIE]
    in_gara = sorted(proprie or utilizzabili, key=_precedenza)
    if not in_gara:
        return _Scelta(None)
    if len(in_gara) > 1 and _differiscono(in_gara):
        elenco = "; ".join(f"{t.sorgente.relativo}: {t.parole} parole" for t in in_gara)
        frase = f"trascrizioni della stessa registrazione che differiscono di oltre il {SOGLIA_DIFFERENZA_PERCENTUALE}%: {elenco}"
        return _Scelta(None, irrisolta=True, avvisi=(frase,), candidate=tuple(in_gara))
    return _Scelta(in_gara[0], candidate=tuple(in_gara))


def _precedenza(trascrizione: Trascrizione) -> Tuple[int, int, str]:
    """Sort key of a transcript: its origin, then how close to ``Audio/<corso>/`` it sits, then its path."""
    relativo = trascrizione.sorgente.relativo
    return (PRECEDENZA_ORIGINE[trascrizione.sorgente.origine], len(PurePosixPath(relativo).parts), relativo)


def _differiscono(trascrizioni: Sequence[Trascrizione]) -> bool:
    """Return whether the shortest transcript falls short of the longest by more than ``SOGLIA_DIFFERENZA``."""
    lunghezze = [t.parole for t in trascrizioni if t.parole is not None]
    return (max(lunghezze) - min(lunghezze)) / max(lunghezze) > SOGLIA_DIFFERENZA


def _voce(contesto: _Contesto, scheda: _Scheda, fase: str, stato: str, motivo: str,
          avvisi: Tuple[str, ...] = ()) -> Voce:
    """Build an entry; what is not done in an archived course says so, for the step that plans the work."""
    if contesto.corso.registrazioni_stato == contesto.regole.stato_archivio and stato != FATTO:
        avvisi = (*avvisi, AVVISO_ARCHIVIO)
    return Voce(contesto.corso.id, fase, scheda.lezione.chiave, stato, motivo, avvisi)


def _fase_ingest(scheda: _Scheda, scelta: _Scelta, contesto: _Contesto) -> Voce:
    """The transcript: done when one sits next to the recording, stale when a filed recording has none."""
    if scelta.irrisolta:
        return _voce(contesto, scheda, FASE_INGEST, STANTIO, MOTIVO_TRASCRIZIONI_IN_DISACCORDO, scelta.avvisi)
    if scelta.trascrizione is None:
        return _ingest_senza_trascrizione(scheda, contesto)
    sorgente = scelta.trascrizione.sorgente
    motivo = f"trascrizione {sorgente.relativo}"
    if sorgente.origine == ORIGINE_PANOPTO:
        motivo += " (di Panopto)"
    if scheda.lezione.tipo == TIPO_ESERCITAZIONE:
        motivo += "; esercitazione: la trascrizione si conserva, non diventa appunti"
    return _voce(contesto, scheda, FASE_INGEST, FATTO, motivo)


def _ingest_senza_trascrizione(scheda: _Scheda, contesto: _Contesto) -> Voce:
    """The ingest of a lecture with no usable transcript: stale if its recording is filed, missing if it is not."""
    per_origine = {origine: [r.relativo for r in scheda.registrazioni if r.origine == origine]
                   for origine in PRECEDENZA_ORIGINE}
    if per_origine[ORIGINE_AUDIO]:
        return _voce(contesto, scheda, FASE_INGEST, STANTIO,
                     f"registrazione senza trascrizione: {per_origine[ORIGINE_AUDIO][0]}")
    if per_origine[ORIGINE_GREZZO]:
        return _voce(contesto, scheda, FASE_INGEST, MANCANTE,
                     f"registrazione in raw/ da assegnare e trascrivere: {per_origine[ORIGINE_GREZZO][0]}")
    if per_origine[ORIGINE_PANOPTO]:
        return _voce(contesto, scheda, FASE_INGEST, MANCANTE,
                     f"registrazione Panopto senza trascrizione: {per_origine[ORIGINE_PANOPTO][0]}")
    return _voce(contesto, scheda, FASE_INGEST, MANCANTE,
                 "nessuna trascrizione utilizzabile e nessuna registrazione in questa copia")


def _fase_appunti(scheda: _Scheda, scelta: _Scelta, contesto: _Contesto) -> Voce:
    """The lecture note: done when a note cites the chosen transcript, stale when that transcript changed since."""
    if scelta.irrisolta:
        return _fase_irrisolta(scheda, scelta, contesto, FASE_APPUNTI, scheda.appunti)
    trascrizione = scelta.trascrizione
    if trascrizione is None:
        return _appunti_senza_trascrizione(scheda, contesto)
    citanti = _citanti(scheda.appunti, trascrizione)
    if not citanti:
        motivo = _motivo_nessuna_citazione(SOGGETTO_NOTA, scheda.appunti, trascrizione)
        return _voce(contesto, scheda, FASE_APPUNTI, MANCANTE, motivo)
    cambiata = _motivo_trascrizione_cambiata(citanti[0], trascrizione, scheda, contesto)
    if cambiata is not None:
        return _voce(contesto, scheda, FASE_APPUNTI, STANTIO, cambiata)
    return _voce(contesto, scheda, FASE_APPUNTI, FATTO, f"nota {citanti[0].relativo}")


def _appunti_senza_trascrizione(scheda: _Scheda, contesto: _Contesto) -> Voce:
    """The appunti of a lecture whose transcript is not here: a note of that date still counts as written."""
    if not scheda.appunti:
        return _voce(contesto, scheda, FASE_APPUNTI, MANCANTE, MOTIVO_MANCA_LA_TRASCRIZIONE)
    nota = scheda.appunti[0]
    dettaglio = "la trascrizione non e' in questa copia" if nota.citazioni else "la nota non cita nessuna trascrizione"
    return _voce(contesto, scheda, FASE_APPUNTI, FATTO, f"nota {nota.relativo}: {dettaglio}")


def _fase_sintesi(scheda: _Scheda, scelta: _Scelta, contesto: _Contesto) -> Voce:
    """The summary: done when a sintetico cites the same transcript, stale when the appunti changed after it."""
    if scelta.irrisolta:
        return _fase_irrisolta(scheda, scelta, contesto, FASE_SINTESI, scheda.sintetici)
    coda = "" if scheda.appunti else CODA_SENZA_APPUNTI
    trascrizione = scelta.trascrizione
    if trascrizione is None:
        return _voce(contesto, scheda, FASE_SINTESI, MANCANTE, MOTIVO_MANCA_LA_TRASCRIZIONE + coda)
    citanti = _citanti(scheda.sintetici, trascrizione)
    if not citanti:
        motivo = _motivo_nessuna_citazione(SOGGETTO_SINTETICO, scheda.sintetici, trascrizione)
        return _voce(contesto, scheda, FASE_SINTESI, MANCANTE, motivo + coda)
    if _appunti_cambiati_dopo_la_sintesi(scheda, contesto):
        return _voce(contesto, scheda, FASE_SINTESI, STANTIO, MOTIVO_APPUNTI_CAMBIATI)
    return _voce(contesto, scheda, FASE_SINTESI, FATTO, f"sintetico {citanti[0].relativo}")


def _fase_integra(scheda: _Scheda, contesto: _Contesto) -> Voce:
    """The merge into the handout: done when every note of the lecture has a dated ``integrato:``, as ``integra.py`` reads it."""
    if not scheda.appunti:
        return _voce(contesto, scheda, FASE_INTEGRA, MANCANTE, "mancano gli appunti da integrare")
    da_integrare = [nota.relativo for nota in scheda.appunti if not nota.integrato]
    if da_integrare:
        return _voce(contesto, scheda, FASE_INTEGRA, MANCANTE,
                     f"appunti senza integrato: {SEPARATORE_ELENCO.join(da_integrare)}")
    date_di_integrazione = sorted({nota.integrato for nota in scheda.appunti})
    return _voce(contesto, scheda, FASE_INTEGRA, FATTO, f"integrato il {SEPARATORE_ELENCO.join(date_di_integrazione)}")


def _fase_irrisolta(scheda: _Scheda, scelta: _Scelta, contesto: _Contesto, fase: str, note: Sequence[Nota]) -> Voce:
    """A stage that rests on a transcript nobody chose: stale if a note cites one of the candidates, missing if none does."""
    percorsi = {trascrizione.sorgente.relativo for trascrizione in scelta.candidate}
    citata = any(percorsi.intersection(nota.citazioni) for nota in note)
    return _voce(contesto, scheda, fase, STANTIO if citata else MANCANTE, MOTIVO_TRASCRIZIONI_IN_DISACCORDO,
                 scelta.avvisi)


def _citanti(note: Sequence[Nota], trascrizione: Trascrizione) -> List[Nota]:
    """Return the notes whose header cites exactly the path of ``trascrizione``, as ``ingest.py pending`` asks."""
    return [nota for nota in note if trascrizione.sorgente.relativo in nota.citazioni]


def _motivo_nessuna_citazione(soggetto: str, note: Sequence[Nota], trascrizione: Trascrizione) -> str:
    """Say that no note of this kind cites the transcript, naming the other source a note cites for the lecture."""
    relativo = trascrizione.sorgente.relativo
    motivo = f"{soggetto} cita {relativo}"
    altre = [citazione for nota in note for citazione in nota.citazioni if citazione != relativo]
    return f"{motivo} (una nota cita {altre[0]})" if altre else motivo


def _motivo_trascrizione_cambiata(nota: Nota, trascrizione: Trascrizione, scheda: _Scheda,
                                  contesto: _Contesto) -> Optional[str]:
    """Return why the transcript is no longer what the note was made from, or ``None`` if nothing says so.

    The note's own ``fonte_sha``, which may be a prefix of the hash, is asked first. Without it the hash
    that the ledger holds for the last run of the stage is compared.
    """
    sha = trascrizione.sha or ""
    if nota.fonte_sha:
        return None if sha.startswith(nota.fonte_sha.lower()) else MOTIVO_FONTE_SHA_DIVERSO
    sha_registrato = _sha_registrato(contesto, FASE_APPUNTI, scheda)
    return MOTIVO_SHA_REGISTRATO_DIVERSO if sha_registrato is not None and sha_registrato != sha else None


def _appunti_cambiati_dopo_la_sintesi(scheda: _Scheda, contesto: _Contesto) -> bool:
    """Return whether the ledger holds a hash of the appunti the last summary was made from, and it is not the current one."""
    sha_registrato = _sha_registrato(contesto, FASE_SINTESI, scheda)
    return bool(scheda.appunti) and sha_registrato is not None and sha_registrato != scheda.appunti[0].sha


def _sha_registrato(contesto: _Contesto, fase: str, scheda: _Scheda) -> Optional[str]:
    """Return the hash the ledger holds for the last run of ``fase`` on the lecture, ``None`` if there is none or it is not text."""
    ultima = registro.ultima(contesto.registro, contesto.corso.id, fase, scheda.lezione.chiave)
    sha = ultima.get(registro.CAMPO_SHA) if ultima is not None else None
    return sha if isinstance(sha, str) else None
