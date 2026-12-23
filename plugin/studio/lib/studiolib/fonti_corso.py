"""What the stages of a course after the lectures find on disk: the vault, the Moodle folders and the exam material.

The handout, calibration, figure, exam, build and export stages (design §5.3) all start from the same
three listings, so they are read once per course here and handed to the stages. Every file is untrusted
input: one that cannot be read, a link that leaves the repository, a named pipe, an oversized note or a
malformed header becomes a warning that names the file, and the other files are still read.
"""

from __future__ import annotations

import fnmatch
import os
import re
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import List, Optional, Tuple

from . import lettura
from .corsi import SYNC_CONFLICT, Corso, Prodotto
from .esiti import AVVISO, Esito
from .lettura import A_CAPO, ESAMI_DIR
from .lezioni_fonti import MOODLE_DIR, PREFISSO_NASCOSTO
from .markdown import scorri_righe
from .tempi import Momento, Orologio
from .testo import split_frontmatter

DISPENSE_DIR = Path("dispense")
USCITE_ESAMI_DIR = Path("esami")
CARTELLA_SORGENTI = "src"
SUFFISSO_PDF = ".pdf"
PARTE_PADRE = ".."
CHIAVE_FONTE = "source"
CHIAVE_APPUNTI = "appunti"
TITOLO = re.compile(r"^#{1,6}\s+(?P<titolo>.+?)\s*$")
# The two ways a note shows an image, as ``latex/build.py`` ``embed_images`` reads them: a Markdown link,
# whose path starts from the note's folder, and an Obsidian embed, found by file name under that folder.
IMMAGINE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")
INCORPORATA = re.compile(r"!\[\[([^\]|]+?\.(?:png|jpe?g|pdf))(?:\|[^\]]*)?\]\]", re.IGNORECASE)
MOTIVO_FUORI_DAL_REPOSITORY = "collegamento che esce dal repository: cartella non letta"
MOTIVO_COLLEGAMENTO_FUORI_DALLA_CARTELLA = "collegamento che esce dalla cartella Moodle: file non considerato"
# A ``source`` or an image written as an address, which no file of the repository stands for.
RIFERIMENTO_ESTERNO = re.compile(r"^[a-z][a-z0-9+.-]*://", re.IGNORECASE)


@dataclass(frozen=True)
class RiferimentoImmagine:
    """An image a note shows.

    Attributes:
        destinazione: The path or file name as the note writes it.
        incorporata: ``True`` for an Obsidian embed (``![[fig.png]]``, found by name), ``False`` for a
            Markdown link (``![](assets/fig.png)``, a path from the note's folder).
    """

    destinazione: str
    incorporata: bool


@dataclass(frozen=True)
class NotaVault:
    """A note of the vault, as the course stages need it.

    Attributes:
        percorso: Where the file is.
        relativo: Its path from the repository root with ``/`` separators.
        in_radice: ``True`` for a note directly in the vault folder, where the handout chapters live.
        fonte: Value of ``source`` in the header, the slide deck the chapter comes from; empty when absent.
        intestazioni: Titles of its headings, outside code blocks.
        immagini: The images it shows, outside code blocks.
        appunti: Value of ``appunti`` in the header, the lecture notes a chapter written from notes was built
            from, as note names joined by ``;``; empty when absent.
    """

    percorso: Path
    relativo: str
    in_radice: bool
    fonte: str
    intestazioni: Tuple[str, ...]
    immagini: Tuple[RiferimentoImmagine, ...]
    appunti: str = ""


@dataclass(frozen=True)
class Vault:
    """The notes of the vault folder of a course, with the warnings met while reading them.

    Attributes:
        cartella: The vault folder; ``None`` when the course has none or it cannot be read.
        note: Every note under it, in path order.
        avvisi: What could not be read, and why there is no folder when there is none to read.
    """

    cartella: Optional[Path]
    note: Tuple[NotaVault, ...]
    avvisi: Tuple[Esito, ...]

    @property
    def note_radice(self) -> Tuple[NotaVault, ...]:
        """The notes directly in the vault folder: the ones the handout is built from."""
        return tuple(nota for nota in self.note if nota.in_radice)

    @property
    def capitoli(self) -> Tuple[NotaVault, ...]:
        """The handout chapters: the notes directly in the vault folder that name a source as ``source``."""
        return tuple(nota for nota in self.note_radice if nota.fonte)


