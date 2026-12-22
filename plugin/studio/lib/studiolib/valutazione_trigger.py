"""The trigger half of the evaluation runner: ``trigger <skill>`` (design §5.8).

Runs skill-creator's own ``run_eval`` machinery on ``evals/trigger/<skill>.json`` (queries that should and should not
make the skill trigger), three runs per query, and prints the two rates. The set passes when at least
``SOGLIA_ATTIVAZIONE`` of the should-trigger queries trigger and at most ``SOGLIA_FALSE_ATTIVAZIONI`` of the
near-misses do. A query counts as triggering when at least ``SOGLIA_QUERY_ATTIVA`` of its runs trigger, which is
skill-creator's own default.

The machinery runs from a new project root under the scratch base that holds only the rival skills as stubs, with a
``claude`` shim first on ``PATH`` that adds narrow tools and a budget to every call the machinery makes. On Windows
the measure is refused (``MOTIVO_TRIGGER_SU_WINDOWS``): the machinery cannot run there.
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import stat
import subprocess
import sys
import tempfile
from contextlib import ExitStack
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from . import piattaforma
from .posizioni import CARTELLA_SKILL_DEL_REPO
from .testo import scrivi_testo, stampabile
from .valutazione_comune import (CODIFICA, ERRORE_USO, ERRORI_DECODIFICA, EXIT_ERRORE, EXIT_OK, EXIT_USO, MOTIVO_NOME,
                                 NOME_CLAUDE, NOME_VALIDO, OPZIONE_RUNS, OPZIONE_WORKERS, SUFFISSO_JSON,
                                 coda_del_testo, controlla_scratch, motivo_non_positivo, motivo_senza_claude,
                                 prepara_scratch)
from .valutazione_rivali import CARTELLA_DELLE_SKILL, FILE_SKILL, scrivi_rivali, trova_rivali

RUN_PER_QUERY_PREDEFINITO = 3
SOGLIA_ATTIVAZIONE = 0.9
SOGLIA_FALSE_ATTIVAZIONI = 0.1
SOGLIA_QUERY_ATTIVA = 0.5
# One call at a time: the machinery writes one command per call into the same folder, all with the skill's own
# description, so with parallel calls the model picks any of the look-alikes and a call that picked a sibling's file
# reads as "not triggered" (measured: 0 of 5 should-trigger queries at 3 workers, 5 of 5 at one).
WORKER_PREDEFINITI = 1
PREFISSO_RADICE_TRIGGER = "valuta-trigger-"
PREFISSO_SHIM = "valuta-shim-"
BUDGET_PER_QUERY_USD = 0.5
TIMEOUT_QUERY_SECONDI = 60
TIMEOUT_TRIGGER_SECONDI = 1800
# The machinery only watches the first tool the model asks for, and kills the run after it.
STRUMENTI_DEL_TRIGGER = "Skill,Read"

CARTELLA_TRIGGER = Path("evals") / "trigger"
# The shim sits first on PATH for skill-creator's machinery, which starts ``claude`` by name and passes no limit.
SHIM_DI_CLAUDE = ('#!/bin/sh\nexec {claude} "$@" --allowedTools {strumenti} --max-budget-usd {budget} '
                  "--no-session-persistence\n")
# The user's Claude folder has the same name as the repository's one, which ``posizioni`` owns.
CARTELLA_CACHE_DEI_PLUGIN = CARTELLA_SKILL_DEL_REPO.parent / "plugins" / "cache"
SCRIPT_DI_SKILL_CREATOR = Path("scripts") / "run_eval.py"
# ``python -m`` takes the dotted form of the same file, so the module that runs and the file that was searched for
# cannot drift apart.
MODULO_DI_SKILL_CREATOR = ".".join(SCRIPT_DI_SKILL_CREATOR.with_suffix("").parts)
# Where the newest installed skill-creator keeps its machinery, below the plugin cache.
MODELLO_DI_SKILL_CREATOR = f"*/skill-creator/*/{CARTELLA_DELLE_SKILL}/skill-creator"
# The keys of the JSON that skill-creator's ``run_eval`` prints.
CHIAVE_RISULTATI = "results"
CHIAVE_QUERY = "query"
CHIAVE_DEVE_ATTIVARE = "should_trigger"
CHIAVE_ATTIVAZIONI = "triggers"
CHIAVE_CORSE = "runs"

MOTIVO_TRIGGER_SU_WINDOWS = ("la misura del trigger usa run_eval di skill-creator, che su Windows non gira "
                             "(select su una pipe; avvia «claude» per nome, salterebbe il limite di spesa): "
                             "lanciala da macOS, Linux o WSL")
MOTIVO_SKILL = "skill «{skill}» sconosciuta: manca {file}"
MOTIVO_INSIEME_DI_QUERY = "manca l'insieme di query {file}"
MOTIVO_SKILL_CREATOR = ("skill-creator non trovato (cerco {script} in {cartella}): "
                        "installa il plugin skill-creator o indica la sua cartella con --skill-creator")
ERRORE_MACCHINA_TIMEOUT = "la macchina di skill-creator non ha finito entro {secondi} s"
ERRORE_MACCHINA_NON_AVVIATA = "la macchina di skill-creator non si avvia: {errore}"
ERRORE_MACCHINA_USCITA = "la macchina di skill-creator e' uscita con codice {codice}: {coda}"
ERRORE_MACCHINA_OUTPUT = "l'output della macchina di skill-creator non si legge: {errore}"
RIGA_ATTIVAZIONE = "attivazione: {n}/{totale} query ({percento:.0%}), {nr}/{totale_runs} corse; soglia {soglia:.0%}"
RIGA_FALSI = "falsi: {n}/{totale} query ({percento:.0%}), {nr}/{totale_runs} corse; soglia {soglia:.0%}"
RIGA_NON_ATTIVATA = "  non attivata: «{query}» ({n}/{runs} corse)"
RIGA_ATTIVATA_A_TORTO = "  attivata a torto: «{query}» ({n}/{runs} corse)"
RIGA_ESITO_TRIGGER = "{skill}: {esito}"
ESITO_TRIGGER_SUPERATA = "SUPERATA"
ESITO_TRIGGER_NON_SUPERATA = "NON SUPERATA"


@dataclass(frozen=True)
class RisultatoQuery:
    """How often one query made the skill trigger.

    Attributes:
        query: Text of the query.
        should_trigger: Whether the skill should trigger for it.
        triggers: Runs in which the skill triggered.
        runs: Runs made.
    """

    query: str
    should_trigger: bool
    triggers: int
    runs: int

    @property
    def attiva(self) -> bool:
        """Whether the skill triggered in at least ``SOGLIA_QUERY_ATTIVA`` of the runs."""
        return self.runs > 0 and self.triggers / self.runs >= SOGLIA_QUERY_ATTIVA


@dataclass(frozen=True)
class Tassi:
    """Counts of a trigger set, by query and by run, for both halves of the set."""

    should_triggering: int
    should_total: int
    should_runs_triggering: int
    should_runs: int
    near_miss_triggering: int
    near_miss_total: int
    near_miss_runs_triggering: int
    near_miss_runs: int

    @property
    def activation_rate(self) -> float:
        """Share of the should-trigger queries that trigger; 0 when there are none."""
        return self.should_triggering / self.should_total if self.should_total else 0.0

    @property
    def false_rate(self) -> float:
        """Share of the near-miss queries that trigger; 0 when there are none."""
        return self.near_miss_triggering / self.near_miss_total if self.near_miss_total else 0.0


def calcola_tassi(risultati: Sequence[RisultatoQuery]) -> Tassi:
    """Count, for the should-trigger and the near-miss queries, those that trigger and the runs that triggered."""
    attese = [risultato for risultato in risultati if risultato.should_trigger]
    vicine = [risultato for risultato in risultati if not risultato.should_trigger]
    return Tassi(
        should_triggering=sum(risultato.attiva for risultato in attese), should_total=len(attese),
        should_runs_triggering=sum(risultato.triggers for risultato in attese),
        should_runs=sum(risultato.runs for risultato in attese),
        near_miss_triggering=sum(risultato.attiva for risultato in vicine), near_miss_total=len(vicine),
        near_miss_runs_triggering=sum(risultato.triggers for risultato in vicine),
        near_miss_runs=sum(risultato.runs for risultato in vicine))


def supera_le_soglie(tassi: Tassi) -> bool:
    """Whether the set passes: enough should-trigger queries trigger, few near-misses do, and both halves exist.

    A set with no near-miss proves nothing about false triggers, so it does not pass.
    """
    return (tassi.should_total > 0 and tassi.near_miss_total > 0
            and tassi.activation_rate >= SOGLIA_ATTIVAZIONE and tassi.false_rate <= SOGLIA_FALSE_ATTIVAZIONI)


def trova_skill_creator() -> Optional[Path]:
    """Return the folder of the newest installed skill-creator that has ``scripts/run_eval.py``, or ``None``."""
    cartelle = (Path.home() / CARTELLA_CACHE_DEI_PLUGIN).glob(MODELLO_DI_SKILL_CREATOR)
    installate = [cartella for cartella in cartelle if (cartella / SCRIPT_DI_SKILL_CREATOR).is_file()]
    # Several versions stay in the cache; the one installed last is the one the user runs.
    return max(installate, key=lambda cartella: (cartella / SCRIPT_DI_SKILL_CREATOR).stat().st_mtime, default=None)


def scrivi_shim(cartella: Path, comando: Sequence[str]) -> None:
    """Write an executable ``claude`` in ``cartella`` that runs ``comando`` with narrow tools and a budget added.

    Args:
        cartella: Existing folder to put the shim in.
        comando: The command line that starts the real ``claude`` (the start ``piattaforma.risolvi_programma``
            returns), which can be more than one word.
    """
    shim = cartella / NOME_CLAUDE
    # Line feeds only: with CRLF the interpreter of the first line reads as ``/bin/sh\r``, which does not exist.
    scrivi_testo(shim, SHIM_DI_CLAUDE.format(claude=shlex.join(comando), strumenti=STRUMENTI_DEL_TRIGGER,
                                             budget=f"{BUDGET_PER_QUERY_USD:g}"))
    shim.chmod(shim.stat().st_mode | stat.S_IXUSR)


def rifiuto_su_windows() -> Optional[str]:
    """Return why the trigger machinery cannot run on this system, or ``None`` where it can.

    skill-creator's ``run_eval`` waits on a pipe with ``select``, which on Windows only works on sockets, and starts
    ``claude`` by its bare name, which there finds only a native ``claude.exe``: the shim is never reached and the
    real program would run without the budget it adds.
    """
    return MOTIVO_TRIGGER_SU_WINDOWS if piattaforma.SU_WINDOWS else None


def rifiuto_del_trigger(argomenti: argparse.Namespace, plugin: Path) -> Optional[str]:
    """Return why the trigger run cannot start, or ``None``: unsafe scratch, a zero count, unknown skill, no claude."""
    motivo = controlla_scratch(argomenti.scratch, plugin) or motivo_non_positivo(
        {OPZIONE_RUNS: argomenti.runs, OPZIONE_WORKERS: argomenti.workers})
    if motivo is not None:
        return motivo
    if not NOME_VALIDO.fullmatch(argomenti.skill):
        return MOTIVO_NOME.format(nome=stampabile(argomenti.skill))
    file_skill = f"{CARTELLA_DELLE_SKILL}/{argomenti.skill}/{FILE_SKILL}"
    file_query = f"{CARTELLA_TRIGGER.as_posix()}/{argomenti.skill}{SUFFISSO_JSON}"
    if not (plugin / file_skill).is_file():
        return MOTIVO_SKILL.format(skill=argomenti.skill, file=file_skill)
    if not (plugin / file_query).is_file():
        return MOTIVO_INSIEME_DI_QUERY.format(file=file_query)
    return motivo_senza_claude()


def rifiuto_del_creator(creator: Optional[Path]) -> Optional[str]:
    """Return why ``creator`` cannot run the trigger sets (not found, no ``scripts/run_eval.py``), or ``None``."""
    if creator is not None and (creator / SCRIPT_DI_SKILL_CREATOR).is_file():
        return None
    cercata = creator if creator is not None else Path.home() / CARTELLA_CACHE_DEI_PLUGIN
    return MOTIVO_SKILL_CREATOR.format(script=SCRIPT_DI_SKILL_CREATOR.as_posix(), cartella=stampabile(str(cercata)))


def comando_della_macchina(plugin: Path, argomenti: argparse.Namespace) -> List[str]:
    """Return the command line of skill-creator's ``run_eval``, run as a module so its own imports resolve."""
    comando = [sys.executable, "-m", MODULO_DI_SKILL_CREATOR,
               "--eval-set", str(plugin / CARTELLA_TRIGGER / f"{argomenti.skill}{SUFFISSO_JSON}"),
               "--skill-path", str(plugin / CARTELLA_DELLE_SKILL / argomenti.skill),
               "--num-workers", str(argomenti.workers), "--timeout", str(TIMEOUT_QUERY_SECONDI),
               "--runs-per-query", str(argomenti.runs), "--trigger-threshold", str(SOGLIA_QUERY_ATTIVA)]
    return comando + (["--model", argomenti.model] if argomenti.model else [])


