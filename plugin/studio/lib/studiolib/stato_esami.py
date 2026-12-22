"""The exam stage of a course: each product by its own rule (design §5.3, ruling C6).

A product is judged from its own folders, by its ``tipo``, never from a glob alone: the Econometria
solutions (``ECON_Sol_*``) and its exercises (``ECON_*``) have globs that overlap, and each lives in a
folder of its own. The skill ``esami`` fixes how many mock exams a course gets and how a source
cites the notes; the scanner reads both from the scripts of the repository it scans.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Callable, Dict, List, Optional, Set, Tuple

from . import lettura
from .esiti import Esito
from .fonti_corso import SUFFISSO_PDF, FileProdotto, FontiCorso, Vault
from .lettura import A_CAPO, SUFFISSO_MARKDOWN, nome_composto
from .moduli import importa_da_file
from .posizioni import cartella_script
from .stato import (FASE_ESAMI, FATTO, MANCANTE, NESSUNA_SCANSIONE, SEPARATORE_ELENCO, SEPARATORE_PROBLEMI, STANTIO,
                    Scansione, Voce, avviso_script, elenca, voce_del_corso)
from .tempi import FileDatato, Momento, Orologio
from .testo import normalize

CARTELLA_SCRIPT_ESAMI = cartella_script("esami")
FILE_COMUNE = "comune.py"
FILE_TESTO = "testo.py"
FILE_CITAZIONI = "citazioni.py"
# ``testo.py`` and ``citazioni.py`` import these siblings by their bare names, in this order.
NOME_COMUNE = "comune"
NOME_TESTO = "testo"
PREFISSO_NOMI_MODULI = "studiolib_esami_"
NOME_MODULO_COMUNE = f"{PREFISSO_NOMI_MODULI}comune"
NOME_MODULO_CITAZIONI = f"{PREFISSO_NOMI_MODULI}citazioni"
TIPO_SIMULATO = "simulato"
TIPO_SCRITTO = "scritto"
MINIMO_DI_UN_PRODOTTO = 1
# A generated product keeps its sources outside the repository, so its PDFs are counted instead.
DESCRIZIONE_SORGENTI = "sorgenti"
DESCRIZIONE_PDF = "PDF di"
# Same rule as ``has_solutions`` of ``skills/esami/scripts/prepara.py``, which cannot be imported here: it
# reads the repository configuration when it loads, and a scanned copy of the repository may not have one.
PREFISSO_SOLUZIONE = "sol"
SUFFISSI_DEI_TESTI = (SUFFISSO_PDF, SUFFISSO_MARKDOWN, ".txt")

IndiceIntestazioni = Dict[str, Set[str]]


@dataclass(frozen=True)
class RegoleEsami:
    """What the skill ``esami`` decides that the scanner shares.

    Attributes:
        appelli_predefiniti: How many mock exams a course gets when the user does not say.
        chiave_nota: Key (``"ERA 03"``) of a note file name, empty when the name has none.
        normalizza_titolo: A heading as the check compares it.
        controlla_citazioni: Problems of the ``(SIGLA NN, «Section»)`` citations of a text, given the
            index of headings and the place to name.
    """

    appelli_predefiniti: int
    chiave_nota: Callable[[str], str]
    normalizza_titolo: Callable[[str], str]
    controlla_citazioni: Callable[[str, IndiceIntestazioni, str], List[Esito]]


@dataclass(frozen=True)
class _Contesto:
    """What the rule of each product needs besides the product."""

    fonti: FontiCorso
    regole: RegoleEsami
    indice: IndiceIntestazioni
    orologio: Orologio


@lru_cache(maxsize=None)
def carica_regole_esami(root: Path) -> RegoleEsami:
    """Read the vocabulary of ``esami`` from the scripts of the repository at ``root``.

    The scripts are loaded by file path, so a copy of the repository is scanned with its own skill.

    Raises:
        ImportError: If a script is missing.
        Exception: Whatever importing a script raises; the caller turns it into a warning.
    """
    cartella = root / CARTELLA_SCRIPT_ESAMI
    try:
        comune = importa_da_file(NOME_MODULO_COMUNE, cartella / FILE_COMUNE)
        citazioni = importa_da_file(NOME_MODULO_CITAZIONI, cartella / FILE_CITAZIONI,
                                    {NOME_COMUNE: cartella / FILE_COMUNE, NOME_TESTO: cartella / FILE_TESTO})
        return RegoleEsami(appelli_predefiniti=comune.DEFAULT_APPELLI, chiave_nota=citazioni.note_key,
                           normalizza_titolo=citazioni.normalize_heading, controlla_citazioni=citazioni.check_citations)
    finally:
        # Only functions and a number are kept; the functions carry their own globals.
        for nome in [nome for nome in sys.modules if nome.startswith(PREFISSO_NOMI_MODULI)]:
            sys.modules.pop(nome, None)


def fase_esami(fonti: FontiCorso, orologio: Orologio) -> Scansione:
    """Return one entry per exam product of the course, keyed by the product's ``tipo``.

    A product is ``mancante`` when it has fewer files than it needs (the default number of appelli for
    ``simulato``, one for any other kind: for ``orale`` the questions are counted by the oral check, here
    the presence of a source is enough) and ``stantio`` when a source cites a heading a note no longer has
    or, for a ``scritto`` product, when Moodle holds a solution newer than the sources. A source that
    cannot be read is a finding that names it; the other sources are still checked.
    """
    if not fonti.prodotti:
        return NESSUNA_SCANSIONE
    try:
        regole = carica_regole_esami(fonti.root)
    except Exception as errore:  # noqa: BLE001 - the scripts are the skill's code, any failure to load is a finding
        return Scansione((), (avviso_script(CARTELLA_SCRIPT_ESAMI, errore, "fase esami non calcolata"),))
    contesto = _Contesto(fonti, regole, _indice_delle_intestazioni(fonti.vault, regole), orologio)
    voci: List[Voce] = []
    avvisi: List[Esito] = []
    for file in fonti.prodotti:
        voce, trovati = _giudica_prodotto(contesto, file)
        voci.append(voce)
        avvisi.extend(trovati)
    return Scansione(tuple(voci), tuple(avvisi))


def _indice_delle_intestazioni(vault: Vault, regole: RegoleEsami) -> IndiceIntestazioni:
    """Map each note key (``"ECON 02"``) to the normalized headings of the notes that carry it, as ``note_index`` does."""
    indice: IndiceIntestazioni = {}
    for nota in vault.note_radice:
        chiave = regole.chiave_nota(nota.percorso.name)
        if chiave:
            indice.setdefault(chiave, set()).update(regole.normalizza_titolo(titolo) for titolo in nota.intestazioni)
    return indice


def _giudica_prodotto(contesto: _Contesto, file: FileProdotto) -> Tuple[Voce, List[Esito]]:
    """Judge one product: its count, then the citations of its sources, then the solutions of Moodle."""
    prodotto = file.prodotto

    def voce(stato: str, motivo: str) -> Voce:
        return voce_del_corso(contesto.fonti.corso, FASE_ESAMI, stato, motivo, chiave=prodotto.tipo)

    minimo = contesto.regole.appelli_predefiniti if prodotto.tipo == TIPO_SIMULATO else MINIMO_DI_UN_PRODOTTO
    if file.conteggio < minimo:
        return voce(MANCANTE, _motivo_insufficiente(contesto.fonti.root, file, minimo)), list(file.avvisi)
    problemi, avvisi = _problemi_delle_citazioni(contesto, file)
    problemi.extend(_problemi_delle_soluzioni(contesto, file))
    if problemi:
        return voce(STANTIO, SEPARATORE_PROBLEMI.join(problemi)), [*file.avvisi, *avvisi]
    contati = DESCRIZIONE_SORGENTI if file.sorgenti else DESCRIZIONE_PDF
    motivo = f"{contati} «{prodotto.glob}»: {file.conteggio}, citazioni e soluzioni di Moodle in ordine"
    return voce(FATTO, motivo), [*file.avvisi, *avvisi]


def _motivo_insufficiente(root: Path, file: FileProdotto, minimo: int) -> str:
    """Say how many files the product has, where they were looked for and how many it needs."""
    cartelle = SEPARATORE_ELENCO.join(lettura.relativo(root, cartella)
                                      for cartella in (file.cartella_sorgenti, file.cartella_pdf))
    return f"{file.conteggio} file «{file.prodotto.glob}» in {cartelle}: ne servono {minimo}"


def _problemi_delle_citazioni(contesto: _Contesto, file: FileProdotto) -> Tuple[List[str], List[Esito]]:
    """Return the sentence about citations that no longer hold, and the sources that could not be read.

    A course with no notes to cite is not checked: every citation would be "inexistent".
    """
    if not contesto.indice:
        return [], []
    errate: List[str] = []
    illeggibili: List[Esito] = []
    for sorgente in file.sorgenti:
        righe, problema = lettura.leggi_righe_del_repo(contesto.fonti.root, sorgente)
        if problema is not None:
            illeggibili.append(problema)
            continue
        nome = lettura.relativo(contesto.fonti.root, sorgente)
        trovati = contesto.regole.controlla_citazioni(A_CAPO.join(righe), contesto.indice, nome)
        errate.extend(f"{sorgente.name}: {problema.message}" for problema in trovati)
    frase = [f"citazioni che non reggono piu' ({len(errate)}): {elenca(list(dict.fromkeys(errate)))}"] if errate else []
    return frase, illeggibili


def _problemi_delle_soluzioni(contesto: _Contesto, file: FileProdotto) -> List[str]:
    """Return the sentence about a Moodle solution newer than the sources of a ``scritto`` product, empty when none is."""
    if file.prodotto.tipo != TIPO_SCRITTO:
        return []
    soluzione = _soluzione_piu_recente(contesto.fonti, contesto.orologio)
    prodotti = _momento_piu_recente(file, contesto.orologio)
    if soluzione is None or prodotti is None or not soluzione.momento.e_piu_recente_di(prodotti):
        return []
    dei_file = f"dei file di «{file.prodotto.glob}» ({prodotti.descrizione()})"
    return [f"soluzione piu' recente in Moodle ({soluzione.nome}, {soluzione.momento.descrizione()}) {dei_file}"]


def _soluzione_piu_recente(fonti: FontiCorso, orologio: Orologio) -> Optional[FileDatato]:
    """Return the newest file of the Moodle folders whose name says it holds solutions, with its date."""
    trovate: List[FileDatato] = []
    for file in fonti.moodle.file:
        momento = orologio.quando(file.percorso) if _e_una_soluzione(file.percorso) else None
        if momento is not None:
            trovate.append(FileDatato(file.percorso.name, momento))
    return max(trovate, key=lambda trovata: trovata.momento.secondi, default=None)


def _e_una_soluzione(percorso: Path) -> bool:
    """Return whether the file name says it holds solutions: a readable file with a word that starts with ``sol``."""
    if percorso.suffix.lower() not in SUFFISSI_DEI_TESTI:
        return False
    return any(parola.startswith(PREFISSO_SOLUZIONE) for parola in normalize(nome_composto(percorso.stem)).split())


def _momento_piu_recente(file: FileProdotto, orologio: Orologio) -> Optional[Momento]:
    """Return the date of the newest source of the product, or of its newest PDF when the sources are not kept here."""
    momenti = [orologio.quando(percorso) for percorso in (file.sorgenti or file.pdf)]
    presenti = [momento for momento in momenti if momento is not None]
    return max(presenti, key=lambda momento: momento.secondi, default=None)
