"""The handout, page-target and figure stages of a course (design §5.3).

The handout of a course is built from the notes directly in its vault folder, each a chapter that names
the slide deck it comes from in ``source:``. The stage rules are those of the skill ``dispensa``:
a deck is a PDF in a folder named like ``slide``, ``teoria`` or ``lezion``, unless the course lists them.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path, PurePath, PurePosixPath
from typing import Dict, FrozenSet, List, Optional, Pattern, Sequence, Tuple, TypeVar

from . import lettura, strumenti
from .corsi import FONTE_APPUNTI, Corso, slide_elencata
from .esiti import AVVISO, Esito
from .fonti_corso import (RIFERIMENTO_ESTERNO, SUFFISSO_PDF, FileDiMoodle, FontiCorso, NotaVault, RiferimentoImmagine,
                          pdf_presente)
from .lettura import nome_composto
from .lezioni_fonti import MOODLE_DIR
from .moduli import importa_da_file
from .posizioni import cartella_script
from .stato import (FASE_CALIBRA, FASE_DISPENSA, FASE_FIGURE, FATTO, MANCANTE, NESSUNA_SCANSIONE, SEPARATORE_ELENCO,
                    SEPARATORE_PROBLEMI, STANTIO, Scansione, Voce, avviso_script, elenca, voce_del_corso)
from .stato_dispensa_appunti import fase_dispensa_appunti
from .tempi import FileDatato, Orologio

PercorsoPuro = TypeVar("PercorsoPuro", bound=PurePath)

CARTELLA_SCRIPT_DISPENSA = cartella_script("dispensa")
FILE_PREPARA = "prepara.py"
FILE_COMUNE = "comune.py"
# ``prepara.py`` imports this sibling by its bare name.
NOME_IMPORTATO_DA_PREPARA = "comune"
PREFISSO_NOMI_MODULI = "studiolib_dispensa_"
NOME_MODULO_PREPARA = f"{PREFISSO_NOMI_MODULI}prepara"
SUFFISSO_PNG = ".png"
TOLLERANZA_PERCENTUALE = 10
SOGLIA_PROPOSTA_PERCENTUALE = 20
PERCENTUALE = 100
MOTIVO_PROPOSTA = "proposta, mai automatica"
MOTIVO_NON_COMPILATA = "dispensa non compilata"
@dataclass(frozen=True)
class RegoleDispensa:
    """What the skill ``dispensa`` decides that the scanner shares.

    Attributes:
        cartella_pacchi: Pattern of the folder names that hold slide decks.
    """

    cartella_pacchi: Pattern[str]


@lru_cache(maxsize=None)
def carica_regole_dispensa(root: Path) -> RegoleDispensa:
    """Read the vocabulary of ``dispensa`` from the scripts of the repository at ``root``.

    The scripts are loaded by file path, so a copy of the repository is scanned with its own skill.

    Raises:
        ImportError: If a script is missing.
        Exception: Whatever importing a script raises; the caller turns it into a warning.
    """
    cartella = root / CARTELLA_SCRIPT_DISPENSA
    try:
        prepara = importa_da_file(NOME_MODULO_PREPARA, cartella / FILE_PREPARA,
                                  {NOME_IMPORTATO_DA_PREPARA: cartella / FILE_COMUNE})
        return RegoleDispensa(cartella_pacchi=prepara.DECK_DIR_HINT)
    finally:
        # Only a pattern is kept, so the modules need not outlive the call.
        for nome in [nome for nome in sys.modules if nome.startswith(PREFISSO_NOMI_MODULI)]:
            sys.modules.pop(nome, None)


def trova_pacchi(fonti: FontiCorso, regole: RegoleDispensa) -> List[FileDiMoodle]:
    """Return the slide decks of the course: the PDFs ``corso.slide`` names, else those in folders that look like slides.

    Args:
        fonti: The files of the course.
        regole: The folder-name hint of ``dispensa``.

    Returns:
        The decks of every Moodle folder of the course, in folder and name order.
    """
    voci = fonti.corso.slide
    if voci:
        return [file for file in fonti.moodle.file if _e_pdf(file.relativo) and slide_elencata(file.relativo, voci)]
    return [file for file in fonti.moodle.file if _e_pdf(file.relativo) and _e_in_cartella_di_slide(file.relativo, regole)]


def fase_dispensa(fonti: FontiCorso, orologio: Orologio) -> Scansione:
    """Return the dispensa entry of the course: the decks against the chapters that cite them.

    ``fatto`` when every deck is named in a chapter, none is newer than the built handout and every
    source a chapter names exists; ``stantio`` ("slide cambiate") otherwise; ``mancante`` when the vault
    has no chapter. A course with no vault gets no entry; one with no Moodle folder in this copy of the
    repository gets none and a finding, because its decks cannot be judged.
    """
    if fonti.vault.cartella is None:
        return NESSUNA_SCANSIONE
    if fonti.corso.dispensa_fonte == FONTE_APPUNTI:
        return fase_dispensa_appunti(fonti, orologio)
    if not fonti.moodle.cartelle:
        return Scansione((), (Esito(AVVISO, fonti.corso.id, _motivo_senza_moodle(fonti.corso)),))
    try:
        regole = carica_regole_dispensa(fonti.root)
    except Exception as errore:  # noqa: BLE001 - the script is the skill's code, any failure to load is a finding
        return Scansione((), (avviso_script(CARTELLA_SCRIPT_DISPENSA, errore, "fase dispensa non calcolata"),))
    pacchi = trova_pacchi(fonti, regole)
    return Scansione((_voce_dispensa(fonti, pacchi, orologio),), ())


def fase_calibra(fonti: FontiCorso) -> Scansione:
    """Return the calibra entry: the pages of the built handout against ``pagine_testo``.

    Within 10% of the target is ``fatto``; over it up to 20% is ``stantio``; over 20% is ``mancante``
    with the motive ``MOTIVO_PROPOSTA``, because calibrating costs hours of model time and is never
    started by itself. Figures add about half a page each to the built PDF and are not subtracted, so the
    count is a little above the pages of text. A course with no target or no handout file gets no entry;
    a PDF that cannot be counted is a finding.
    """
    pdf = fonti.dispensa
    if not fonti.corso.pagine_testo or pdf is None:
        return NESSUNA_SCANSIONE
    presente, problema = pdf_presente(fonti.root, pdf)
    if problema is not None:
        return Scansione((), (problema,))
    if not presente:
        return Scansione((voce_del_corso(fonti.corso, FASE_CALIBRA, MANCANTE, MOTIVO_NON_COMPILATA),), ())
    pagine, problema = _conta_pagine(fonti.root, pdf)
    if pagine is None:
        return Scansione((), (problema,)) if problema is not None else NESSUNA_SCANSIONE
    return Scansione((_voce_pagine(fonti.corso, pagine),), ())


def fase_figure(fonti: FontiCorso) -> Scansione:
    """Return the figure entry: every image a note shows must be where LaTeX will look for it.

    The rule is the one of ``latex/build.py``: a Markdown link is a path from the folder of the note,
    an Obsidian embed is found by file name anywhere under that folder, and a PNG is satisfied by a PDF
    of the same name. Addresses (``https://``) are not files. Images inside code are not shown, so
    they are not asked for. The vector twin of a figure and the script that draws it are not checked.
    """
    vault = fonti.vault
    if vault.cartella is None:
        return NESSUNA_SCANSIONE
    mancanti = _immagini_mancanti(fonti)
    mostrate = sum(len(nota.immagini) for nota in vault.note)
    if mancanti:
        motivo = f"{len(mancanti)} immagini mancanti: {elenca(mancanti)}"
        return Scansione((voce_del_corso(fonti.corso, FASE_FIGURE, MANCANTE, motivo),), ())
    motivo = f"{mostrate} immagini nelle note, tutte presenti" if mostrate else "nessuna immagine nelle note"
    return Scansione((voce_del_corso(fonti.corso, FASE_FIGURE, FATTO, motivo),), ())


def _immagini_mancanti(fonti: FontiCorso) -> List[str]:
    """Return ``note: image`` for each image a note of the vault shows that is not there, once each."""
    indice = _NomiSottoCartella(fonti.root)
    mancanti = (f"{nota.relativo}: {immagine.destinazione}" for nota in fonti.vault.note for immagine in nota.immagini
                if not _immagine_presente(fonti.root, nota, immagine, indice))
    return list(dict.fromkeys(mancanti))


def _motivo_senza_moodle(corso: Corso) -> str:
    """Return the finding for a course none of whose Moodle folders is in this copy of the repository."""
    cartelle = SEPARATORE_ELENCO.join(corso.moodle) or "nessuna cartella configurata"
    return f"nessuna cartella Moodle del corso in {MOODLE_DIR}/ ({cartelle}): slide non cercate, fase dispensa non calcolata"


def _e_pdf(relativo: PurePosixPath) -> bool:
    """Return whether the file is a PDF, whatever the case of its suffix."""
    return relativo.suffix.lower() == SUFFISSO_PDF


def _e_in_cartella_di_slide(relativo: PurePosixPath, regole: RegoleDispensa) -> bool:
    """Return whether the file sits under a first-level folder whose name looks like slides."""
    return len(relativo.parts) > 1 and regole.cartella_pacchi.search(nome_composto(relativo.parts[0])) is not None


def _voce_dispensa(fonti: FontiCorso, pacchi: Sequence[FileDiMoodle], orologio: Orologio) -> Voce:
    """Judge the course: the decks, the chapters and the built handout."""
    capitoli = fonti.vault.capitoli
    if not capitoli:
        return voce_del_corso(fonti.corso, FASE_DISPENSA, MANCANTE, _motivo_senza_capitoli(fonti, pacchi))
    problemi = [*_pacchi_non_citati(capitoli, pacchi), *_pacchi_piu_recenti(fonti, pacchi, orologio),
                *_fonti_assenti(fonti, capitoli)]
    if problemi:
        return voce_del_corso(fonti.corso, FASE_DISPENSA, STANTIO, SEPARATORE_PROBLEMI.join(problemi))
    slide = f"pacchi di slide citati e non piu' recenti della dispensa: {len(pacchi)}" if pacchi else "nessun pacco di slide"
    return voce_del_corso(fonti.corso, FASE_DISPENSA, FATTO, f"capitoli: {len(capitoli)}; {slide}")


def _motivo_senza_capitoli(fonti: FontiCorso, pacchi: Sequence[FileDiMoodle]) -> str:
    """Say that no note of the vault names a source, and how many decks wait to become chapters."""
    cartella = lettura.relativo(fonti.root, fonti.vault.cartella) if fonti.vault.cartella else ""
    attesa = f" ({len(pacchi)} pacchi di slide da trasformare)" if pacchi else ""
    return f"nessun capitolo: nessuna nota di {cartella} indica una fonte in «source»{attesa}"


def _nome_della_fonte(fonte: str) -> str:
    """Return the file name a ``source`` header names, in composed form."""
    return nome_composto(PurePosixPath(fonte).name)


def _pacchi_non_citati(capitoli: Sequence[NotaVault], pacchi: Sequence[FileDiMoodle]) -> List[str]:
    """Return the sentence about decks no chapter names, empty when every deck is named."""
    citati = {_nome_della_fonte(capitolo.fonte) for capitolo in capitoli}
    non_citati = [pacco.percorso.name for pacco in pacchi if nome_composto(pacco.percorso.name) not in citati]
    if not non_citati:
        return []
    return [f"slide cambiate, non citate da nessuna nota ({len(non_citati)}): {elenca(non_citati)}"]


def _pacchi_piu_recenti(fonti: FontiCorso, pacchi: Sequence[FileDiMoodle], orologio: Orologio) -> List[str]:
    """Return the sentence about decks changed after the handout was built, empty when none was."""
    costruita = fonti.momento_dispensa(orologio)
    if costruita is None:
        return []
    cambiati = [pacco for pacco in _momenti_dei_pacchi(pacchi, orologio) if pacco.momento.e_piu_recente_di(costruita)]
    if not cambiati:
        return []
    ultimo = max(cambiati, key=lambda pacco: pacco.momento.secondi).momento
    nomi = [pacco.nome for pacco in cambiati]
    date = f"{ultimo.descrizione()}; dispensa: {costruita.descrizione()}"
    return [f"slide cambiate dopo l'ultima dispensa ({len(nomi)}): {elenca(nomi)} ({date})"]


def _momenti_dei_pacchi(pacchi: Sequence[FileDiMoodle], orologio: Orologio) -> List[FileDatato]:
    """Return the name and last change of each deck whose date can be read."""
    momenti = [FileDatato(pacco.percorso.name, momento) for pacco in pacchi
               if (momento := orologio.quando(pacco.percorso)) is not None]
    return momenti


def _fonti_assenti(fonti: FontiCorso, capitoli: Sequence[NotaVault]) -> List[str]:
    """Return the sentence about sources a chapter names that no Moodle folder holds, empty when all are there."""
    presenti = {nome_composto(file.percorso.name) for file in fonti.moodle.file}
    citate = dict.fromkeys(_nome_della_fonte(capitolo.fonte) for capitolo in capitoli
                           if not RIFERIMENTO_ESTERNO.match(capitolo.fonte))
    assenti = [fonte for fonte in citate if fonte not in presenti]
    return [f"fonti citate dai capitoli e assenti da Moodle ({len(assenti)}): {elenca(assenti)}"] if assenti else []


def _conta_pagine(root: Path, pdf: Path) -> Tuple[Optional[int], Optional[Esito]]:
    """Return the pages of ``pdf``, or ``None`` and the finding that says why they could not be counted."""
    nome = lettura.relativo(root, pdf)
    try:
        pagine = strumenti.pdf_page_count(pdf)
    except OSError as errore:
        return None, Esito(AVVISO, nome, f"pdfinfo non utilizzabile ({lettura.motivo(errore)}): pagine non contate")
    if not pagine:
        return None, Esito(AVVISO, nome, "pagine non leggibili: il file non risulta un PDF valido")
    return pagine, None


def _voce_pagine(corso: Corso, pagine: int) -> Voce:
    """Judge the pages of the handout against the target with integer arithmetic, so 144 of 120 is exactly 20%."""
    obiettivo = corso.pagine_testo
    scarto = (pagine - obiettivo) * PERCENTUALE
    percentuale = scarto // obiettivo
    if scarto > SOGLIA_PROPOSTA_PERCENTUALE * obiettivo:
        dettaglio = f"{pagine} pagine contro {obiettivo} previste (+{percentuale}%): calibra va avviato a mano"
        return voce_del_corso(corso, FASE_CALIBRA, MANCANTE, MOTIVO_PROPOSTA, (dettaglio,))
    if scarto > TOLLERANZA_PERCENTUALE * obiettivo:
        motivo = f"{pagine} pagine contro {obiettivo} previste (+{percentuale}%): oltre il {TOLLERANZA_PERCENTUALE}% ammesso"
        return voce_del_corso(corso, FASE_CALIBRA, STANTIO, motivo)
    if scarto < -TOLLERANZA_PERCENTUALE * obiettivo:
        motivo = f"{pagine} pagine, sotto le {obiettivo} previste: calibra taglia soltanto"
        return voce_del_corso(corso, FASE_CALIBRA, FATTO, motivo)
    motivo = f"{pagine} pagine contro {obiettivo} previste: entro il {TOLLERANZA_PERCENTUALE}%"
    return voce_del_corso(corso, FASE_CALIBRA, FATTO, motivo)


class _NomiSottoCartella:
    """The file names under a folder, listed once each, for the embeds that Obsidian finds by name."""

    def __init__(self, root: Path) -> None:
        """Create an index of the repository at ``root``; a folder is listed the first time it is asked about."""
        self._root = root
        self._nomi: Dict[Path, FrozenSet[str]] = {}

    def contiene(self, cartella: Path, nome: str) -> bool:
        """Return whether a file named ``nome`` is anywhere under ``cartella``, whatever the Unicode form of either."""
        if cartella not in self._nomi:
            trovati, _ = lettura.elenca_file(self._root, cartella, ricorsivo=True)
            self._nomi[cartella] = frozenset(nome_composto(percorso.name) for percorso in trovati)
        return nome_composto(nome) in self._nomi[cartella]


def _immagine_presente(root: Path, nota: NotaVault, immagine: RiferimentoImmagine, indice: _NomiSottoCartella) -> bool:
    """Return whether the image a note shows exists, by the rule of ``latex/build.py``."""
    if RIFERIMENTO_ESTERNO.match(immagine.destinazione):
        return True
    if immagine.incorporata:
        nome = PurePosixPath(immagine.destinazione)
        return any(indice.contiene(nota.percorso.parent, forma.name) for forma in _forme_dell_immagine(nome))
    candidato = nota.percorso.parent / immagine.destinazione
    return any(lettura.dentro(root, forma) and forma.is_file() for forma in _forme_dell_immagine(candidato))


def _forme_dell_immagine(percorso: PercorsoPuro) -> List[PercorsoPuro]:
    """Return what satisfies an image: itself, and for a PNG the PDF of the same name that LaTeX takes instead."""
    if percorso.suffix.lower() == SUFFISSO_PNG:
        return [percorso, percorso.with_suffix(SUFFISSO_PDF)]
    return [percorso]
