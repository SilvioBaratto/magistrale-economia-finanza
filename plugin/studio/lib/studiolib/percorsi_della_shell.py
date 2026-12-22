"""Read shell text (folders, program names, substitutions) the way Git Bash and POSIX shells do.

The approval-gate hook has to decide *in which folder* a ``git push`` would run from the text of a
command, before the command runs. Everything here is pure: it never touches the disk, spawns a
process or asks the OS to resolve a path, so each function behaves the same on every host and the
Windows rules can be tested on Linux with ``PureWindowsPath``. Where the text does not say which
folder is meant (a variable, a glob, ``~user``, an MSYS mount we cannot know), the answer is
``None``: the caller treats it as "could be anywhere" and never as a guess.
"""

from __future__ import annotations

import ntpath
import os
import posixpath
import re
from dataclasses import dataclass
from pathlib import PurePath, PurePosixPath, PureWindowsPath
from typing import List, Mapping, Optional, Tuple, Type

# What bash (and cmd) expand at run time, so the word is not the folder it names. ``~`` is not here:
# it is read through ``ShellDelComando.casa``.
CARATTERI_DI_ESPANSIONE = frozenset("$`*?[{%\0")
GRUPPO_UNITA = "unita"
GRUPPO_RESTO = "resto"
# Git Bash mounts ``C:\`` as ``/c`` and nothing else a path can start with is knowable without
# spawning ``cygpath`` (``/tmp``, ``/usr``, ``/home`` and ``/cygdrive`` all map under the Git folder).
UNITA_MSYS = re.compile(rf"/(?P<{GRUPPO_UNITA}>[A-Za-z])(?P<{GRUPPO_RESTO}>/.*)?", re.DOTALL)
SUFFISSI_ESEGUIBILI = (".exe", ".cmd", ".bat", ".com")
PREFISSO_ESTESO_UNC = "\\\\?\\UNC\\"
PREFISSO_ESTESO = "\\\\?\\"
PREFISSI_DISPOSITIVO = ("\\\\.\\", "\\\\?\\GLOBALROOT")
COMPONENTI_DEL_DRIVE_UNC = 2
UNC_DOPO_IL_PREFISSO = PREFISSO_ESTESO_UNC[len(PREFISSO_ESTESO):].casefold()

NOME_DEL_SISTEMA_WINDOWS = "nt"
VARIABILE_CASA_POSIX = "HOME"
VARIABILE_CASA_WINDOWS = "USERPROFILE"
NUL = "\0"
TILDE = "~"
SEPARATORI_WINDOWS = "/\\"
SEPARATORE_POSIX = "/"
BARRA_INVERSA = "\\"
RADICE_UNC = BARRA_INVERSA * 2
LUNGHEZZA_RADICE_UNC = len(RADICE_UNC)
DOPPIA_BARRA_POSIX = SEPARATORE_POSIX * LUNGHEZZA_RADICE_UNC
SEPARATORE_DI_UNITA = ":"
LUNGHEZZA_PREFISSO_DI_UNITA = 1 + len(SEPARATORE_DI_UNITA)
SEPARATORE_DI_PERCORSO = re.compile("[" + re.escape(SEPARATORI_WINDOWS) + "]")
ALTRA_STRADA = "-"
# ``pathlib`` takes any character before a colon as a drive; Windows only knows letters.
UNITA_ASSOLUTA = re.compile(r"[A-Za-z]:[\\/].*", re.DOTALL)
UNITA_CON_RESTO_FACOLTATIVO = re.compile(r"[A-Za-z]:(?:[\\/].*)?", re.DOTALL)
COMPONENTI_DI_NOME_FISSO = frozenset({"", ".", ".."})
FINALI_CHE_WINDOWS_TOGLIE = (".", " ")

