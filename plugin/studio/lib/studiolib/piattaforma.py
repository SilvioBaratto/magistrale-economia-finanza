"""The edge between the plugin and the operating system: whether a process is alive, finding programs, the
environment of a child, decoding what a child prints and the encoding of our own standard streams.

What differs between Windows, macOS and Linux lives here, so the rest of the plugin asks one question and gets
one answer. ``SU_WINDOWS`` is read at call time (``piattaforma.SU_WINDOWS``), never imported by name, so a test
can switch it.
"""

from __future__ import annotations

import codecs
import contextlib
import functools
import json
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, Mapping, Optional, Tuple

SU_WINDOWS = os.name == "nt"

CODIFICA_DEI_PROGRAMMI = "utf-8"
ERRORI_DEI_PROGRAMMI = "replace"
VARIABILE_CODIFICA_PYTHON = "PYTHONIOENCODING"
# Plain "utf-8" makes a Python child crash on a lone surrogate; this one escapes it instead.
CODIFICA_PYTHON_FIGLIO = "utf-8:backslashreplace"
CODIFICA_DEI_FLUSSI = "utf-8"
ERRORI_FLUSSI_IN_USCITA = "backslashreplace"
ERRORI_FLUSSO_IN_ENTRATA = "replace"
A_CAPO_DEI_FLUSSI = "\n"
A_CAPO_DELL_USCITA = "\n"

PREFISSO_VARIABILE_PROGRAMMA = "STUDIO_PROGRAMMA_"
NOME_DI_PROGRAMMA = re.compile(r"[A-Za-z0-9][A-Za-z0-9._+-]*")
NON_ALFANUMERICO = re.compile(r"[^A-Za-z0-9]")
CARATTERE_NUL = "\0"
SEPARATORE_POSIX = "/"
SEGNO_DI_ASSEGNAZIONE = "="
VARIABILE_DEI_PERCORSI = "PATH"
NOME_LIBRERIA_KERNEL32 = "kernel32"
ESTENSIONI_NATIVE_WINDOWS = (".exe", ".com")
ESTENSIONI_SCRIPT_WINDOWS = (".cmd", ".bat")
SUFFISSO_PYTHON = ".py"
SUFFISSO_ESEGUIBILE_NPM = ".exe"
CARTELLA_PACCHETTI_NPM = "node_modules"
FILE_DESCRIZIONE_PACCHETTO = "package.json"
CODIFICA_DESCRIZIONE_PACCHETTO = "utf-8-sig"
CAMPO_BIN = "bin"
PACCHETTI_NPM = {"claude": ("@anthropic-ai", "claude-code")}
VARIABILI_DI_SISTEMA_WINDOWS = (
    "SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "COMSPEC", "PATHEXT", "TEMP", "TMP", "USERPROFILE", "HOMEDRIVE",
    "HOMEPATH", "APPDATA", "LOCALAPPDATA", "PROGRAMDATA", "PROCESSOR_ARCHITECTURE", "NUMBER_OF_PROCESSORS",
)

PRIMO_PID_VALIDO = 1
PID_MASSIMO_POSIX = 2**31 - 1
PID_MASSIMO_WINDOWS = 0xFFFF_FFFF
_SEGNALE_NESSUNO = 0

ACCESSO_INTERROGAZIONE_LIMITATA = 0x1000
ACCESSO_SINCRONIZZAZIONE = 0x0010_0000
ERRORE_PROCESSO_INESISTENTE = 87
ATTESA_NULLA_MS = 0
OGGETTO_SEGNALATO = 0
EPOCA_FILETIME = 116_444_736_000_000_000
CENTINAIA_NS_PER_SECONDO = 10_000_000
TOLLERANZA_NASCITA_SECONDI = 2.0
BIT_DELLA_PAROLA_ALTA = 32

