"""The scenario files of the evaluation runner: loading, validating and selecting them (design §5.8).

A scenario is a real mistake of the past, rebuilt from git history in ``lib/studiolib/tests/fixtures/scenari/<id>/``,
and the plugin agent that should catch it (``evals/scenari/<id>.json``). Nothing here starts ``claude``: this module
only decides which scenarios may run, and ``valutazione_scenari`` runs them.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .testo import leggi_testo, stampabile
from .valutazione_comune import (CARATTERI_DELLA_CODA, ERRORE_USO, MOTIVO_NOME, NOME_VALIDO, OPZIONE_BUDGET,
                                 SUFFISSO_JSON, controlla_scratch, motivo_non_positivo)

INSIEME_PER_MODIFICA = "per-modifica"
INSIEME_RILASCIO = "rilascio"
INSIEMI = (INSIEME_PER_MODIFICA, INSIEME_RILASCIO)
# Read-only tools, so a scenario can read the fixture and the plugin's references but not write anything; the agent
# of a scenario may need more (the web) and says so in its file. No Agent tool: the agent is the main agent of the
# session, and the Agent tool would run it in the background and end the turn before the answer arrives.
STRUMENTI_BASE = ("Read", "Bash(grep *)", "Bash(ls *)", "Bash(wc *)")
# The scenario field ``strumenti`` widens what a nested session may do, so only these names pass: the base tools,
# the search tools, the Skill tool, and the two web tools that the scenarios of the shipped plugin need.
# Tools that write files stay out (Write, Edit, and bare Bash, which can redirect into any file): add a name here
# only together with a scenario that needs it.
STRUMENTI_AGGIUNTIVI_AMMESSI = ("Grep", "Glob", "Skill", "WebSearch", "WebFetch")
STRUMENTI_AMMESSI = frozenset((*STRUMENTI_BASE, *STRUMENTI_AGGIUNTIVI_AMMESSI))

CARTELLA_SCENARI = Path("evals") / "scenari"
CARTELLA_INPUT = "input"

CAMPO_FIXTURE = "fixture"
CAMPO_AGENTE = "agente"
CAMPO_COMPITO = "compito"
CAMPO_ATTESO = "atteso"
CAMPO_STRUMENTI = "strumenti"
CAMPO_INSIEME = "insieme"
CAMPO_DESCRIZIONE = "descrizione"
CAMPO_DA_TROVARE = "da-trovare"
CAMPI_OBBLIGATORI = (CAMPO_FIXTURE, CAMPO_AGENTE, CAMPO_COMPITO, CAMPO_ATTESO)
CAMPI_DELLA_RIGA_DI_COMANDO = (CAMPO_AGENTE, CAMPO_COMPITO)
PREFISSO_OPZIONE = "-"

MOTIVO_SCENARIO_ASSENTE = "scenario sconosciuto: manca {file}"
MOTIVO_JSON = "{file} non e' un JSON valido ({errore})"
MOTIVO_FORMA = "{file} non e' un oggetto JSON"
MOTIVO_CAMPO = "{file}: manca il campo «{campo}»"
MOTIVO_ATTESO = "{file}: il campo «atteso» deve essere un elenco non vuoto di stringhe"
MOTIVO_ATTESO_VUOTO = ("{file}: la voce {posizione} del campo «atteso» e' vuota («{voce}»): una voce vuota e' "
                       "contenuta in ogni risposta")
MOTIVO_STRUMENTI = "{file}: il campo «strumenti» deve essere un elenco di nomi di strumenti, stringhe non vuote"
MOTIVO_STRUMENTO_NON_AMMESSO = ("{file}: lo strumento «{strumento}» del campo «strumenti» non e' ammesso: "
                                "ammessi {ammessi}")
MOTIVO_TESTO_DELLA_RIGA = ("{file}: il campo «{campo}» deve essere un testo non vuoto che non comincia con un "
                           "trattino: la riga di comando di claude lo leggerebbe come un'opzione")
MOTIVO_FIXTURE_FUORI = "{file}: il campo «fixture» deve essere un percorso relativo dentro il plugin"
MOTIVO_DA_TROVARE = "scenario da trovare, non ricostruibile dalla storia: {motivo}"
MOTIVO_FIXTURE_MANCANTE = "manca la fixture «{fixture}»: nessun file in {cartella}/"
MOTIVO_INSIEME = "insieme «{insieme}» sconosciuto: scegli tra {insiemi}"
MOTIVO_NIENTE_DA_FARE = "indica almeno un id di scenario o --insieme"
MOTIVO_INSIEME_VUOTO = "l'insieme «{insieme}» non contiene nessuno scenario: non c'e' niente da eseguire"
RIFIUTO = "RIFIUTATO {id}: {motivo}"


class ScenarioNonValido(ValueError):
    """A scenario file that cannot be used; the message says which and why, in Italian."""


@dataclass(frozen=True)
class Scenario:
    """One scenario file.

    Attributes:
        id: Name of the file without its suffix.
        descrizione: What the scenario reproduces, for the reader.
        insieme: ``per-modifica`` or ``rilascio``, the set that runs it.
        fixture: Absolute folder of the fixture; only its ``input/`` is shown to the agent.
        agente: Plugin agent that runs the run as its main agent (``--agent``), ``studio:<nome>``.
        compito: Brief given to the agent as the prompt; ``{PLUGIN}`` stands for the plugin folder.
        atteso: Strings that every run's answer must contain.
        strumenti: Tools to allow in addition to ``STRUMENTI_BASE``.
        da_trovare: Why the scenario cannot run, or ``None`` when it can.
    """

    id: str
    descrizione: str
    insieme: str
    fixture: Path
    agente: str
    compito: str
    atteso: Tuple[str, ...]
    strumenti: Tuple[str, ...]
    da_trovare: Optional[str]


def leggi_json_dello_scenario(percorso: Path) -> Dict[str, Any]:
    """Return the JSON object in a scenario file.

    Raises:
        ScenarioNonValido: If the file is missing, is not JSON or is not an object.
    """
    # The name comes from a directory listing when the caller is ``scenari_dell_insieme``, so it is not a checked id.
    nome = f"{CARTELLA_SCENARI.as_posix()}/{stampabile(percorso.name)}"
    try:
        dati = json.loads(leggi_testo(percorso))
    except FileNotFoundError:
        raise ScenarioNonValido(MOTIVO_SCENARIO_ASSENTE.format(file=nome)) from None
    except (OSError, ValueError) as errore:
        raise ScenarioNonValido(MOTIVO_JSON.format(file=nome, errore=type(errore).__name__)) from None
    if not isinstance(dati, dict):
        raise ScenarioNonValido(MOTIVO_FORMA.format(file=nome))
    return dati


def controlla_strumenti(nome: str, dati: Dict[str, Any]) -> None:
    """Raise ``ScenarioNonValido`` unless the ``strumenti`` field, when present, lists only allowed tool names.

    A string would otherwise be split into letters for ``--allowedTools``, a number would crash a run after earlier
    scenarios had spent money, and an unknown name would give the nested session a tool nobody reviewed.
    """
    if CAMPO_STRUMENTI not in dati:
        return
    strumenti = dati[CAMPO_STRUMENTI]
    if not (isinstance(strumenti, list) and all(isinstance(voce, str) and voce.strip() for voce in strumenti)):
        raise ScenarioNonValido(MOTIVO_STRUMENTI.format(file=nome))
    for strumento in strumenti:
        if strumento not in STRUMENTI_AMMESSI:
            raise ScenarioNonValido(MOTIVO_STRUMENTO_NON_AMMESSO.format(
                file=nome, strumento=stampabile(strumento[:CARATTERI_DELLA_CODA]),
                ammessi=", ".join(sorted(STRUMENTI_AMMESSI))))


def controlla_testi_della_riga_di_comando(nome: str, dati: Dict[str, Any]) -> None:
    """Raise ``ScenarioNonValido`` unless ``agente`` and ``compito`` are text that cannot pass for an option.

    The task is the word after ``-p`` and the agent follows ``--agent``: a leading dash would let a scenario file add an
    option of its own (``--dangerously-skip-permissions``, a wider ``--allowedTools``) to the narrow command line.
    """
    for campo in CAMPI_DELLA_RIGA_DI_COMANDO:
        valore = dati[campo]
        if not isinstance(valore, str) or valore.lstrip().startswith(PREFISSO_OPZIONE) or not valore.strip():
            raise ScenarioNonValido(MOTIVO_TESTO_DELLA_RIGA.format(file=nome, campo=campo))


def controlla_atteso(nome: str, dati: Dict[str, Any]) -> None:
    """Raise ``ScenarioNonValido`` unless ``atteso`` is a non-empty list of strings that hold something to look for.

    A blank string is contained in every answer once white space is collapsed, so an entry like that would let a run
    that found nothing pass.
    """
    atteso = dati[CAMPO_ATTESO]
    if not (isinstance(atteso, list) and atteso and all(isinstance(voce, str) for voce in atteso)):
        raise ScenarioNonValido(MOTIVO_ATTESO.format(file=nome))
    for posizione, voce in enumerate(atteso, start=1):
        if not voce.strip():
            raise ScenarioNonValido(MOTIVO_ATTESO_VUOTO.format(
                file=nome, posizione=posizione, voce=stampabile(voce[:CARATTERI_DELLA_CODA])))


def controlla_campi(nome: str, dati: Dict[str, Any]) -> None:
    """Raise ``ScenarioNonValido`` unless ``dati`` has the fields a runnable scenario needs, well formed."""
    for campo in CAMPI_OBBLIGATORI:
        if campo not in dati:
            raise ScenarioNonValido(MOTIVO_CAMPO.format(file=nome, campo=campo))
    controlla_atteso(nome, dati)
    controlla_testi_della_riga_di_comando(nome, dati)
    controlla_strumenti(nome, dati)
    fixture = Path(str(dati[CAMPO_FIXTURE]))
    if fixture.is_absolute() or ".." in fixture.parts:
        raise ScenarioNonValido(MOTIVO_FIXTURE_FUORI.format(file=nome))


def voci_del_campo(dati: Dict[str, Any], campo: str) -> Tuple[str, ...]:
    """Return the entries of the list in ``campo`` as strings, or ``()`` when the field is missing or no list.

    A scenario marked ``da-trovare`` never runs and its fields are not checked, so they must not be able to crash
    the load; for a runnable scenario ``controlla_campi`` has already made them lists of strings.
    """
    valore = dati.get(campo)
    return tuple(str(voce) for voce in valore) if isinstance(valore, list) else ()


def carica_scenario(plugin: Path, scenario_id: str) -> Scenario:
    """Load ``evals/scenari/<scenario_id>.json`` of ``plugin``.

    A scenario marked ``da-trovare`` need not have the other fields: it is loaded so it can be refused with its reason.

    Raises:
        ScenarioNonValido: If the id is not a plain name, the file is missing or malformed, or a field is lacking.
    """
    if not NOME_VALIDO.fullmatch(scenario_id):
        raise ScenarioNonValido(MOTIVO_NOME.format(nome=stampabile(scenario_id)))
    nome = f"{CARTELLA_SCENARI.as_posix()}/{scenario_id}{SUFFISSO_JSON}"
    dati = leggi_json_dello_scenario(plugin / CARTELLA_SCENARI / f"{scenario_id}{SUFFISSO_JSON}")
    da_trovare = dati.get(CAMPO_DA_TROVARE)
    if da_trovare is None:
        controlla_campi(nome, dati)
    return Scenario(
        id=scenario_id, descrizione=str(dati.get(CAMPO_DESCRIZIONE, "")), insieme=str(dati.get(CAMPO_INSIEME, "")),
        fixture=plugin / str(dati.get(CAMPO_FIXTURE, "")), agente=str(dati.get(CAMPO_AGENTE, "")),
        compito=str(dati.get(CAMPO_COMPITO, "")), atteso=voci_del_campo(dati, CAMPO_ATTESO),
        strumenti=voci_del_campo(dati, CAMPO_STRUMENTI), da_trovare=None if da_trovare is None else str(da_trovare))


def scenari_dell_insieme(plugin: Path, insieme: str) -> List[str]:
    """Return the ids, sorted, of the scenario files of ``plugin`` whose ``insieme`` field is ``insieme``.

    Raises:
        ScenarioNonValido: If one of the scenario files is not valid JSON.
    """
    ids = []
    for percorso in sorted((plugin / CARTELLA_SCENARI).glob(f"*{SUFFISSO_JSON}")):
        if leggi_json_dello_scenario(percorso).get(CAMPO_INSIEME) == insieme:
            ids.append(percorso.stem)
    return ids


def motivo_di_rifiuto(scenario: Scenario) -> Optional[str]:
    """Return why ``scenario`` must not run (marked ``da-trovare``, or no file under its ``input/``), else ``None``."""
    if scenario.da_trovare is not None:
        return MOTIVO_DA_TROVARE.format(motivo=stampabile(scenario.da_trovare))
    cartella = scenario.fixture / CARTELLA_INPUT
    if not any(percorso.is_file() for percorso in cartella.rglob("*")):
        return MOTIVO_FIXTURE_MANCANTE.format(fixture=stampabile(scenario.fixture.name), cartella=CARTELLA_INPUT)
    return None


def ids_della_richiesta(plugin: Path, argomenti: argparse.Namespace) -> Tuple[List[str], List[str]]:
    """Return the scenario ids the arguments name (ids first, then the set) and the refusals found listing them.

    A set that adds no scenario to an otherwise empty selection is refused: running it would report ``0 su 0`` as a
    success. Ids given next to such a set still run.
    """
    ids: List[str] = list(argomenti.id)
    if not argomenti.insieme:
        return ids, []
    try:
        ids += scenari_dell_insieme(plugin, argomenti.insieme)
    except ScenarioNonValido as errore:
        return ids, [ERRORE_USO.format(motivo=errore)]
    if not ids:
        return ids, [ERRORE_USO.format(motivo=MOTIVO_INSIEME_VUOTO.format(insieme=stampabile(argomenti.insieme)))]
    return ids, []


def raccogli_scenari(plugin: Path, argomenti: argparse.Namespace) -> Tuple[List[Scenario], List[str]]:
    """Load the scenarios the arguments name (ids first, then the set) and return them with the refusals found.

    A refusal is a line ready to print: the scenario could not be loaded, is marked ``da-trovare`` or lacks its fixture,
    or the set asked for holds no scenario at all.
    """
    ids, rifiuti = ids_della_richiesta(plugin, argomenti)
    scenari: List[Scenario] = []
    for scenario_id in dict.fromkeys(ids):
        try:
            scenario = carica_scenario(plugin, scenario_id)
        except ScenarioNonValido as errore:
            rifiuti.append(RIFIUTO.format(id=stampabile(scenario_id), motivo=errore))
            continue
        motivo = motivo_di_rifiuto(scenario)
        if motivo is None:
            scenari.append(scenario)
        else:
            rifiuti.append(RIFIUTO.format(id=stampabile(scenario_id), motivo=motivo))
    return scenari, rifiuti


def rifiuto_della_richiesta(argomenti: argparse.Namespace, plugin: Path) -> Optional[str]:
    """Return why the scenario request is wrong (unsafe scratch, no budget, unknown set, nothing asked), or ``None``."""
    motivo = controlla_scratch(argomenti.scratch, plugin) or motivo_non_positivo(
        {OPZIONE_BUDGET: argomenti.max_budget_usd})
    if motivo is not None:
        return motivo
    if argomenti.insieme is not None and argomenti.insieme not in INSIEMI:
        return MOTIVO_INSIEME.format(insieme=stampabile(argomenti.insieme), insiemi=", ".join(INSIEMI))
    if not (argomenti.id or argomenti.insieme):
        return MOTIVO_NIENTE_DA_FARE
    return None