APERTURE_DI_SOSTITUZIONE = "$<>"
APERTURA_DI_SOSTITUZIONE_CON_DOLLARO = "$("
APICE_INVERSO = "`"
APICE = "'"
VIRGOLETTE = '"'
PARENTESI_APERTA = "("
PARENTESI_CHIUSA = ")"
LUNGHEZZA_COPPIA_CON_BARRA = len(BARRA_INVERSA) + 1
# ``<(`` and ``>(`` are as long as ``$(``.
LUNGHEZZA_APERTURA_DI_SOSTITUZIONE = len(APERTURA_DI_SOSTITUZIONE_CON_DOLLARO)
CONTESTO_PARENTESI = "parentesi"
CONTESTO_VIRGOLETTE = "virgolette"
CONTESTO_APERTO_DA = {PARENTESI_APERTA: CONTESTO_PARENTESI, VIRGOLETTE: CONTESTO_VIRGOLETTE}
# Inside an old-style substitution bash removes the backslash only before these characters.
ESCAPE_NEL_CORPO_CON_APICI = frozenset("`\\$")
CONFINI_DI_PAROLA = frozenset(" \t\n;&|()<>")
INIZIO_DI_COMMENTO = "#"
# A ``)`` that closes a ``case`` pattern ends the substitution early under plain parenthesis counting.
PAROLE_CHE_CONFONDONO_LE_PARENTESI = re.compile(r"\b(?:case|esac)\b")

GRUPPO_COMMENTO = "commento"
# Alternation order matters: a comment, then a quoted span, then any other character. A ``#`` only
# starts a comment at the start of a word, and the whole comment is kept as it is because a
# backslash before a newline does not continue a comment. Quoted spans are scanned only so that a
# ``#`` inside them is not read as a comment; an unterminated quote runs to the end.
SEGMENTO_DI_RIGA = re.compile(
    rf"""(?P<{GRUPPO_COMMENTO}>(?<![^\s;&|()<>])\#[^\n]*)
       |(?P<apici>'[^']*(?:'|\Z))
       |(?P<virgolette>"[^"\\]*(?:\\.[^"\\]*)*(?:"|\Z))
       |(?P<altro>[^'"\\\#]+|\\.|.)""",
    re.DOTALL | re.VERBOSE)
COPPIA_CON_BARRA = re.compile(r"\\.", re.DOTALL)
CONTINUAZIONE_DI_RIGA = "\\\n"


@dataclass(frozen=True)
class ShellDelComando:
    """The shell a command line is read for.

    Attributes:
        windows: ``True`` for Git Bash on Windows (MSYS paths, case-insensitive programs), ``False``
            for a POSIX shell.
        casa: Folder that ``~`` and a bare ``cd`` reach, in the flavour of ``windows``; ``None``
            when the text cannot say.
        opaca: ``True`` when the text is not Bash (PowerShell, cmd): its quoting and variables are
            not read, so no folder can be named from it.
    """

    windows: bool
    casa: Optional[PurePath]
    opaca: bool = False


def _classe_dei_percorsi(windows: bool) -> Type[PurePath]:
    return PureWindowsPath if windows else PurePosixPath


def _e_assoluto(percorso: PurePath, windows: bool) -> bool:
    return isinstance(percorso, _classe_dei_percorsi(windows)) and percorso.is_absolute()


def _variabile(ambiente: Mapping[str, str], nome: str, windows: bool) -> Optional[str]:
    if nome in ambiente:
        return ambiente[nome]
    if not windows:
        return None
    # The Windows environment block ignores case, and a mapping built by hand may not.
    return next((valore for chiave, valore in ambiente.items() if chiave.casefold() == nome.casefold()), None)


def _casa_da_testo(testo: str, windows: bool) -> Optional[PurePath]:
    percorso = percorso_nativo(testo, windows)
    return percorso if percorso is not None and _e_assoluto(percorso, windows) else None


def _cartella_di_casa(ambiente: Mapping[str, str], windows: bool) -> Optional[PurePath]:
    home = _variabile(ambiente, VARIABILE_CASA_POSIX, windows)
    if home is not None:
        # Git Bash uses HOME as it finds it, so an unreadable HOME must not fall back to USERPROFILE.
        return _casa_da_testo(home, windows)
    if windows:
        profilo = _variabile(ambiente, VARIABILE_CASA_WINDOWS, windows)
        return None if profilo is None else _casa_da_testo(profilo, windows)
    return _casa_da_testo(posixpath.expanduser(TILDE), windows)


