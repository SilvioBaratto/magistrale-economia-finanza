"""What ``studio.py init`` infers about a course from the folders of the repository and from the exam-mode file.

Everything here works on names and text it is given, so it reads no file; the command lists the folders and reads the
file. A folder name is untrusted: it is a candidate only if it is short and printable, which is also what lets it go
into a TOML string with its quotes and backslashes escaped and nothing else. The proposal never guesses: two folders
for one name are reported, and an exam mode the file does not state in one word is left for the user.
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterator, List, Mapping, Optional, Sequence, Tuple

from .corsi import Corso, cartelle_chiamate, corso_della_cartella
from .lettura import VAULT_DIR, nome_composto
from .lezioni_fonti import AUDIO_DIR, MOODLE_DIR
from .repo import REPO_CONFIG
from .testo import normalize, stampabile

RADICI = (MOODLE_DIR, VAULT_DIR, AUDIO_DIR)
LUNGHEZZA_MASSIMA_NOME = 100
# A course folder starts with its number, and the current edition of a Moodle folder ends with the year.
NUMERO_E_TRATTINO = re.compile(r"\d+-")
EDIZIONE_FINALE = re.compile(r"-\d{4}-\d{2}$")
SEPARATORI_DEL_NOME = re.compile(r"[-_]+")
MODALITA_SCRITTO, MODALITA_ORALE = "scritto", "orale"
MODALITA_DA_CONFERMARE = "da-confermare"
INIZIO_RIGA_DI_TABELLA = "|"
SEPARATORE_DI_CELLA = "|"
CELLA_ESAME, CELLA_MODALITA = 0, 3
CELLE_MINIME = CELLA_MODALITA + 1
GRASSETTO = re.compile(r"\*\*(.+?)\*\*")
MOTIVO_NESSUNA_RIGA = "il file della modalita' non ha una riga per questo corso"
MOTIVO_RIGHE_RIPETUTE = "il file della modalita' ha piu' righe per questo corso"
MOTIVO_NESSUNA_DICHIARAZIONE = "il file della modalita' non dichiara scritto ne' orale in grassetto"
MOTIVO_DUE_MODALITA = "il programma dichiara sia scritto sia orale"
MOTIVO_FILE_NON_USABILE = "il file della modalita' non e' indicato o non si puo' leggere"
COMMENTO_DAL_NOME = "dedotto dal nome della cartella"
COMMENTO_DALLA_RADICE = "dedotto da {radice}/"
COMMENTO_AGGIORNA = "sempre false alla creazione: mettila a true quando la configurazione e' finita"
COMMENTO_DAL_FILE = "dedotto da {fonte}"
COMMENTO_FONTE = f"dedotto da {REPO_CONFIG.name}, chiave file_modalita"
COMMENTO_DA_CONFERMARE = "{motivo}: scrivi \"scritto\" o \"orale\" e togli il «#»"
COMMENTO_CARTELLA_ASSENTE = "nessuna cartella trovata in {radice}/: indicala tu se esiste"


class NessunaCartella(LookupError):
    """No folder of the repository fits the name the user gave; the message says what exists."""


class CartelleAmbigue(LookupError):
    """More than one folder of a root fits the name; the message lists them all and none is chosen."""


@dataclass(frozen=True)
class Cartelle:
    """The folders that belong to one course, found by name.

    Attributes:
        chiave: The name the three roots share once the number and the edition are dropped and it is folded.
        moodle: The Moodle folder, none when the course has none.
        obsidian: The vault folder, ``None`` when there is none.
        audio: The folder under ``Audio/``, ``None`` when there is none.
    """

    chiave: str
    moodle: Tuple[str, ...]
    obsidian: Optional[str]
    audio: Optional[str]

    @property
    def tutte(self) -> Tuple[str, ...]:
        """Every folder name, Moodle first."""
        return (*self.moodle, *(nome for nome in (self.obsidian, self.audio) if nome))


@dataclass(frozen=True)
class ModalitaLetta:
    """The exam mode as the exam-mode file states it.

    Attributes:
        valore: ``scritto`` or ``orale``, ``None`` when it cannot be told from the file.
        motivo: Why it cannot, empty when ``valore`` is set.
    """

    valore: Optional[str]
    motivo: str = ""


@dataclass(frozen=True)
class Proposta:
    """The course file ``init`` proposes.

    Attributes:
        id: The slug of the course, the name of its file.
        nome: Display name taken from the folder name.
        cartelle: The folders found.
        modalita: What the exam-mode file says.
        fonte: The exam-mode file, set only when it has a row for the course.
    """

    id: str
    nome: str
    cartelle: Cartelle
    modalita: ModalitaLetta
    fonte: Optional[str]


@dataclass(frozen=True)
class Gruppo:
    """The folders of one course that no course file claims.

    Attributes:
        id: The slug ``init`` would give the course.
        cartelle: The folders by root, each in name order; a root with none has an empty tuple.
    """

    id: str
    cartelle: Mapping[str, Tuple[str, ...]]


def nome_valido(nome: str) -> bool:
    """Return whether ``nome`` can be used as a folder name or typed as a name: short, printable, not hidden."""
    return 0 < len(nome) <= LUNGHEZZA_MASSIMA_NOME and nome.isprintable() and not nome.startswith(".")


def chiave_del_nome(nome: str) -> str:
    """Return the folded name without number and edition: ``01-Econometria-2026-27`` gives ``econometria``."""
    return normalize(EDIZIONE_FINALE.sub("", NUMERO_E_TRATTINO.sub("", nome, count=1)))


def id_del_corso(chiave: str) -> str:
    """Return the slug for a folded name: its words joined by ``-``."""
    return "-".join(chiave.split())


def nome_del_corso(cartelle: Cartelle) -> str:
    """Return the display name: the name of the first folder without number and edition, separators as spaces."""
    nome = cartelle.tutte[0]
    senza_numero = EDIZIONE_FINALE.sub("", NUMERO_E_TRATTINO.sub("", nome, count=1))
    return SEPARATORI_DEL_NOME.sub(" ", senza_numero).strip()


def trova_cartelle(query: str, elenchi: Mapping[str, Sequence[str]]) -> Cartelle:
    """Find the Moodle, vault and audio folders of the course that ``query`` names.

    The Moodle folder is found from what was typed (a number, a name, or the exact name of a folder); the vault and
    audio folders are found from the name of that folder without its number and edition, so naming one edition
    still finds the vault folder both editions share. A root that answers with two folders is reported, never
    resolved: an exact folder name settles it.

    Args:
        query: What the user typed.
        elenchi: The names of the folders of each root of ``RADICI``, as the command listed them.

    Raises:
        NessunaCartella: If neither a Moodle nor a vault folder fits, or the name has no letter or digit.
        CartelleAmbigue: If a root has more than one fitting folder; the message lists them by root.
    """
    moodle = _chiamate(query, elenchi[MOODLE_DIR])
    di_partenza = moodle or _chiamate(query, elenchi[VAULT_DIR])
    chiave = chiave_del_nome(di_partenza[0] if len(di_partenza) == 1 else query)
    vault = _chiamate(chiave, elenchi[VAULT_DIR]) if chiave else []
    audio = _chiamate(chiave, elenchi[AUDIO_DIR]) if chiave else []
    ambigue = {radice: nomi for radice, nomi in ((MOODLE_DIR, moodle), (VAULT_DIR, vault), (AUDIO_DIR, audio))
               if len(nomi) > 1}
    if ambigue:
        raise CartelleAmbigue(_messaggio_ambiguita(query, ambigue))
    if not chiave or not (moodle or vault):
        raise NessunaCartella(_messaggio_nessuna_cartella(query, elenchi))
    return Cartelle(chiave, tuple(moodle), vault[0] if vault else None, audio[0] if audio else None)


def leggi_modalita(righe: Sequence[str], chiave: str) -> Optional[ModalitaLetta]:
    """Read the exam mode of the course from the table of the exam-mode file.

    Args:
        righe: The lines of the file.
        chiave: The folded name of the course, as ``chiave_del_nome`` gives it.

    Returns:
        ``None`` when the table has no row for the course (the course has no section). Otherwise the mode, which
        is ``scritto`` or ``orale`` only when the first bold phrase of the declared-mode cell names just one of
        them; a cell that names both («scritto e orale») or neither is left for the user, with the reason.
    """
    del_corso = [celle for celle in _righe_della_tabella(righe) if normalize(celle[CELLA_ESAME]) == chiave]
    if not del_corso:
        return None
    if len(del_corso) > 1:
        return ModalitaLetta(None, MOTIVO_RIGHE_RIPETUTE)
    return _modalita_dichiarata(del_corso[0][CELLA_MODALITA])


def modalita_non_leggibile() -> ModalitaLetta:
    """Return the answer for a course whose exam-mode file cannot be used at all."""
    return ModalitaLetta(None, MOTIVO_FILE_NON_USABILE)


def modalita_senza_riga() -> ModalitaLetta:
    """Return the answer for a course the exam-mode file has no row for."""
    return ModalitaLetta(None, MOTIVO_NESSUNA_RIGA)


def testo_toml(proposta: Proposta) -> str:
    """Write the proposal as the text of ``.studio/corsi/<id>.toml``, every key marked with what it came from.

    The course is left frozen (``aggiorna = false``) and the keys the folders cannot give are left out, so the file
    loads and ``Corso.mancanti`` says what is still to be filled in. An exam mode that cannot be told is written as a
    comment, because the loader accepts only ``scritto`` and ``orale``.

    Raises:
        ValueError: If a name that would go into the file is not printable.
    """
    righe = [riga_toml("id", stringa_toml(proposta.id), COMMENTO_DAL_NOME),
             riga_toml("nome", stringa_toml(proposta.nome), COMMENTO_DAL_NOME),
             riga_toml("aggiorna", "false", COMMENTO_AGGIORNA), "",
             "[cartelle]", *_righe_delle_cartelle(proposta.cartelle), "",
             "[esame]", *_righe_dell_esame(proposta)]
    return "\n".join(righe) + "\n"


def corso_in_conflitto(proposta: Proposta, corsi: Mapping[str, Corso]) -> Optional[Corso]:
    """Return the first course (by id) whose file already claims the proposal's name or one of its folders.

    Writing the proposal next to such a course would make two files claim one thing: the loader refuses a repeated
    name, audio folder or vault folder, and every command would stop until one file was edited by hand.
    """
    cartelle = proposta.cartelle
    for corso in sorted(corsi.values(), key=lambda voce: voce.id):
        nomi = (corso.id, corso.sigla, *corso.alias)
        luoghi = ((corso.obsidian, cartelle.obsidian), (corso.audio, cartelle.audio))
        if (any(_uguali(proposta.id, nome) for nome in nomi if nome)
                or any(corso_della_cartella(nome, {corso.id: corso}) for nome in cartelle.moodle)
                or any(_uguali(esistente, trovata) for esistente, trovata in luoghi if esistente and trovata)):
            return corso
    return None


def gruppi_senza_configurazione(elenchi: Mapping[str, Sequence[str]], corsi: Mapping[str, Corso]) -> List[Gruppo]:
    """Group the folders of the three roots by course and return the groups no course file claims.

    A group is a course only if it has a Moodle or a vault folder, so ``Audio/raw``, the inbox of the recordings,
    is not offered as one. Two editions of a Moodle folder are one group.

    Args:
        elenchi: The names of the folders of each root of ``RADICI``.
        corsi: The courses of the repository.

    Returns:
        The unclaimed groups, in the order of their ids.
    """
    per_chiave: Dict[str, Dict[str, List[str]]] = defaultdict(lambda: {radice: [] for radice in RADICI})
    for radice in RADICI:
        for nome in elenchi[radice]:
            per_chiave[chiave_del_nome(nome)][radice].append(nome)
    gruppi = [Gruppo(id_del_corso(chiave), {radice: tuple(sorted(nomi)) for radice, nomi in cartelle.items()})
              for chiave, cartelle in per_chiave.items()
              if chiave and (cartelle[MOODLE_DIR] or cartelle[VAULT_DIR]) and not _rivendicato(cartelle, corsi)]
    return sorted(gruppi, key=lambda gruppo: gruppo.id)


def _chiamate(query: str, nomi: Sequence[str]) -> List[str]:
    """Return the folders of ``nomi`` that ``query`` names, as ``corsi.cartelle_chiamate`` decides."""
    return [cartella.name for cartella in cartelle_chiamate(query, [Path(nome) for nome in nomi])]


def _messaggio_ambiguita(query: str, ambigue: Mapping[str, Sequence[str]]) -> str:
    """Return the message that lists, for each root with more than one fitting folder, the folders."""
    elenco = "; ".join(f"{radice}/: {', '.join(stampabile(nome) for nome in nomi)}"
                       for radice, nomi in ambigue.items())
    return (f"«{stampabile(query)}» corrisponde a piu' cartelle ({elenco}): "
            "ripeti il comando con il nome esatto di una delle cartelle")


def _messaggio_nessuna_cartella(query: str, elenchi: Mapping[str, Sequence[str]]) -> str:
    """Return the message that says no folder fits and lists the course folders that exist."""
    esistenti = ", ".join(stampabile(nome) for nome in elenchi[MOODLE_DIR])
    return (f"nessuna cartella di {MOODLE_DIR}/ o {VAULT_DIR}/ corrisponde a «{stampabile(query)}» "
            f"(in {MOODLE_DIR}/: {esistenti})")


def _righe_della_tabella(righe: Sequence[str]) -> Iterator[List[str]]:
    """Yield the cells of each row of a Markdown table that has enough of them to hold a declared mode."""
    for riga in righe:
        if not riga.startswith(INIZIO_RIGA_DI_TABELLA):
            continue
        celle = [cella.strip() for cella in riga.strip().strip(SEPARATORE_DI_CELLA).split(SEPARATORE_DI_CELLA)]
        if len(celle) >= CELLE_MINIME:
            yield celle


def _modalita_dichiarata(cella: str) -> ModalitaLetta:
    """Return the mode that the first bold phrase of the cell names, or why it names none."""
    grassetto = GRASSETTO.search(cella)
    if grassetto is None:
        return ModalitaLetta(None, MOTIVO_NESSUNA_DICHIARAZIONE)
    parole = set(normalize(grassetto.group(1)).split())
    scritto, orale = MODALITA_SCRITTO in parole, MODALITA_ORALE in parole
    if scritto and orale:
        return ModalitaLetta(None, MOTIVO_DUE_MODALITA)
    if not (scritto or orale):
        return ModalitaLetta(None, MOTIVO_NESSUNA_DICHIARAZIONE)
    return ModalitaLetta(MODALITA_SCRITTO if scritto else MODALITA_ORALE)


def riga_toml(chiave: str, valore: str, commento: str) -> str:
    """Return one ``key = value`` line with the note on where the value came from."""
    return f"{chiave} = {valore}  # {commento}"


def stringa_toml(testo: str) -> str:
    """Return ``testo`` as a TOML basic string, its quotes and backslashes escaped.

    Raises:
        ValueError: If ``testo`` holds a character that is not printable: a TOML string cannot hold it as it is,
            and the names that reach here have been checked already, so it is a defect, not a user error.
    """
    if not testo.isprintable():
        raise ValueError(f"testo non stampabile in un file TOML: {stampabile(testo)}")
    return '"' + testo.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _righe_delle_cartelle(cartelle: Cartelle) -> List[str]:
    """Return the lines of ``[cartelle]``; a root with no folder is a comment that says so."""
    moodle = (riga_toml("moodle", "[" + ", ".join(stringa_toml(nome) for nome in cartelle.moodle) + "]",
                    COMMENTO_DALLA_RADICE.format(radice=MOODLE_DIR))
              if cartelle.moodle else _assente(MOODLE_DIR, "moodle"))
    return [moodle, _riga_opzionale("obsidian", cartelle.obsidian, VAULT_DIR),
            _riga_opzionale("audio", cartelle.audio, AUDIO_DIR)]


def _riga_opzionale(chiave: str, nome: Optional[str], radice: str) -> str:
    """Return the line of a folder, or the comment that says the root had none."""
    if nome is None:
        return _assente(radice, chiave)
    return riga_toml(chiave, stringa_toml(nome), COMMENTO_DALLA_RADICE.format(radice=radice))


def _assente(radice: str, chiave: str) -> str:
    """Return the comment that stands for the key of a folder that was not found."""
    return f"# {chiave}: {COMMENTO_CARTELLA_ASSENTE.format(radice=radice)}"


def _righe_dell_esame(proposta: Proposta) -> List[str]:
    """Return the lines of ``[esame]``: the mode, or the comment that leaves it to the user, and the source."""
    modalita = proposta.modalita
    if modalita.valore is not None:
        riga = riga_toml("modalita", stringa_toml(modalita.valore), COMMENTO_DAL_FILE.format(fonte=proposta.fonte))
    else:
        riga = f"# modalita = \"{MODALITA_DA_CONFERMARE}\"  # {COMMENTO_DA_CONFERMARE.format(motivo=modalita.motivo)}"
    if proposta.fonte is None:
        return [riga]
    return [riga, riga_toml("fonte", stringa_toml(proposta.fonte), COMMENTO_FONTE)]


def _uguali(prima: str, seconda: str) -> bool:
    """Return whether two names are the same once composed and lower-cased, as the loader compares aliases."""
    return nome_composto(prima).lower() == nome_composto(seconda).lower()


def _rivendicato(cartelle: Mapping[str, Sequence[str]], corsi: Mapping[str, Corso]) -> bool:
    """Return whether any course file names one of the folders of the group."""
    return (any(corso_della_cartella(nome, corsi) for nome in cartelle[MOODLE_DIR])
            or any(_uguali(nome, corso.obsidian) for nome in cartelle[VAULT_DIR]
                   for corso in corsi.values() if corso.obsidian)
            or any(_uguali(nome, corso.audio) for nome in cartelle[AUDIO_DIR]
                   for corso in corsi.values() if corso.audio))