FINE_RIGA_QUALSIASI = re.compile(r"\r\n?")
COPPIA_DI_SURROGATI = re.compile(r"[\ud800-\udbff][\udc00-\udfff]")
SURROGATO_ISOLATO = re.compile(r"[\ud800-\udfff]")
CARATTERE_DI_SOSTITUZIONE = "\ufffd"
CODIFICA_DELLE_COPPIE = "utf-16-le"
ERRORI_SURROGATI_AMMESSI = "surrogatepass"
NOME_CODEC_UTF8 = "utf-8"

MESSAGGIO_NOME_NON_VALIDO = "nome di programma non valido: {nome!r}"
MESSAGGIO_NOME_DI_VARIABILE_NON_VALIDO = "ambiente: il nome {nome!r} non si puo' usare come variabile"
MESSAGGIO_VALORE_DI_VARIABILE_NON_VALIDO = "ambiente: il valore di {nome} contiene un carattere NUL"
MESSAGGIO_NON_NEL_PATH = "«{nome}» non trovato nel PATH; indicane il percorso con {variabile}"
MESSAGGIO_VARIABILE_SENZA_PERCORSO = "{variabile} deve indicare il percorso di un programma, non «{valore}»"
MESSAGGIO_PERCORSO_ASSENTE = "«{percorso}» non esiste"
MESSAGGIO_PERCORSO_DELLA_VARIABILE_ASSENTE = "{variabile} indica «{percorso}», che non esiste"
MESSAGGIO_NON_ESEGUIBILE_POSIX = "«{percorso}» esiste ma non e' un file eseguibile: dagli il permesso di esecuzione"
MESSAGGIO_NON_ESEGUIBILE_WINDOWS = ("«{percorso}» esiste ma non e' un programma avviabile qui: su Windows serve un "
                                    ".exe, uno script Unix non parte")
MESSAGGIO_SUFFISSO_NON_AVVIABILE = "«{percorso}» non e' un .exe: lo studio avvia solo programmi nativi (.exe, .com)"
MESSAGGIO_SCRIPT_NON_AVVIATO = ("«{percorso}» e' uno script .cmd o .bat, che lo studio non avvia: usa il programma "
                                f"nativo (.exe) o indicane uno con {PREFISSO_VARIABILE_PROGRAMMA}<NOME>")
MESSAGGIO_NPM_SENZA_EXE = ("«{nome}» installato da npm parte da uno script .cmd che lo studio non avvia: aggiorna il "
                           "pacchetto o usa l'installer nativo ({nome}.exe)")


class ProgrammaAssente(FileNotFoundError):
    """A program is not where it was asked for. Being a ``FileNotFoundError``, it is caught wherever one was."""


class ProgrammaNonAvviabile(OSError):
    """A program exists but cannot be started safely, or not on this system; the message says what to do."""


def processo_vivo(pid: int, *, nato_entro: Optional[float] = None) -> bool:
    """Return whether a process with the id ``pid`` exists now.

    Args:
        pid: The process id. A value below 1 or above what the system can hold is no process and costs no
            system call (0 and -1 address whole process groups on POSIX).
        nato_entro: When a process id was written down earlier, the moment (seconds since the epoch) by which
            its process had started. On Windows, ids are reused fast, so a process that started more than
            ``TOLLERANZA_NASCITA_SECONDI`` after this moment is a stranger with the same id and does not count.
            Ignored on POSIX, which has no portable way to read a start time.

    Returns:
        ``True`` if the process exists, also when it belongs to another user or its state cannot be read: the
        safe answer for a lock, which is then respected instead of stolen. A zombie counts as alive until its
        parent reaps it. ``False`` if it does not exist.

    Raises:
        OSError: On POSIX, for a failure of ``os.kill`` that is neither "no such process" nor "not permitted".
    """
    massimo = PID_MASSIMO_WINDOWS if SU_WINDOWS else PID_MASSIMO_POSIX
    if pid < PRIMO_PID_VALIDO or pid > massimo:
        return False
    return _vivo_su_windows(pid, nato_entro) if SU_WINDOWS else _vivo_su_posix(pid)


