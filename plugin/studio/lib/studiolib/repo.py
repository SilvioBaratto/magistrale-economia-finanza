"""Where the repository lives, for every skill and script that must not hard-code a path."""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass, fields
from pathlib import Path
from typing import Any, Collection, Dict, List, Mapping, Optional, Tuple

from .testo import CODIFICA_IN_LETTURA

ROOT_VARIABLE = "STUDIO_ROOT"
RECORDER_VARIABLE = "RECORDER_BIN"
SUFFISSO_TOML = ".toml"
REPO_CONFIG = Path(".studio") / "repo.toml"
# plugin/studio/lib/studiolib/repo.py: studiolib, lib, studio and plugin sit between this file and
# the repository root. Moving the library one level deeper breaks the fallback, and a test pins it.
PARENTS_TO_REPO_ROOT = 4
# The public export holds a repo.toml without these two: they name a machine path and the private
# repository, and the builds that run from the export need neither.
OPTIONAL_REPO_KEYS = ("recorder", "repo_privato")


def repo_root() -> Path:
    """Return the root of the repository the caller works on.

    The answer is recomputed on every call, so a test can change ``$STUDIO_ROOT`` or its working
    directory between calls. In order: ``$STUDIO_ROOT`` when it is set and not empty; else the
    nearest ancestor of the current directory (itself included) that holds ``.studio/repo.toml``;
    else the repository that holds this library, so a script started outside any configured
    folder still finds the repository it lives in.

    A non-empty ``$STUDIO_ROOT`` is returned as given: this function does not check that the folder
    exists or holds a repository, so callers that need one must validate it.
    """
    return radice_dichiarata() or Path(__file__).resolve().parents[PARENTS_TO_REPO_ROOT]


def radice_dichiarata() -> Optional[Path]:
    """Return the root that the environment or the working directory names, ``None`` when neither does.

    This is ``repo_root`` without its last resort. A command that may run before the repository is set up
    (``studio.py init``) uses it so that it does not mistake the folder that holds the library for the repository.
    """
    forced = os.environ.get(ROOT_VARIABLE)
    if forced:
        return Path(forced)
    return trova_radice(Path.cwd())


def trova_radice(partenza: Path) -> Optional[Path]:
    """Return the nearest ancestor of ``partenza`` (itself included) that holds ``.studio/repo.toml``.

    Unlike ``repo_root`` this has no fallback: a caller that must not guess, such as a hook that runs
    in any project, gets ``None`` for a folder outside the repository.
    """
    for folder in (partenza, *partenza.parents):
        if (folder / REPO_CONFIG).is_file():
            return folder
    return None


@dataclass(frozen=True)
class RepoConfig:
    """The settings that belong to the whole repository, read from ``.studio/repo.toml``.

    Attributes:
        autore: Author name printed on the title page of every PDF.
        universita: University name printed on the title page.
        anno_accademico: Academic year printed on the title page, e.g. ``2026/2027``.
        file_modalita: Path, relative to the repository root, of the file that records how each
            exam is held.
        prezzo_minuto: Cost of one minute of transcription, in dollars.
        repo_pubblico: ``owner/name`` of the public repository the export is pushed to.
        pubblico_ammesso: Glob patterns of the files a push to the public repository may change
            without the user's approval.
        recorder: Where the program that records a lecture may be, in the order they are tried (one text in the
            file reads as one candidate); ``~`` is expanded by ``percorso_recorder``. Empty when the
            configuration has none, as in the public export, which has no recorder.
        repo_privato: ``owner/name`` of the private repository that holds this collection.
            Absent from the configuration the public export ships, which must not name it.
    """

    autore: str
    universita: str
    anno_accademico: str
    file_modalita: str
    prezzo_minuto: float
    repo_pubblico: str
    pubblico_ammesso: Tuple[str, ...]
    recorder: Tuple[str, ...] = ()
    repo_privato: Optional[str] = None


def leggi_toml(path: Path) -> Dict[str, Any]:
    """Read one TOML file of the configuration.

    Args:
        path: File to read.

    Returns:
        The parsed top-level table.

    Raises:
        FileNotFoundError: If ``path`` does not exist; the message names it.
        ValueError: If the content is not UTF-8 or not valid TOML; the message names the file.
            A leading byte-order mark, which Notepad adds on saving, is ignored.
    """
    try:
        # tomllib refuses a byte-order mark, and a person edits this file.
        return tomllib.loads(path.read_bytes().decode(CODIFICA_IN_LETTURA))
    except FileNotFoundError:
        raise FileNotFoundError(f"{path}: file di configurazione assente") from None
    except UnicodeDecodeError as error:
        # tomllib decodes the bytes before it parses, so a Latin-1 save would otherwise surface
        # as a decode error that never mentions which file it came from.
        raise ValueError(f"{path}: il file non e' UTF-8 ({error})") from error
    except tomllib.TOMLDecodeError as error:
        raise ValueError(f"{path}: TOML non valido ({error})") from error


def radice_effettiva(root: Optional[Path]) -> Path:
    """Return ``root`` when given, else the repository ``repo_root()`` finds.

    Args:
        root: Repository root a caller passed explicitly, or ``None``.
    """
    return repo_root() if root is None else root


def controlla_chiavi(tabella: Mapping[str, Any], ammesse: Collection[str], dove: str) -> None:
    """Reject the keys of ``tabella`` that are not in ``ammesse``.

    A misspelt key would otherwise be dropped without a word and its default would apply, which
    is how a typo in a policy ends up unnoticed.

    Args:
        tabella: Parsed TOML table to check.
        ammesse: Every key the schema knows for this table.
        dove: File and table the message names, e.g. ``corsi/ecc.toml [esame]``.

    Raises:
        ValueError: Listing the unknown keys.
    """
    sconosciute = sorted(set(tabella) - set(ammesse))
    if sconosciute:
        raise ValueError(f"{dove}: chiavi sconosciute: {', '.join(sconosciute)}")