@dataclass(frozen=True)
class FileDiMoodle:
    """A file under a Moodle folder of a course.

    Attributes:
        percorso: Where the file is.
        relativo: Its path from the Moodle folder it was found under.
    """

    percorso: Path
    relativo: PurePosixPath


@dataclass(frozen=True)
class FileMoodle:
    """The files of the Moodle folders of a course.

    Attributes:
        cartelle: The folders of ``Moodle/`` that exist, the current edition first.
        file: Every file under them, hidden files left out, in folder and name order.
        avvisi: Folders and links that leave the repository or cannot be listed.
    """

    cartelle: Tuple[Path, ...]
    file: Tuple[FileDiMoodle, ...]
    avvisi: Tuple[Esito, ...]


@dataclass(frozen=True)
class FileProdotto:
    """The files of one exam product of a course.

    Attributes:
        prodotto: The product, as configured.
        cartella_sorgenti: Where its Markdown sources are kept.
        cartella_pdf: Where its PDFs are written.
        sorgenti: The sources that match the product's glob.
        pdf: The PDFs whose name matches the glob with ``.pdf`` for its suffix.
        avvisi: The glob that cannot be used, folders that leave the repository.
    """

    prodotto: Prodotto
    cartella_sorgenti: Path
    cartella_pdf: Path
    sorgenti: Tuple[Path, ...]
    pdf: Tuple[Path, ...]
    avvisi: Tuple[Esito, ...]

    @property
    def conteggio(self) -> int:
        """How many files the product has: its sources, or its PDFs when the sources are not kept here.

        A generated product leaves its sources in a build folder that is not tracked, and the entry-test
        bank is built from Moodle, so for them the PDFs stand for the sources.
        """
        return len(self.sorgenti or self.pdf)


@dataclass(frozen=True)
class FontiCorso:
    """Everything the stages of a course after the lectures read, listed once.

    Attributes:
        root: Repository root.
        corso: The course.
        vault: Its notes.
        moodle: Its Moodle files.
        prodotti: The files of each exam product, in the order of the configuration.
    """

    root: Path
    corso: Corso
    vault: Vault
    moodle: FileMoodle
    prodotti: Tuple[FileProdotto, ...]

    @property
    def avvisi(self) -> Tuple[Esito, ...]:
        """The warnings met while listing, without repetitions."""
        trovati = (*self.vault.avvisi, *self.moodle.avvisi, *(a for file in self.prodotti for a in file.avvisi))
        return tuple(dict.fromkeys(trovati))

    @property
    def dispensa(self) -> Optional[Path]:
        """Where the built handout is, ``None`` when the course names no handout file."""
        return self.root / DISPENSE_DIR / f"{self.corso.pdf}{SUFFISSO_PDF}" if self.corso.pdf else None

    def momento_dispensa(self, orologio: Orologio) -> Optional[Momento]:
        """When the built handout last changed; ``None`` when there is none or it is not a plain file of the repository."""
        pdf = self.dispensa
        if pdf is None or not pdf_presente(self.root, pdf)[0]:
            return None
        return orologio.quando(pdf)


def leggi_fonti(root: Path, corso: Corso) -> FontiCorso:
    """List the notes, the Moodle files and the exam files of ``corso`` once for all its stages."""
    prodotti = tuple(file_del_prodotto(root, corso, prodotto) for prodotto in corso.prodotti)
    return FontiCorso(root, corso, leggi_vault(root, corso), elenca_moodle(root, corso), prodotti)


