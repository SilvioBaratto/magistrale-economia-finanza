"""The course stages of ``studio.py stato`` after the lectures: dispensa, calibra, figure, esami, build and export (design §5.3).

Every stage reads files, never writes: it lists what is on disk once (``fonti_corso``), compares dates
through one clock (``tempi``) and returns entries and the findings it met. The stages are independent, so a
folder that cannot be read or a skill script that does not load costs the stages that need it and no other.
"""

from __future__ import annotations

import filecmp
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, List, Mapping, Optional, Sequence, Tuple

from . import lettura
from .corsi import Corso
from .esiti import AVVISO, Esito
from .fonti_corso import (MOTIVO_FUORI_DAL_REPOSITORY, SUFFISSO_PDF, FileProdotto, FontiCorso, NotaVault, leggi_fonti,
                          pdf_presente)
from .stato import (FASE_BUILD, FASE_EXPORT, FATTO, MANCANTE, NESSUNA_SCANSIONE, SEPARATORE_PROBLEMI, STANTIO,
                    Scansione, Voce, elenca, voce_del_corso)
from .stato_dispensa import fase_calibra, fase_dispensa, fase_figure
from .stato_esami import fase_esami
from .tempi import FileDatato, Momento, Orologio

CARTELLA_EXPORT = "github"
CHIAVE_DISPENSA = "dispensa"
MOTIVO_EXPORT_NON_DISPONIBILE = "export non disponibile qui"


@dataclass(frozen=True)
class PdfVecchio:
    """A PDF older than the source it is built from.

    Attributes:
        nome: File name of the PDF.
        sorgente: When the source last changed.
        pdf: When the PDF last changed.
    """

    nome: str
    sorgente: Momento
    pdf: Momento


def fasi_corso(root: Path, corso: Corso, registro: Sequence[Mapping[str, Any]]) -> List[Voce]:
    """Return the entries of the course stages of ``corso``: dispensa, calibra, figure, esami, build and export.

    Args:
        root: Repository root.
        corso: Course to scan.
        registro: Ledger entries. These stages judge files on disk and read none of them; the argument keeps
            the signature of ``stato.lezioni``, so the command passes the same arguments to both.
    """
    return list(scansiona_corso(root, corso).voci)


def scansiona_corso(root: Path, corso: Corso, orologio: Optional[Orologio] = None) -> Scansione:
    """Compute the course stages of ``corso`` from the files on disk, with the findings met on the way.

    Args:
        root: Repository root.
        corso: Course to scan.
        orologio: Clock that dates the files; one clock shared by several courses reads git once. A new
            one is made when omitted.

    Returns:
        The entries of the stages that apply to the course, and the findings, without repetitions. The
        finding that dates fall back to modification times, when git cannot answer, is among them.
    """
    orologio = orologio or Orologio(root)
    fonti = leggi_fonti(root, corso)
    fasi = [fase_dispensa(fonti, orologio), fase_calibra(fonti), fase_figure(fonti), fase_esami(fonti, orologio),
            fase_build(fonti, orologio), fase_export(fonti)]
    unite = _unisci(fasi)
    avvisi = dict.fromkeys((*fonti.avvisi, *unite.avvisi, *orologio.avvisi))
    return Scansione(unite.voci, tuple(avvisi))


def fase_build(fonti: FontiCorso, orologio: Orologio) -> Scansione:
    """Return the build entries: the handout and each product against the files they are made from.

    A PDF that is absent is ``mancante``; one older than a source is ``stantio``; otherwise ``fatto``. The
    handout is made from the notes directly in the vault folder and is keyed ``dispensa``; a product is
    made from its sources, each paired with the PDF of the same name, and is keyed by its ``tipo``. A
    generated product keeps its sources outside the repository and has no entry here. The volumes that
    gather a product and the lecture-note PDFs are not checked.
    """
    return _unisci([_build_dispensa(fonti, orologio), *(_build_prodotto(fonti, file, orologio) for file in fonti.prodotti)])


