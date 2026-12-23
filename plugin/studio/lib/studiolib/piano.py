"""The costed plan: the steps that bring each course up to date, in the order they run (design §5.3, §5.4).

A step is one thing for the main session or for a tool: a command of the repository's own scripts, a skill
that needs agents, or an open decision recorded for the user. The planner builds the steps from the stages
``studio.py stato`` finds missing or stale, prices each one and names the files it may write; the plan is
saved as ``piano.json`` in the run folder so that ``esegui --riprendi`` can go on after ``/clear``.

Everything in ``piano.json`` is read back as untrusted input: it is a file the model can edit. A command is
therefore built here only from fixed templates and run only if it is one of them (``motivo_comando_non_ammesso``),
and the gates a step needs are computed again when it runs, not read from the ``cancelli`` field.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path, PurePath
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Set, Tuple

from . import lettura
from .cancelli import (CANCELLO_G2, CANCELLO_G3, TIPO_PATCH, TIPO_RISCRITTURA, Scrittura)
from .corsi import FONTE_APPUNTI, Corso
from .costi import Stima, stima
from .esiti import ERRORE
from .identificatori import e_codice, e_id_passo, genera_codice
from .lezioni_fonti import FILE_INGEST, RegoleSkill, carica_regole
from .misure import Misuratore
from .posizioni import SKILL_DISPENSA, SKILL_ESAMI, SKILL_INTEGRA, SKILL_LEZIONE, cartella_script
from .registro import CAMPO_FASE, leggi as leggi_registro
from .repo import RepoConfig
from .scrittura import scrivi_atomico
from .stato import (FASE_APPUNTI, FASE_BUILD, FASE_DISPENSA, FASE_ESAMI, FASE_EXPORT, FASE_FIGURE, FASE_INGEST,
                    FASE_INTEGRA, FASE_SINTESI, FASI_LEZIONE, FATTO, MOTIVO_TRASCRIZIONI_IN_DISACCORDO, STANTIO,
                    Voce, elenca)
from .stato_corso import CHIAVE_DISPENSA, MOTIVO_EXPORT_NON_DISPONIBILE

FILE_PIANO = "piano.json"
INDENTAZIONE_JSON = 2
CODIFICA = "utf-8"
INTERPRETE = "python3"
INDICE_SCRIPT = 1
SCRIPT_INGEST = (cartella_script("lezione") / FILE_INGEST).as_posix()
SCRIPT_BUILD = "latex/build.py"
SCRIPT_BUILD_ESAMI = "latex/build_esami.py"
SCRIPT_EXPORT = "export_github.py"
INTERPRETI_AMMESSI = frozenset({INTERPRETE})
SCRIPT_AMMESSI = frozenset({SCRIPT_INGEST, SCRIPT_BUILD, SCRIPT_BUILD_ESAMI, SCRIPT_EXPORT})
# A name, a flag or a value: no control character, so an argument cannot carry a second line to a script.
ARGOMENTO_AMMESSO = re.compile(r"[\w ./=:@+,-]+")
SOTTOCOMANDO_INGEST = "run"
OPZIONE_SOGGETTO_BUILD = "--subject"
OPZIONE_SENZA_FONTI_BUILD = "--no-sources"
OPZIONE_CORSO_BUILD_ESAMI = "--corso"
OPZIONE_TUTTO_BUILD_ESAMI = "--all"
# A step names its skill by its logical name, the one the main session invokes it by (``studio:<name>``). Only the
# lecture-notes stage has a skill that is not called after it.
SKILL_APPUNTI = SKILL_LEZIONE
ID_PASSO_EXPORT = "export"
SEPARATORE_ID = "-"
SOSTITUTO_ID = "-"
# The planner never writes a ``.`` into an id, so no piece can be ``..`` or end in one.
CARATTERI_NON_AMMESSI_NELL_ID = re.compile(r"[^a-z0-9_-]+")
ID_PASSO_SENZA_NOME = "x"
SEPARATORE_RIGHE = "\n"
OPZIONE_TRASCRIZIONE_TRACCIATA = "tenere la trascrizione tracciata in git e lasciare l'altra dov'e'"
OPZIONE_ALTRA_TRASCRIZIONE = "tenere l'altra trascrizione"
MOTIVO_SCRIPT_NON_CARICABILI = "script delle skill non caricabili ({tipo}: {dettaglio}): piano non costruito"
MOTIVO_COMANDO_INCOMPLETO = "il comando deve avere almeno un programma e uno script"
STIMA_NULLA = Stima(token=0, dollari=0.0)


class PianoNonValido(ValueError):
    """``piano.json`` cannot be used: it is missing, unreadable, not JSON or not the shape ``salva`` writes."""


@dataclass(frozen=True)
class Passo:
    """One step of the plan.

    Attributes:
        id: Name of the step in the run, e.g. ``appunti-econometria``; letters, digits, ``.``, ``_``, ``-``.
        corso: Course the step belongs to, and whose ledger entry records it.
        fase: Stage of ``studio.py stato`` the step works on.
        descrizione: What the step does, in Italian; for an open decision, the question and each option on
            its own line.
        scritture: The files the step may write; what the gate G2 looks at.
        stima: Expected tokens and dollars. Printed, never a gate.
        comando: Program and arguments of a script of the repository, or ``None``. The script is a path
            relative to the root; only the planner's templates run (``motivo_comando_non_ammesso``).
        skill: Skill the main session runs for the step, or ``None``. A step with neither ``comando`` nor
            ``skill`` is an open decision: it is written to ``decisioni.md`` and the run goes on.
        cancelli: The gates the planner expected (``G2``, ``G3``). Informational: ``esegui`` computes the
            gates again from the files and git, so editing this field drops nothing.
        codice: Four characters ``A-Z0-9`` the user types to approve a gate of this step.
    """

    id: str
    corso: str
    fase: str
    descrizione: str
    scritture: Tuple[Scrittura, ...]
    stima: Stima
    comando: Optional[Tuple[str, ...]]
    skill: Optional[str]
    cancelli: Tuple[str, ...]
    codice: str

    def __post_init__(self) -> None:
        if not e_id_passo(self.id):
            raise ValueError(f"id del passo non valido: «{self.id}»")
        if not e_codice(self.codice):
            raise ValueError(f"codice del passo «{self.id}» non valido")
        if self.comando is not None and self.skill is not None:
            raise ValueError(f"il passo «{self.id}» ha sia un comando sia una skill")

    @property
    def e_decisione(self) -> bool:
        """Whether the step is an open decision: it asks nothing of a tool or of the main session."""
        return self.comando is None and self.skill is None

    @property
    def e_export(self) -> bool:
        """Whether the step builds the export that goes to the public repository, which the gate G3 guards."""
        return self.fase == FASE_EXPORT or script_del_comando(self.comando or ()) == SCRIPT_EXPORT


def script_del_comando(comando: Sequence[str]) -> Optional[str]:
    """Return the script a command runs (its second element, after the interpreter), ``None`` if it has none."""
    return comando[INDICE_SCRIPT] if len(comando) > INDICE_SCRIPT else None


def motivo_comando_non_ammesso(comando: Sequence[str]) -> Optional[str]:
    """Return why ``comando`` may not run, or ``None`` when it is one of the planner's templates.

    The program must be one of ``INTERPRETI_AMMESSI``, the script one of ``SCRIPT_AMMESSI`` written as the
    planner writes it, and every argument a plain word. A plan that was edited to run anything else is refused.
    """
    if len(comando) <= INDICE_SCRIPT:
        return MOTIVO_COMANDO_INCOMPLETO
    programma, script, *argomenti = comando
    if programma not in INTERPRETI_AMMESSI:
        return f"programma «{programma}» non ammesso"
    if script not in SCRIPT_AMMESSI:
        return f"script «{script}» non ammesso"
    scorretto = next((argomento for argomento in argomenti if not ARGOMENTO_AMMESSO.fullmatch(argomento)), None)
    return None if scorretto is None else f"argomento «{scorretto}» non ammesso"


def argv_del_comando(root: Path, comando: Sequence[str]) -> List[str]:
    """Return the argument list that runs ``comando`` from ``root``: this interpreter and the script by absolute path.

    The interpreter that runs ``studio.py`` runs the scripts too, so no ``PATH`` lookup can substitute another.
    The command must already have passed ``motivo_comando_non_ammesso``.
    """
    _, script, *argomenti = comando
    return [sys.executable, str(root / script), *argomenti]


def piloti(passi: Sequence[Passo], registro: Sequence[Mapping[str, object]]) -> Tuple[str, ...]:
    """Return the ids of the pilot steps: the first step of each stage that has no history in the ledger.

    A decision is not a pilot: there is nothing to look at after it.
    """
    con_storia = {voce.get(CAMPO_FASE) for voce in registro}
    fasi_viste: Set[str] = set()
    pilota: List[str] = []
    for passo in passi:
        if passo.e_decisione or passo.fase in con_storia or passo.fase in fasi_viste:
            continue
        fasi_viste.add(passo.fase)
        pilota.append(passo.id)
    return tuple(pilota)


def costruisci(root: Path, corsi: Sequence[Corso], voci: Sequence[Voce], repo: RepoConfig) -> List[Passo]:
    """Turn the stages that are missing or stale into the steps that bring ``corsi`` up to date.

    Per course the order is: the open decisions, then ``ingest``, ``appunti``, ``sintesi``, ``integra``, then
    ``dispensa``, ``figure``, ``esami`` and the builds. One step covers all the lectures of a stage, and one
    export step at the end covers every course whose PDFs differ from the export. ``calibra`` is never
    planned: it costs hours of model time and is proposed, not started. A course in the archive (no new
    recordings) gets no lecture steps. Two transcripts of a recording that disagree are an open decision
    and keep the lecture out of the steps that read the transcript.

    Args:
        root: Repository root.
        corsi: The courses to plan, in the order their steps run.
        voci: The entries of ``studio.py stato`` for those courses.
        repo: Repository configuration, whose price per minute prices transcription.

    Raises:
        ValueError: If the scripts of the skills cannot be loaded (the notes' folders come from them) or
            the cost table is malformed; the plan is not built rather than built without its gates.
    """
    try:
        regole = carica_regole(root)
    except Exception as errore:  # noqa: BLE001 - the scripts are the skills' code, any failure to load stops the plan
        raise ValueError(MOTIVO_SCRIPT_NON_CARICABILI.format(tipo=type(errore).__name__, dettaglio=errore)) from errore
    costruttore = _Costruttore(root, repo, regole)
    passi = [passo for corso in corsi
             for passo in _passi_del_corso(costruttore, corso, [voce for voce in voci if voce.corso == corso.id])]
    passi.extend(_passo_export(costruttore, corsi, voci))
    return passi


def salva(passi: Sequence[Passo], cartella: Path) -> None:
    """Write the plan to ``cartella/piano.json``, creating the folder; the file holds a whole plan or the previous one.

    The file is a JSON list with one object per step, as ``dataclasses.asdict`` gives them, with each
    ``Path`` written as text, so ``carica`` returns equal steps.

    Raises:
        OSError: If the folder cannot be written.
    """
    cartella.mkdir(parents=True, exist_ok=True)
    testo = json.dumps([asdict(passo) for passo in passi], default=_come_testo_json, ensure_ascii=False,
                       indent=INDENTAZIONE_JSON)
    scrivi_atomico(cartella / FILE_PIANO, testo)


def carica(cartella: Path) -> List[Passo]:
    """Read ``cartella/piano.json`` as untrusted input and return its steps.

    Raises:
        PianoNonValido: If the file is missing, a link out of the folder, not a plain file, too large, not
            UTF-8, not JSON, not a list of steps of the shape ``salva`` writes (an unknown or missing key,
            a value of the wrong kind, an id or a code that is not valid, a step with both a command and a
            skill, a repeated id or code); the message names the file and the step.
    """
    file = cartella / FILE_PIANO
    contenuto = _leggi_json(cartella, file)
    if not isinstance(contenuto, list):
        raise PianoNonValido(f"{file}: deve contenere un elenco di passi")
    passi = [_passo_da_json(grezzo, f"{file}: passo {numero}") for numero, grezzo in enumerate(contenuto, start=1)]
    if len({passo.id for passo in passi}) != len(passi):
        raise PianoNonValido(f"{file}: id ripetuto in piu' passi")
    if len({passo.codice for passo in passi}) != len(passi):
        raise PianoNonValido(f"{file}: codice ripetuto in piu' passi")
    return passi


def _come_testo_json(valore: object) -> str:
    """Write a path as text in ``json.dumps``; any other object that is not JSON is a bug, not something to hide."""
    if isinstance(valore, PurePath):
        return valore.as_posix()
    raise TypeError(f"non serializzabile: {type(valore).__name__}")


def _leggi_json(cartella: Path, file: Path) -> Any:
    """Read and parse ``file``, which must be a plain UTF-8 file inside ``cartella``."""
    righe, problema = lettura.leggi_righe_del_repo(cartella, file, ERRORE)
    if problema is not None:
        raise PianoNonValido(f"{file}: {problema.message}")
    try:
        return json.loads(lettura.A_CAPO.join(righe))
    except (ValueError, RecursionError):
        raise PianoNonValido(f"{file}: non e' JSON valido") from None


def _come_testo(valore: Any) -> str:
    """Return ``valore`` if it is text, else raise ``ValueError``."""
    if not isinstance(valore, str):
        raise ValueError("ci si aspetta un testo")
    return valore


def _come_testo_o_nullo(valore: Any) -> Optional[str]:
    """Return ``valore`` if it is text or ``None``, else raise ``ValueError``."""
    return None if valore is None else _come_testo(valore)


def _come_elenco_di_testi(valore: Any) -> Tuple[str, ...]:
    """Return a JSON list of text as a tuple, else raise ``ValueError``."""
    if not isinstance(valore, list):
        raise ValueError("ci si aspetta un elenco")
    return tuple(_come_testo(elemento) for elemento in valore)


def _come_comando(valore: Any) -> Optional[Tuple[str, ...]]:
    """Return a JSON list of text as a tuple, ``None`` for ``null``, else raise ``ValueError``."""
    return None if valore is None else _come_elenco_di_testi(valore)


def _come_intero(valore: Any) -> int:
    """Return ``valore`` if it is a whole number of at least zero (not a boolean), else raise ``ValueError``."""
    if isinstance(valore, bool) or not isinstance(valore, int) or valore < 0:
        raise ValueError("ci si aspetta un intero non negativo")
    return valore


def _come_numero(valore: Any) -> float:
    """Return ``valore`` as a float if it is a number of at least zero (not a boolean), else raise ``ValueError``."""
    if isinstance(valore, bool) or not isinstance(valore, (int, float)) or valore < 0:
        raise ValueError("ci si aspetta un numero non negativo")
    return float(valore)


def _come_oggetto(valore: Any, convertitori: Mapping[str, Callable[[Any], Any]]) -> Dict[str, Any]:
    """Convert a JSON object that has exactly the keys of ``convertitori``, each with its converter."""
    if not isinstance(valore, dict) or set(valore) != set(convertitori):
        raise ValueError(f"chiavi attese: {', '.join(convertitori)}")
    return {nome: converti(valore[nome]) for nome, converti in convertitori.items()}


def _come_percorso(valore: Any) -> Path:
    """Return a JSON text as a path, else raise ``ValueError``."""
    return Path(_come_testo(valore))


_CONVERTITORI_SCRITTURA: Dict[str, Callable[[Any], Any]] = {"percorso": _come_percorso, "tipo": _come_testo}
_CONVERTITORI_STIMA: Dict[str, Callable[[Any], Any]] = {"token": _come_intero, "dollari": _come_numero}


def _come_scritture(valore: Any) -> Tuple[Scrittura, ...]:
    """Return a JSON list of ``{percorso, tipo}`` objects as ``Scrittura`` values, else raise ``ValueError``."""
    if not isinstance(valore, list):
        raise ValueError("ci si aspetta un elenco")
    return tuple(Scrittura(**_come_oggetto(elemento, _CONVERTITORI_SCRITTURA)) for elemento in valore)


def _come_stima(valore: Any) -> Stima:
    """Return a JSON ``{token, dollari}`` object as a ``Stima``, else raise ``ValueError``."""
    return Stima(**_come_oggetto(valore, _CONVERTITORI_STIMA))


_CONVERTITORI_PASSO: Dict[str, Callable[[Any], Any]] = {
    "id": _come_testo, "corso": _come_testo, "fase": _come_testo, "descrizione": _come_testo,
    "scritture": _come_scritture, "stima": _come_stima, "comando": _come_comando, "skill": _come_testo_o_nullo,
    "cancelli": _come_elenco_di_testi, "codice": _come_testo,
}


def _passo_da_json(grezzo: Any, dove: str) -> Passo:
    """Build a ``Passo`` from one element of ``piano.json``, or raise ``PianoNonValido`` naming ``dove``."""
    try:
        return Passo(**_come_oggetto(grezzo, _CONVERTITORI_PASSO))
    except (ValueError, TypeError) as errore:
        raise PianoNonValido(f"{dove}: {errore}") from None


@dataclass(frozen=True)
class _Lavoro:
    """The words and minutes a step reads, and the files it may write, for the pricing and the gates."""

    parole: int = 0
    minuti: float = 0.0
    scritture: Tuple[Scrittura, ...] = ()


class _Costruttore:
    """Builds the steps of one plan, drawing each approval code so that no two steps share one."""

    def __init__(self, root: Path, repo: RepoConfig, regole: RegoleSkill) -> None:
        self.root = root
        self.repo = repo
        self.regole = regole
        # Read once: every step of the plan is priced from the same ledger.
        self._storia = leggi_registro(root)
        self._codici: Set[str] = set()

    def passo(self, id_passo: str, corso: str, fase: str, descrizione: str, *, lavoro: _Lavoro = _Lavoro(),
              comando: Optional[Tuple[str, ...]] = None, skill: Optional[str] = None) -> Passo:
        """Return the step with its cost, its gates and a new approval code."""
        codice = genera_codice(self._codici)
        self._codici.add(codice)
        return Passo(id=id_passo, corso=corso, fase=fase, descrizione=descrizione, scritture=lavoro.scritture,
                     stima=self._stima(fase, lavoro, comando, skill), comando=comando, skill=skill,
                     cancelli=self._etichette(fase, lavoro), codice=codice)

    def _stima(self, fase: str, lavoro: _Lavoro, comando: Optional[Tuple[str, ...]], skill: Optional[str]) -> Stima:
        """Price the step; an open decision costs nothing."""
        if comando is None and skill is None:
            return STIMA_NULLA
        return stima(fase, parole=lavoro.parole, minuti=lavoro.minuti, repo=self.repo, registro_voci=self._storia)

    @staticmethod
    def _etichette(fase: str, lavoro: _Lavoro) -> Tuple[str, ...]:
        """Name the gates the step is expected to meet, for the printed plan."""
        if fase == FASE_EXPORT:
            return (CANCELLO_G3,)
        return (CANCELLO_G2,) if lavoro.scritture else ()


def _pezzo_di_id(testo: str) -> str:
    """Return ``testo`` as a piece of a step id: lower case, with every other run of characters made one ``-``."""
    pezzo = CARATTERI_NON_AMMESSI_NELL_ID.sub(SOSTITUTO_ID, testo.lower()).strip(SOSTITUTO_ID)
    return pezzo or ID_PASSO_SENZA_NOME


def _id_del_passo(*pezzi: str) -> str:
    """Join the pieces of a step id."""
    return SEPARATORE_ID.join(_pezzo_di_id(pezzo) for pezzo in pezzi)


def _come_relativo(root: Path, percorsi: Sequence[Path], tipo: str) -> Tuple[Scrittura, ...]:
    """Return ``percorsi`` as writes of ``tipo``, the paths relative to ``root``."""
    return tuple(Scrittura(percorso.relative_to(root), tipo) for percorso in percorsi)


def _passi_del_corso(costruttore: _Costruttore, corso: Corso, voci: Sequence[Voce]) -> List[Passo]:
    """Return the steps of one course, in the order they run."""
    da_fare = [voce for voce in voci if voce.stato != FATTO]
    in_disaccordo = {voce.chiave for voce in da_fare if voce.motivo == MOTIVO_TRASCRIZIONI_IN_DISACCORDO}
    passi = [_passo_decisione(costruttore, corso, voce) for voce in da_fare
             if voce.fase == FASE_INGEST and voce.chiave in in_disaccordo]
    misuratore = Misuratore(costruttore.root, corso, costruttore.regole)
    da_appunti = corso.dispensa_fonte == FONTE_APPUNTI
    if corso.registrazioni_stato != costruttore.regole.stato_archivio:
        fasi = tuple(fase for fase in FASI_LEZIONE if not (da_appunti and fase == FASE_INTEGRA))
        lezioni = [voce for voce in da_fare if voce.fase in fasi and voce.chiave not in in_disaccordo]
        passi.extend(_passi_delle_lezioni(costruttore, corso, misuratore, lezioni))
    passi.extend(_passi_del_corso_intero(costruttore, corso, misuratore, da_fare))
    return passi


def _passo_decisione(costruttore: _Costruttore, corso: Corso, voce: Voce) -> Passo:
    """Return the open decision about two transcripts that disagree, with both options and the safe default."""
    domanda = f"Quale trascrizione tenere per la lezione {voce.chiave} di {corso.id}?"
    righe = [domanda, *voce.avvisi, f"A (predefinita): {OPZIONE_TRASCRIZIONE_TRACCIATA}",
             f"B: {OPZIONE_ALTRA_TRASCRIZIONE}"]
    return costruttore.passo(_id_del_passo("decisione", corso.id, voce.chiave), corso.id, FASE_INGEST,
                             SEPARATORE_RIGHE.join(righe))


def _passi_delle_lezioni(costruttore: _Costruttore, corso: Corso, misuratore: Misuratore,
                         voci: Sequence[Voce]) -> List[Passo]:
    """Return the steps of the four lecture stages that have something to do."""
    passi: List[Passo] = []
    da_trascrivere = [voce.chiave for voce in voci if voce.fase == FASE_INGEST
                      and misuratore.ha_registrazioni_proprie(voce.chiave)]
    if da_trascrivere:
        passi.append(_passo_ingest(costruttore, corso, misuratore, da_trascrivere))
    for fase, skill in ((FASE_APPUNTI, SKILL_APPUNTI), (FASE_SINTESI, SKILL_APPUNTI), (FASE_INTEGRA, SKILL_INTEGRA)):
        della_fase = [voce for voce in voci if voce.fase == fase]
        if della_fase:
            passi.append(_passo_di_lezioni(costruttore, corso, misuratore, fase, skill, della_fase))
    return passi


def _passo_ingest(costruttore: _Costruttore, corso: Corso, misuratore: Misuratore, chiavi: Sequence[str]) -> Passo:
    """Return the transcription of the recordings that wait for one.

    ``ingest.py run`` works on every course, so a later ingest step of the same plan may find nothing left.
    """
    registrazioni = misuratore.registrazioni(chiavi)
    descrizione = f"trascrizione di {len(chiavi)} registrazioni ({elenca(list(chiavi))})"
    if registrazioni.non_misurate:
        descrizione += f"; durata non misurabile per {registrazioni.non_misurate}: costo sottostimato"
    return costruttore.passo(_id_del_passo(FASE_INGEST, corso.id), corso.id, FASE_INGEST, descrizione,
                             lavoro=_Lavoro(minuti=registrazioni.minuti),
                             comando=(INTERPRETE, SCRIPT_INGEST, SOTTOCOMANDO_INGEST))


def _passo_di_lezioni(costruttore: _Costruttore, corso: Corso, misuratore: Misuratore, fase: str, skill: str,
                      voci: Sequence[Voce]) -> Passo:
    """Return the step of one lecture stage (appunti, sintesi or integra) for the lectures in ``voci``."""
    chiavi = [voce.chiave for voce in voci]
    stantie = [voce.chiave for voce in voci if voce.stato == STANTIO]
    descrizione = f"{fase} di {len(chiavi)} lezioni ({elenca(chiavi)}), da fare con la skill {skill}"
    return costruttore.passo(_id_del_passo(fase, corso.id), corso.id, fase, descrizione,
                             lavoro=_lavoro_delle_lezioni(costruttore, misuratore, fase, chiavi, stantie), skill=skill)


def _lavoro_delle_lezioni(costruttore: _Costruttore, misuratore: Misuratore, fase: str, chiavi: Sequence[str],
                          stantie: Sequence[str]) -> _Lavoro:
    """Measure what a lecture stage reads and name the notes it may overwrite.

    A stale note is rewritten whole. Integration only edits the note it merges and the chapters of the
    handout, so those are patches. A note that does not exist yet has no name to list and cannot be lost.
    """
    root, regole = costruttore.root, costruttore.regole
    if fase == FASE_APPUNTI:
        note = misuratore.note_della_data(regole.cartella_appunti, stantie)
        return _Lavoro(misuratore.parole_trascrizioni(chiavi), scritture=_come_relativo(root, note, TIPO_RISCRITTURA))
    if fase == FASE_SINTESI:
        note = misuratore.note_della_data(regole.cartella_sintetici, stantie)
        parole = misuratore.parole_note(regole.cartella_appunti, chiavi)
        return _Lavoro(parole, scritture=_come_relativo(root, note, TIPO_RISCRITTURA))
    note = [*misuratore.note_della_data(regole.cartella_appunti, chiavi), *misuratore.capitoli()]
    return _Lavoro(misuratore.parole_note(regole.cartella_appunti, chiavi), scritture=_come_relativo(root, note, TIPO_PATCH))


def _passi_del_corso_intero(costruttore: _Costruttore, corso: Corso, misuratore: Misuratore,
                            da_fare: Sequence[Voce]) -> List[Passo]:
    """Return the steps of dispensa, figure, esami and the builds of one course."""
    chiavi = {fase: [voce.chiave for voce in da_fare if voce.fase == fase] for fase in
              (FASE_DISPENSA, FASE_FIGURE, FASE_ESAMI, FASE_BUILD)}
    passi: List[Passo] = []
    if chiavi[FASE_DISPENSA]:
        passi.append(_passo_dispensa(costruttore, corso, misuratore, da_fare))
    if chiavi[FASE_FIGURE] and corso.dispensa_fonte != FONTE_APPUNTI:
        passi.append(_passo_della_skill(costruttore, corso, FASE_FIGURE, SKILL_DISPENSA, "figure da disegnare"))
    if chiavi[FASE_ESAMI]:
        passi.append(_passo_della_skill(costruttore, corso, FASE_ESAMI, SKILL_ESAMI,
                                        f"esami da preparare ({elenca(chiavi[FASE_ESAMI])})"))
    passi.extend(_passi_di_build(costruttore, corso, chiavi[FASE_BUILD]))
    return passi


def _passo_della_skill(costruttore: _Costruttore, corso: Corso, fase: str, skill: str, cosa: str) -> Passo:
    """Return a step of a course stage that the main session runs with ``skill``."""
    return costruttore.passo(_id_del_passo(fase, corso.id), corso.id, fase, f"{cosa}, da fare con la skill {skill}",
                             lavoro=_Lavoro(), skill=skill)


def _passo_dispensa(costruttore: _Costruttore, corso: Corso, misuratore: Misuratore, da_fare: Sequence[Voce]) -> Passo:
    """Return the writing of the handout: chapters to patch when the slides changed, none to patch when it has none yet.

    The cost scales with the target size of the handout, ``pagine_testo`` pages of ``parole_per_pagina`` words.
    """
    stantia = any(voce.fase == FASE_DISPENSA and voce.stato == STANTIO for voce in da_fare)
    capitoli = misuratore.capitoli() if stantia else []
    parole = corso.pagine_testo * corso.parole_per_pagina.seme if corso.pagine_testo and corso.parole_per_pagina else 0
    descrizione = f"dispensa da scrivere o aggiornare, da fare con la skill {SKILL_DISPENSA}"
    return costruttore.passo(_id_del_passo(FASE_DISPENSA, corso.id), corso.id, FASE_DISPENSA, descrizione,
                             lavoro=_Lavoro(parole, scritture=_come_relativo(costruttore.root, capitoli, TIPO_PATCH)),
                             skill=SKILL_DISPENSA)


def _passi_di_build(costruttore: _Costruttore, corso: Corso, chiavi: Sequence[str]) -> List[Passo]:
    """Return the build of the handout and the build of the exam PDFs, whichever are missing or stale."""
    passi: List[Passo] = []
    if CHIAVE_DISPENSA in chiavi and corso.obsidian:
        comando = (INTERPRETE, SCRIPT_BUILD, OPZIONE_SOGGETTO_BUILD, corso.obsidian)
        if corso.dispensa_fonte == FONTE_APPUNTI:
            # Without it the build prints the ``appunti:<id>`` of every chapter as a source file under it.
            comando = (*comando, OPZIONE_SENZA_FONTI_BUILD)
        passi.append(costruttore.passo(_id_del_passo(FASE_BUILD, corso.id, CHIAVE_DISPENSA), corso.id, FASE_BUILD,
                                       "compilazione del PDF della dispensa", comando=comando))
    prodotti = [chiave for chiave in chiavi if chiave != CHIAVE_DISPENSA]
    if prodotti:
        comando = (INTERPRETE, SCRIPT_BUILD_ESAMI, OPZIONE_CORSO_BUILD_ESAMI, corso.id, OPZIONE_TUTTO_BUILD_ESAMI)
        passi.append(costruttore.passo(_id_del_passo(FASE_BUILD, corso.id, FASE_ESAMI), corso.id, FASE_BUILD,
                                       f"compilazione dei PDF degli esami ({elenca(prodotti)})", comando=comando))
    return passi


def _passo_export(costruttore: _Costruttore, corsi: Sequence[Corso], voci: Sequence[Voce]) -> List[Passo]:
    """Return the single export step, or none when no course needs it or the export folder is not on this machine.

    ``export_github.py`` rebuilds the export of every course, so there is one step for the plan. It is
    ledgered under the first course that needs it.
    """
    ordine = [corso.id for corso in corsi]
    da_esportare = sorted({voce.corso for voce in voci if voce.fase == FASE_EXPORT and voce.stato != FATTO
                           and voce.motivo != MOTIVO_EXPORT_NON_DISPONIBILE and voce.corso in ordine},
                          key=ordine.index)
    if not da_esportare:
        return []
    descrizione = f"export per il repository pubblico dei corsi: {', '.join(da_esportare)}"
    return [costruttore.passo(ID_PASSO_EXPORT, da_esportare[0], FASE_EXPORT, descrizione,
                              comando=(INTERPRETE, SCRIPT_EXPORT))]
