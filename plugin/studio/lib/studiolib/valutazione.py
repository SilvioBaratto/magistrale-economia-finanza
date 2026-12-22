"""Model-based evaluation of the studio plugin: when skills trigger and whether agents catch defects (design §5.8).

Two checks, both of which start the real ``claude`` and therefore cost money (the unit tests replace it with a fake):

* ``trigger <skill>``: runs skill-creator's own ``run_eval`` machinery on ``evals/trigger/<skill>.json`` (queries that
  should and should not make the skill trigger), three runs per query, and prints the two rates. The set passes when
  at least ``SOGLIA_ATTIVAZIONE`` of the should-trigger queries trigger and at most ``SOGLIA_FALSE_ATTIVAZIONI`` of
  the near-misses do. A query counts as triggering when at least ``SOGLIA_QUERY_ATTIVA`` of its runs trigger, which is
  skill-creator's own default. It does not run on Windows, where skill-creator's machinery cannot: use macOS, Linux
  or WSL.
* ``scenario <id>...``: runs each scenario of ``evals/scenari/<id>.json`` twice. A scenario is a real mistake of the
  past, rebuilt from git history in ``lib/studiolib/tests/fixtures/scenari/<id>/``, and the plugin agent that should
  catch it, which runs as the main agent of the nested session (``--agent``) with the model of its own file unless
  ``--model`` says otherwise. It passes only if both runs contain every ``atteso`` string (compared without case and
  with white space collapsed). Only the final answer of the run is searched, never a file it wrote.

Every nested ``claude -p`` call runs from a new empty folder under the scratch base, never from a repository, with
standard input closed, a narrow list of allowed tools and a budget. Nested calls load the user's global hooks.

The scratch base is ``--scratch``; without it, the folder named by the environment variable ``STUDIO_VALUTA_SCRATCH``;
without that, the temporary folder of the system. It must lie outside every repository.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional, Sequence

from .valutazione_comune import VARIABILE_SCRATCH, scratch_predefinito
from .valutazione_definizioni import INSIEMI
from .valutazione_scenari import BUDGET_PER_CORSA_USD, esegui_scenari
from .valutazione_trigger import RUN_PER_QUERY_PREDEFINITO, WORKER_PREDEFINITI, esegui_trigger

# lib/studiolib/valutazione.py: studiolib and lib sit between this file and the plugin folder.
LIVELLI_FINO_AL_PLUGIN = 2
PLUGIN_PREDEFINITO = Path(__file__).resolve().parents[LIVELLI_FINO_AL_PLUGIN]
COMANDO_TRIGGER = "trigger"
COMANDO_SCENARIO = "scenario"
AIUTO_SCRATCH = ("cartella fuori dal repository dove nascono le cartelle di lavoro delle chiamate; se manca, "
                 f"la cartella indicata dalla variabile d'ambiente {VARIABILE_SCRATCH}, altrimenti "
                 "la cartella temporanea del sistema")
AIUTO_MODELLO = ("modello delle sessioni annidate; se manca, una corsa di scenario usa quello scritto nel file "
                 "dell'agente e il trigger quello predefinito di claude")


def costruisci_parser() -> argparse.ArgumentParser:
    """Return the command-line parser: the ``trigger`` and ``scenario`` subcommands and their options."""
    comuni = argparse.ArgumentParser(add_help=False)
    comuni.add_argument("--plugin", type=Path, default=PLUGIN_PREDEFINITO, help="cartella del plugin da provare")
    comuni.add_argument("--scratch", type=Path, default=scratch_predefinito(), help=AIUTO_SCRATCH)
    comuni.add_argument("--model", default=None, help=AIUTO_MODELLO)
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    comandi = parser.add_subparsers(dest="comando", required=True)
    trigger = comandi.add_parser(COMANDO_TRIGGER, parents=[comuni], help="misura quando una skill si attiva")
    trigger.set_defaults(funzione=esegui_trigger)
    trigger.add_argument("skill", help="nome della skill, con il suo insieme in evals/trigger/")
    trigger.add_argument("--runs", type=int, default=RUN_PER_QUERY_PREDEFINITO, help="corse per ogni query")
    trigger.add_argument("--workers", type=int, default=WORKER_PREDEFINITI, help="chiamate in parallelo")
    trigger.add_argument("--skill-creator", type=Path, default=None, help="cartella di skill-creator")
    scenario = comandi.add_parser(COMANDO_SCENARIO, parents=[comuni], help="prova gli agenti sugli errori del passato")
    scenario.set_defaults(funzione=esegui_scenari)
    scenario.add_argument("id", nargs="*", help="id degli scenari (evals/scenari/<id>.json)")
    scenario.add_argument("--insieme", default=None, help=f"aggiunge gli scenari di un insieme: {', '.join(INSIEMI)}")
    scenario.add_argument("--max-budget-usd", type=float, default=BUDGET_PER_CORSA_USD,
                          help="tetto di spesa di ogni corsa, in dollari")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run the chosen subcommand and return its exit code (0 passed, 1 failed, 2 refused or misused)."""
    argomenti = costruisci_parser().parse_args(argv)
    return argomenti.funzione(argomenti)
