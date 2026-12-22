"""Agent briefs: a Markdown template with ``{{NAME}}`` placeholders, filled in when a run asks for it (design §5.5).

A brief tells an agent what to read and where; the folders are given at run time from the table of ``posizioni``, so no
path is written in prose and moving a skill never leaves a stale one behind. The template file and the names that pick
it are untrusted input: a brief is read only if it is a plain file of the repository, and a value is inserted as it is,
never expanded again.
"""

from __future__ import annotations

import os
import re
from pathlib import Path, PurePath
from typing import Dict, Mapping

from . import lettura, posizioni
from .esiti import ERRORE
from .testo import percorso_come_testo

# Upper case only, so braces in code or prose that quotes a template are not mistaken for a placeholder.
SEGNAPOSTO = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")
NOME_BRIEF = re.compile(r"[a-z0-9][a-z0-9-]*", re.ASCII)
FILE_BRIEF = "brief-{nome}.md"
APERTURA_SEGNAPOSTO, CHIUSURA_SEGNAPOSTO = "{{", "}}"
SEPARATORE_NOMI = ", "
RADICE, PLUGIN, SKILL, SCRIPT, RIFERIMENTI = "RADICE", "PLUGIN", "SKILL", "SCRIPT", "RIFERIMENTI"
# The folders every brief may name, as absolute paths; a caller adds the values of its own (the course, the date).
NOMI_PREDEFINITI = (RADICE, PLUGIN, SKILL, SCRIPT, RIFERIMENTI)


class BriefIncompleto(ValueError):
    """The brief has a placeholder that no value fills; the message names each one."""


class BriefNonTrovato(LookupError):
    """The brief cannot be used: the name or the skill is not valid, or the file is missing or not safe to read."""


def riempi(testo: str, valori: Mapping[str, str]) -> str:
    """Replace each ``{{NAME}}`` of ``testo`` with the value of ``NAME``, in one pass.

    A value is inserted as it is: a ``{{X}}`` inside it stays ``{{X}}`` even when ``X`` has a value, so a value that
    came from a file or from the user cannot pull another value into the prompt. Values nobody asks for are ignored,
    which lets one set of values serve every brief.

    Args:
        testo: The template.
        valori: The text of each placeholder, by name; a path is written in its POSIX form, anything else that is
            not text with ``str``.

    Returns:
        The template with every placeholder replaced.

    Raises:
        BriefIncompleto: If a placeholder has no value; nothing is returned half-filled.
    """
    mancanti = sorted({nome for nome in SEGNAPOSTO.findall(testo) if nome not in valori})
    if mancanti:
        elenco = SEPARATORE_NOMI.join(f"{APERTURA_SEGNAPOSTO}{nome}{CHIUSURA_SEGNAPOSTO}" for nome in mancanti)
        raise BriefIncompleto(f"brief incompleto: manca il valore di {elenco}")
    return SEGNAPOSTO.sub(lambda trovato: _come_testo(valori[trovato.group(1)]), testo)


def _come_testo(valore: object) -> str:
    """Return ``valore`` as brief text; a path takes its POSIX form, which an agent can paste into Git Bash."""
    return percorso_come_testo(valore) if isinstance(valore, PurePath) else str(valore)


def carica(root: Path, skill: str, nome: str, **valori: str) -> str:
    """Read ``references/brief-<nome>.md`` of the skill and fill it with absolute paths and the given values.

    The paths are ``{{RADICE}}`` (the repository), ``{{PLUGIN}}``, ``{{SKILL}}`` and ``{{SCRIPT}}`` (the folders of
    the skill, as ``posizioni`` says), and ``{{RIFERIMENTI}}`` (the references that skills share). The keyword
    arguments fill the placeholders whose name is the argument in upper case, so ``corso="x"`` is ``{{CORSO}}``;
    one named like a path replaces it.

    Args:
        root: Repository root.
        skill: A logical skill of ``posizioni.SKILL_LOGICHE``.
        nome: Name of the brief, lower-case letters, digits and ``-``: the ``scrittore`` of ``brief-scrittore.md``.
        **valori: The text of the placeholders that are not paths.

    Returns:
        The brief, with every placeholder replaced.

    Raises:
        BriefNonTrovato: If the skill is unknown, the name is not valid or the file is missing, is a link out of the
            repository, is not a plain file or is too large.
        BriefIncompleto: If a placeholder is left without a value.
    """
    file = _file_del_brief(root, skill, nome)
    righe, problema = lettura.leggi_righe_del_repo(root, file, ERRORE)
    if problema is not None:
        raise BriefNonTrovato(f"brief «{nome}» della skill «{skill}» non leggibile: {problema.message}")
    return riempi(lettura.A_CAPO.join(righe), {**_percorsi(root, skill), **_in_maiuscolo(valori)})


def _file_del_brief(root: Path, skill: str, nome: str) -> Path:
    """Return the path of the brief ``nome`` of the skill, after checking the name and that the file exists."""
    if not NOME_BRIEF.fullmatch(nome):
        raise BriefNonTrovato(f"nome non valido per un brief: {nome!r} (lettere minuscole, cifre e «-»)")
    try:
        cartella = root / posizioni.cartella_skill(skill) / posizioni.NOME_CARTELLA_RIFERIMENTI
    except KeyError as errore:
        raise BriefNonTrovato(errore.args[0]) from None
    file = cartella / FILE_BRIEF.format(nome=nome)
    if not os.path.lexists(file):
        raise BriefNonTrovato(f"nessun brief «{nome}» per la skill «{skill}»: manca {lettura.relativo(root, file)}")
    return file


def _percorsi(root: Path, skill: str) -> Dict[str, str]:
    """Return the absolute folders a brief of the skill may name, from the table of ``posizioni``."""
    base = root.resolve()
    return {RADICE: base.as_posix(), PLUGIN: (base / posizioni.CARTELLA_DEL_PLUGIN).as_posix(),
            SKILL: (base / posizioni.cartella_skill(skill)).as_posix(),
            SCRIPT: (base / posizioni.cartella_script(skill)).as_posix(),
            RIFERIMENTI: (base / posizioni.CARTELLA_RIFERIMENTI_CONDIVISI).as_posix()}


def _in_maiuscolo(valori: Mapping[str, str]) -> Dict[str, str]:
    """Return ``valori`` with the names in upper case, the way a placeholder is written."""
    return {nome.upper(): valore for nome, valore in valori.items()}
