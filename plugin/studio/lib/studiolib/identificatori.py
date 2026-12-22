"""The identifiers of a run, a step and an approval, and the check every one must pass before it reaches a path (design §5.4).

A run id, a step id and an approval code are typed by the user or read from files the model can edit, and
two of them end up in file names under ``.tmp-studio/run/``. Each is matched in full against a closed
alphabet, so no separator, ``..`` or control character can leave the run folder.
"""

from __future__ import annotations

import re
import secrets
import string
from datetime import datetime
from typing import Any, Collection

LUNGHEZZA_CODICE = 4
ALFABETO_CODICE = string.ascii_uppercase + string.digits
FORMATO_ID_RUN = "%Y%m%d-%H%M%S"
LUNGHEZZA_MASSIMA_ID_PASSO = 80
# ASCII flags: a Unicode digit or letter must never pass for one of these.
CODICE = re.compile(rf"[A-Z0-9]{{{LUNGHEZZA_CODICE}}}", re.ASCII)
ID_RUN = re.compile(r"[0-9]{8}-[0-9]{6}", re.ASCII)
ID_PASSO = re.compile(rf"[a-z0-9][a-z0-9._-]{{0,{LUNGHEZZA_MASSIMA_ID_PASSO - 1}}}", re.ASCII)


def e_codice(valore: Any) -> bool:
    """Return whether ``valore`` is an approval code: four characters of ``A-Z`` and ``0-9``, nothing else."""
    return isinstance(valore, str) and CODICE.fullmatch(valore) is not None


def e_id_run(valore: Any) -> bool:
    """Return whether ``valore`` is a run id, ``AAAAMMGG-OOMMSS``, nothing else."""
    return isinstance(valore, str) and ID_RUN.fullmatch(valore) is not None


def e_id_passo(valore: Any) -> bool:
    """Return whether ``valore`` is a step id: lower-case letters, digits, ``.``, ``_`` and ``-``, not starting with a symbol."""
    return isinstance(valore, str) and ID_PASSO.fullmatch(valore) is not None


def id_run_di(momento: datetime) -> str:
    """Return the run id of a run that starts at ``momento``, the local time to the second."""
    return momento.strftime(FORMATO_ID_RUN)


def genera_codice(esclusi: Collection[str] = ()) -> str:
    """Return a new approval code, drawn from the operating system's source of randomness.

    A code is a secret the user is shown and nobody else can guess, so ``secrets`` is used, never ``random``.

    Args:
        esclusi: Codes already in use or retired, which the new one must differ from.
    """
    while True:
        codice = "".join(secrets.choice(ALFABETO_CODICE) for _ in range(LUNGHEZZA_CODICE))
        if codice not in esclusi:
            return codice
