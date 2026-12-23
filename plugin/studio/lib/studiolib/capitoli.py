"""Group the lecture notes of a course into the chapters its course file declares.

A handout written from the lecture notes has one chapter per theme, each built from several notes. The
course file (``[dispensa] capitoli``) is the only place that says which. ``stato`` and ``prepara.py`` ask this
module which notes a chapter has, and ``controlla.py`` reads the ``appunti`` header of a written chapter by the
same rule as ``stato``, so they cannot disagree on it.
"""

from __future__ import annotations

import fnmatch
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from .corsi import Capitolo, Corso
from .esiti import AVVISO, Esito
from .lettura import cartella_vault, elenca_markdown, nome_composto, relativo

# A chapter written from notes cites its id in the ``source`` header as ``appunti:<id>``.
PREFISSO_FONTE_APPUNTI = "appunti:"
# The folder of the vault where ``/studio:lezione`` writes the lecture notes; its summaries live in a sibling.
CARTELLA_APPUNTI = "appunti"
# Separates the note names in the ``appunti`` header of a chapter.
SEPARATORE_NOTE = ";"
PREFISSO_FILE_NASCOSTO = "."


@dataclass(frozen=True)
class CapitoloAppunti:
    """A chapter of the course file with the notes that belong to it.

    Attributes:
        id: Id of the chapter in the course file.
        titolo: Title of the chapter.
        note: The notes of the chapter, in file-name order, which is lecture order.
    """

    id: str
    titolo: str
    note: Tuple[Path, ...]


@dataclass(frozen=True)
class Raggruppamento:
    """How the lecture notes of a course fall into the chapters of its course file.

    Attributes:
        capitoli: The chapters in the order of the course file.
        senza_capitolo: Notes no chapter claims.
        in_conflitto: Notes claimed by more than one chapter, each with the ids that claim it; the
            note is kept by the first of them only.
        senza_note: Ids of chapters whose patterns match no note, for example a lecture not held yet.
        cartella: The ``appunti/`` folder, ``None`` when the vault or the folder is not there.
        avvisi: Findings met while locating and listing the notes.
    """

    capitoli: Tuple[CapitoloAppunti, ...]
    senza_capitolo: Tuple[Path, ...]
    in_conflitto: Tuple[Tuple[Path, Tuple[str, ...]], ...]
    senza_note: Tuple[str, ...]
    cartella: Optional[Path]
    avvisi: Tuple[Esito, ...]


def raggruppa_appunti(root: Path, corso: Corso) -> Raggruppamento:
    """Assign the lecture notes of ``corso`` to the chapters its course file declares.

    Only the Markdown files directly in ``appunti/`` count: the summaries folder and the sub-folders
    (figures) are never read. A pattern matches the file name without its suffix, in composed Unicode,
    because macOS hands Syncthing decomposed accents.

    Args:
        root: Repository root.
        corso: The course; its ``capitoli`` and ``obsidian`` folder are read.

    Returns:
        The grouping. A missing vault or ``appunti/`` folder gives empty chapters and no exception,
        because a vault not yet synced on this machine must not stop every command.
    """
    cartella, avvisi = _cartella_appunti(root, corso)
    note, avvisi_elenco = _note_della_cartella(root, cartella)
    rivendicazioni = [(nota, tuple(capitolo.id for capitolo in corso.capitoli if _rivendica(capitolo, nota)))
                      for nota in note]
    assegnate: Dict[str, List[Path]] = {capitolo.id: [] for capitolo in corso.capitoli}
    for nota, identificativi in rivendicazioni:
        if identificativi:
            assegnate[identificativi[0]].append(nota)
    citati = {identificativo for _, identificativi in rivendicazioni for identificativo in identificativi}
    return Raggruppamento(
        capitoli=tuple(CapitoloAppunti(capitolo.id, capitolo.titolo, tuple(assegnate[capitolo.id]))
                       for capitolo in corso.capitoli),
        senza_capitolo=tuple(nota for nota, identificativi in rivendicazioni if not identificativi),
        in_conflitto=tuple((nota, identificativi) for nota, identificativi in rivendicazioni
                           if len(identificativi) > 1),
        senza_note=tuple(capitolo.id for capitolo in corso.capitoli if capitolo.id not in citati),
        cartella=cartella, avvisi=(*avvisi, *avvisi_elenco))


def _cartella_appunti(root: Path, corso: Corso) -> Tuple[Optional[Path], List[Esito]]:
    """Return the ``appunti/`` folder of the vault of ``corso`` and the findings about reaching it."""
    vault, avvisi = cartella_vault(root, corso)
    if vault is None:
        return None, avvisi
    cartella = vault / CARTELLA_APPUNTI
    if cartella.is_dir():
        return cartella, avvisi
    return None, [*avvisi, Esito(AVVISO, relativo(root, cartella), "cartella delle note di lezione assente")]


def _note_della_cartella(root: Path, cartella: Optional[Path]) -> Tuple[List[Path], List[Esito]]:
    """Return the notes of ``cartella`` in file-name order, none when there is no folder.

    A name that starts with a dot is left out: a macOS resource fork (``._nota.md``) that Syncthing carries
    along is not a lecture, and it would stay a note no chapter claims for good.
    """
    if cartella is None:
        return [], []
    note, avvisi = elenca_markdown(root, cartella, ricorsivo=False)
    return [nota for nota in note if not nota.name.startswith(PREFISSO_FILE_NASCOSTO)], avvisi


def capitolo_citato(fonte: str) -> Optional[str]:
    """Return the chapter id a ``source`` header cites as ``appunti:<id>``, trimmed; ``None`` for any other source.

    ``stato`` and ``controlla.py`` both read the id through this, so a space after the colon cannot make one
    of them find a chapter the other does not.
    """
    if not fonte.startswith(PREFISSO_FONTE_APPUNTI):
        return None
    return fonte[len(PREFISSO_FONTE_APPUNTI):].strip()


def intestazione_appunti(nomi: Iterable[str]) -> str:
    """Return the value of the ``appunti`` header of a chapter built from the notes ``nomi``.

    Args:
        nomi: The file names of the notes without ``.md``, in lecture order.

    Returns:
        The names in composed Unicode joined by ``; ``, the form ``note_dichiarate`` reads back.
    """
    return f"{SEPARATORE_NOTE} ".join(nome_composto(nome) for nome in nomi)


def note_dichiarate(intestazione: str) -> Tuple[str, ...]:
    """Return the note names an ``appunti`` header lists, trimmed, in composed Unicode and in the order written.

    This is the one reading of the header: ``stato`` judges a chapter by it and ``controlla.py`` checks it, so
    they cannot disagree about what counts as the same notes.
    """
    voci = (voce.strip() for voce in intestazione.split(SEPARATORE_NOTE))
    return tuple(nome_composto(voce) for voce in voci if voce)


def _rivendica(capitolo: Capitolo, nota: Path) -> bool:
    """Return whether any pattern of ``capitolo`` matches the name of ``nota``."""
    nome = nome_composto(nota.stem)
    return any(fnmatch.fnmatchcase(nome, nome_composto(modello)) for modello in capitolo.note)