def shell_di_questo_sistema(ambiente: Mapping[str, str], *, opaca: bool = False,
                            windows: Optional[bool] = None) -> ShellDelComando:
    """Describe the shell that runs commands on this system.

    Args:
        ambiente: Environment of the hook (``os.environ`` or a copy). ``HOME`` decides ``~``; when it
            is unset, ``USERPROFILE`` on Windows and the account's home folder on POSIX.
        opaca: Mark the text as not Bash, so that no folder is read from it.
        windows: Force the flavour (tests do); ``None`` reads ``os.name``.

    Returns:
        The shell. ``casa`` is ``None`` when ``HOME`` is set but is not an absolute folder this
        flavour can name (on Windows ``/home/x`` is a Git mount we cannot resolve) or when nothing
        names a home.
    """
    su_windows = os.name == NOME_DEL_SISTEMA_WINDOWS if windows is None else windows
    return ShellDelComando(windows=su_windows, casa=_cartella_di_casa(ambiente, su_windows), opaca=opaca)


def _con_barre_inverse(testo: str) -> str:
    return testo.replace(SEPARATORE_POSIX, BARRA_INVERSA)


def _e_prefisso_di_dispositivo(testo: str) -> bool:
    uniforme = _con_barre_inverse(testo).casefold()
    return any(uniforme.startswith(prefisso.casefold()) for prefisso in PREFISSI_DISPOSITIVO)


def _percorso_unc(testo: str) -> Optional[PureWindowsPath]:
    """Return ``testo`` (two identical leading separators) as a UNC path with a server, a share and a root."""
    dopo_la_radice = testo[LUNGHEZZA_RADICE_UNC:]
    if not dopo_la_radice or dopo_la_radice[0] in SEPARATORI_WINDOWS or SEPARATORE_DI_UNITA in dopo_la_radice:
        return None
    percorso = PureWindowsPath(testo)
    componenti = percorso.drive.lstrip(BARRA_INVERSA).split(BARRA_INVERSA)
    valido = len(componenti) == COMPONENTI_DEL_DRIVE_UNC and all(componenti) and bool(percorso.root)
    return percorso if valido else None


def _percorso_con_unita(testo: str) -> Optional[PureWindowsPath]:
    """Return a drive-absolute or relative path; a drive without a root, or any other colon, is unknown."""
    if SEPARATORE_DI_UNITA in testo and (UNITA_ASSOLUTA.fullmatch(testo) is None
                                         or SEPARATORE_DI_UNITA in testo[LUNGHEZZA_PREFISSO_DI_UNITA:]):
        return None
    return PureWindowsPath(testo)


def _percorso_msys(testo: str) -> Optional[PureWindowsPath]:
    corrisponde = UNITA_MSYS.fullmatch(testo)
    if corrisponde is None:
        return None
    unita = corrisponde[GRUPPO_UNITA].upper() + SEPARATORE_DI_UNITA
    return _percorso_con_unita(unita + (corrisponde[GRUPPO_RESTO] or SEPARATORE_POSIX))


def _componenti_si_leggono_come_scritti(componenti: List[str]) -> bool:
    return not any(c in COMPONENTI_DI_NOME_FISSO or c.endswith(FINALI_CHE_WINDOWS_TOGLIE) for c in componenti)


def _percorso_esteso(dopo_il_prefisso: str) -> Optional[PureWindowsPath]:
    """Read what follows ``\\\\?\\``: Windows folds no ``.``/``..``, takes no ``/`` and trims no trailing dot there."""
    if SEPARATORE_POSIX in dopo_il_prefisso:
        return None
    e_unc = dopo_il_prefisso.casefold().startswith(UNC_DOPO_IL_PREFISSO)
    corpo = dopo_il_prefisso[len(UNC_DOPO_IL_PREFISSO):] if e_unc else dopo_il_prefisso
    componenti = corpo.removesuffix(BARRA_INVERSA).split(BARRA_INVERSA)
    if not _componenti_si_leggono_come_scritti(componenti if e_unc else componenti[1:]):
        return None
    percorso = _percorso_unc(RADICE_UNC + corpo) if e_unc else _percorso_con_unita(corpo)
    return percorso if percorso is not None and percorso.is_absolute() else None


def _percorso_a_doppia_barra(testo: str) -> Optional[PureWindowsPath]:
    if _e_prefisso_di_dispositivo(testo):
        return None
    if _con_barre_inverse(testo).startswith(PREFISSO_ESTESO):
        # ``//?/`` is not the extended prefix to Windows or to MSYS, so it is not read.
        return _percorso_esteso(testo[len(PREFISSO_ESTESO):]) if testo.startswith(PREFISSO_ESTESO) else None
    return _percorso_unc(testo)


