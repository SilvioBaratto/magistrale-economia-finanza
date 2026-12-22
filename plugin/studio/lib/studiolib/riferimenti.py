"""The references a Markdown line makes to files, notes and headings, and how they resolve on disk.

Extraction is pure text work and the resolver is the only part that touches the file system. A
reference that points outside the repository is never followed: it is reported as one the check
could not verify, and nothing outside the root is opened or listed.
"""

from __future__ import annotations

import os
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, FrozenSet, Iterator, List, Optional, Sequence, Set, Tuple
from urllib.parse import unquote

from .esiti import AVVISO, ERRORE, Esito
from .lettura import (CARTELLA_LATEX, CARTELLE_SALTATE, ESAMI_DIR, FILE_GITIGNORE, SUFFISSO_MARKDOWN, VAULT_DIR, dentro,
                      leggi_righe_del_repo, percorri, relativo, voce_sul_disco)
from .markdown import SEGNAPOSTO_CODICE, scorri_righe
from .posizioni import CARTELLA_SKILL_DEL_REPO, cartelle_della_skill_di
from .testo import percorso_come_testo

LINK = "link"
WIKILINK = "wikilink"
INCORPORA = "incorpora"
CODICE = "codice"

# ``[[nota#titolo|alias]]`` and ``![[figura.png|300]]``; the embed mark is captured separately.
WIKILINK_MODELLO = re.compile(r"(?P<incorpora>!?)\[\[(?P<contenuto>[^\[\]\n]{1,300})\]\]")
# ``](target "title")`` with a target in angle brackets (it may hold spaces) or bare.
LINK_MODELLO = re.compile(
    r"\]\([ \t]{0,10}(?:<(?P<angolare>[^<>\n]{1,500})>|(?P<semplice>[^()\s<>]{1,500}))"
    r"(?:[ \t]{1,10}(?:\"[^\"\n]{0,200}\"|'[^'\n]{0,200}'))?[ \t]{0,10}\)")
# Inline math can hold ``[[`` and ``](`` (matrices, intervals); it is blanked before the search.
MATEMATICA_IN_RIGA = re.compile(r"\$\$[^$]{0,2000}\$\$|\$[^$\n]{1,400}\$")
SCHEMA_URL = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
PREFISSO_TITOLO = re.compile(r"^[ \t]{0,3}#{1,6}[ \t]++")
NON_ALFANUMERICO = re.compile(r"[\W_]+")

# Extensions that mark a code span as the name of a file of the repository; ``v1.2`` or ``e.g.`` are not.
ESTENSIONI_DI_FILE = frozenset({"py", "md", "toml", "json", "jsonl", "yaml", "yml", "tex", "sh", "txt", "csv",
                                "pdf", "png", "jpg", "jpeg", "svg", "xlsx", "docx", "js", "lua", "html", "css"})
ESTENSIONI_DI_SCRIPT = frozenset({"py", "sh", "js", "lua"})
ESTENSIONI_ALLEGATI = frozenset({SUFFISSO_MARKDOWN, ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".pdf", ".mp3", ".mp4",
                                 ".m4a", ".csv", ".xlsx", ".txt", ".canvas", ".html"})
CARATTERI_DI_PERCORSO = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-/")
LUNGHEZZA_MASSIMA_PERCORSO = 300
# ``NN``, ``YYYY``, ``MM``, ``DD`` and ``XX`` stand for a number or a date in a name pattern, not for a file.
SEGNAPOSTO_NEL_NOME = re.compile(r"(?<![A-Za-z])(?:NN+|YYYY|MM|DD|XX+)(?![A-Za-z])")
CARATTERI_DI_MODELLO = frozenset("<>{}*?$[]|:\0")
MARCA_BLOCCO = "^"
SEPARATORE_ANCORE = "#"
MOTIVO_FILE_NON_TROVATO = "file non trovato"
# The exam sources sit under ``latex/`` but are not the build toolchain: a script in them is a course's own.
ESAMI_FUORI_DAL_TOOLCHAIN = frozenset({ESAMI_DIR.name})
NESSUNA_CARTELLA_SALTATA: FrozenSet[str] = frozenset()
# A ``.gitignore`` line that is one plain folder name: ``github/`` or ``/github/``.
CARTELLA_IGNORATA = re.compile(r"/?(?P<nome>[\w.-]{1,100})/")


