"""The rivals of a skill under test: finding them and writing them as stub skills (design §5.8).

A trigger query is only meaningful next to the other skills that could answer it. The rivals are the other skills of the
plugin and the study coaches of the repository; each is written as a stub with its real description and no body.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, Sequence

from .posizioni import CARTELLA_DEL_PLUGIN, CARTELLA_SKILL_DEL_PLUGIN, CARTELLA_SKILL_DEL_REPO
from .testo import leggi_testo, scrivi_testo
from .valutazione_comune import NOME_VALIDO, repo_del_plugin

CARTELLA_DELLE_SKILL = CARTELLA_SKILL_DEL_PLUGIN.relative_to(CARTELLA_DEL_PLUGIN)
FILE_SKILL = "SKILL.md"
CHIAVE_DESCRIZIONE = "description:"
DELIMITATORE_FRONTMATTER = "---"
INDICATORI_DI_BLOCCO = (">", ">-", "|", "|-")
CARATTERI_DI_CITAZIONE = "\"'"
MIN_LUNGHEZZA_CITATA = 2
# The rivals of a skill under test: the other skills of the plugin and these study coaches of the repository.
MODELLI_DEI_COACH = ("capire-*", "orale-*")
STUB_DI_SKILL = ("---\nname: {nome}\ndescription: {descrizione}\n---\n\n"
                 "Stub di prova: il corpo non serve a misurare quando la skill si attiva.\n")


def leggi_descrizione(file_skill: Path) -> str:
    """Return the ``description`` of a ``SKILL.md``, or an empty string when it has none.

    Reads a single-line value and the folded or literal block forms (``>``, ``>-``, ``|``, ``|-``) that the skills of
    the repository use; the continuation lines are joined with one space. A file that cannot be read or is not UTF-8
    has no description, so ``trova_rivali`` leaves its skill out instead of failing the whole run.
    """
    try:
        righe = leggi_testo(file_skill).splitlines()
    except (OSError, ValueError):
        return ""
    if not righe or righe[0].strip() != DELIMITATORE_FRONTMATTER:
        return ""
    for indice, riga in enumerate(righe[1:], start=1):
        if riga.strip() == DELIMITATORE_FRONTMATTER:
            break
        if riga.startswith(CHIAVE_DESCRIZIONE):
            valore = riga[len(CHIAVE_DESCRIZIONE):].strip()
            if valore in INDICATORI_DI_BLOCCO:
                return descrizione_a_blocco(righe[indice + 1:])
            return togli_citazione(valore)
    return ""


def togli_citazione(valore: str) -> str:
    """Return ``valore`` without the matching quotes that surround it, if there are any."""
    circondato = len(valore) >= MIN_LUNGHEZZA_CITATA and valore[0] == valore[-1] and valore[0] in CARATTERI_DI_CITAZIONE
    return valore[1:-1] if circondato else valore


def descrizione_a_blocco(righe: Sequence[str]) -> str:
    """Join the indented lines that open ``righe``, which are the body of a block scalar."""
    corpo = []
    for riga in righe:
        if not riga[:1].isspace():
            break
        corpo.append(riga.strip())
    return " ".join(corpo)


def cartelle_dei_coach(plugin: Path) -> List[Path]:
    """Return the folders of the study coaches in the repository above ``plugin``; none if no repository is above it."""
    repo = repo_del_plugin(plugin)
    if repo is None:
        return []
    del_repo = repo / CARTELLA_SKILL_DEL_REPO
    return [cartella for modello in MODELLI_DEI_COACH for cartella in sorted(del_repo.glob(modello))]


def trova_rivali(plugin: Path, skill: str) -> Dict[str, str]:
    """Return name and description of every skill that competes with ``skill``.

    Those are the other skills of the plugin and the study coaches of the repository.
    """
    cartelle = [percorso.parent for percorso in sorted((plugin / CARTELLA_DELLE_SKILL).glob(f"*/{FILE_SKILL}"))
                if percorso.parent.name != skill]
    cartelle += cartelle_dei_coach(plugin)
    # A folder name goes into the stub's frontmatter unquoted, so one with a line break could add keys of its own.
    descrizioni = {cartella.name: leggi_descrizione(cartella / FILE_SKILL) for cartella in cartelle
                   if NOME_VALIDO.fullmatch(cartella.name)}
    return {nome: descrizione for nome, descrizione in descrizioni.items() if descrizione}


def scrivi_rivali(radice: Path, rivali: Dict[str, str]) -> None:
    """Write one stub skill per rival under ``radice``, with its real description and no body.

    Without the rivals in sight a near-miss query has nothing else to go to, and the false-trigger rate would
    measure nothing. The description goes in as a JSON string, which is also a valid quoted YAML scalar.
    """
    for nome, descrizione in rivali.items():
        cartella = radice / CARTELLA_SKILL_DEL_REPO / nome
        cartella.mkdir(parents=True)
        stub = STUB_DI_SKILL.format(nome=nome, descrizione=json.dumps(descrizione, ensure_ascii=False))
        scrivi_testo(cartella / FILE_SKILL, stub)