def _percorso_windows(testo: str) -> Optional[PureWindowsPath]:
    if testo[:LUNGHEZZA_RADICE_UNC] in (DOPPIA_BARRA_POSIX, RADICE_UNC):
        return _percorso_a_doppia_barra(testo)
    if testo[0] in SEPARATORI_WINDOWS:
        return _percorso_msys(testo)
    return _percorso_con_unita(testo)


def percorso_nativo(testo: str, windows: bool) -> Optional[PurePath]:
    """Read ``testo`` as the path the shell would hand to the OS.

    On Windows (Git Bash) the MSYS forms ``/c`` and ``/C/x`` become ``C:\\`` and ``C:\\x``;
    ``//server/share`` and ``\\\\server\\share`` are UNC paths; ``\\\\?\\C:\\x`` and
    ``\\\\?\\UNC\\s\\h\\x`` lose the extended prefix. ``C:\\x`` and ``C:/x`` stay as they are and a
    relative path stays relative. On POSIX the text is taken as it is, so ``/c/Users`` is a POSIX
    path and ``C:\\x`` one relative name.

    Args:
        testo: A word of the command (already unquoted), not yet expanded.
        windows: Which flavour to read it in.

    Returns:
        A pure path in that flavour, or ``None`` when the text cannot name one: empty text or NUL;
        on Windows also a device path (``\\\\.\\``, ``\\\\?\\GLOBALROOT``), a UNC without both server
        and share, a drive without a root (``C:foo``, ``C:``), a rooted path with no drive
        (``/tmp``, ``\\foo``, ``/cc``: Git's other mounts are not knowable without spawning
        ``cygpath``), a stray colon, and an extended path whose ``..``, ``/`` or trailing dot
        Windows would not fold.
    """
    if not testo or NUL in testo:
        return None
    return _percorso_windows(testo) if windows else PurePosixPath(testo)


def _resto_dopo_la_tilde(parola: str, windows: bool) -> Optional[str]:
    """Return what follows ``~`` or ``~/``; ``None`` for ``~user``, ``~+``, ``~-`` and ``~//x``."""
    if parola == TILDE:
        return ""
    separatori = SEPARATORI_WINDOWS if windows else SEPARATORE_POSIX
    dopo_la_tilde = parola[len(TILDE):]
    if dopo_la_tilde[0] not in separatori:
        return None
    resto = dopo_la_tilde[1:]
    return None if resto and resto[0] in separatori else resto


def _destinazione(parola: str, shell: ShellDelComando) -> Optional[PurePath]:
    if not parola.startswith(TILDE):
        return percorso_nativo(parola, shell.windows)
    resto = _resto_dopo_la_tilde(parola, shell.windows)
    if resto is None or shell.casa is None or not _e_assoluto(shell.casa, shell.windows):
        return None
    if not resto:
        return shell.casa
    relativo = percorso_nativo(resto, shell.windows)
    if relativo is None or relativo.drive or relativo.root:
        return None
    return shell.casa / relativo


def cartella_raggiunta(base: PurePath, parola: str, shell: ShellDelComando, *, logica: bool) -> Optional[PurePath]:
    """Return the folder a ``cd`` or ``git -C`` with ``parola`` reaches from ``base``.

    Args:
        base: Absolute folder the command starts in, in the flavour of ``shell``.
        parola: The operand, already unquoted. An absolute word wins over ``base``.
        shell: The shell the text is read for.
        logica: ``True`` for ``cd``, which folds ``.`` and ``..`` in the text as bash does;
            ``False`` for ``git -C``, which keeps ``..`` so that git resolves it as the OS does.

    Returns:
        The folder, or ``None`` when the text cannot name it: opaque (non-Bash) text; a word with
        ``$``, a backtick, ``*``, ``?``, ``[``, ``{``, ``%`` or NUL; ``-``; ``~user``, ``~+``,
        ``~-``; ``~`` with no known home; a word ``percorso_nativo`` cannot read; or a ``base`` that
        is not absolute in the shell's flavour.
    """
    if shell.opaca or parola == ALTRA_STRADA or CARATTERI_DI_ESPANSIONE.intersection(parola):
        return None
    destino = _destinazione(parola, shell)
    if destino is None or not _e_assoluto(base, shell.windows):
        return None
    raggiunta = base / destino
    if not logica:
        return raggiunta
    piega = ntpath.normpath if shell.windows else posixpath.normpath
    return type(raggiunta)(piega(str(raggiunta)))