@dataclass(frozen=True)
class Riferimento:
    """One reference found on a line.

    Attributes:
        forma: ``LINK`` for ``[t](path)``, ``WIKILINK`` for ``[[nota]]``, ``INCORPORA`` for
            ``![[figura.png]]`` and ``CODICE`` for a file name in a code span.
        bersaglio: The path or note name without its anchor; empty for a reference to the same file.
        ancora: What follows ``#``: a heading, a chain of headings or a block id (``^id``); empty if none.
        scritto: The reference as written, for messages.
    """

    forma: str
    bersaglio: str
    ancora: str
    scritto: str


Problema = Tuple[str, str]


def estrai_riferimenti(prosa: str, codice: Sequence[str]) -> List[Riferimento]:
    """Return the references of one line, each once, in the order they appear.

    Args:
        prosa: The line with its code spans lifted out (``markdown.separa_codice``).
        codice: The contents of those code spans.

    Returns:
        Wikilinks and embeds, Markdown links and images, and the code spans that look like the
        name of a file. URLs, ``mailto:``, absolute and ``~`` paths, and anything inside inline
        math are not references to the repository and are left out.
    """
    senza_formule = MATEMATICA_IN_RIGA.sub(SEGNAPOSTO_CODICE, prosa)
    trovati = [*_wikilink(senza_formule), *_link(senza_formule), *_menzioni_nel_codice(codice)]
    return list(dict.fromkeys(trovati))


def normalizza_titolo(titolo: str) -> str:
    """Return ``titolo`` folded for comparison: NFC, case-folded, punctuation and emphasis marks dropped."""
    piegato = unicodedata.normalize("NFC", titolo).casefold()
    return NON_ALFANUMERICO.sub(" ", piegato).strip()