def variabile_del_programma(nome: str) -> str:
    """Return the name of the environment variable that tells where the program ``nome`` is.

    ``a-b`` and ``a_b`` share one variable, because a variable name has no hyphen.

    Raises:
        ValueError: If ``nome`` is not a plain program name.
    """
    if not NOME_DI_PROGRAMMA.fullmatch(nome):
        raise ValueError(MESSAGGIO_NOME_NON_VALIDO.format(nome=nome))
    return PREFISSO_VARIABILE_PROGRAMMA + NON_ALFANUMERICO.sub("_", nome).upper()


def risolvi_programma(programma: str) -> Tuple[str, ...]:
    """Return the start of the command line that runs ``programma``; callers write ``[*risolvi_programma("git"), ...]``.

    A plain name is looked up through the variable ``STUDIO_PROGRAMMA_<NOME>`` first, and only if it is not set in
    the absolute folders of ``PATH``: the current folder and relative entries are never searched, so a program
    planted in a synced folder does not run. A variable that is set is never overridden by ``PATH``, so a test
    double that is mis-set can never start the real program. A path is used as it is. A ``.py`` file is run with
    this interpreter, which is how test doubles are started the same way on every system.

    On Windows only native programs start. A ``.cmd`` or ``.bat`` is refused, except the npm launcher of
    ``claude``, which is replaced by the ``.exe`` it calls: ``cmd.exe`` would re-read the prompt text that is
    passed to it, with its quotes, ``%`` and line ends.

    Args:
        programma: A program name such as ``git``, or a path to one.

    Returns:
        The command line prefix, one element for a program and two for a ``.py`` file.

    Raises:
        ValueError: If ``programma`` is empty, holds a NUL, or is neither a path nor a plain program name.
        ProgrammaAssente: If the program is not where it was asked for; the message names the variable to set.
        ProgrammaNonAvviabile: If the program exists but is not one that can be started here.
    """
    if not programma or CARATTERE_NUL in programma:
        raise ValueError(MESSAGGIO_NOME_NON_VALIDO.format(nome=programma))
    if _e_un_percorso(programma):
        return _risolvi_percorso(programma, None)
    variabile = variabile_del_programma(programma)
    if variabile in os.environ:
        return _risolvi_indicato(variabile, os.environ[variabile])
    return _risolvi_nel_path(programma, variabile)


def programma_disponibile(nome: str) -> bool:
    """Return whether ``risolvi_programma(nome)`` finds a program that can start here.

    Raises:
        ValueError: If ``nome`` is not a program name or a path.
    """
    try:
        risolvi_programma(nome)
    except (ProgrammaAssente, ProgrammaNonAvviabile):
        return False
    return True


def ambiente_figlio(base: Optional[Mapping[str, str]] = None, *, solo: Optional[Iterable[str]] = None,
                    togli: Iterable[str] = (), aggiunte: Optional[Mapping[str, str]] = None) -> Dict[str, str]:
    """Return a new environment for a child process.

    Names are compared without regard to case on Windows and exactly on POSIX; the spelling of ``base`` is kept.

    Args:
        base: The starting environment; the current one if omitted.
        solo: If given, only these variables are kept, plus the ones Windows needs to start a program at all
            (``SYSTEMROOT`` and the like). Without them a child fails in odd ways, for example Python's
            ``asyncio`` on a missing ``SYSTEMROOT``.
        togli: Variables to drop.
        aggiunte: Variables to set; they win over ``base``. ``PYTHONIOENCODING`` is set to UTF-8 unless this
            sets it, so a Python child writes the same bytes into a pipe on every system.

    Raises:
        ValueError: If a name in ``aggiunte`` is empty or holds ``=`` or NUL, or a value holds NUL.
    """
    aggiunte = {} if aggiunte is None else aggiunte
    _convalida_aggiunte(aggiunte)
    ambiente = dict(os.environ if base is None else base)
    if solo is not None:
        ambiente = _tieni_solo(ambiente, solo)
    scartate = {_chiave_del_nome(nome) for nome in togli}
    ambiente = {nome: valore for nome, valore in ambiente.items() if _chiave_del_nome(nome) not in scartate}
    for nome, valore in aggiunte.items():
        _imposta(ambiente, nome, valore)
    if _chiave_del_nome(VARIABILE_CODIFICA_PYTHON) not in {_chiave_del_nome(nome) for nome in aggiunte}:
        _imposta(ambiente, VARIABILE_CODIFICA_PYTHON, CODIFICA_PYTHON_FIGLIO)
    return ambiente


