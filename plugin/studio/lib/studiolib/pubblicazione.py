"""The commands the user runs to publish, as text (design §5.4, §5.6).

Nothing here starts a process: ``studio.py pubblica`` prints these lines and the user runs them, so the push to a
repository, which only the user's account may do, is never made from the pipeline. A line is built to run exactly as
printed from any folder: it names the repository with ``git -C`` and quotes every name for a POSIX shell, paths in
their ``/`` form (``C:/Users/...`` on Windows, where the shell is Git Bash). A name
that carries a control character cannot be quoted so that it prints safely, so it is left out and reported written
out; a root or a repository name that has one stops the command.

The address of a remote is read and printed here as text too: it is whatever the configuration of the export folder
says, so it is untrusted, and a login inside it is never printed.
"""

from __future__ import annotations

import re
import shlex
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

from .stato_corso import CARTELLA_EXPORT
from .testo import ELLISSI, stampabile

RAMO_PRIVATO = "feature/pubblica-{giorno}"
RAMO_PUBBLICO = "feature/export-{giorno}"
REMOTO = "origin"
RAMO_PRINCIPALE = "main"
TITOLO_PRIVATO = "Salva le modifiche locali del {giorno} nel repository privato"
TITOLO_PUBBLICO = "Aggiorna la versione pubblica del {giorno}"
CORPO_DELLA_PR = "Creata con studio.py pubblica."
NOTA_PRIVATA = ("Il controllo con diff --stat deve restare vuoto: altrimenti il cambio di ramo toglie file tracciati "
                "qui e, via Syncthing, sulle altre macchine.")
NOTA_PUBBLICA = ("Il repository e' pubblico: il merge della PR pubblica il contenuto, quindi guarda la PR prima di "
                 "unirla. L'export sta sul disco sincronizzato e Syncthing propaga alle altre macchine ogni file che "
                 "toglie o crea.")
ESCLUSO = "non incluso, il nome ha caratteri non stampabili: {nome}"
TITOLO_CON_ORIGINE = "{titolo} (origin di {cartella}/: {origine})"
NESSUN_REMOTO = "nessuno"
LUNGHEZZA_MASSIMA_REMOTO = 200
# GitHub owners and repositories are made of these characters; anything else is not a name this check can compare.
_NOME_NEL_REMOTO = r"(?P<proprietario>[A-Za-z0-9._-]+)/(?P<nome>[A-Za-z0-9._-]+?)(?:\.git)?/?"
# ``[indirizzo rimosso]:owner/name`` and ``https://[login@]github.com/owner/name``, ``ssh://`` and ``http://`` included:
# the host is matched whole, so ``github.com.example`` and ``example/github.com/...`` are other places.
_REMOTO_SCP = re.compile(rf"git@(?i:github\.com):{_NOME_NEL_REMOTO}", re.ASCII)
_REMOTO_URL = re.compile(rf"(?:https?|ssh|git)://(?:[^/]*@)?(?i:github\.com)/{_NOME_NEL_REMOTO}", re.ASCII)
# Everything between ``://`` and the last ``@`` of the authority: a user, or a user and a token.
_CREDENZIALI_NEL_REMOTO = re.compile(r"(?<=://)[^/]*@")


class NomeNonStampabile(ValueError):
    """A root or a repository name has a character that cannot be put in a command that prints safely."""


@dataclass(frozen=True)
class BloccoDiComandi:
    """A sequence of commands for one repository.

    Attributes:
        titolo: What the block is, one line.
        note: Sentences that go with it, printed before the commands.
        comandi: The commands, in the order they run; each is a complete line for a POSIX shell.
        esclusi: A line for each changed path that was left out because its name has a control character, the
            name written out.
    """

    titolo: str
    note: Tuple[str, ...]
    comandi: Tuple[str, ...]
    esclusi: Tuple[str, ...] = ()


def comandi_privato(root: Path, repo_privato: str, percorsi: Sequence[str], giorno: date) -> BloccoDiComandi:
    """Build the commands that put the changed files of the private repository on a branch and open its PR.

    There is no merge: the user merges the PR. Files are staged by name (never ``add -A``), taken literally, so a
    name with ``[``, ``*`` or a leading ``:`` is the file and not a pattern.

    Args:
        root: The private repository, where ``studio.py`` runs.
        repo_privato: ``owner/name`` of the private repository on GitHub.
        percorsi: The changed paths relative to ``root`` with ``/`` separators, as git lists them.
        giorno: The day, for the branch and the title.

    Returns:
        The block; with no path, or none that can be printed, there are no commands.

    Raises:
        NomeNonStampabile: If ``root`` or ``repo_privato`` has a control character.
    """
    cartella, repo = _cita(root.as_posix()), _cita(repo_privato)
    stampabili = sorted(percorso for percorso in set(percorsi) if percorso.isprintable())
    esclusi = tuple(ESCLUSO.format(nome=stampabile(percorso))
                    for percorso in sorted(set(percorsi)) if not percorso.isprintable())
    titolo_del_blocco = f"Repo privato {stampabile(repo_privato)}"
    if not stampabili:
        return BloccoDiComandi(titolo_del_blocco, (), (), esclusi)
    ramo = RAMO_PRIVATO.format(giorno=giorno.isoformat())
    titolo = _cita(TITOLO_PRIVATO.format(giorno=giorno.isoformat()))
    git = f"git -C {cartella}"
    comandi = (*_per_arrivare_al_ramo(git, ramo),
               f"{git} --literal-pathspecs add -- {' '.join(_cita(percorso) for percorso in stampabili)}",
               *_per_pubblicare_il_ramo(git, ramo, titolo, repo))
    return BloccoDiComandi(titolo_del_blocco, (NOTA_PRIVATA,), comandi, esclusi)