def carica_repo(root: Optional[Path] = None) -> RepoConfig:
    """Read ``.studio/repo.toml`` of the repository at ``root``.

    Args:
        root: Repository root; ``repo_root()`` when omitted.

    Raises:
        FileNotFoundError: If the file is missing.
        ValueError: If the file is not valid TOML, has an unknown top-level key, lacks a required
            key (every one but ``recorder`` and ``repo_privato``), holds a value of the wrong kind
            or an empty ``recorder`` or ``repo_privato``; the message names the file.
    """
    path = radice_effettiva(root) / REPO_CONFIG
    impostazioni = leggi_toml(path)
    nomi = [campo.name for campo in fields(RepoConfig)]
    controlla_chiavi(impostazioni, nomi, str(path))
    assenti = [nome for nome in nomi if nome not in impostazioni and nome not in OPTIONAL_REPO_KEYS]
    if assenti:
        raise ValueError(f"{path}: chiavi mancanti: {', '.join(assenti)}")
    _controlla_tipi_repo(impostazioni, path)
    valori = {**impostazioni, "pubblico_ammesso": tuple(impostazioni["pubblico_ammesso"]),
              "prezzo_minuto": float(impostazioni["prezzo_minuto"])}
    if "recorder" in impostazioni:
        valori["recorder"] = _candidati_del_recorder(impostazioni["recorder"])
    return RepoConfig(**valori)


def _candidati_del_recorder(valore: str | List[str]) -> Tuple[str, ...]:
    """Return the ``recorder`` of the file as the tuple of candidates: one text is a single candidate."""
    return (valore,) if isinstance(valore, str) else tuple(valore)


def _controlla_tipi_repo(impostazioni: Mapping[str, Any], path: Path) -> None:
    """Raise ``ValueError`` naming ``path`` if a value of ``repo.toml`` has the wrong kind.

    A key that is absent is skipped: ``carica_repo`` has already rejected every absent key that is
    required. An optional key that is present must hold text (``recorder`` also a list of texts), and
    not an empty one, because an empty value is a half-written entry rather than the absence the file
    may express by omission.
    """
    for campo in fields(RepoConfig):
        if campo.name not in impostazioni:
            continue
        valore = impostazioni[campo.name]
        if not _ha_il_tipo_giusto(campo.name, valore):
            raise ValueError(f"{path}: «{campo.name}» ha un valore del tipo sbagliato")
        if campo.name in OPTIONAL_REPO_KEYS and _e_vuoto(valore):
            raise ValueError(f"{path}: «{campo.name}» e' vuoto: togli la chiave se non serve")


def _ha_il_tipo_giusto(nome: str, valore: Any) -> bool:
    """Return whether ``valore`` has the kind the ``repo.toml`` key ``nome`` is defined with."""
    if nome == "prezzo_minuto":
        return isinstance(valore, (int, float)) and not isinstance(valore, bool)
    if nome == "pubblico_ammesso":
        return _e_un_elenco_di_testi(valore)
    if nome == "recorder":
        return isinstance(valore, str) or _e_un_elenco_di_testi(valore)
    return isinstance(valore, str)


def _e_un_elenco_di_testi(valore: Any) -> bool:
    """Return whether ``valore`` is a list whose every item is text."""
    return isinstance(valore, list) and all(isinstance(voce, str) for voce in valore)


def _e_vuoto(valore: str | List[str]) -> bool:
    """Return whether an optional value is a half-written entry: empty text, an empty list or an empty item."""
    voci = [valore] if isinstance(valore, str) else valore
    return not voci or not all(voci)


def percorso_recorder(config: RepoConfig) -> Path:
    """Return the recorder executable to run.

    The paths in the configuration win because the shell variable is machine-local and has gone
    stale before (it pointed into a virtual environment that no longer existed). A list holds one
    spelling per system, since a virtual environment keeps its programs in ``bin/`` on macOS and
    Linux and in ``Scripts\\`` on Windows.

    Args:
        config: Repository configuration whose ``recorder`` candidates are tried in order, each with
            ``~`` expanded. It may have none (the public export's), which leaves only ``$RECORDER_BIN``.

    Returns:
        The first configured path that exists, else ``$RECORDER_BIN`` if that exists.

    Raises:
        FileNotFoundError: If none exists; the message lists every candidate and ``$RECORDER_BIN``, or
            says that no recorder is configured when ``config.recorder`` is empty.
    """
    # An empty text would become the current folder, which exists and would be run as the recorder.
    candidati = [Path(testo).expanduser() for testo in config.recorder if testo]
    for candidato in candidati:
        if candidato.exists():
            return candidato
    ambiente = os.environ.get(RECORDER_VARIABLE)
    if ambiente and Path(ambiente).expanduser().exists():
        return Path(ambiente).expanduser()
    indicato = ambiente or f"variabile {RECORDER_VARIABLE} non impostata"
    if not candidati:
        raise FileNotFoundError(
            f"recorder non configurato: manca «recorder» in {REPO_CONFIG} e "
            f"{indicato} (da ${RECORDER_VARIABLE})"
        )
    elenco = ", ".join(str(candidato) for candidato in candidati)
    raise FileNotFoundError(
        f"recorder non trovato: {elenco} (da repo.toml), {indicato} (da ${RECORDER_VARIABLE})"
    )
