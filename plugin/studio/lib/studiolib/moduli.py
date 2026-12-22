"""Loading a Python script of a skill by its file path, for library code that reuses what it defines."""

from __future__ import annotations

import contextlib
import importlib.util
import sys
from pathlib import Path
from types import ModuleType
from typing import Iterator, Mapping, Optional


def importa_da_file(nome: str, percorso: Path, fratelli: Optional[Mapping[str, Path]] = None) -> ModuleType:
    """Import the Python file ``percorso`` as the module ``nome``.

    The scripts of the skills import their siblings by bare name (``import audio_format``) and several
    skills have modules with the same bare name, so putting a skill's folder on ``sys.path`` would let
    one skill shadow another. Each sibling is loaded under a name of its own and made visible under its
    bare name only while the script executes.

    Args:
        nome: Unique name to register the module under in ``sys.modules``; it stays registered, and
            loading another file under the same name replaces it.
        percorso: Script to load.
        fratelli: Bare name to file of each sibling module the script imports by that name. The
            siblings load in the order given and each one sees, by bare name, those listed before it,
            so a sibling that imports another must come after it.

    Returns:
        The executed module. ``sys.path`` and the bare names are as they were before the call, and no
        bytecode was written next to the scripts.

    Raises:
        ImportError: If ``percorso`` is not a Python file that exists.
        Exception: Whatever the script or a sibling raises while it executes; nothing of the failed
            load stays registered.
    """
    file_dei_fratelli = dict(fratelli or {})
    nomi_dei_fratelli = {bare: f"{nome}__{bare}" for bare in file_dei_fratelli}
    percorso_di_ricerca = list(sys.path)
    try:
        with contextlib.ExitStack() as visibili:
            visibili.enter_context(_senza_bytecode())
            for bare, file in file_dei_fratelli.items():
                fratello = _carica(nomi_dei_fratelli[bare], file)
                visibili.enter_context(_visibili_come({bare: fratello}))
            return _carica(nome, percorso)
    except BaseException:
        for registrato in nomi_dei_fratelli.values():
            sys.modules.pop(registrato, None)
        raise
    finally:
        # A script puts its own library folder first on the path; left there it would shadow whatever
        # the next skill imports by the same name.
        sys.path[:] = percorso_di_ricerca


def _carica(nome: str, percorso: Path) -> ModuleType:
    """Execute the file ``percorso`` as the module ``nome`` and register it."""
    if not percorso.is_file():
        raise ImportError(f"{percorso}: file assente")
    specifica = importlib.util.spec_from_file_location(nome, percorso)
    if specifica is None or specifica.loader is None:
        raise ImportError(f"{percorso}: non e' un modulo Python")
    modulo = importlib.util.module_from_spec(specifica)
    # ``@dataclass`` looks its module up in ``sys.modules`` while the class body runs.
    sys.modules[nome] = modulo
    try:
        specifica.loader.exec_module(modulo)
    except BaseException:
        sys.modules.pop(nome, None)
        raise
    return modulo


@contextlib.contextmanager
def _senza_bytecode() -> Iterator[None]:
    """Stop Python from writing ``__pycache__`` next to the scripts while they load.

    The scripts belong to the repository that is being scanned, and a scan writes nothing there.
    """
    precedente = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        yield
    finally:
        sys.dont_write_bytecode = precedente


@contextlib.contextmanager
def _visibili_come(moduli: Mapping[str, ModuleType]) -> Iterator[None]:
    """Make each module importable under its key for the duration of the block, then put back what was there."""
    precedenti = {nome: sys.modules.get(nome) for nome in moduli}
    sys.modules.update(moduli)
    try:
        yield
    finally:
        for nome, precedente in precedenti.items():
            if precedente is None:
                sys.modules.pop(nome, None)
            else:
                sys.modules[nome] = precedente