def fase_export(fonti: FontiCorso) -> Scansione:
    """Return the export entry: the PDFs of the course against their copy in ``github/``.

    Only a course with ``pubblica.export`` is compared. Without ``github/`` (the worktree and the
    scratch copies have none) the export is ``mancante`` with ``MOTIVO_EXPORT_NON_DISPONIBILE``, which is
    a state and not an error. With it, a PDF with no copy or a different one makes the export ``stantio``.
    The text sources are not compared: the export rewrites them.
    """
    corso = fonti.corso
    if not corso.pubblica_export:
        return NESSUNA_SCANSIONE
    cartella = fonti.root / CARTELLA_EXPORT
    if not cartella.is_dir():
        return Scansione((voce_del_corso(corso, FASE_EXPORT, MANCANTE, MOTIVO_EXPORT_NON_DISPONIBILE),), ())
    if not lettura.dentro(fonti.root, cartella):
        avviso = Esito(AVVISO, lettura.relativo(fonti.root, cartella), MOTIVO_FUORI_DAL_REPOSITORY)
        return Scansione((voce_del_corso(corso, FASE_EXPORT, MANCANTE, MOTIVO_EXPORT_NON_DISPONIBILE),), (avviso,))
    return _confronta_con_l_export(fonti, cartella)


def _unisci(fasi: Iterable[Scansione]) -> Scansione:
    """Put the entries and the findings of several stages together, in order."""
    elenco = list(fasi)
    return Scansione(tuple(voce for fase in elenco for voce in fase.voci),
                     tuple(avviso for fase in elenco for avviso in fase.avvisi))


def _build_dispensa(fonti: FontiCorso, orologio: Orologio) -> Scansione:
    """Judge the built handout against the newest note directly in the vault folder."""
    pdf, note = fonti.dispensa, fonti.vault.note_radice
    if pdf is None or not note:
        return NESSUNA_SCANSIONE
    presente, problema = pdf_presente(fonti.root, pdf)
    nome = lettura.relativo(fonti.root, pdf)
    if problema is not None:
        return Scansione((), (problema,))
    if not presente:
        motivo = f"{nome} assente: dispensa da compilare"
        return Scansione((voce_del_corso(fonti.corso, FASE_BUILD, MANCANTE, motivo, chiave=CHIAVE_DISPENSA),), ())
    costruita, ultima = orologio.quando(pdf), _nota_piu_recente(note, orologio)
    if costruita is None or ultima is None:
        return NESSUNA_SCANSIONE
    if not ultima.momento.e_piu_recente_di(costruita):
        motivo = f"{nome} non piu' vecchio delle note del vault"
        return Scansione((voce_del_corso(fonti.corso, FASE_BUILD, FATTO, motivo, chiave=CHIAVE_DISPENSA),), ())
    motivo = f"{nome} piu' vecchio di {ultima.nome} ({ultima.momento.descrizione()}; dispensa: {costruita.descrizione()})"
    return Scansione((voce_del_corso(fonti.corso, FASE_BUILD, STANTIO, motivo, chiave=CHIAVE_DISPENSA),), ())


def _nota_piu_recente(note: Sequence[NotaVault], orologio: Orologio) -> Optional[FileDatato]:
    """Return the newest of ``note`` with its date, ``None`` when no date can be read."""
    datate = [FileDatato(nota.percorso.name, momento) for nota in note
              if (momento := orologio.quando(nota.percorso)) is not None]
    return max(datate, key=lambda file: file.momento.secondi, default=None)


def _build_prodotto(fonti: FontiCorso, file: FileProdotto, orologio: Orologio) -> Scansione:
    """Judge the PDFs of a product against the sources they are built from, one source and one PDF of the same name."""
    if not file.sorgenti:
        return NESSUNA_SCANSIONE
    assenti: List[str] = []
    vecchi: List[PdfVecchio] = []
    avvisi: List[Esito] = []
    for sorgente in file.sorgenti:
        pdf = file.cartella_pdf / f"{sorgente.stem}{SUFFISSO_PDF}"
        presente, problema = pdf_presente(fonti.root, pdf)
        avvisi.extend([] if problema is None else [problema])
        if not presente:
            assenti.append(pdf.name)
        else:
            vecchi.extend(_se_piu_vecchio(sorgente, pdf, orologio))
    return Scansione((_voce_build_prodotto(fonti.corso, file, assenti, vecchi),), tuple(avvisi))