class Risolutore:
    """Checks, against the files of one repository, that references lead somewhere.

    Notes are looked up by file name in the whole ``obsidian/`` tree, the course's own vault first;
    a link is a path relative to the referencing file, the vault or the root; a file name in a code
    span is judged by ``_Menzioni``. The indexes are built on first use and live as long as the
    object, so a run reads the tree once.
    """

    def __init__(self, root: Path, vault: Optional[Path]) -> None:
        self._root = root
        self._vault = vault
        self._avvisi: List[Esito] = []
        self._menzioni = _Menzioni(root, self._avvisi)
        self._note: Optional[Dict[str, List[Path]]] = None
        self._titoli: Dict[Path, Optional[Set[str]]] = {}
        self._nomi_sul_disco: Dict[Tuple[Path, str], Optional[str]] = {}

    def avvisi(self) -> List[Esito]:
        """Return the warnings about the folders that could not be listed while resolving.

        The indexes are built when a reference first needs them, so ask after the last ``verifica``:
        a note inside such a folder shows as missing, and the warning says why.
        """
        return list(self._avvisi)

    def verifica(self, riferimento: Riferimento, sorgente: Path) -> Optional[Problema]:
        """Check one reference made by ``sorgente``.

        Returns:
            ``None`` when it resolves; otherwise the level (``ERRORE`` or ``AVVISO``) and the reason.
        """
        if riferimento.forma == CODICE:
            return self._menzioni.verifica(riferimento.bersaglio, sorgente)
        destinazione, problema = self._destinazione(riferimento, sorgente)
        if problema is not None or destinazione is None or not riferimento.ancora:
            return problema
        return self._verifica_ancora(riferimento.ancora, destinazione)

    def _destinazione(self, riferimento: Riferimento, sorgente: Path) -> Tuple[Optional[Path], Optional[Problema]]:
        """Return the file a link or wikilink points to, or why there is none; the source itself for ``#titolo``."""
        if not riferimento.bersaglio:
            return sorgente, None
        if riferimento.forma == LINK:
            return self._trova_percorso(riferimento.bersaglio, sorgente)
        nota = self._trova_nota(riferimento.bersaglio)
        return (nota, None) if nota is not None else (None, (ERRORE, "nota o file non trovato nel vault"))

    def _trova_percorso(self, bersaglio: str, sorgente: Path) -> Tuple[Optional[Path], Optional[Problema]]:
        """Resolve a relative path against the source's folder, the vault and the root, in that order.

        A file that the disk finds under another case is not a match: GitHub and Linux would not open
        it, so the verdict must not depend on the operating system that runs the check.
        """
        basi = [sorgente.parent]
        if self._vault is not None:
            basi.append(self._vault)
        basi.append(self._root)
        esce = False
        ortografia_sul_disco: Optional[str] = None
        for base in basi:
            candidato = base / bersaglio
            if not dentro(self._root, candidato):
                esce = True
            elif candidato.exists():
                diversa = self._ortografia_diversa(candidato)
                if diversa is None:
                    return candidato, None
                ortografia_sul_disco = ortografia_sul_disco or diversa
        if ortografia_sul_disco is not None:
            return None, (ERRORE, f"{MOTIVO_FILE_NON_TROVATO}: sul disco si chiama «{ortografia_sul_disco}»")
        if esce:
            return None, (AVVISO, "esce dal repository: non verificato")
        return None, (ERRORE, MOTIVO_FILE_NON_TROVATO)

    def _ortografia_diversa(self, candidato: Path) -> Optional[str]:
        """Return how the disk spells ``candidato`` (from the root) when that differs in case, else ``None``.

        Each segment is compared with the listing of its folder, never with the result of opening the
        joined path: that inherits the folding of the file system. The comparison is lexical, so a
        path that does not lead back under the root, or a folder that cannot be listed, is not judged.
        """
        radice = Path(os.path.normpath(self._root))
        try:
            scritte = Path(os.path.normpath(candidato)).relative_to(radice).parts
        except ValueError:
            return None
        cartella, reali = radice, []
        for scritta in scritte:
            reale = self._nome_sul_disco(cartella, scritta)
            if reale is None:
                break
            reali.append(reale)
            cartella = cartella / reale
        reali.extend(scritte[len(reali):])
        ortografia = percorso_come_testo(Path(*reali))
        return None if ortografia == percorso_come_testo(Path(*scritte)) else ortografia

    def _nome_sul_disco(self, cartella: Path, nome: str) -> Optional[str]:
        """Return the name ``cartella`` lists for ``nome`` in any case, looked up once per folder and name."""
        chiave = (cartella, nome)
        if chiave not in self._nomi_sul_disco:
            self._nomi_sul_disco[chiave] = voce_sul_disco(cartella, nome, ignora_maiuscole=True)
        return self._nomi_sul_disco[chiave]

    def _trova_nota(self, nome: str) -> Optional[Path]:
        """Return the file a wikilink names, found by file name anywhere under ``obsidian/``.

        A name without a known extension is a note, so ``.md`` is tried first; a match inside the
        course's vault wins over one elsewhere.
        """
        chiave = _chiave_nome(nome)
        da_provare = [chiave] if _ha_estensione(chiave) else [f"{chiave}{SUFFISSO_MARKDOWN}", chiave]
        for voce in da_provare:
            trovati = self._cerca_per_nome(voce)
            if trovati:
                nel_vault = [percorso for percorso in trovati if self._vault and percorso.is_relative_to(self._vault)]
                return (nel_vault or trovati)[0]
        return None

    def _cerca_per_nome(self, chiave: str) -> List[Path]:
        """Return the files under ``obsidian/`` whose name, or folder-qualified name, is ``chiave``."""
        candidati = self._indice_note().get(chiave.rsplit("/", 1)[-1], [])
        if "/" not in chiave:
            return candidati
        return [percorso for percorso in candidati if f"/{_chiave_nome(percorso.as_posix())}".endswith(f"/{chiave}")]

    def _indice_note(self) -> Dict[str, List[Path]]:
        """Return every file under ``obsidian/`` by case- and accent-folded file name, built once."""
        if self._note is None:
            self._note = {}
            for corrente, _, nomi in _percorri(self._root, self._avvisi, self._root / VAULT_DIR):
                for nome in sorted(nomi):
                    self._note.setdefault(_chiave_nome(nome), []).append(Path(corrente) / nome)
        return self._note

    def _verifica_ancora(self, ancora: str, destinazione: Path) -> Optional[Problema]:
        """Check the heading part of a reference against the headings of ``destinazione``.

        A block id (``^id``) counts as resolved as long as the file exists, and a file that is not
        Markdown has no headings to check.
        """
        if destinazione.suffix.lower() != SUFFISSO_MARKDOWN or not destinazione.is_file():
            return None
        titoli = self._titoli_di(destinazione)
        nome = relativo(self._root, destinazione)
        if titoli is None:
            return AVVISO, f"intestazioni di «{nome}» non leggibili: non verificato"
        for parte in ancora.split(SEPARATORE_ANCORE):
            if parte and not parte.startswith(MARCA_BLOCCO) and normalizza_titolo(parte) not in titoli:
                return ERRORE, f"intestazione «{parte}» assente in «{nome}»"
        return None

    def _titoli_di(self, file: Path) -> Optional[Set[str]]:
        """Return the folded headings of ``file``, or ``None`` if it cannot be read; read once per file."""
        if file not in self._titoli:
            righe, problema = leggi_righe_del_repo(self._root, file)
            self._titoli[file] = None if problema is not None else _titoli_delle_righe(righe)
        return self._titoli[file]


