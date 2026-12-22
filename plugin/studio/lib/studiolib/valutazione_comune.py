"""What the two halves of the evaluation runner share: exit codes, the safety check of the scratch base and the text
helpers of error messages (design §5.8).

``valutazione_scenari`` and ``valutazione_trigger`` both start the real ``claude`` from folders below a scratch base and
both import from here; this module imports from neither, so the three have no cycle.
"""

from __future__ import annotations

import math
import os
import re
import tempfile
from pathlib import Path
from typing import Mapping, Optional

from . import piattaforma
from .testo import stampabile

EXIT_OK = 0
EXIT_ERRORE = 1
EXIT_USO = 2

# The repository is one level above the plugin's parent (plugin/studio).
LIVELLI_DAL_PLUGIN_AL_REPO = 1
VARIABILE_SCRATCH = "STUDIO_VALUTA_SCRATCH"
NOME_CLAUDE = "claude"
SUFFISSO_JSON = ".json"
CODIFICA = "utf-8"
ERRORI_DECODIFICA = "replace"
NOME_VALIDO = re.compile(r"[\w-]+")
CARATTERI_DELLA_CODA = 600

MOTIVO_SCRATCH = ("la cartella di lavoro «{scratch}» contiene il repository o ci sta dentro: "
                  "indica con --scratch una cartella fuori dal repository")
MOTIVO_PLUGIN_TROPPO_IN_ALTO = ("la cartella del plugin «{plugin}» sta troppo vicino alla radice del disco e non ha "
                                "un repository sopra di essa: indica con --plugin la cartella plugin/studio di un "
                                "repository")
MOTIVO_NOME = "nome «{nome}» non valido: ammesse lettere, cifre, trattini e trattini bassi"
MOTIVO_CLAUDE_ASSENTE = ("claude non trovato nel PATH "
                         f"(indicalo con {piattaforma.variabile_del_programma(NOME_CLAUDE)})")
ERRORE_USO = "errore: {motivo}"
MOTIVO_SCRATCH_NON_CREATA = "la cartella di lavoro «{scratch}» non si crea: {errore}"
MOTIVO_NON_POSITIVO = "{opzione} deve essere un numero maggiore di zero, non {valore}"
OPZIONE_RUNS = "--runs"
OPZIONE_WORKERS = "--workers"
OPZIONE_BUDGET = "--max-budget-usd"


def scratch_predefinito() -> Path:
    """Return the scratch base to use when ``--scratch`` is not given.

    It is the folder the environment variable ``STUDIO_VALUTA_SCRATCH`` names, so a machine or a session can point
    every run at a folder of its own. Without the variable, or with an empty one, it is the temporary folder of the
    system. Either way ``controlla_scratch`` still refuses a base that holds or lies inside a repository.
    """
    indicata = os.environ.get(VARIABILE_SCRATCH)
    return Path(indicata) if indicata else Path(tempfile.gettempdir())


def prepara_scratch(scratch: Path) -> Optional[str]:
    """Create ``scratch`` and any missing parent; return why that failed, or ``None``.

    A base that cannot be created (no permission, a file in the way) is a wrong request, so it is reported before any
    nested call is started instead of surfacing as a traceback after the first one has spent money.
    """
    try:
        scratch.mkdir(parents=True, exist_ok=True)
    except OSError as errore:
        return MOTIVO_SCRATCH_NON_CREATA.format(scratch=stampabile(str(scratch)), errore=type(errore).__name__)
    return None


def motivo_senza_claude() -> Optional[str]:
    """Return why the real ``claude`` cannot be started on this system, or ``None`` when it can.

    Asked before anything is created or spent, so a machine without ``claude`` is a wrong request and not a run that
    fails after the first nested call. A program that exists but is not one the study starts (an npm launcher whose
    package holds no native program, for instance) gets the message of ``piattaforma``, which says what to do.
    """
    try:
        piattaforma.risolvi_programma(NOME_CLAUDE)
    except piattaforma.ProgrammaAssente:
        return MOTIVO_CLAUDE_ASSENTE
    except piattaforma.ProgrammaNonAvviabile as errore:
        return stampabile(str(errore))
    return None


def motivo_non_positivo(opzioni: Mapping[str, float]) -> Optional[str]:
    """Return why the first of ``opzioni`` (option name to value) is not a finite number above zero, or ``None``.

    Zero or a negative count makes a run meaningless (zero runs divide by zero inside skill-creator) and a budget of
    ``nan`` or ``inf`` is no cap at all, so such a request is refused before anything starts.
    """
    for opzione, valore in opzioni.items():
        if not (math.isfinite(valore) and valore > 0):
            return MOTIVO_NON_POSITIVO.format(opzione=opzione, valore=valore)
    return None


def repo_del_plugin(plugin: Path) -> Optional[Path]:
    """Return the repository that holds ``plugin`` (``<repo>/plugin/studio``), or ``None`` if there is none above it.

    A plugin at the disk root or in a folder right below it has no repository above: asking for one would be an
    ``IndexError``, so the caller gets ``None`` and decides what that means.
    """
    antenati = plugin.parents
    return antenati[LIVELLI_DAL_PLUGIN_AL_REPO] if len(antenati) > LIVELLI_DAL_PLUGIN_AL_REPO else None


def controlla_scratch(scratch: Path, plugin: Path) -> Optional[str]:
    """Return why ``scratch`` is not a safe base for nested calls, or ``None``.

    It is not safe when it is the repository of ``plugin``, holds it or lies inside it: a nested session started
    there would read, and could write, the repository. A plugin with no repository above it is refused too, because
    without the repository there is nothing to keep the base out of.
    """
    repo = repo_del_plugin(plugin)
    if repo is None:
        return MOTIVO_PLUGIN_TROPPO_IN_ALTO.format(plugin=stampabile(str(plugin)))
    repo = repo.resolve()
    base = scratch.resolve()
    if base == repo or repo in base.parents or base in repo.parents:
        return MOTIVO_SCRATCH.format(scratch=stampabile(str(scratch)))
    return None


def coda_del_testo(testo: str) -> str:
    """Return the last ``CARATTERI_DELLA_CODA`` characters of ``testo``, white space trimmed and made printable."""
    return stampabile(testo.strip()[-CARATTERI_DELLA_CODA:])