def decodifica_uscita(dati: bytes, codifica: str = CODIFICA_DEI_PROGRAMMI) -> str:
    """Return what a child wrote as text, whatever bytes it wrote.

    Bytes that do not fit ``codifica`` become U+FFFD instead of raising, and line ends become ``\\n``, as
    ``text=True`` did. Some PDF tools write a character outside the Basic Multilingual Plane (a math italic
    ``x``, say) as two UTF-8 encoded surrogates (CESU-8), which strict UTF-8 rejects: for UTF-8 those pairs
    are joined into the character. If the same output also holds another bad byte, the pairs in it are lost.

    Args:
        dati: The bytes read from the child.
        codifica: How the child encoded them.

    Raises:
        LookupError: If ``codifica`` is not the name of an encoding, which is a programming error.
    """
    if codecs.lookup(codifica).name == NOME_CODEC_UTF8:
        testo = _decodifica_utf8(dati)
    else:
        testo = dati.decode(codifica, ERRORI_DEI_PROGRAMMI)
    return FINE_RIGA_QUALSIASI.sub(A_CAPO_DELL_USCITA, testo)


def usa_utf8_nei_flussi() -> None:
    """Make standard output and error write UTF-8 with ``\\n`` line ends, and standard input read UTF-8.

    Without it a Python process whose output is redirected on Windows writes the console code page and ends
    lines with ``\\r\\n``, and dies on ``→``. A character that cannot be written is escaped, never fatal, and
    a byte that cannot be read becomes U+FFFD. A stream that does not exist or cannot be reconfigured (a test
    double, ``pythonw``, a stream already read) is left as it is. Safe to call more than once; call it first.
    """
    for flusso in (sys.stdout, sys.stderr):
        _riconfigura(flusso, errors=ERRORI_FLUSSI_IN_USCITA, newline=A_CAPO_DEI_FLUSSI)
    _riconfigura(sys.stdin, errors=ERRORI_FLUSSO_IN_ENTRATA)


def _vivo_su_posix(pid: int) -> bool:
    """Return whether ``pid`` exists, asking the system with the null signal."""
    try:
        os.kill(pid, _SEGNALE_NESSUNO)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _vivo_su_windows(pid: int, nato_entro: Optional[float]) -> bool:
    """Return whether ``pid`` exists, by opening the process: it sends no signal, which on Windows would be Ctrl-C."""
    import ctypes

    kernel32 = _kernel32()
    maniglia = kernel32.OpenProcess(ACCESSO_INTERROGAZIONE_LIMITATA | ACCESSO_SINCRONIZZAZIONE, False, pid)
    if not maniglia:
        return _vivo_se_apertura_negata(ctypes.get_last_error())
    try:
        # A wait of zero ends as soon as the process has exited, also one that exited with the code 259 that
        # GetExitCodeProcess would report as "still active".
        if kernel32.WaitForSingleObject(maniglia, ATTESA_NULLA_MS) == OGGETTO_SEGNALATO:
            return False
        return nato_entro is None or not _nato_dopo(_momento_di_nascita(kernel32, maniglia), nato_entro)
    finally:
        kernel32.CloseHandle(maniglia)