def nome_del_programma(parola: str) -> str:
    """Return the name a program word runs as, for comparing with ``git``, ``gh``, ``bash``...

    Splits on both ``/`` and ``\\``, case-folds and drops one ``.exe``, ``.cmd``, ``.bat`` or
    ``.com``. It does this on every OS: Git Bash and macOS find ``GIT`` and ``git.exe``, and reading
    a word as a program it is not only makes the gate stricter.

    Args:
        parola: A program word of the command (already unquoted).

    Returns:
        The normalised name; empty when the word ends in a separator.
    """
    nome = SEPARATORE_DI_PERCORSO.split(parola)[-1].casefold()
    for suffisso in SUFFISSI_ESEGUIBILI:
        if nome.endswith(suffisso):
            return nome[:-len(suffisso)]
    return nome


def senza_prefisso_esteso(percorso: str) -> str:
    """Remove the Windows extended-length prefix that ``os.path.realpath`` may put on a path.

    ``\\\\?\\C:\\x`` becomes ``C:\\x`` and ``\\\\?\\UNC\\s\\h\\x`` becomes ``\\\\s\\h\\x``, so that
    two spellings of one folder compare equal. A device or volume form (``\\\\?\\GLOBALROOT\\..``,
    ``\\\\?\\Volume{..}\\..``) has no plain spelling and is returned unchanged.

    Args:
        percorso: A path as text.

    Returns:
        The path without the prefix, or unchanged when it has none.
    """
    if percorso[:len(PREFISSO_ESTESO_UNC)].casefold() == PREFISSO_ESTESO_UNC.casefold():
        return RADICE_UNC + percorso[len(PREFISSO_ESTESO_UNC):]
    resto = percorso[len(PREFISSO_ESTESO):]
    if percorso.startswith(PREFISSO_ESTESO) and UNITA_CON_RESTO_FACOLTATIVO.fullmatch(resto):
        return resto
    return percorso


def _corpo_tra_apici_inversi(testo: str, inizio: int) -> Tuple[int, str]:
    """Return the index of the closing backtick (the text length if none) and the body with escapes undone."""
    corpo: List[str] = []
    indice = inizio
    while indice < len(testo) and testo[indice] != APICE_INVERSO:
        if testo[indice] == BARRA_INVERSA and testo[indice + 1:indice + 2] in ESCAPE_NEL_CORPO_CON_APICI:
            indice += 1
        corpo.append(testo[indice])
        indice += 1
    return indice, "".join(corpo)


def _passo_tra_virgolette(testo: str, indice: int, contesti: List[str]) -> int:
    """Consume one token inside ``"..."``, where only a nested ``$(`` and the closing quote matter."""
    if testo[indice] == BARRA_INVERSA:
        return indice + LUNGHEZZA_COPPIA_CON_BARRA
    if testo.startswith(APERTURA_DI_SOSTITUZIONE_CON_DOLLARO, indice):
        contesti.append(CONTESTO_PARENTESI)
        return indice + LUNGHEZZA_APERTURA_DI_SOSTITUZIONE
    if testo[indice] == VIRGOLETTE:
        contesti.pop()
    return indice + 1


def _passo_tra_parentesi(testo: str, indice: int, contesti: List[str]) -> int:
    """Consume one token inside a parenthesis level; once the body ends, return the index of its final ``)``."""
    carattere = testo[indice]
    if carattere == BARRA_INVERSA:
        return indice + LUNGHEZZA_COPPIA_CON_BARRA
    if testo.startswith(APERTURA_DI_SOSTITUZIONE_CON_DOLLARO, indice):
        contesti.append(CONTESTO_PARENTESI)
        return indice + LUNGHEZZA_APERTURA_DI_SOSTITUZIONE
    if carattere == PARENTESI_CHIUSA:
        contesti.pop()
        return indice if not contesti else indice + 1
    if carattere == APICE:
        chiusura = testo.find(APICE, indice + 1)
        return len(testo) if chiusura < 0 else chiusura + 1
    # A comment may hide a ``)``; reading to the end of the text over-approximates the body.
    if carattere == INIZIO_DI_COMMENTO and (indice == 0 or testo[indice - 1] in CONFINI_DI_PAROLA):
        return len(testo)
    if carattere in CONTESTO_APERTO_DA:
        contesti.append(CONTESTO_APERTO_DA[carattere])
    return indice + 1