class _Menzioni:
    """Judges the file names that a document writes in code spans.

    A name with a folder is a path and must exist relative to the document or to a folder above it.
    A bare script name (``calc.py``) must exist there too, in the ``scripts/`` of the skill the
    document belongs to, or anywhere in the build toolchain (``latex/`` outside ``latex/esami/``),
    which is where the skills' documents mean it when they name a script without a folder. A bare
    name of any other kind (``progress.md``) is a file the pipeline writes while it runs and is not
    judged.
    """

    def __init__(self, root: Path, avvisi: List[Esito]) -> None:
        self._root = root
        self._avvisi = avvisi
        self._cartelle_locali: Optional[FrozenSet[str]] = None
        self._nomi: Dict[Path, FrozenSet[str]] = {}

    def verifica(self, menzione: str, sorgente: Path) -> Optional[Problema]:
        """Return why ``menzione`` does not resolve for ``sorgente``, or ``None`` if it does or cannot be told."""
        if menzione.split("/", 1)[0] in self._locali():
            return None
        for base in self._basi(sorgente):
            candidato = base / menzione
            if dentro(self._root, candidato) and candidato.exists():
                return None
        if "/" not in menzione and menzione in self._script_noti(sorgente):
            return None
        return ERRORE, "file non trovato nel repository"

    def _basi(self, sorgente: Path) -> List[Path]:
        """Return the folders a name may be relative to: the source's and each folder above it up to the root."""
        try:
            cartella = sorgente.parent.relative_to(self._root)
        except ValueError:
            return [sorgente.parent, self._root]
        return [self._root / cartella, *(self._root / antenato for antenato in cartella.parents)]

    def _script_noti(self, sorgente: Path) -> FrozenSet[str]:
        """Return the file names of the skill the source belongs to and of the build toolchain."""
        nomi = self._nomi_sotto(self._root / CARTELLA_LATEX, ESAMI_FUORI_DAL_TOOLCHAIN)
        for cartella in self._cartelle_della_skill(sorgente):
            nomi = nomi | self._nomi_sotto(cartella, NESSUNA_CARTELLA_SALTATA)
        return nomi

    def _cartelle_della_skill(self, sorgente: Path) -> List[Path]:
        """Return the folders of the skills that hold ``sorgente``, or none if it is not in a skill.

        A skill of the plugin keeps its scripts, tests and references in separate folders (``calibra`` has its
        script in the folder of ``dispensa``), so the table says where to look; a skill that stays in
        ``.claude/skills/`` (a ``capire-*`` one) is its own folder.
        """
        try:
            relativa = sorgente.relative_to(self._root)
        except ValueError:
            return []
        cartelle = [self._root / cartella for cartella in cartelle_della_skill_di(relativa)]
        livello = len(CARTELLA_SKILL_DEL_REPO.parts)
        if len(relativa.parts) > livello and relativa.parts[:livello] == CARTELLA_SKILL_DEL_REPO.parts:
            cartelle.append(self._root / CARTELLA_SKILL_DEL_REPO / relativa.parts[livello])
        return cartelle

    def _nomi_sotto(self, cartella: Path, saltate: FrozenSet[str]) -> FrozenSet[str]:
        """Return the names of the files under ``cartella``, not entering the folders in ``saltate``; read once."""
        if cartella not in self._nomi:
            trovati: Set[str] = set()
            for _, sottocartelle, nomi in _percorri(self._root, self._avvisi, cartella):
                sottocartelle[:] = [nome for nome in sottocartelle if nome not in saltate and nome not in CARTELLE_SALTATE]
                trovati.update(nomi)
            self._nomi[cartella] = frozenset(trovati)
        return self._nomi[cartella]

    def _locali(self) -> FrozenSet[str]:
        """Return the top-level folders that ``.gitignore`` lists by name: they exist on the user's disk, not in a checkout."""
        if self._cartelle_locali is None:
            righe, problema = leggi_righe_del_repo(self._root, self._root / FILE_GITIGNORE)
            voci = [] if problema is not None else [CARTELLA_IGNORATA.fullmatch(riga.strip()) for riga in righe]
            self._cartelle_locali = frozenset(trovata["nome"] for trovata in voci if trovata)
        return self._cartelle_locali