def leggi_vault(root: Path, corso: Corso) -> Vault:
    """Read every note of the vault folder of ``corso``, subfolders included.

    Args:
        root: Repository root.
        corso: Course whose ``obsidian`` folder is read.

    Returns:
        The notes, and a warning for each note or folder that could not be read. A course with no vault
        gives an empty result and no warning; one whose folder is missing or leaves ``obsidian/`` gives
        a warning and no folder.
    """
    cartella, problemi = lettura.cartella_vault(root, corso)
    avvisi = lettura.come_avvisi(problemi)
    if cartella is None:
        return Vault(None, (), tuple(avvisi))
    file, problemi_elenco = lettura.elenca_markdown(root, cartella, ricorsivo=True)
    avvisi.extend(problemi_elenco)
    note: List[NotaVault] = []
    for percorso in file:
        if _e_nascosto(percorso.relative_to(cartella)):
            continue
        nota, problema = _leggi_nota(root, cartella, percorso)
        if problema is not None:
            avvisi.append(problema)
        if nota is not None:
            note.append(nota)
    return Vault(cartella, tuple(note), tuple(avvisi))


def elenca_moodle(root: Path, corso: Corso) -> FileMoodle:
    """List the files under each Moodle folder of ``corso`` that exists.

    Args:
        root: Repository root.
        corso: Course whose ``moodle`` folders are listed. A folder that is not in this copy of the
            repository is left out without a word: the export has none.

    Returns:
        The folders found, every file under them and the warnings met on the way.
    """
    base = root / MOODLE_DIR
    cartelle: List[Path] = []
    file: List[FileDiMoodle] = []
    avvisi: List[Esito] = []
    for nome in corso.moodle:
        cartella = base / nome
        if not cartella.is_dir():
            continue
        if not lettura.dentro(base, cartella):
            avvisi.append(Esito(AVVISO, lettura.relativo(root, cartella), MOTIVO_FUORI_DAL_REPOSITORY))
            continue
        trovati, problemi = lettura.elenca_file(root, cartella, ricorsivo=True)
        cartelle.append(cartella)
        avvisi.extend(problemi)
        for percorso in trovati:
            elemento, problema = _file_della_cartella(root, cartella, percorso)
            file.extend([] if elemento is None else [elemento])
            avvisi.extend([] if problema is None else [problema])
    return FileMoodle(tuple(cartelle), tuple(file), tuple(avvisi))


def file_del_prodotto(root: Path, corso: Corso, prodotto: Prodotto) -> FileProdotto:
    """Find the sources and the PDFs of ``prodotto``, each counted in the folder of that product only.

    Two products of one course can have globs that overlap (the Econometria solutions are
    ``ECON_Sol_*.md`` and its exercises ``ECON_*.md``), so each is looked for in its own folder: a
    generated product in the folder of its generator under ``latex/esami/``, any other in the folder of
    the course.

    Args:
        root: Repository root.
        corso: Course the product belongs to.
        prodotto: The product, whose ``glob`` names its sources.
    """
    slug = _slug_del_prodotto(corso, prodotto)
    cartella_sorgenti = root / ESAMI_DIR / slug / CARTELLA_SORGENTI
    cartella_pdf = root / USCITE_ESAMI_DIR / slug
    modello_pdf = os.path.splitext(prodotto.glob)[0] + SUFFISSO_PDF
    sorgenti, avvisi_sorgenti = _corrispondenti(root, cartella_sorgenti, prodotto.glob)
    pdf, avvisi_pdf = _corrispondenti(root, cartella_pdf, modello_pdf)
    return FileProdotto(prodotto, cartella_sorgenti, cartella_pdf, sorgenti, pdf, (*avvisi_sorgenti, *avvisi_pdf))


def pdf_presente(root: Path, pdf: Path) -> Tuple[bool, Optional[Esito]]:
    """Say whether ``pdf`` is a plain file inside the repository, and why not when it is something else.

    Returns:
        ``(True, None)`` for a usable file; ``(False, None)`` when there is no such file; ``(False,
        finding)`` for a link that leaves the repository, a named pipe, a folder or a file that cannot
        be examined. Nothing is opened.
    """
    if not os.path.lexists(pdf):
        return False, None
    problema = lettura.problema_del_file(root, pdf)
    return problema is None, problema


