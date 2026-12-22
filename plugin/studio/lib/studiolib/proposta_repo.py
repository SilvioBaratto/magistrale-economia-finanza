"""What ``studio.py init --repo`` proposes for the first ``.studio/repo.toml`` (design §5.2).

Everything here works on text it is given, so it reads no file and starts no process: the command asks git for the
name. The proposal never guesses. The one value it can offer, the author, is a visible proposal that the user
confirms; the public repository and the figures that only the user knows are left empty with a comment that says so,
and the keys that may be absent are comments, because the loader refuses an empty one.
"""

from __future__ import annotations

from typing import Optional

from .proposta_corso import riga_toml, stringa_toml

LUNGHEZZA_MASSIMA_AUTORE = 100
# An author name that holds an address is not a name, and the proposal must not carry a contact detail.
SEGNO_DELL_INDIRIZZO_EMAIL = "@"
# The patterns the design lets through the public gate (design §5.4): lecture notes, their PDFs and the figures the
# notes reconstruct are the layout of the lecture skill, so they do not depend on who owns the repository.
PUBBLICO_AMMESSO_PREDEFINITO = ("obsidian/*/appunti*/", "dispense/appunti*/", "latex/figure-src/*/appunti-*",
                                "README.md")
VALORE_DA_COMPILARE = '""'
PREZZO_DA_COMPILARE = "0.0"
COMMENTO_AUTORE_DA_GIT = "proposto da git config user.name: confermalo o correggilo"
COMMENTO_AUTORE_MANCANTE = ("da compilare: git config user.name non e' impostato o non e' un nome utilizzabile, "
                            "scrivilo tu")
COMMENTO_UNIVERSITA = "da compilare: il nome dell'universita' stampato sul frontespizio di ogni PDF"
COMMENTO_ANNO_ACCADEMICO = "da compilare: per esempio 2026/2027, stampato sul frontespizio"
COMMENTO_FILE_MODALITA = ("da compilare: percorso, dalla radice del repository, del file che dice come si svolge "
                          "ogni esame")
COMMENTO_PREZZO_MINUTO = "da compilare: dollari per un minuto di trascrizione, servono alle stime dei piani"
COMMENTO_REPO_PUBBLICO = ("da compilare: owner/nome del repository pubblico su GitHub; non si indovina, lo scrive "
                          "l'utente")
COMMENTO_PUBBLICO_AMMESSO = ("dedotto dal layout delle skill: le note delle lezioni e i loro PDF passano senza "
                             "approvazione")
RIGA_REPO_PRIVATO = ('# repo_privato = "owner/nome"  # facoltativo: il repository privato, per la PR che prepara '
                     'studio.py pubblica')
RIGA_RECORDER = ('# recorder = "~/percorso/del/recorder"  # facoltativo: il comando che registra una lezione, '
                 "cambia da macchina a macchina")


def proponi_autore(grezzo: Optional[str]) -> Optional[str]:
    """Return the author name git gave, if it can be offered to the user; ``None`` when it cannot.

    The text comes from a configuration file that anyone could have edited, so it is checked as untrusted input:
    it is stripped, and it is left out if it is empty, too long, holds a character that is not printable (a line
    break or an escape sequence would forge a line of the file or of the terminal) or looks like an e-mail address.

    Args:
        grezzo: The output of ``git config user.name``, or ``None`` when git gave nothing.
    """
    if grezzo is None:
        return None
    nome = grezzo.strip()
    if not nome or len(nome) > LUNGHEZZA_MASSIMA_AUTORE or not nome.isprintable():
        return None
    return None if SEGNO_DELL_INDIRIZZO_EMAIL in nome else nome


def testo_repo(autore: Optional[str]) -> str:
    """Write the proposal as the text of ``.studio/repo.toml``, every value marked with where it came from.

    Every required key of ``studiolib.repo.RepoConfig`` is there and the file loads as it is, so a command that
    needs a value the user has not given yet works until it reaches it.

    Args:
        autore: A name that ``proponi_autore`` accepted, or ``None`` to leave the author for the user.
    """
    riga_autore = (riga_toml("autore", stringa_toml(autore), COMMENTO_AUTORE_DA_GIT) if autore is not None
                   else riga_toml("autore", VALORE_DA_COMPILARE, COMMENTO_AUTORE_MANCANTE))
    ammesso = "[" + ", ".join(stringa_toml(modello) for modello in PUBBLICO_AMMESSO_PREDEFINITO) + "]"
    righe = [riga_autore,
             riga_toml("universita", VALORE_DA_COMPILARE, COMMENTO_UNIVERSITA),
             riga_toml("anno_accademico", VALORE_DA_COMPILARE, COMMENTO_ANNO_ACCADEMICO),
             riga_toml("file_modalita", VALORE_DA_COMPILARE, COMMENTO_FILE_MODALITA),
             riga_toml("prezzo_minuto", PREZZO_DA_COMPILARE, COMMENTO_PREZZO_MINUTO),
             riga_toml("repo_pubblico", VALORE_DA_COMPILARE, COMMENTO_REPO_PUBBLICO),
             riga_toml("pubblico_ammesso", ammesso, COMMENTO_PUBBLICO_AMMESSO),
             RIGA_REPO_PRIVATO,
             RIGA_RECORDER]
    return "\n".join(righe) + "\n"