def _percorri(root: Path, avvisi: List[Esito], cartella: Path) -> Iterator[Tuple[str, List[str], List[str]]]:
    """Walk ``cartella`` like ``os.walk``, adding a warning to ``avvisi`` for each folder it cannot list.

    A folder that is not there yields nothing and no warning: absence is not unreadability.
    """
    if not cartella.is_dir():
        return iter(())
    return percorri(root, cartella, avvisi)


def _titoli_delle_righe(righe: Sequence[str]) -> Set[str]:
    """Return the folded text of every heading outside fenced blocks."""
    titoli = set()
    for riga in scorri_righe(righe):
        prefisso = PREFISSO_TITOLO.match(riga.testo)
        if prefisso:
            titoli.add(normalizza_titolo(riga.testo[prefisso.end():].rstrip(" \t#")))
    return titoli


def _wikilink(prosa: str) -> List[Riferimento]:
    """Return the wikilinks and embeds of a line."""
    trovati = []
    for trovato in WIKILINK_MODELLO.finditer(prosa):
        destinazione = trovato["contenuto"].partition("|")[0].rstrip("\\").strip()
        bersaglio, _, ancora = destinazione.partition(SEPARATORE_ANCORE)
        if bersaglio.strip() or ancora.strip():
            forma = INCORPORA if trovato["incorpora"] else WIKILINK
            trovati.append(Riferimento(forma, bersaglio.strip(), ancora.strip(), trovato[0]))
    return trovati


def _link(prosa: str) -> List[Riferimento]:
    """Return the Markdown links and images of a line that point to a file or to a heading of the same one."""
    trovati = []
    for trovato in LINK_MODELLO.finditer(prosa):
        grezzo = unquote(trovato["angolare"] or trovato["semplice"])
        bersaglio, _, ancora = grezzo.partition(SEPARATORE_ANCORE)
        if _e_riferimento_al_repository(bersaglio, ancora):
            trovati.append(Riferimento(LINK, bersaglio, ancora, grezzo))
    return trovati


def _e_riferimento_al_repository(bersaglio: str, ancora: str) -> bool:
    """Return whether a link target is a path of the repository or an anchor in the same file.

    A URL, an absolute or home path and a template (``{nome}``, ``<id>``) are not. A bare word
    with no folder, extension or anchor is not either: ``](x)`` after a bracket is most often math.
    """
    if not bersaglio:
        return bool(ancora)
    if SCHEMA_URL.match(bersaglio) or bersaglio.startswith(("/", "~")):
        return False
    if any(carattere in CARATTERI_DI_MODELLO for carattere in bersaglio):
        return False
    return "/" in bersaglio or "." in bersaglio


def _menzioni_nel_codice(codice: Sequence[str]) -> List[Riferimento]:
    """Return the code spans that are the name of a file: a path with a known extension and nothing else."""
    return [Riferimento(CODICE, voce, "", voce) for voce in codice if _sembra_un_file(voce)]


def _sembra_un_file(voce: str) -> bool:
    """Return whether a code span reads as the relative path of a file of the repository."""
    if not 0 < len(voce) <= LUNGHEZZA_MASSIMA_PERCORSO or not set(voce) <= CARATTERI_DI_PERCORSO:
        return False
    if voce.startswith("/") or "//" in voce or SEGNAPOSTO_NEL_NOME.search(voce):
        return False
    nome, _, estensione = voce.rsplit("/", 1)[-1].rpartition(".")
    if not nome:
        return False
    # A bare ``progress.md`` or ``manifest.json`` is most often a file the pipeline writes while it
    # runs; a bare script name is a claim that the script exists.
    ammesse = ESTENSIONI_DI_FILE if "/" in voce else ESTENSIONI_DI_SCRIPT
    return estensione.lower() in ammesse


def _chiave_nome(nome: str) -> str:
    """Return ``nome`` folded the way Obsidian compares file names: NFC and case-insensitive."""
    return unicodedata.normalize("NFC", nome).casefold()


def _ha_estensione(chiave: str) -> bool:
    """Return whether a folded wikilink name already ends with a known attachment extension."""
    return Path(chiave).suffix in ESTENSIONI_ALLEGATI