def ambiente_della_macchina(creator: Path, cartella_shim: Path) -> Dict[str, str]:
    """Return the environment of the machinery: its folder on ``PYTHONPATH`` and the shim first on ``PATH``."""
    ambiente = dict(os.environ)
    python_path = ambiente.get("PYTHONPATH")
    ambiente["PYTHONPATH"] = os.pathsep.join([str(creator), *([python_path] if python_path else [])])
    ambiente["PATH"] = os.pathsep.join([str(cartella_shim), ambiente.get("PATH", "")])
    return ambiente


def leggi_risultati(testo: str) -> List[RisultatoQuery]:
    """Return the per-query results in what skill-creator's ``run_eval`` printed.

    Raises:
        ValueError: If the text is not the JSON the machinery prints, or a count in it is not a finite number.
    """
    try:
        dati = json.loads(testo)
        return [RisultatoQuery(str(voce[CHIAVE_QUERY]), bool(voce[CHIAVE_DEVE_ATTIVARE]),
                               int(voce[CHIAVE_ATTIVAZIONI]), int(voce[CHIAVE_CORSE]))
                for voce in dati[CHIAVE_RISULTATI]]
    # The JSON reader turns ``Infinity`` and ``1e999`` into an infinite float, which ``int`` refuses with an
    # ``OverflowError`` that is not a ``ValueError``.
    except (KeyError, TypeError, OverflowError) as errore:
        raise ValueError(type(errore).__name__) from None