def _vivo_se_apertura_negata(codice: int) -> bool:
    """Return whether a process that could not be opened, with the Windows error ``codice``, may still exist.

    Only "no such process" means it is gone; "access denied" (a system process, another user's) means it is there.
    """
    return codice != ERRORE_PROCESSO_INESISTENTE


def _nato_dopo(nato_il: Optional[float], nato_entro: float) -> bool:
    """Return whether a process that started at ``nato_il`` started after ``nato_entro``, so it is not the one meant.

    An unknown start time (``None``) never says so: the process is then assumed to be the one meant.
    """
    return nato_il is not None and nato_il > nato_entro + TOLLERANZA_NASCITA_SECONDI


def _momento_di_nascita(kernel32: Any, maniglia: Any) -> Optional[float]:
    """Return when the process behind ``maniglia`` started, in seconds since the epoch, or ``None`` if unreadable."""
    import ctypes
    from ctypes import wintypes

    creazione, uscita, nucleo, utente = (wintypes.FILETIME() for _ in range(4))
    letto = kernel32.GetProcessTimes(maniglia, ctypes.byref(creazione), ctypes.byref(uscita),
                                     ctypes.byref(nucleo), ctypes.byref(utente))
    if not letto:
        return None
    centinaia = (creazione.dwHighDateTime << BIT_DELLA_PAROLA_ALTA) | creazione.dwLowDateTime
    return (centinaia - EPOCA_FILETIME) / CENTINAIA_NS_PER_SECONDO


@functools.lru_cache(maxsize=None)
def _kernel32() -> Any:
    """Return ``kernel32`` with the signatures of the calls used here, loaded once."""
    # ctypes.WinDLL only exists on Windows, so the import and the load wait until a Windows call needs them.
    import ctypes
    from ctypes import wintypes

    kernel32 = ctypes.WinDLL(NOME_LIBRERIA_KERNEL32, use_last_error=True)
    kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    # A handle is pointer-sized: the default int result would cut it to 32 bits on 64-bit Windows.
    kernel32.OpenProcess.restype = wintypes.HANDLE
    kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    kernel32.WaitForSingleObject.restype = wintypes.DWORD
    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel32.CloseHandle.restype = wintypes.BOOL
    tempo = ctypes.POINTER(wintypes.FILETIME)
    kernel32.GetProcessTimes.argtypes = [wintypes.HANDLE, tempo, tempo, tempo, tempo]
    kernel32.GetProcessTimes.restype = wintypes.BOOL
    return kernel32


def _e_un_percorso(testo: str) -> bool:
    """Return whether ``testo`` names a place (it has a folder part or is absolute) rather than a program to find."""
    separatori = {SEPARATORE_POSIX, os.sep, os.altsep} - {None}
    return os.path.isabs(testo) or any(separatore in testo for separatore in separatori)


def _risolvi_indicato(variabile: str, valore: str) -> Tuple[str, ...]:
    """Resolve the path that the variable ``variabile`` holds; it is never turned into a search through ``PATH``."""
    if CARATTERE_NUL in valore or not _e_un_percorso(valore):
        raise ProgrammaAssente(MESSAGGIO_VARIABILE_SENZA_PERCORSO.format(variabile=variabile, valore=valore))
    return _risolvi_percorso(valore, variabile)


def _risolvi_percorso(percorso: str, variabile: Optional[str]) -> Tuple[str, ...]:
    """Resolve ``percorso``, a path that was given by the caller or by ``variabile``."""
    if Path(percorso).suffix.lower() == SUFFISSO_PYTHON and os.path.isfile(percorso):
        return (sys.executable, percorso)
    trovato = shutil.which(percorso)
    if trovato is None:
        raise _errore_di_percorso(percorso, variabile)
    return _con_politica_dei_suffissi(trovato)


