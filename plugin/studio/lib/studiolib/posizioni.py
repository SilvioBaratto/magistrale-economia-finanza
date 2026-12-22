"""Where the study skills keep their scripts, tests and references: the one table to edit when they move.

Every other module asks here, so none of them writes the folders the skills sit in. The answers are paths
relative to the repository root, to be joined to the root that is being scanned or run.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

# Where the repository keeps the skills that are not part of the plugin (the ``capire-*`` and ``orale-*`` ones).
CARTELLA_SKILL_DEL_REPO = Path(".claude") / "skills"
CARTELLA_COMANDI_DEL_REPO = CARTELLA_SKILL_DEL_REPO.parent / "commands"
CARTELLA_DEGLI_SCRIPT = "scripts"
CARTELLA_DEL_PLUGIN = Path("plugin") / "studio"
CARTELLA_SKILL_DEL_PLUGIN = CARTELLA_DEL_PLUGIN / "skills"
# Where a skill keeps its rules and the briefs of its agents, inside the skill's own folder.
NOME_CARTELLA_RIFERIMENTI = "references"
# Documents that no skill owns because several of them send their agents to it (the dispensa style guide).
CARTELLA_RIFERIMENTI_CONDIVISI = CARTELLA_DEL_PLUGIN / NOME_CARTELLA_RIFERIMENTI

# The logical names are also the names the main session invokes the skills by (``studio:<name>``).
SKILL_LEZIONE = "lezione"
SKILL_DISPENSA = "dispensa"
SKILL_CALIBRA = "calibra"
SKILL_INTEGRA = "integra"
SKILL_ESAMI = "esami"


@dataclass(frozen=True)
class _Posizione:
    """The folders of one logical skill.

    Attributes:
        skill: Folder that holds the skill's ``tests/`` and ``references/``.
        script: Folder of the scripts the skill runs.
        script_storico: Folder the scripts were in before they moved into the plugin.
    """

    skill: Path
    script: Path
    script_storico: Path


_LEZIONE = CARTELLA_SKILL_DEL_PLUGIN / SKILL_LEZIONE
_DISPENSA = CARTELLA_SKILL_DEL_PLUGIN / SKILL_DISPENSA
_CALIBRA = CARTELLA_SKILL_DEL_PLUGIN / SKILL_CALIBRA
_INTEGRA = CARTELLA_SKILL_DEL_PLUGIN / SKILL_INTEGRA
_ESAMI = CARTELLA_SKILL_DEL_PLUGIN / SKILL_ESAMI
_SCRIPT_STORICI_LEZIONE = CARTELLA_SKILL_DEL_REPO / "appunti-lezione" / CARTELLA_DEGLI_SCRIPT
_SCRIPT_STORICI_DISPENSA = CARTELLA_SKILL_DEL_REPO / "genera-dispensa" / CARTELLA_DEGLI_SCRIPT
_SCRIPT_STORICI_INTEGRA = CARTELLA_SKILL_DEL_REPO / "integra-appunti" / CARTELLA_DEGLI_SCRIPT
_SCRIPT_STORICI_ESAMI = CARTELLA_SKILL_DEL_REPO / "genera-esami" / CARTELLA_DEGLI_SCRIPT

# A skill has three folders, not one, because what a single old folder held is now split: scripts, tests and
# references sit in the plugin, and ``calibra`` has a folder of references of its own but keeps its script next to
# the ``comune.py`` of ``dispensa`` that it imports.
_TABELLA: Dict[str, _Posizione] = {
    SKILL_LEZIONE: _Posizione(skill=_LEZIONE, script=_LEZIONE / CARTELLA_DEGLI_SCRIPT,
                              script_storico=_SCRIPT_STORICI_LEZIONE),
    SKILL_DISPENSA: _Posizione(skill=_DISPENSA, script=_DISPENSA / CARTELLA_DEGLI_SCRIPT,
                               script_storico=_SCRIPT_STORICI_DISPENSA),
    SKILL_CALIBRA: _Posizione(skill=_CALIBRA, script=_DISPENSA / CARTELLA_DEGLI_SCRIPT,
                              script_storico=_SCRIPT_STORICI_DISPENSA),
    SKILL_INTEGRA: _Posizione(skill=_INTEGRA, script=_INTEGRA / CARTELLA_DEGLI_SCRIPT,
                              script_storico=_SCRIPT_STORICI_INTEGRA),
    SKILL_ESAMI: _Posizione(skill=_ESAMI, script=_ESAMI / CARTELLA_DEGLI_SCRIPT,
                            script_storico=_SCRIPT_STORICI_ESAMI),
}
SKILL_LOGICHE = tuple(_TABELLA)


def cartella_skill(logica: str) -> Path:
    """Return the folder of the skill's ``tests/`` and ``references/``, relative to the repository root.

    Args:
        logica: A name of ``SKILL_LOGICHE``.

    Raises:
        KeyError: If ``logica`` is not a name of ``SKILL_LOGICHE``; the message lists the valid ones.
    """
    return _posizione(logica).skill


def cartella_script(logica: str) -> Path:
    """Return the folder of the scripts the skill runs, relative to the repository root.

    For ``calibra`` it is the folder of ``dispensa``, because ``calibra.py`` stays with the ``comune.py`` it imports.

    Args:
        logica: A name of ``SKILL_LOGICHE``.

    Raises:
        KeyError: If ``logica`` is not a name of ``SKILL_LOGICHE``; the message lists the valid ones.
    """
    return _posizione(logica).script


def cartella_script_storica(logica: str) -> Path:
    """Return the folder the scripts of the skill were in before they moved, relative to the repository root.

    The scripts no longer sit there and the folder is gone. Only ``bin/baseline.py`` asks, to read a snapshot
    taken before the move as if its script paths had not changed.

    Args:
        logica: A name of ``SKILL_LOGICHE``.

    Raises:
        KeyError: If ``logica`` is not a name of ``SKILL_LOGICHE``; the message lists the valid ones.
    """
    return _posizione(logica).script_storico


def cartelle_della_skill_di(percorso: Path) -> Tuple[Path, ...]:
    """Return the folders whose file names a document may name without a folder, or ``()`` if it is in no skill.

    A document is in a skill when it sits under the folder of the skill's tests and references or of its scripts.

    Args:
        percorso: Path of the document, relative to the repository root.

    Returns:
        The skill folder and the script folder of each skill that holds the document, without repeats. A
        document of ``.claude/skills/<other>/`` (a ``capire-*`` skill) and the shared references are in no row.
    """
    cartelle: List[Path] = []
    for posizione in _TABELLA.values():
        if any(percorso.is_relative_to(cartella) for cartella in (posizione.skill, posizione.script)):
            cartelle.extend(cartella for cartella in (posizione.skill, posizione.script) if cartella not in cartelle)
    return tuple(cartelle)


def _posizione(logica: str) -> _Posizione:
    """Return the row of ``logica``, or raise the ``KeyError`` that names the valid skills."""
    if logica not in _TABELLA:
        raise KeyError(f"skill «{logica}» sconosciuta: quelle valide sono {', '.join(SKILL_LOGICHE)}")
    return _TABELLA[logica]