def righe_del_trigger(skill: str, risultati: Sequence[RisultatoQuery]) -> Tuple[List[str], bool]:
    """Return the report lines of a trigger set and whether it passed: both rates, the misses, the verdict."""
    tassi = calcola_tassi(risultati)
    righe = [
        RIGA_ATTIVAZIONE.format(n=tassi.should_triggering, totale=tassi.should_total, percento=tassi.activation_rate,
                                nr=tassi.should_runs_triggering, totale_runs=tassi.should_runs,
                                soglia=SOGLIA_ATTIVAZIONE),
        RIGA_FALSI.format(n=tassi.near_miss_triggering, totale=tassi.near_miss_total, percento=tassi.false_rate,
                          nr=tassi.near_miss_runs_triggering, totale_runs=tassi.near_miss_runs,
                          soglia=SOGLIA_FALSE_ATTIVAZIONI)]
    for risultato in risultati:
        if risultato.should_trigger != risultato.attiva:
            modello = RIGA_NON_ATTIVATA if risultato.should_trigger else RIGA_ATTIVATA_A_TORTO
            righe.append(modello.format(query=stampabile(risultato.query), n=risultato.triggers, runs=risultato.runs))
    passata = supera_le_soglie(tassi)
    esito = ESITO_TRIGGER_SUPERATA if passata else ESITO_TRIGGER_NON_SUPERATA
    return righe + [RIGA_ESITO_TRIGGER.format(skill=stampabile(skill), esito=esito)], passata


