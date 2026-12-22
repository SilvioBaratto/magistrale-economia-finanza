"""The command line of ``studio.py``: every module of ``studiolib.comandi`` adds one sub-command."""

from __future__ import annotations

import argparse
import importlib
import pkgutil
import sys
from pathlib import Path
from typing import Optional, Sequence

from . import comandi
from .repo import REPO_CONFIG, repo_root
from .testo import stampabile

PROGRAMMA = "studio.py"
EXIT_USO = 2
# A sub-command that creates the configuration itself sets this to ``False`` in its defaults.
OPZIONE_RICHIEDE_REPO = "richiede_repo"
REPO_NON_CONFIGURATO = ("nessun {file} trovato da {cartella} in su: lancia il comando dentro il repository, "
                        "o prepara la configurazione con /studio:init")


def costruisci_parser() -> argparse.ArgumentParser:
    """Build the parser with one sub-command for each module of ``studiolib.comandi`` that has ``registra``.

    A module that cannot be imported is reported on stderr and left out, so one broken command
    does not take the others down with it.
    """
    parser = argparse.ArgumentParser(prog=PROGRAMMA, description="Strumenti del plugin studio.")
    sottocomandi = parser.add_subparsers(dest="comando", required=True, metavar="comando")
    for info in sorted(pkgutil.iter_modules(comandi.__path__), key=lambda voce: voce.name):
        try:
            registra = getattr(importlib.import_module(f"{comandi.__name__}.{info.name}"), "registra", None)
        except Exception as errore:  # noqa: BLE001 - any import failure is reported, never a traceback
            print(f"{PROGRAMMA}: comando «{info.name}» non caricabile ({type(errore).__name__}: {errore})",
                  file=sys.stderr)
            continue
        if registra is not None:
            registra(sottocomandi)
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run the sub-command named on the command line.

    Args:
        argv: Arguments without the program name; ``sys.argv[1:]`` when omitted.

    Returns:
        The exit code of the sub-command. A bad command line gives 2 and ``--help`` gives 0:
        argparse's own exit is turned into a return value so callers get an integer either way.
        Without a ``.studio/repo.toml`` at the root, one line on standard error names the file and
        ``/studio:init``, the exit is 2 and the sub-command does not run, unless it sets
        ``richiede_repo=False`` because it prepares the configuration itself.
    """
    parser = costruisci_parser()
    try:
        argomenti = parser.parse_args(argv)
    except SystemExit as uscita:
        return uscita.code if isinstance(uscita.code, int) else EXIT_USO
    esegui = getattr(argomenti, "func", None)
    if esegui is None:
        parser.print_usage(sys.stderr)
        return EXIT_USO
    if getattr(argomenti, OPZIONE_RICHIEDE_REPO, True) and not (repo_root() / REPO_CONFIG).is_file():
        print(REPO_NON_CONFIGURATO.format(file=REPO_CONFIG.as_posix(), cartella=stampabile(str(Path.cwd()))),
              file=sys.stderr)
        return EXIT_USO
    return esegui(argomenti)