def _se_piu_vecchio(sorgente: Path, pdf: Path, orologio: Orologio) -> List[PdfVecchio]:
    """Return ``pdf`` as outdated when it is older than ``sorgente``, otherwise nothing."""
    momento_sorgente, momento_pdf = orologio.quando(sorgente), orologio.quando(pdf)
    if momento_sorgente is None or momento_pdf is None or not momento_sorgente.e_piu_recente_di(momento_pdf):
        return []
    return [PdfVecchio(pdf.name, momento_sorgente, momento_pdf)]


def _voce_build_prodotto(corso: Corso, file: FileProdotto, assenti: Sequence[str], vecchi: Sequence[PdfVecchio]) -> Voce:
    """Turn the missing and the outdated PDFs of a product into its entry."""
    chiave = file.prodotto.tipo
    problemi = []
    if assenti:
        problemi.append(f"PDF assenti ({len(assenti)}): {elenca(list(assenti))}")
    if vecchi:
        primo = vecchi[0]
        dettaglio = f"{primo.nome}: sorgente {primo.sorgente.descrizione()}, PDF {primo.pdf.descrizione()}"
        nomi = elenca([vecchio.nome for vecchio in vecchi])
        problemi.append(f"PDF piu' vecchi del sorgente ({len(vecchi)}): {nomi} ({dettaglio})")
    stato = MANCANTE if assenti else STANTIO if vecchi else FATTO
    motivo = SEPARATORE_PROBLEMI.join(problemi) or f"PDF aggiornati rispetto ai sorgenti: {len(file.sorgenti)}"
    return voce_del_corso(corso, FASE_BUILD, stato, motivo, chiave=chiave)


def _pdf_del_corso(fonti: FontiCorso) -> Tuple[List[Path], List[Esito]]:
    """Return the PDFs the course exports (handout and products) that are plain files, and findings for the others."""
    candidati = [fonti.dispensa] if fonti.dispensa is not None else []
    candidati.extend(percorso for file in fonti.prodotti for percorso in file.pdf)
    locali: List[Path] = []
    avvisi: List[Esito] = []
    for percorso in candidati:
        presente, problema = pdf_presente(fonti.root, percorso)
        locali.extend([percorso] if presente else [])
        avvisi.extend([] if problema is None else [problema])
    return locali, avvisi


def _confronta_con_l_export(fonti: FontiCorso, cartella: Path) -> Scansione:
    """Compare each PDF of the course with the same path under ``github/``, byte for byte."""
    locali, avvisi = _pdf_del_corso(fonti)
    da_riesportare: List[str] = []
    for locale in locali:
        relativo = locale.relative_to(fonti.root)
        uguale, problemi = _copia_uguale(fonti.root, locale, cartella / relativo)
        avvisi.extend(problemi)
        if not uguale:
            da_riesportare.append(lettura.relativo(fonti.root, locale))
    if da_riesportare:
        motivo = f"PDF da riesportare in {CARTELLA_EXPORT}/ ({len(da_riesportare)}): {elenca(da_riesportare)}"
        return Scansione((voce_del_corso(fonti.corso, FASE_EXPORT, STANTIO, motivo),), tuple(avvisi))
    motivo = f"{len(locali)} PDF identici alla copia in {CARTELLA_EXPORT}/" if locali else "nessun PDF locale da confrontare"
    return Scansione((voce_del_corso(fonti.corso, FASE_EXPORT, FATTO, motivo),), tuple(avvisi))


def _copia_uguale(root: Path, locale: Path, copia: Path) -> Tuple[bool, List[Esito]]:
    """Return whether ``copia`` holds the same bytes as ``locale``, with the finding when it is not a file that can be read.

    A copy that is absent, is a link out of the repository, a pipe or cannot be read counts as different.
    """
    presente, problema = pdf_presente(root, copia)
    if not presente:
        return False, [] if problema is None else [problema]
    try:
        return filecmp.cmp(locale, copia, shallow=False), []
    except OSError as errore:
        motivo = f"file illeggibile ({lettura.motivo(errore)}): non confrontato"
        return False, [Esito(AVVISO, lettura.relativo(root, copia), motivo)]