def avvia_la_macchina(plugin: Path, argomenti: argparse.Namespace, creator: Path,
                      scratch: Path) -> "subprocess.CompletedProcess[str]":
    """Run the machinery from a new scratch project root with the shim first on ``PATH``; delete both folders after.

    Raises:
        subprocess.TimeoutExpired: If the machinery does not finish in ``TIMEOUT_TRIGGER_SECONDI``.
        OSError: If a folder or file cannot be made or the process cannot be started.
    """
    with ExitStack() as pila:
        radice = Path(pila.enter_context(tempfile.TemporaryDirectory(prefix=PREFISSO_RADICE_TRIGGER, dir=scratch)))
        cartella_shim = Path(pila.enter_context(tempfile.TemporaryDirectory(prefix=PREFISSO_SHIM, dir=scratch)))
        scrivi_rivali(radice, trova_rivali(plugin, argomenti.skill))
        scrivi_shim(cartella_shim, piattaforma.risolvi_programma(NOME_CLAUDE))
        return subprocess.run(comando_della_macchina(plugin, argomenti), cwd=radice, stdin=subprocess.DEVNULL,
                              capture_output=True, text=True, encoding=CODIFICA, errors=ERRORI_DECODIFICA,
                              env=ambiente_della_macchina(creator, cartella_shim),
                              timeout=TIMEOUT_TRIGGER_SECONDI, check=False)