def _file_della_cartella(root: Path, cartella: Path, percorso: Path) -> Tuple[Optional[FileDiMoodle], Optional[Esito]]:
    """Return ``percorso`` as a file of the Moodle folder ``cartella``, or why it is left out.

    A hidden file is left out without a word; a link that leaves the folder is left out and named.
    """
    relativo = percorso.relative_to(cartella)
    if _e_nascosto(relativo):
        return None, None
    if not lettura.dentro(cartella, percorso):
        return None, Esito(AVVISO, lettura.relativo(root, percorso), MOTIVO_COLLEGAMENTO_FUORI_DALLA_CARTELLA)
    return FileDiMoodle(percorso, PurePosixPath(relativo.as_posix())), None


def _leggi_nota(root: Path, cartella: Path, percorso: Path) -> Tuple[Optional[NotaVault], Optional[Esito]]:
    """Read one note of the vault; ``None`` and the warning when it cannot be read."""
    righe, problema = lettura.leggi_righe_del_repo(root, percorso)
    if problema is not None:
        return None, problema
    meta, corpo = split_frontmatter(A_CAPO.join(righe))
    intestazioni: List[str] = []
    immagini: List[RiferimentoImmagine] = []
    for riga in scorri_righe(corpo.split(A_CAPO)):
        titolo = TITOLO.match(riga.testo)
        if titolo is not None:
            intestazioni.append(titolo["titolo"])
        immagini.extend(_immagini_della_riga(riga.prosa))
    nota = NotaVault(percorso=percorso, relativo=lettura.relativo(root, percorso),
                     in_radice=percorso.parent == cartella, fonte=meta.get(CHIAVE_FONTE, "").strip(),
                     intestazioni=tuple(intestazioni), immagini=tuple(immagini),
                     appunti=meta.get(CHIAVE_APPUNTI, "").strip())
    return nota, None


def _immagini_della_riga(prosa: str) -> List[RiferimentoImmagine]:
    """Return the images a line of prose shows: embeds first, then Markdown links."""
    incorporate = [RiferimentoImmagine(destinazione, True) for destinazione in INCORPORATA.findall(prosa)]
    collegate = [RiferimentoImmagine(destinazione, False) for destinazione in IMMAGINE.findall(prosa)]
    return [*incorporate, *collegate]


def _e_nascosto(relativo: Path) -> bool:
    """Return whether a part of ``relativo`` starts with a dot: a ``.DS_Store``, a ``._`` copy, a ``.trash`` folder."""
    return any(parte.startswith(PREFISSO_NASCOSTO) for parte in relativo.parts)


def _slug_del_prodotto(corso: Corso, prodotto: Prodotto) -> str:
    """Return the folder of ``prodotto`` under ``latex/esami/`` and ``esami/``: the course id unless a generator names one."""
    if prodotto.generatore:
        try:
            slug = PurePosixPath(prodotto.generatore).parent.relative_to(PurePosixPath(ESAMI_DIR.as_posix()))
        except ValueError:
            return corso.id
        if slug.parts and PARTE_PADRE not in slug.parts:
            return slug.as_posix()
    return corso.id


def _corrispondenti(root: Path, cartella: Path, modello: str) -> Tuple[Tuple[Path, ...], Tuple[Esito, ...]]:
    """Return the files directly in ``cartella`` that match ``modello``, in name order, and the warnings met."""
    if not cartella.is_dir():
        return (), ()
    nome = lettura.relativo(root, cartella)
    if not lettura.dentro(root, cartella):
        return (), (Esito(AVVISO, nome, MOTIVO_FUORI_DAL_REPOSITORY),)
    try:
        trovati = sorted(percorso for percorso in cartella.glob(modello) if _e_un_candidato(percorso))
    except (ValueError, NotImplementedError, OSError) as errore:
        return (), (Esito(AVVISO, nome, f"modello «{modello}» non utilizzabile ({errore}): nessun file cercato"),)
    return tuple(trovati), ()


def _e_un_candidato(percorso: Path) -> bool:
    """Return whether a glob hit is a file to count: not a folder, a conflict copy or a hidden file.

    A link that leaves the repository still counts here; reading the file names it.
    """
    return (not percorso.is_dir() and not percorso.name.startswith(PREFISSO_NASCOSTO)
            and not fnmatch.fnmatchcase(percorso.name, SYNC_CONFLICT))
