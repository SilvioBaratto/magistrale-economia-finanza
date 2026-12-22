"""The scenario half of the evaluation runner: ``scenario <id>...`` (design §5.8).

Each scenario of ``evals/scenari/<id>.json`` runs twice, from a new empty folder under the scratch base holding only a
copy of the fixture's ``input/``, and passes only if both final answers contain every ``atteso`` string (compared
without case and with white space collapsed). A file the agent wrote is never searched. Which scenarios may run is
decided by ``valutazione_definizioni``.

The agent of a scenario is the main agent of the session (``claude -p <task> --agent studio:<nome>``), never started
through the Agent tool: for a long run (web research) that tool runs the agent in the background and the session ends
its turn saying the agent has not answered yet, so the run measures nothing.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from . import piattaforma
from .testo import stampabile
from .valutazione_comune import (CARATTERI_DELLA_CODA, CODIFICA, ERRORE_USO, ERRORI_DECODIFICA, EXIT_ERRORE, EXIT_OK,
                                 EXIT_USO, MOTIVO_CLAUDE_ASSENTE, NOME_CLAUDE, coda_del_testo, motivo_senza_claude,
                                 prepara_scratch)
from .valutazione_definizioni import (CARTELLA_INPUT, STRUMENTI_BASE, Scenario, raccogli_scenari,
                                      rifiuto_della_richiesta)

RUN_PER_SCENARIO = 2
PREFISSO_CORSA = "valuta-corsa-"
BUDGET_PER_CORSA_USD = 2.0
TIMEOUT_ESECUZIONE_SECONDI = 900
SEGNAPOSTO_PLUGIN = "{PLUGIN}"
SEPARATORE_MIGLIAIA = "."
SEPARATORE_DECIMALI = ","

CAMPI_TOKEN_PER_MODELLO = ("inputTokens", "outputTokens", "cacheReadInputTokens", "cacheCreationInputTokens")
CAMPI_TOKEN_DELLA_SESSIONE = ("input_tokens", "output_tokens", "cache_read_input_tokens",
                              "cache_creation_input_tokens")

ERRORE_CARTELLA_DI_LAVORO = "cartella di lavoro non creata: {errore}"
ERRORE_COPIA = "copia della fixture non riuscita: {errore}"
ERRORE_NON_AVVIATO = "claude non si avvia: {errore}"
ERRORE_TIMEOUT = "scaduto: nessuna risposta dopo {secondi} s"
ERRORE_USCITA = "claude e' uscito con codice {codice}: {coda}"
ERRORE_NON_JSON = "la risposta di claude non e' un JSON"
ERRORE_NEL_RISULTATO = "il risultato segnala un errore: {testo}"
ERRORE_SENZA_RISPOSTA = "il risultato non contiene la risposta"
AVVISO_PULIZIA = "la cartella di lavoro «{cartella}» non si cancella ({errore}): cancellala a mano"
AVVISO_DELLA_CORSA = "avviso, {id} corsa {numero}: {avviso}"
CORSA_FALLITA = "  corsa {numero}: la corsa non e' andata a buon fine: {errore}"
CORSA_MANCANTE = "  corsa {numero}: mancano {mancanti}"
VOCE_MANCANTE = "«{voce}»"
SEPARATORE_ELENCO = ", "
ESITO_SCENARIO = "{id}: {esito}"
ESITO_SUPERATO = "SUPERATO"
ESITO_FALLITO = "FALLITO"
RIGA_TOTALE = "Totale: {token} token, {dollari} USD"
RIGA_SCENARI = "Scenari superati: {superati} su {totale}"


@dataclass(frozen=True)
class OpzioniCorsa:
    """How a run of a scenario is started.

    Attributes:
        plugin: Plugin folder, loaded into the nested session and readable by it.
        scratch: Base under which each run gets a new working folder.
        modello: Model the user asked for with ``--model``, or ``None`` to keep the one the agent's own file names.
        budget_usd: Spending cap of one run.
    """

    plugin: Path
    scratch: Path
    modello: Optional[str]
    budget_usd: float


@dataclass(frozen=True)
class EsitoCorsa:
    """What one run of ``claude -p`` gave back.

    Attributes:
        risposta: Final text of the session.
        token: Input, output and cache tokens of every model that took part.
        dollari: Cost of the run.
        errore: Why the run did not complete, or ``None``.
        avviso: A problem after the run that left its result intact (the work folder could not be deleted), or ``None``.
    """

    risposta: str = ""
    token: int = 0
    dollari: float = 0.0
    errore: Optional[str] = None
    avviso: Optional[str] = None


@dataclass(frozen=True)
class RisultatoScenario:
    """The runs of one scenario and what each lacked.

    Attributes:
        scenario: The scenario that ran.
        corse: One outcome per run.
        mancanti: For each run, the expected strings its answer does not contain.
    """

    scenario: Scenario
    corse: Tuple[EsitoCorsa, ...]
    mancanti: Tuple[Tuple[str, ...], ...]

    @property
    def superato(self) -> bool:
        """Whether every run completed and contained every expected string."""
        return all(corsa.errore is None for corsa in self.corse) and not any(self.mancanti)


def normalizza_testo(testo: str) -> str:
    """Return ``testo`` lower-cased with every run of white space (non-breaking spaces too) as one space."""
    return " ".join(testo.split()).casefold()


def stringhe_mancanti(risposta: str, attese: Sequence[str]) -> List[str]:
    """Return the expected strings that ``risposta`` does not contain, as written in ``attese``.

    The comparison ignores case and the amount and kind of white space.
    """
    normalizzata = normalizza_testo(risposta)
    return [atteso for atteso in attese if normalizza_testo(atteso) not in normalizzata]


def somma_numeri(voce: Any, campi: Sequence[str]) -> int:
    """Return the sum of the numeric ``campi`` of ``voce``; 0 for a ``voce`` that is no dictionary."""
    if not isinstance(voce, dict):
        return 0
    return sum(int(valore) for valore in (voce.get(campo) for campo in campi)
               if isinstance(valore, (int, float)) and not isinstance(valore, bool))


def conta_costo(dati: Dict[str, Any]) -> Tuple[int, float]:
    """Return the tokens and dollars a ``claude -p --output-format json`` result reports.

    Tokens are summed over the models of ``modelUsage``, because one session can use more than one model; the plain
    ``usage`` is the fallback when ``modelUsage`` is missing.
    """
    per_modello = dati.get("modelUsage")
    if isinstance(per_modello, dict) and per_modello:
        token = sum(somma_numeri(voce, CAMPI_TOKEN_PER_MODELLO) for voce in per_modello.values())
    else:
        token = somma_numeri(dati.get("usage"), CAMPI_TOKEN_DELLA_SESSIONE)
    costo = dati.get("total_cost_usd")
    dollari = float(costo) if isinstance(costo, (int, float)) and not isinstance(costo, bool) else 0.0
    return token, dollari


def leggi_esito(testo: str) -> EsitoCorsa:
    """Turn what ``claude -p --output-format json`` printed into an outcome, with the reason when it failed."""
    try:
        dati = json.loads(testo)
    except json.JSONDecodeError:
        return EsitoCorsa(errore=ERRORE_NON_JSON)
    if not isinstance(dati, dict):
        return EsitoCorsa(errore=ERRORE_NON_JSON)
    token, dollari = conta_costo(dati)
    risposta = dati.get("result")
    if dati.get("is_error"):
        errore: Optional[str] = ERRORE_NEL_RISULTATO.format(testo=stampabile(str(risposta)[:CARATTERI_DELLA_CODA]))
    else:
        errore = None if isinstance(risposta, str) else ERRORE_SENZA_RISPOSTA
    return EsitoCorsa(risposta if isinstance(risposta, str) else "", token, dollari, errore)


def costruisci_prompt(scenario: Scenario, plugin: Path) -> str:
    """Return the task of ``scenario`` with ``{PLUGIN}`` replaced by the plugin folder; it is the whole prompt."""
    return scenario.compito.replace(SEGNAPOSTO_PLUGIN, str(plugin))


def comando_claude(scenario: Scenario, opzioni: OpzioniCorsa) -> List[str]:
    """Return the command line of one run: the agent as main agent, the plugin loaded, narrow tools and a budget.

    ``--model`` is added only when the user asked for one; otherwise the model comes from the agent's own file, which
    is what the plugin ships and therefore what the scenario has to measure.
    """
    strumenti = ",".join((*STRUMENTI_BASE, *scenario.strumenti))
    plugin = str(opzioni.plugin)
    comando = [NOME_CLAUDE, "-p", costruisci_prompt(scenario, opzioni.plugin), "--agent", scenario.agente,
               "--plugin-dir", plugin, "--add-dir", plugin, "--allowedTools", strumenti, "--output-format", "json",
               "--max-budget-usd", f"{opzioni.budget_usd:g}", "--strict-mcp-config", "--no-session-persistence"]
    if opzioni.modello:
        comando += ["--model", opzioni.modello]
    return comando


def lancia_claude(comando: Sequence[str], cartella: Path) -> EsitoCorsa:
    """Run ``comando`` in ``cartella`` with standard input closed and return its outcome; failures are outcomes.

    ``comando[0]`` is a program name: it is resolved by ``piattaforma`` just before the start, so the command line
    that ``comando_claude`` builds stays free of any path of this machine.
    """
    try:
        argv = [*piattaforma.risolvi_programma(comando[0]), *comando[1:]]
        fatto = subprocess.run(argv, cwd=cartella, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                               encoding=CODIFICA, errors=ERRORI_DECODIFICA, timeout=TIMEOUT_ESECUZIONE_SECONDI,
                               env=piattaforma.ambiente_figlio(), check=False)
    except FileNotFoundError:
        return EsitoCorsa(errore=MOTIVO_CLAUDE_ASSENTE)
    except subprocess.TimeoutExpired:
        return EsitoCorsa(errore=ERRORE_TIMEOUT.format(secondi=TIMEOUT_ESECUZIONE_SECONDI))
    except piattaforma.ProgrammaNonAvviabile as errore:
        return EsitoCorsa(errore=stampabile(str(errore)))
    except OSError as errore:
        return EsitoCorsa(errore=ERRORE_NON_AVVIATO.format(errore=type(errore).__name__))
    if fatto.returncode:
        return EsitoCorsa(errore=ERRORE_USCITA.format(codice=fatto.returncode, coda=coda_del_testo(fatto.stderr)))
    return leggi_esito(fatto.stdout)


def esegui_nella_cartella(scenario: Scenario, opzioni: OpzioniCorsa, cartella: Path) -> EsitoCorsa:
    """Copy the fixture's ``input/`` into ``cartella`` and run ``scenario`` there; a failed copy is an outcome.

    The README of the fixture names the planted defect, so it is never copied.
    """
    try:
        shutil.copytree(scenario.fixture / CARTELLA_INPUT, cartella / CARTELLA_INPUT)
    except OSError as errore:
        return EsitoCorsa(errore=ERRORE_COPIA.format(errore=type(errore).__name__))
    return lancia_claude(comando_claude(scenario, opzioni), cartella)


def cancella_cartella(cartella: tempfile.TemporaryDirectory[str]) -> Optional[str]:
    """Delete ``cartella``; return a warning when that fails, ``None`` when it worked.

    A folder that a scanner or an editor still holds open cannot be deleted on Windows. The run it served is over and
    paid for, so this is not allowed to raise.
    """
    try:
        cartella.cleanup()
    except OSError as errore:
        return AVVISO_PULIZIA.format(cartella=stampabile(cartella.name), errore=type(errore).__name__)
    return None


def esegui_corsa(scenario: Scenario, opzioni: OpzioniCorsa) -> EsitoCorsa:
    """Run ``scenario`` once in a new folder holding only a copy of the fixture's ``input/``, then delete the folder.

    A folder that cannot be deleted is a warning on the outcome (``EsitoCorsa.avviso``): the result is kept.
    """
    try:
        cartella_di_lavoro = tempfile.TemporaryDirectory(prefix=PREFISSO_CORSA, dir=opzioni.scratch)
    except OSError as errore:
        return EsitoCorsa(errore=ERRORE_CARTELLA_DI_LAVORO.format(errore=type(errore).__name__))
    try:
        esito = esegui_nella_cartella(scenario, opzioni, Path(cartella_di_lavoro.name))
    finally:
        avviso = cancella_cartella(cartella_di_lavoro)
    return replace(esito, avviso=avviso)


def valuta_scenario(scenario: Scenario, opzioni: OpzioniCorsa) -> RisultatoScenario:
    """Run ``scenario`` ``RUN_PER_SCENARIO`` times and record which expected strings each answer lacks."""
    corse = tuple(esegui_corsa(scenario, opzioni) for _ in range(RUN_PER_SCENARIO))
    mancanti = tuple(tuple(stringhe_mancanti(corsa.risposta, scenario.atteso)) for corsa in corse)
    return RisultatoScenario(scenario, corse, mancanti)


def formatta_token(token: int) -> str:
    """Return ``token`` with the Italian thousands separator."""
    return f"{token:,}".replace(",", SEPARATORE_MIGLIAIA)


def formatta_dollari(dollari: float) -> str:
    """Return ``dollari`` with two decimals and the Italian decimal comma."""
    return f"{dollari:.2f}".replace(".", SEPARATORE_DECIMALI)


def elenca_mancanti(mancanti: Sequence[str]) -> str:
    """Return the expected strings ``mancanti`` as one quoted, comma-separated list that is safe to print.

    The strings come from the scenario file, which is untrusted text: a control character in one is written out.
    """
    return SEPARATORE_ELENCO.join(VOCE_MANCANTE.format(voce=stampabile(voce)) for voce in mancanti)


def righe_del_risultato(risultato: RisultatoScenario) -> List[str]:
    """Return the report lines of one scenario: the verdict, then what each failing run lacked or why it failed."""
    esito = ESITO_SUPERATO if risultato.superato else ESITO_FALLITO
    righe = [ESITO_SCENARIO.format(id=stampabile(risultato.scenario.id), esito=esito)]
    for numero, (corsa, mancanti) in enumerate(zip(risultato.corse, risultato.mancanti), start=1):
        if corsa.errore is not None:
            righe.append(CORSA_FALLITA.format(numero=numero, errore=corsa.errore))
        elif mancanti:
            righe.append(CORSA_MANCANTE.format(numero=numero, mancanti=elenca_mancanti(mancanti)))
    return righe


def avvisi_del_risultato(risultato: RisultatoScenario) -> List[str]:
    """Return one warning line for each run of ``risultato`` that left a problem behind (see ``EsitoCorsa.avviso``)."""
    return [AVVISO_DELLA_CORSA.format(id=stampabile(risultato.scenario.id), numero=numero, avviso=corsa.avviso)
            for numero, corsa in enumerate(risultato.corse, start=1) if corsa.avviso is not None]


def riporta_scenario(risultato: RisultatoScenario) -> None:
    """Print the verdict of one scenario on standard output and its warnings on standard error."""
    print("\n".join(righe_del_risultato(risultato)), flush=True)
    for avviso in avvisi_del_risultato(risultato):
        print(avviso, file=sys.stderr, flush=True)


def totali(risultati: Sequence[RisultatoScenario]) -> Tuple[int, float]:
    """Return the tokens and dollars summed over every run of every scenario."""
    corse = [corsa for risultato in risultati for corsa in risultato.corse]
    return sum(corsa.token for corsa in corse), sum(corsa.dollari for corsa in corse)


def riporta_totali(risultati: Sequence[RisultatoScenario]) -> int:
    """Print the number of scenarios that passed and the sums of tokens and dollars; return the exit code."""
    token, dollari = totali(risultati)
    superati = sum(risultato.superato for risultato in risultati)
    print(RIGA_SCENARI.format(superati=superati, totale=len(risultati)))
    print(RIGA_TOTALE.format(token=formatta_token(token), dollari=formatta_dollari(dollari)))
    return EXIT_OK if superati == len(risultati) else EXIT_ERRORE


def esegui_scenari(argomenti: argparse.Namespace) -> int:
    """Run the scenarios the arguments name and print one verdict each, then the totals.

    Returns:
        ``EXIT_OK`` when every scenario passed, ``EXIT_ERRORE`` when one failed, ``EXIT_USO`` when the request is
        wrong, a scenario cannot run or ``claude`` cannot be started (nothing is started in that case, so no money
        is spent).
    """
    plugin = argomenti.plugin.resolve()
    motivo = rifiuto_della_richiesta(argomenti, plugin)
    if motivo is not None:
        print(ERRORE_USO.format(motivo=motivo), file=sys.stderr)
        return EXIT_USO
    scenari, rifiuti = raccogli_scenari(plugin, argomenti)
    if rifiuti:
        print("\n".join(rifiuti), file=sys.stderr)
        return EXIT_USO
    scratch = argomenti.scratch.resolve()
    # Before the scratch base, so a machine without a usable claude leaves nothing behind.
    motivo = motivo_senza_claude() or prepara_scratch(scratch)
    if motivo is not None:
        print(ERRORE_USO.format(motivo=motivo), file=sys.stderr)
        return EXIT_USO
    opzioni = OpzioniCorsa(plugin, scratch, argomenti.model, argomenti.max_budget_usd)
    risultati = []
    for scenario in scenari:
        risultati.append(valuta_scenario(scenario, opzioni))
        riporta_scenario(risultati[-1])
    return riporta_totali(risultati)