def comandi_pubblico(root: Path, repo_pubblico: str, giorno: date, origine: Optional[str] = None) -> BloccoDiComandi:
    """Build the commands that put the export folder on a branch of the public repository and open its PR.

    The export folder is one export, rebuilt whole, so everything in it is staged with ``add -A``; its own
    ``.gitignore`` leaves out the intermediate files. There is no merge: the merge publishes, and the user decides.

    Args:
        root: The private repository, which holds the export folder.
        repo_pubblico: ``owner/name`` of the public repository on GitHub.
        giorno: The day, for the branch and the title.
        origine: ``owner/name`` the export folder was cloned from, shown next to ``repo_pubblico`` so the user sees
            where the push goes from and where the PR goes to; left out of the title when ``None``.

    Raises:
        NomeNonStampabile: If ``root`` or ``repo_pubblico`` has a control character.
    """
    cartella = _cita((root / CARTELLA_EXPORT).as_posix())
    repo = _cita(repo_pubblico)
    ramo = RAMO_PUBBLICO.format(giorno=giorno.isoformat())
    titolo = _cita(TITOLO_PUBBLICO.format(giorno=giorno.isoformat()))
    git = f"git -C {cartella}"
    comandi = (*_per_arrivare_al_ramo(git, ramo), f"{git} add -A", *_per_pubblicare_il_ramo(git, ramo, titolo, repo))
    intestazione = f"Export pubblico {stampabile(repo_pubblico)}"
    if origine is not None:
        intestazione = TITOLO_CON_ORIGINE.format(titolo=intestazione, cartella=CARTELLA_EXPORT,
                                                 origine=stampabile(origine))
    return BloccoDiComandi(intestazione, (NOTA_PUBBLICA,), comandi)


def nome_dal_remoto(indirizzo: str) -> Optional[str]:
    """Return ``owner/name`` of the GitHub repository that a remote address names, ``None`` if it names no such one.

    The forms are the ones git prints for a clone: ``[indirizzo rimosso]:owner/name``, ``https://github.com/owner/name``
    and ``ssh://[indirizzo rimosso]/owner/name``, with or without ``.git`` and a closing ``/``, and a login before the
    host. The host is compared in any case; the owner and the name are returned as written. A path on this disk, a
    host that only contains ``github.com`` and an address with more segments are not repositories of GitHub.

    Args:
        indirizzo: The text of the address, as ``git remote get-url`` printed it (a closing line break is dropped).
    """
    testo = indirizzo.strip()
    trovato = _REMOTO_SCP.fullmatch(testo) or _REMOTO_URL.fullmatch(testo)
    return f"{trovato['proprietario']}/{trovato['nome']}" if trovato else None


def descrizione_del_remoto(indirizzo: Optional[str]) -> str:
    """Return the address of a remote as text that is safe to put in a message.

    A GitHub address is described by ``owner/name`` alone, which holds no login. Any other address is cut after
    ``LUNGHEZZA_MASSIMA_REMOTO`` characters, loses what stands before an ``@`` in its authority (a token has no
    business in a message) and has its control characters written out, so it cannot forge a line or move the cursor.

    Args:
        indirizzo: The address, or ``None`` when the folder has no remote.
    """
    if indirizzo is None:
        return NESSUN_REMOTO
    nome = nome_dal_remoto(indirizzo)
    if nome is not None:
        return nome
    senza_credenziali = _CREDENZIALI_NEL_REMOTO.sub("", indirizzo.strip())
    testo = stampabile(senza_credenziali[:LUNGHEZZA_MASSIMA_REMOTO])
    return testo + ELLISSI if len(senza_credenziali) > LUNGHEZZA_MASSIMA_REMOTO else testo


def _per_arrivare_al_ramo(git: str, ramo: str) -> List[str]:
    """Return the commands that bring the repository up to date and open the branch from the remote ``main``."""
    principale = f"{REMOTO}/{RAMO_PRINCIPALE}"
    return [f"{git} fetch {REMOTO}", f"{git} diff --stat HEAD {principale}",
            f"{git} switch -c {ramo} --no-track {principale}"]


def _per_pubblicare_il_ramo(git: str, ramo: str, titolo: str, repo: str) -> List[str]:
    """Return the commands that commit, push the branch and open the PR on ``repo``; both arguments come quoted."""
    return [f"{git} commit -m {titolo}", f"{git} push -u {REMOTO} {ramo}",
            f"gh pr create --repo {repo} --base {RAMO_PRINCIPALE} --head {ramo} --title {titolo} "
            f"--body {shlex.quote(CORPO_DELLA_PR)}"]


def _cita(testo: str) -> str:
    """Quote ``testo`` for a POSIX shell.

    Raises:
        NomeNonStampabile: If ``testo`` has a character that is not printable: inside quotes it would still be
            printed raw, and it can move the cursor or forge a line.
    """
    if not testo.isprintable():
        raise NomeNonStampabile(f"nome non stampabile: {stampabile(testo)}")
    return shlex.quote(testo)