def _errore_di_percorso(percorso: str, variabile: Optional[str]) -> OSError:
    """Return the error for a path that ``shutil.which`` refused: absent, or there but not something to start."""
    if os.path.exists(percorso):
        modello = MESSAGGIO_NON_ESEGUIBILE_WINDOWS if SU_WINDOWS else MESSAGGIO_NON_ESEGUIBILE_POSIX
        return ProgrammaNonAvviabile(modello.format(percorso=percorso))
    if variabile is None:
        return ProgrammaAssente(MESSAGGIO_PERCORSO_ASSENTE.format(percorso=percorso))
    return ProgrammaAssente(MESSAGGIO_PERCORSO_DELLA_VARIABILE_ASSENTE.format(variabile=variabile, percorso=percorso))


def _risolvi_nel_path(nome: str, variabile: str) -> Tuple[str, ...]:
    """Find ``nome`` in the absolute folders of ``PATH``, in order."""
    # shutil.which on Windows puts the current folder first unless the system is told not to, and execvp reads an
    # empty or relative entry as the current folder: neither may start a program found there.
    for cartella in os.environ.get(VARIABILE_DEI_PERCORSI, "").split(os.pathsep):
        if not os.path.isabs(cartella):
            continue
        trovato = shutil.which(os.path.join(cartella, nome))
        if trovato is not None:
            return _con_politica_dei_suffissi(trovato)
    raise ProgrammaAssente(MESSAGGIO_NON_NEL_PATH.format(nome=nome, variabile=variabile))


def _con_politica_dei_suffissi(percorso: str) -> Tuple[str, ...]:
    """Return the command line prefix for a program that ``shutil.which`` found, or refuse it on Windows."""
    if not SU_WINDOWS:
        return (percorso,)
    suffisso = Path(percorso).suffix.lower()
    if suffisso in ESTENSIONI_NATIVE_WINDOWS:
        return (percorso,)
    if suffisso in ESTENSIONI_SCRIPT_WINDOWS:
        return _eseguibile_npm(Path(percorso))
    raise ProgrammaNonAvviabile(MESSAGGIO_SUFFISSO_NON_AVVIABILE.format(percorso=percorso))


def _eseguibile_npm(shim: Path) -> Tuple[str, ...]:
    """Return the ``.exe`` that the npm launcher ``shim`` calls, which is what is started instead of the launcher.

    Raises:
        ProgrammaNonAvviabile: If ``shim`` is not the launcher of a known package, or the package does not hold
            a native program inside its own folder.
    """
    nome = shim.stem.lower()
    pacchetto = PACCHETTI_NPM.get(nome)
    if pacchetto is None:
        raise ProgrammaNonAvviabile(MESSAGGIO_SCRIPT_NON_AVVIATO.format(percorso=shim))
    eseguibile = _eseguibile_del_pacchetto(shim.parent / CARTELLA_PACCHETTI_NPM / Path(*pacchetto), nome)
    if eseguibile is None:
        raise ProgrammaNonAvviabile(MESSAGGIO_NPM_SENZA_EXE.format(nome=nome))
    return (str(eseguibile),)


def _eseguibile_del_pacchetto(cartella: Path, nome: str) -> Optional[Path]:
    """Return the native program that the ``package.json`` in ``cartella`` names for ``nome``, or ``None``.

    The file is read as untrusted: the program must be a ``.exe`` that exists inside ``cartella`` once links
    and ``..`` are resolved.
    """
    try:
        with open(cartella / FILE_DESCRIZIONE_PACCHETTO, encoding=CODIFICA_DESCRIZIONE_PACCHETTO) as file:
            descrizione = json.load(file)
        percorso_indicato = _percorso_di_bin(descrizione, nome)
        if percorso_indicato is None:
            return None
        radice = cartella.resolve()
        eseguibile = (cartella / percorso_indicato).resolve()
    except (OSError, ValueError, RecursionError):
        return None
    nativo = eseguibile.suffix.lower() == SUFFISSO_ESEGUIBILE_NPM
    return eseguibile if nativo and eseguibile.is_relative_to(radice) and eseguibile.is_file() else None