def _fine_della_sostituzione(testo: str, inizio: int) -> int:
    """Return the index of the ``)`` closing the body that starts at ``inizio``, or the text length.

    Quotes, escapes and nested ``$(`` are followed so that a ``)`` inside a string does not end the
    body early and leave the rest of it unread. Whatever the scan cannot be sure of (an open quote,
    a comment, a ``case`` pattern) runs to the end of the text.
    """
    contesti = [CONTESTO_PARENTESI]
    indice = inizio
    while indice < len(testo):
        passo = _passo_tra_virgolette if contesti[-1] == CONTESTO_VIRGOLETTE else _passo_tra_parentesi
        indice = passo(testo, indice, contesti)
        if not contesti:
            confusa = PAROLE_CHE_CONFONDONO_LE_PARENTESI.search(testo, inizio, indice)
            return len(testo) if confusa else indice
    return len(testo)


def corpi_delle_sostituzioni(testo: str) -> List[str]:
    """Return the body of every outermost ``$(..)``, ``<(..)``, ``>(..)`` and backtick pair in ``testo``.

    Quotes do not hide a substitution: one in single quotes is returned too, which only makes the
    caller stricter, and so is one inside double quotes, where a shell tokenizer cannot see it. An
    unbalanced body runs to the end of the text. A body keeps its own nested substitutions: call
    this function again on each body to reach them. A backtick body has the backslash removed before
    a backtick, a backslash or a dollar sign first, as bash does before it runs the body.

    Args:
        testo: A shell line, with continuation lines already joined.

    Returns:
        The bodies in the order their openers appear.
    """
    corpi: List[str] = []
    indice = 0
    while indice < len(testo):
        carattere = testo[indice]
        if carattere == BARRA_INVERSA:
            indice += LUNGHEZZA_COPPIA_CON_BARRA
        elif carattere == APICE_INVERSO:
            fine, corpo = _corpo_tra_apici_inversi(testo, indice + 1)
            corpi.append(corpo)
            indice = fine + 1
        elif carattere in APERTURE_DI_SOSTITUZIONE and testo.startswith(PARENTESI_APERTA, indice + 1):
            inizio_del_corpo = indice + LUNGHEZZA_APERTURA_DI_SOSTITUZIONE
            fine = _fine_della_sostituzione(testo, inizio_del_corpo)
            corpi.append(testo[inizio_del_corpo:fine])
            indice = fine + 1
        else:
            indice += 1
    return corpi


def _sostituisci_la_coppia(coppia: re.Match[str]) -> str:
    return "" if coppia.group() == CONTINUAZIONE_DI_RIGA else coppia.group()


def _segmento_senza_continuazioni(segmento: re.Match[str]) -> str:
    if segmento.lastgroup == GRUPPO_COMMENTO:
        return segmento.group()
    return COPPIA_CON_BARRA.sub(_sostituisci_la_coppia, segmento.group())


def unisci_righe_continuate(testo: str) -> str:
    """Join the lines that end in a backslash, the way the shell does before it reads the words.

    Args:
        testo: A shell line or script.

    Returns:
        ``testo`` without each backslash plus newline that bash reads as a continuation. An escaped
        backslash before the newline does not continue the line, and neither does a comment. Text
        inside quotes is joined too: that never hides a command, it only reads a single-quoted word
        the way a double-quoted one is read.
    """
    return SEGMENTO_DI_RIGA.sub(_segmento_senza_continuazioni, testo)


def e_unc_o_dispositivo(percorso: PurePath) -> bool:
    """Tell whether ``percorso`` is on a network share or in the Windows device namespace.

    Resolving such a path can block on the network, so a caller with a deadline must not touch it.

    Args:
        percorso: A path. Only a Windows path can be one: ``//x/y`` is an ordinary POSIX path.

    Returns:
        ``True`` for ``\\\\server\\share\\..``, ``\\\\?\\..`` and ``\\\\.\\..``, whose drive starts
        with two backslashes; ``False`` for drive-letter, relative and POSIX paths.
    """
    return isinstance(percorso, PureWindowsPath) and percorso.drive.startswith(RADICE_UNC)