def lancia_la_macchina(plugin: Path, argomenti: argparse.Namespace, creator: Path, scratch: Path) -> int:
    """Run the machinery and report the rates; a machinery that cannot start or finish is a reported failure."""
    try:
        fatto = avvia_la_macchina(plugin, argomenti, creator, scratch)
    except subprocess.TimeoutExpired:
        print(ERRORE_MACCHINA_TIMEOUT.format(secondi=TIMEOUT_TRIGGER_SECONDI), file=sys.stderr)
        return EXIT_ERRORE
    except OSError as errore:
        print(ERRORE_MACCHINA_NON_AVVIATA.format(errore=type(errore).__name__), file=sys.stderr)
        return EXIT_ERRORE
    return riporta_il_trigger(argomenti.skill, fatto)


def riporta_il_trigger(skill: str, fatto: "subprocess.CompletedProcess[str]") -> int:
    """Print the outcome of a finished machinery run; return ``EXIT_OK`` for a passing set, else ``EXIT_ERRORE``."""
    if fatto.returncode:
        print(ERRORE_MACCHINA_USCITA.format(codice=fatto.returncode, coda=coda_del_testo(fatto.stderr)),
              file=sys.stderr)
        return EXIT_ERRORE
    try:
        risultati = leggi_risultati(fatto.stdout)
    except ValueError as errore:
        print(ERRORE_MACCHINA_OUTPUT.format(errore=stampabile(str(errore))), file=sys.stderr)
        return EXIT_ERRORE
    righe, passata = righe_del_trigger(skill, risultati)
    print("\n".join(righe))
    return EXIT_OK if passata else EXIT_ERRORE


def esegui_trigger(argomenti: argparse.Namespace) -> int:
    """Measure when ``argomenti.skill`` triggers, with skill-creator's machinery, and print the two rates.

    Returns:
        ``EXIT_OK`` when the set passes both thresholds, ``EXIT_ERRORE`` when it does not or the machinery fails,
        ``EXIT_USO`` when the skill, its query set, skill-creator or ``claude`` is missing, or the system is Windows,
        where the machinery does not run (nothing runs then).
    """
    plugin = argomenti.plugin.resolve()
    creator = argomenti.skill_creator or trova_skill_creator()
    motivo = rifiuto_del_trigger(argomenti, plugin) or rifiuto_del_creator(creator)
    if motivo is not None or creator is None:
        print(ERRORE_USO.format(motivo=motivo), file=sys.stderr)
        return EXIT_USO
    scratch = argomenti.scratch.resolve()
    # The platform reason goes last, so a bad skill, skill-creator or scratch base is reported as such on Windows too.
    motivo = prepara_scratch(scratch) or rifiuto_su_windows()
    if motivo is not None:
        print(ERRORE_USO.format(motivo=motivo), file=sys.stderr)
        return EXIT_USO
    return lancia_la_macchina(plugin, argomenti, creator, scratch)