def _percorso_di_bin(descrizione: object, nome: str) -> Optional[str]:
    """Return the ``bin`` entry of a parsed ``package.json`` for ``nome``, or ``None`` if it has none that is text."""
    if not isinstance(descrizione, dict):
        return None
    indicato = descrizione.get(CAMPO_BIN)
    if isinstance(indicato, dict):
        indicato = indicato.get(nome)
    return indicato if isinstance(indicato, str) else None


def _chiave_del_nome(nome: str) -> str:
    """Return ``nome`` in the form used to compare variable names: upper case on Windows, as it is elsewhere."""
    return nome.upper() if SU_WINDOWS else nome


def _convalida_aggiunte(aggiunte: Mapping[str, str]) -> None:
    """Raise ``ValueError`` for a variable that no process environment can hold."""
    for nome, valore in aggiunte.items():
        if not nome or SEGNO_DI_ASSEGNAZIONE in nome or CARATTERE_NUL in nome:
            raise ValueError(MESSAGGIO_NOME_DI_VARIABILE_NON_VALIDO.format(nome=nome))
        if CARATTERE_NUL in valore:
            raise ValueError(MESSAGGIO_VALORE_DI_VARIABILE_NON_VALIDO.format(nome=nome))


def _tieni_solo(ambiente: Mapping[str, str], nomi: Iterable[str]) -> Dict[str, str]:
    """Return the entries of ``ambiente`` named in ``nomi``, with the variables Windows needs added to the names."""
    tenute = {_chiave_del_nome(nome) for nome in nomi}
    if SU_WINDOWS:
        tenute |= {_chiave_del_nome(nome) for nome in VARIABILI_DI_SISTEMA_WINDOWS}
    return {nome: valore for nome, valore in ambiente.items() if _chiave_del_nome(nome) in tenute}


def _imposta(ambiente: Dict[str, str], nome: str, valore: str) -> None:
    """Set ``nome`` in ``ambiente``, under the spelling already there if the same variable is."""
    chiave = _chiave_del_nome(nome)
    esistente = next((presente for presente in ambiente if _chiave_del_nome(presente) == chiave), nome)
    ambiente[esistente] = valore


def _decodifica_utf8(dati: bytes) -> str:
    """Decode UTF-8 so that surrogate pairs written as two sequences become the character they stand for."""
    try:
        testo = dati.decode(NOME_CODEC_UTF8, ERRORI_SURROGATI_AMMESSI)
    except UnicodeDecodeError:
        testo = dati.decode(NOME_CODEC_UTF8, ERRORI_DEI_PROGRAMMI)
    testo = COPPIA_DI_SURROGATI.sub(_unisci_coppia, testo)
    return SURROGATO_ISOLATO.sub(CARATTERE_DI_SOSTITUZIONE, testo)


def _unisci_coppia(trovata: re.Match) -> str:
    """Return the one character that the surrogate pair in ``trovata`` stands for."""
    coppia = trovata.group().encode(CODIFICA_DELLE_COPPIE, ERRORI_SURROGATI_AMMESSI)
    return coppia.decode(CODIFICA_DELLE_COPPIE)


def _riconfigura(flusso: Any, **opzioni: str) -> None:
    """Reconfigure ``flusso`` to UTF-8 with ``opzioni``, if it is a text stream that allows it."""
    riconfigura = getattr(flusso, "reconfigure", None)
    if riconfigura is None:
        return
    # A stream that was read already, or is closed, keeps its encoding: the tool must still start.
    with contextlib.suppress(OSError, ValueError):
        riconfigura(encoding=CODIFICA_DEI_FLUSSI, **opzioni)
