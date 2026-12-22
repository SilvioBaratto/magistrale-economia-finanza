"""Finding the ``a op b = c`` equations of a text and recomputing them, with Italian number formats.

The text is split into tokens once, in one linear pass. For each ``=`` the longest run of numbers,
operators and parentheses that ends right before it is parsed as an expression (``^`` binds tighter
than ``*`` and ``/``, which bind tighter than ``+`` and ``-``), and the number right after it is the
stated result. Anything the finder cannot be sure about, such as a variable glued to the
expression, a unit between the numbers or a list marker, makes it skip that equation: a missed
equation costs nothing, a false alarm costs the reader's trust in the check.

Numbers are written the Italian way, ``5.567`` for five thousand five hundred sixty-seven and
``1,07`` for one point oh seven, but notes also hold ``3.976`` where the dot may be a decimal point.
The way the rest of the line writes its numbers decides the reading; only a line that gives no hint
keeps both readings, and then an equation that fits neither is reported as ambiguous, not as wrong.
"""

from __future__ import annotations

import itertools
import math
import operator
import re
from dataclasses import dataclass
from typing import Callable, Dict, Iterable, Iterator, List, Mapping, Optional, Sequence, Tuple, Union

from .testo import ELLISSI

NUMERO = "numero"
OPERATORE = "operatore"
APERTA = "aperta"
CHIUSA = "chiusa"
UGUALE = "uguale"
PAROLA = "parola"
ALTRO = "altro"

CONFERMATA = "confermata"
DISCORDE = "discorde"
AMBIGUA = "ambigua"

FORMATO_ITALIANO = "italiano"
FORMATO_PUNTO_DECIMALE = "punto-decimale"
FORMATO_INCERTO = "incerto"

SEGNI = "+-−"
MENO = "-−"
PRODOTTI = "×*·⋅∙"
QUOZIENTI = "/÷∕⁄"
POTENZA = "^"
TRATTINO = "-"
ASTERISCO = "*"
SOMMA = "+"
DIFFERENZA = TRATTINO
PRODOTTO = "×"
QUOZIENTE = "/"
OPERAZIONI: Mapping[str, Callable[[float, float], float]] = {
    SOMMA: operator.add,
    DIFFERENZA: operator.sub,
    PRODOTTO: operator.mul,
    QUOZIENTE: operator.truediv,
    POTENZA: math.pow,
}
# Operations on whole numbers that cannot lose a digit: nothing in them is rounded.
OPERAZIONI_ESATTE = (SOMMA, DIFFERENZA, PRODOTTO)
OPERAZIONI_DI_SOMMA = (SOMMA, DIFFERENZA)
PERCENTUALE = "%"
PERCENTO = 100
APPROSSIMATO = "≈"
# Characters that, written right before or after ``=``, make it a different relation (``<=``, ``:=``, ``=>``).
PRECEDENTI_NON_UGUALE = "<>!:=~\\"
SEGUENTI_NON_UGUALE = "=>"
CIFRE_GRUPPO_MIGLIAIA = 3
PUNTI_PERCENTUALE_IN_PIU = 2

# The stated result is right within half a unit of its last digit; the expression's own steps may
# have been rounded on the way, which the notes allow by up to one more unit.
TOLLERANZA_ARROTONDAMENTO = 0.5
TOLLERANZA_PASSAGGI_INTERMEDI = 1.0
MARGINE_NUMERICO = 1e-9
# An expression longer than this is not a hand-written calculation; the cap also bounds the work a
# line of nothing but operators can cost.
MAX_GETTONI_ESPRESSIONE = 60
MAX_NUMERI_AMBIGUI = 4
MAX_LUNGHEZZA_ESPRESSIONE_MOSTRATA = 120
BASE_DECIMALE = 10.0
# The numeric margin is relative to the value compared, but never to less than this, so values near zero keep a margin.
SCALA_MINIMA_DEL_MARGINE = 1.0
# A result is shown with one more digit than the figure the note states, so a difference of one unit shows.
CIFRE_IN_PIU_MOSTRATE = 1
# A number with this many dots or more can only group thousands (``1.234.567``).
MIN_PUNTI_DI_SOLE_MIGLIAIA = 2
MAX_VIRGOLE_IN_UN_NUMERO = 1
CIFRA_ZERO = "0"

# ``[0-9]`` and not ``\d``: the latter also matches digits of other scripts. Possessive repeats
# (``++``, ``*+``) forbid backtracking, so no input makes the scan super-linear.
GETTONI = re.compile(
    r"(?P<data>[0-9]{1,4}/[0-9]{1,2}/[0-9]{1,4})"
    r"|(?P<incollato>[0-9]++(?:[.,][0-9]++)*+[^\W0-9]\w*+)"
    r"|(?P<numero>(?:[0-9]++(?:[.,][0-9]++)*+|(?<![\w.,)])\.[0-9]++)%?)"
    r"|(?P<enfasi>\*{2,}+|_{2,}+)"
    r"|(?P<parola>[^\W0-9]\w*+)"
    r"|(?P<simbolo>[√∛∜∑∏∫∂∆∇∞±∓°])"
    r"|(?P<uguale>[=≈])"
    r"|(?P<operatore>[-+−×*/^÷·⋅∙∕⁄])"
    r"|(?P<aperta>\()"
    r"|(?P<chiusa>\))"
    r"|(?P<spazio>\s++)"
    r"|(?P<altro>.)",
    re.DOTALL,
)
PARENTESI_INTORNO_A_UN_NUMERO = re.compile(r"\(([0-9][0-9.,]*+%?)\)")
GRUPPI_MIGLIAIA = re.compile(r"[1-9][0-9]{0,2}(?:\.[0-9]{3})++")
TIPI_DELL_ESPRESSIONE = frozenset({NUMERO, OPERATORE, APERTA, CHIUSA})
FINE_OPERANDO = (NUMERO, CHIUSA)
# Read from the right, a ``)`` opens a level of nesting that the matching ``(`` closes.
VARIAZIONE_DI_PROFONDITA: Mapping[str, int] = {CHIUSA: 1, APERTA: -1}


@dataclass(frozen=True)
class _Numero:
    """A number of the expression.

    Attributes:
        indice: Position of its token among the tokens of the text.
    """

    indice: int


@dataclass(frozen=True)
class _Segno:
    """The negation of an operand: ``-x``.

    Attributes:
        figlio: The operand that is negated.
    """

    figlio: Nodo


@dataclass(frozen=True)
class _Binario:
    """An operation on two operands: ``sinistra operatore destra``.

    Attributes:
        operatore: One of the keys of ``OPERAZIONI``.
        sinistra: The left operand.
        destra: The right operand.
    """

    operatore: str
    sinistra: Nodo
    destra: Nodo


Nodo = Union[_Numero, _Segno, _Binario]


class EspressioneNonValida(ValueError):
    """The tokens do not form one arithmetic expression."""


@dataclass(frozen=True)
class Gettone:
    """One token of a text, with where it sits and whether it has a space on each side."""

    tipo: str
    testo: str
    inizio: int
    fine: int
    spazio_prima: bool
    spazio_dopo: bool


@dataclass(frozen=True)
class Lettura:
    """One way to read a written number.

    Attributes:
        valore: The value, a percentage already divided by 100.
        decimali: Digits after the decimal point in the value as it is stated (a percentage counts two
            more, as it is stored divided by 100), so that ``10 ** -decimali`` is the unit of its last digit.
        percentuale: Whether the number was written with ``%``.
        zeri_finali: Zeros that end a whole number as written (``65.000`` has three), where a rounded
            figure stops being exact; zero for a number with decimals or a percentage.
    """

    valore: float
    decimali: int
    percentuale: bool
    zeri_finali: int = 0


@dataclass(frozen=True)
class Verifica:
    """The outcome of recomputing one equation of a text.

    Attributes:
        stato: ``CONFERMATA`` when the stated result fits, ``DISCORDE`` when it does not, ``AMBIGUA``
            when it does not fit and a number of the line could be read two ways.
        espressione: The equation as the finder read it, e.g. ``5.567/(1,07^5) = 3.976``.
        calcolato: What the expression gives, in the notation of the notes.
        dichiarato: The result as stated.
    """

    stato: str
    espressione: str
    calcolato: str
    dichiarato: str


def verifica_testo(testo: str, matematica: bool, formato_di_riserva: str = FORMATO_INCERTO) -> List[Verifica]:
    """Recompute every ``a op b = c`` equation of ``testo``.

    Args:
        testo: One line of prose, or a formula already translated to plain text.
        matematica: Whether ``testo`` is a formula; in prose a hyphen between two numbers is a
            range or an identifier (``2016-2020``, ``12-bis``), in a formula it is a subtraction.
        formato_di_riserva: How the rest of the document writes its dots (``formato_del_documento``),
            used for the numbers of a line that gives no hint of its own.

    Returns:
        One entry for each equation that could be read, whatever the outcome; the caller reports
        the ones that are not ``CONFERMATA``. An ``=`` with no arithmetic expression before it and
        a single number after it (``x = 3``, ``12-bis = 4``) is not an equation and has no entry.
    """
    gettoni = tokenizza(testo, matematica)
    formato = formato_della_riga(gettoni)
    if formato == FORMATO_INCERTO:
        formato = formato_di_riserva
    verifiche = []
    for indice, gettone in enumerate(gettoni):
        if gettone.tipo == UGUALE:
            verifica = _verifica_uguaglianza(testo, gettoni, indice, formato, matematica)
            if verifica is not None:
                verifiche.append(verifica)
    return verifiche


def tokenizza(testo: str, matematica: bool) -> List[Gettone]:
    """Split ``testo`` into tokens, white space dropped; see ``verifica_testo`` for ``matematica``."""
    gettoni = []
    for trovato in GETTONI.finditer(testo):
        if trovato.lastgroup == "spazio":
            continue
        inizio, fine = trovato.span()
        gettoni.append(Gettone(
            tipo=_tipo(testo, trovato, matematica), testo=trovato[0], inizio=inizio, fine=fine,
            spazio_prima=inizio == 0 or testo[inizio - 1].isspace(),
            spazio_dopo=fine == len(testo) or testo[fine].isspace()))
    return gettoni


def formato_della_riga(gettoni: Sequence[Gettone]) -> str:
    """Tell how the numbers of one line write their dot, from the numbers that can only be read one way.

    A comma decimal or a number with two or more groups of thousands means the dot groups thousands.
    A dot followed by other than three digits means the dot is a decimal point. A line with both, or
    with neither, gives no hint.
    """
    return _indizi_di_formato(gettoni).formato


def formato_del_documento(testi: Iterable[Tuple[str, bool]]) -> str:
    """Tell how a whole document writes its dots, from every segment of it.

    Args:
        testi: ``(text, is_math)`` for each segment, as ``verifica_testo`` takes them.

    Returns:
        ``FORMATO_ITALIANO`` or ``FORMATO_PUNTO_DECIMALE`` when the document's own numbers agree
        on one way to write the dot; ``FORMATO_INCERTO`` when they mix the two or give no hint.
    """
    indizi = _Indizi()
    for testo, matematica in testi:
        indizi = indizi.con(_indizi_di_formato(tokenizza(testo, matematica)))
    return indizi.formato


@dataclass(frozen=True)
class _Indizi:
    """What numbers that can be read only one way say about how a text writes its dot."""

    italiano: bool = False
    punto_decimale: bool = False

    def con(self, altri: "_Indizi") -> "_Indizi":
        """Return the hints of both."""
        return _Indizi(self.italiano or altri.italiano, self.punto_decimale or altri.punto_decimale)

    @property
    def formato(self) -> str:
        """The format the hints agree on, or ``FORMATO_INCERTO`` when they conflict or are missing."""
        if self.italiano == self.punto_decimale:
            return FORMATO_INCERTO
        return FORMATO_ITALIANO if self.italiano else FORMATO_PUNTO_DECIMALE


def _indizi_di_formato(gettoni: Sequence[Gettone]) -> _Indizi:
    """Collect the hints that the numbers among ``gettoni`` give."""
    indizi = _Indizi()
    for gettone in gettoni:
        if gettone.tipo != NUMERO:
            continue
        cifre = gettone.testo.rstrip(PERCENTUALE)
        if "," in cifre or cifre.count(".") >= MIN_PUNTI_DI_SOLE_MIGLIAIA:
            indizi = indizi.con(_Indizi(italiano=True))
        elif "." in cifre and not _puo_essere_migliaia(cifre):
            indizi = indizi.con(_Indizi(punto_decimale=True))
    return indizi


def letture_del_numero(testo: str, formato: str) -> Optional[List[Lettura]]:
    """Return the ways ``testo`` can be read as a number, the most likely first, or ``None`` if it is not one.

    Args:
        testo: A number as written: digits with dots and a comma, optionally followed by ``%``.
        formato: What the rest of the line says about the dot (``formato_della_riga``).

    Returns:
        One reading, or two when the text is ``d.ddd`` and the line does not say whether the dot
        groups thousands: thousands first, decimal point second.
    """
    percentuale = testo.endswith(PERCENTUALE)
    cifre = testo.rstrip(PERCENTUALE)
    if cifre.count(",") > MAX_VIRGOLE_IN_UN_NUMERO:
        return None
    if "," in cifre:
        return _lettura_con_virgola(cifre, percentuale)
    if cifre.count(".") >= MIN_PUNTI_DI_SOLE_MIGLIAIA:
        return _lettura_solo_migliaia(cifre, percentuale)
    if cifre.count(".") == 0:
        return [_lettura(float(cifre), 0, percentuale, cifre)]
    return _letture_con_un_punto(cifre, formato, percentuale)


def _tipo(testo: str, trovato: re.Match[str], matematica: bool) -> str:
    """Return the kind of the token ``trovato`` matched."""
    gruppo = trovato.lastgroup
    if gruppo == "numero":
        return NUMERO if letture_del_numero(trovato[0], FORMATO_INCERTO) else ALTRO
    if gruppo == "operatore":
        return OPERATORE if _e_operatore(testo, trovato, matematica) else ALTRO
    if gruppo == "uguale":
        return UGUALE if _e_uguaglianza(testo, trovato) else ALTRO
    # A number glued to letters (``100ln``, ``2x``, ``8,0x``) and a root, sum or degree sign act as
    # a variable: they make the expression next to them part of a formula this reader cannot evaluate.
    return {"parola": PAROLA, "incollato": PAROLA, "simbolo": PAROLA,
            "aperta": APERTA, "chiusa": CHIUSA}.get(gruppo, ALTRO)


def _e_operatore(testo: str, trovato: re.Match[str], matematica: bool) -> bool:
    """Return whether an operator character is arithmetic here.

    In prose a hyphen glued to a letter, a digit or ``)`` is a range or an identifier, and a lone
    ``*`` next to a letter is emphasis.
    """
    if matematica:
        return True
    prima, dopo = _vicini(testo, trovato)
    if trovato[0] == TRATTINO:
        return not _e_trattino_di_un_codice(prima, dopo)
    if trovato[0] == ASTERISCO:
        return _chiude_un_operando(prima) and _apre_un_operando(dopo)
    return True


def _vicini(testo: str, trovato: re.Match[str]) -> Tuple[str, str]:
    """Return the characters right before and right after ``trovato``, a space where the text ends."""
    prima = testo[trovato.start() - 1] if trovato.start() else " "
    dopo = testo[trovato.end()] if trovato.end() < len(testo) else " "
    return prima, dopo


def _e_trattino_di_un_codice(prima: str, dopo: str) -> bool:
    """Return whether a hyphen is glued to what precedes it and to what follows: ``2016-2020``, ``12-bis``."""
    return (prima.isalnum() or prima == ")") and not dopo.isspace()


def _chiude_un_operando(carattere: str) -> bool:
    """Return whether ``carattere``, right before an operator, can be the end of an operand or a gap."""
    return carattere.isspace() or carattere.isdigit() or carattere == ")"


def _apre_un_operando(carattere: str) -> bool:
    """Return whether ``carattere``, right after an operator, can be the start of an operand or a gap."""
    return carattere.isspace() or carattere.isdigit() or carattere in "(-"


def _e_uguaglianza(testo: str, trovato: re.Match[str]) -> bool:
    """Return whether this ``=`` is an equality and not part of ``<=``, ``:=``, ``==`` or ``=>``."""
    prima, dopo = _vicini(testo, trovato)
    return prima not in PRECEDENTI_NON_UGUALE and dopo not in SEGUENTI_NON_UGUALE


def _puo_essere_migliaia(cifre: str) -> bool:
    """Return whether ``cifre`` is written as groups of thousands (``5.567``, ``1.234.567``)."""
    return GRUPPI_MIGLIAIA.fullmatch(cifre) is not None


def _lettura(valore: float, decimali: int, percentuale: bool, intero: str = "") -> Lettura:
    """Build a reading; a percentage is stored as a fraction with two more digits of precision.

    Args:
        valore: The number as written, a percentage not yet divided by 100.
        decimali: Digits after the decimal point as written.
        percentuale: Whether it was written with ``%``.
        intero: The digits of a whole number without separators, to count the zeros that end it.
    """
    if percentuale:
        return Lettura(valore / PERCENTO, decimali + PUNTI_PERCENTUALE_IN_PIU, True)
    zeri = len(intero) - len(intero.rstrip(CIFRA_ZERO)) if intero.strip(CIFRA_ZERO) else 0
    return Lettura(valore, decimali, False, zeri)


def _lettura_con_virgola(cifre: str, percentuale: bool) -> Optional[List[Lettura]]:
    """Read a number whose comma is the decimal separator, with optional dots grouping thousands."""
    intera, _, decimale = cifre.partition(",")
    if not decimale.isdigit() or ("." in intera and not _puo_essere_migliaia(intera)):
        return None
    valore = float(f"{intera.replace('.', '')}.{decimale}")
    return [_lettura(valore, len(decimale), percentuale)]


def _lettura_solo_migliaia(cifre: str, percentuale: bool) -> Optional[List[Lettura]]:
    """Read a number with two or more dots, which can only group thousands."""
    if not _puo_essere_migliaia(cifre):
        return None
    intero = cifre.replace(".", "")
    return [_lettura(float(intero), 0, percentuale, intero)]


def _letture_con_un_punto(cifre: str, formato: str, percentuale: bool) -> List[Lettura]:
    """Read a number with one dot: a decimal point, or thousands when three digits follow it."""
    dopo = cifre.partition(".")[2]
    decimale = _lettura(float(cifre), len(dopo), percentuale)
    if not _puo_essere_migliaia(cifre):
        return [decimale]
    intero = cifre.replace(".", "")
    migliaia = _lettura(float(intero), 0, percentuale, intero)
    if formato == FORMATO_ITALIANO:
        return [migliaia]
    if formato == FORMATO_PUNTO_DECIMALE:
        return [decimale]
    return [migliaia, decimale]


@dataclass(frozen=True)
class _Uguaglianza:
    """An expression and the result stated for it, ready to be compared.

    Attributes:
        nodo: Tree of the expression.
        letture_foglie: The readings of each number of the tree, by token index.
        letture_risultato: The readings of the stated result.
        segno: ``-1`` when the result is written with a minus sign, else ``1``.
        scritta: The equation as shown in a message.
        dichiarato: The stated result as written, sign included.
        approssimato: Whether the result follows ``≈``, which allows a rounded figure.
    """

    nodo: Nodo
    letture_foglie: Mapping[int, List[Lettura]]
    letture_risultato: List[Lettura]
    segno: int
    scritta: str
    dichiarato: str
    approssimato: bool


def _verifica_uguaglianza(testo: str, gettoni: Sequence[Gettone], indice: int, formato: str,
                          matematica: bool) -> Optional[Verifica]:
    """Recompute the equation around the ``=`` at ``indice``, or return ``None`` if it is not one."""
    sinistra = _espressione_prima(gettoni, indice, matematica)
    if sinistra is None or not _ha_operazioni(sinistra[1]) or _somma_percentuale_e_numero(sinistra[1], gettoni):
        return None
    destra = _risultato_dopo(gettoni, indice, formato)
    if destra is None:
        return None
    inizio, nodo = sinistra
    indice_destra, segno, letture_risultato = destra
    letture_foglie = {foglia: letture_del_numero(gettoni[foglia].testo, formato) for foglia in _foglie(nodo)}
    if any(letture is None for letture in letture_foglie.values()):
        return None
    scritta = _mostra(testo[gettoni[inizio].inizio:gettoni[indice_destra].fine])
    dichiarato = ("-" if segno < 0 else "") + gettoni[indice_destra].testo
    approssimato = gettoni[indice].testo == APPROSSIMATO
    return _giudica(_Uguaglianza(nodo, letture_foglie, letture_risultato, segno, scritta, dichiarato, approssimato))


def _giudica(uguaglianza: _Uguaglianza) -> Optional[Verifica]:
    """Compare the value of the expression, under every reading of its numbers, with the stated result."""
    predefinite = {foglia: letture[0] for foglia, letture in uguaglianza.letture_foglie.items()}
    calcolato = _valuta_o_niente(uguaglianza.nodo, predefinite)
    if calcolato is None:
        return None
    for assegnazione in _assegnazioni(uguaglianza.letture_foglie):
        valore = _valuta_o_niente(uguaglianza.nodo, assegnazione)
        # ``≈`` says the figures were rounded before they were combined, so no whole-number sum is exact.
        esatta = not uguaglianza.approssimato and _e_esatta(uguaglianza.nodo, assegnazione)
        if valore is not None and any(_torna(valore, lettura, uguaglianza, esatta)
                                      for lettura in uguaglianza.letture_risultato):
            return Verifica(CONFERMATA, uguaglianza.scritta, "", uguaglianza.dichiarato)
    ambigua = len(uguaglianza.letture_risultato) > 1 or any(
        len(letture) > 1 for letture in uguaglianza.letture_foglie.values())
    return Verifica(AMBIGUA if ambigua else DISCORDE, uguaglianza.scritta,
                    _formatta(calcolato, uguaglianza.letture_risultato[0]), uguaglianza.dichiarato)


def _torna(valore: float, dichiarato: Lettura, uguaglianza: _Uguaglianza, esatta: bool) -> bool:
    """Return whether ``valore`` fits the stated result within the rounding the notes allow.

    A percentage result also fits the plain number the expression gives when it multiplies by 100
    on purpose (``100 × 0,2037 ≈ 20,37%``).
    """
    atteso = uguaglianza.segno * dichiarato.valore
    zeri = dichiarato.zeri_finali if uguaglianza.approssimato else 0
    if _entro_tolleranza(valore, atteso, dichiarato.decimali, zeri, esatta):
        return True
    if not dichiarato.percentuale:
        return False
    come_scritto = atteso * PERCENTO
    return _entro_tolleranza(valore, come_scritto, dichiarato.decimali - PUNTI_PERCENTUALE_IN_PIU, 0, esatta)


def _entro_tolleranza(valore: float, atteso: float, decimali: int, zeri_finali: int, esatta: bool) -> bool:
    """Return whether ``valore`` is close enough to ``atteso``, stated with ``decimali`` digits.

    An expression of whole numbers joined by ``+``, ``-`` and ``×`` has no step to round, so it
    gets only the half unit of the stated digit. Any other gets one more unit for the rounding
    of its intermediate values. ``zeri_finali`` widens the margin to half a unit of the last
    non-zero digit, for a rounded figure such as ``≈ 65.000``.
    """
    unita_ammesse = TOLLERANZA_ARROTONDAMENTO if esatta else TOLLERANZA_ARROTONDAMENTO + TOLLERANZA_PASSAGGI_INTERMEDI
    tolleranza = unita_ammesse * BASE_DECIMALE ** -decimali
    if zeri_finali:
        tolleranza = max(tolleranza, TOLLERANZA_ARROTONDAMENTO * BASE_DECIMALE ** zeri_finali)
    return abs(valore - atteso) <= tolleranza + MARGINE_NUMERICO * max(SCALA_MINIMA_DEL_MARGINE, abs(valore))


def _assegnazioni(letture_foglie: Mapping[int, List[Lettura]]) -> Iterator[Dict[int, Lettura]]:
    """Yield every combination of readings of the numbers, exploring at most ``MAX_NUMERI_AMBIGUI`` doubtful ones."""
    foglie = list(letture_foglie)
    dubbie = [foglia for foglia in foglie if len(letture_foglie[foglia]) > 1][:MAX_NUMERI_AMBIGUI]
    for scelte in itertools.product(*(letture_foglie[foglia] for foglia in dubbie)):
        assegnazione = {foglia: letture_foglie[foglia][0] for foglia in foglie}
        assegnazione.update(zip(dubbie, scelte))
        yield assegnazione


def _espressione_prima(gettoni: Sequence[Gettone], fine: int, matematica: bool) -> Optional[Tuple[int, Nodo]]:
    """Return where the expression that ends just before ``fine`` starts, and its tree.

    The run of number, operator and parenthesis tokens before ``fine`` is parsed from its longest
    suffix inwards, but only from the starts ``_inizi_possibili`` leaves. What is left before the
    suffix must be an open parenthesis: anything else (a leftover operator, number or variable)
    means the expression is part of something larger that this reader cannot evaluate, and the
    equation is skipped.
    """
    inizio_corsa = fine
    while (inizio_corsa > 0 and fine - inizio_corsa < MAX_GETTONI_ESPRESSIONE
           and gettoni[inizio_corsa - 1].tipo in TIPI_DELL_ESPRESSIONE):
        inizio_corsa -= 1
    for inizio in _inizi_possibili(gettoni, inizio_corsa, fine):
        nodo = _analizza(gettoni, inizio, fine)
        if nodo is not None:
            if _e_contaminata(gettoni, inizio, inizio_corsa, matematica):
                return None
            return inizio, nodo
    return None


def _inizi_possibili(gettoni: Sequence[Gettone], inizio_corsa: int, fine: int) -> List[int]:
    """Return, farthest first, the positions in ``[inizio_corsa, fine)`` where an expression ending at ``fine`` can start.

    Parsing every position of the run costs up to ``MAX_GETTONI_ESPRESSIONE`` squared steps for each
    ``=``, enough to stall a long line of ``1+1+...+1 2=`` repeated. One walk back from ``fine``
    finds the positions worth a parse: it stops at the first pair that ``_coppia_possibile`` refuses
    and at a ``(`` that has no ``)`` to close it, and it keeps only the positions where the
    parentheses balance. An expression ends on a number or ``)``, so any other last token leaves
    none. Every position it drops is one that ``_analizza`` could never accept.
    """
    if fine == inizio_corsa or gettoni[fine - 1].tipo not in FINE_OPERANDO:
        return []
    inizi = []
    profondita = 0
    for posizione in range(fine - 1, inizio_corsa - 1, -1):
        if posizione + 1 < fine and not _coppia_possibile(gettoni[posizione], gettoni[posizione + 1]):
            break
        profondita += VARIAZIONE_DI_PROFONDITA.get(gettoni[posizione].tipo, 0)
        if profondita < 0:
            break
        if profondita == 0:
            inizi.append(posizione)
    return inizi[::-1]


def _coppia_possibile(precedente: Gettone, successivo: Gettone) -> bool:
    """Return whether ``successivo`` can sit right after ``precedente`` inside one expression.

    The grammar lets only an operator or ``)`` follow a number or ``)``, and only a number, ``(`` or
    a sign follow an operator or ``(``. Every other pair can never parse, whatever surrounds it:
    two numbers (``1 2``), ``)(``, ``(`` and ``)`` side by side, or an operator followed by another
    that is not a sign (``* *``, ``+ /``). No start before such a pair is worth trying.
    """
    if precedente.tipo in FINE_OPERANDO:
        return successivo.tipo in (OPERATORE, CHIUSA)
    return successivo.tipo in (NUMERO, APERTA) or _e_segno(successivo)


def _e_contaminata(gettoni: Sequence[Gettone], inizio: int, inizio_corsa: int, matematica: bool) -> bool:
    """Return whether something before ``gettoni[inizio]`` makes the expression part of a larger formula."""
    if inizio > inizio_corsa:
        return gettoni[inizio - 1].tipo != APERTA
    if inizio_corsa > 0 and gettoni[inizio_corsa - 1].tipo in TIPI_DELL_ESPRESSIONE:
        return True
    if inizio == 0 or gettoni[inizio - 1].tipo != PAROLA:
        return False
    return matematica or not gettoni[inizio].spazio_prima


def _risultato_dopo(gettoni: Sequence[Gettone], indice: int, formato: str) -> Optional[Tuple[int, int, List[Lettura]]]:
    """Return the index, sign and readings of the single number stated right after the ``=`` at ``indice``.

    ``None`` when what follows is not one number: a longer expression, a number glued to another
    one or to a parenthesis, or a unit-less word.
    """
    posizione = indice + 1
    segno = 1
    if posizione < len(gettoni) and _e_segno_attaccato(gettoni[posizione]):
        segno = -1 if gettoni[posizione].testo in MENO else 1
        posizione += 1
    if posizione >= len(gettoni) or gettoni[posizione].tipo != NUMERO:
        return None
    if _continua_oltre(gettoni, posizione):
        return None
    return posizione, segno, letture_del_numero(gettoni[posizione].testo, formato) or []


def _e_segno(gettone: Gettone) -> bool:
    """Return whether ``gettone`` is a plus or minus, which an operand can start with."""
    return gettone.tipo == OPERATORE and gettone.testo in SEGNI


def _e_segno_attaccato(gettone: Gettone) -> bool:
    """Return whether ``gettone`` is a plus or minus glued to what follows, so it is the sign of the next number."""
    return _e_segno(gettone) and not gettone.spazio_dopo


def _continua_oltre(gettoni: Sequence[Gettone], posizione: int) -> bool:
    """Return whether the number at ``posizione`` is the start of a longer expression or glued to its neighbour."""
    if posizione + 1 >= len(gettoni):
        return False
    seguente = gettoni[posizione + 1]
    if seguente.tipo == OPERATORE:
        return _operatore_apre_un_operando(gettoni, posizione + 1)
    if seguente.tipo == NUMERO:
        return True
    return seguente.tipo == APERTA and not seguente.spazio_prima


def _operatore_apre_un_operando(gettoni: Sequence[Gettone], indice: int) -> bool:
    """Return whether the operator at ``indice`` is followed by an operand.

    ``= 60 - quindi`` is prose after a result; ``= 60 - 10`` is a longer expression.
    """
    if indice + 1 >= len(gettoni):
        return False
    dopo = gettoni[indice + 1]
    return dopo.tipo in (NUMERO, APERTA) or _e_segno_attaccato(dopo)


def _analizza(gettoni: Sequence[Gettone], inizio: int, fine: int) -> Optional[Nodo]:
    """Parse ``gettoni[inizio:fine]`` as one expression, or return ``None`` if it is not one."""
    primo = gettoni[inizio]
    if primo.tipo == OPERATORE and (primo.testo not in SEGNI or primo.spazio_dopo):
        return None
    try:
        analizzatore = _Analizzatore(gettoni, inizio, fine)
        nodo = analizzatore.espressione()
    except EspressioneNonValida:
        return None
    return nodo if analizzatore.posizione == fine else None


class _Analizzatore:
    """Recursive-descent parser of an expression with ``+ - * / ^``, parentheses and signs.

    A sign binds looser than ``^``, so ``-2^2`` is ``-(2^2)``; ``^`` is right-associative.
    """

    def __init__(self, gettoni: Sequence[Gettone], inizio: int, fine: int) -> None:
        self._gettoni = gettoni
        self._fine = fine
        self.posizione = inizio

    def espressione(self) -> Nodo:
        nodo = self._prodotto()
        while self._e_operatore(SEGNI):
            operatore = DIFFERENZA if self._avanza().testo in MENO else SOMMA
            nodo = _Binario(operatore, nodo, self._prodotto())
        return nodo

    def _prodotto(self) -> Nodo:
        nodo = self._segno()
        while self._e_operatore(PRODOTTI + QUOZIENTI):
            operatore = PRODOTTO if self._avanza().testo in PRODOTTI else QUOZIENTE
            nodo = _Binario(operatore, nodo, self._segno())
        return nodo

    def _segno(self) -> Nodo:
        if self._e_operatore(SEGNI):
            negativo = self._avanza().testo in MENO
            figlio = self._segno()
            return _Segno(figlio) if negativo else figlio
        return self._potenza()

    def _potenza(self) -> Nodo:
        base = self._atomo()
        if self._e_operatore(POTENZA):
            self._avanza()
            return _Binario(POTENZA, base, self._segno())
        return base

    def _atomo(self) -> Nodo:
        gettone = self._avanza()
        if gettone.tipo == NUMERO:
            return _Numero(self.posizione - 1)
        if gettone.tipo == APERTA:
            nodo = self.espressione()
            if self._avanza().tipo != CHIUSA:
                raise EspressioneNonValida("parentesi non chiusa")
            return nodo
        raise EspressioneNonValida("operando atteso")

    def _e_operatore(self, ammessi: str) -> bool:
        if self.posizione >= self._fine:
            return False
        gettone = self._gettoni[self.posizione]
        return gettone.tipo == OPERATORE and gettone.testo in ammessi

    def _avanza(self) -> Gettone:
        if self.posizione >= self._fine:
            raise EspressioneNonValida("espressione interrotta")
        gettone = self._gettoni[self.posizione]
        self.posizione += 1
        return gettone


def _e_esatta(nodo: Nodo, letture: Mapping[int, Lettura]) -> bool:
    """Return whether the tree only adds, subtracts and multiplies whole numbers."""
    if isinstance(nodo, _Numero):
        lettura = letture[nodo.indice]
        return lettura.decimali == 0 and not lettura.percentuale
    if isinstance(nodo, _Segno):
        return _e_esatta(nodo.figlio, letture)
    return nodo.operatore in OPERAZIONI_ESATTE and _e_esatta(nodo.sinistra, letture) and _e_esatta(nodo.destra, letture)


def _somma_percentuale_e_numero(nodo: Nodo, gettoni: Sequence[Gettone]) -> bool:
    """Return whether the tree adds or subtracts a percentage and a plain number (``150 - 20%``).

    The notes mean "less 20% of it", or percentage points (``5% + 2,4``), and either reading needs
    a base this reader does not have, so such an equation is not recomputed.
    """
    if isinstance(nodo, _Numero):
        return False
    if isinstance(nodo, _Segno):
        return _somma_percentuale_e_numero(nodo.figlio, gettoni)
    if nodo.operatore in OPERAZIONI_DI_SOMMA and _e_percentuale(nodo.sinistra, gettoni) != _e_percentuale(nodo.destra, gettoni):
        return True
    return _somma_percentuale_e_numero(nodo.sinistra, gettoni) or _somma_percentuale_e_numero(nodo.destra, gettoni)


def _e_percentuale(nodo: Nodo, gettoni: Sequence[Gettone]) -> bool:
    """Return whether the tree is a single number written with ``%``."""
    return isinstance(nodo, _Numero) and gettoni[nodo.indice].testo.endswith(PERCENTUALE)


def _ha_operazioni(nodo: Nodo) -> bool:
    """Return whether the tree holds at least one binary operation, so ``(5)`` and ``-5`` are not expressions."""
    if isinstance(nodo, _Binario):
        return True
    return isinstance(nodo, _Segno) and _ha_operazioni(nodo.figlio)


def _foglie(nodo: Nodo) -> List[int]:
    """Return the token indexes of the numbers in the tree, left to right."""
    if isinstance(nodo, _Numero):
        return [nodo.indice]
    if isinstance(nodo, _Segno):
        return _foglie(nodo.figlio)
    return _foglie(nodo.sinistra) + _foglie(nodo.destra)


def _valuta_o_niente(nodo: Nodo, letture: Mapping[int, Lettura]) -> Optional[float]:
    """Return the value of the tree, or ``None`` if it overflows, divides by zero or leaves the reals."""
    try:
        valore = _valuta(nodo, letture)
    except (ArithmeticError, ValueError):
        return None
    return valore if math.isfinite(valore) else None


def _valuta(nodo: Nodo, letture: Mapping[int, Lettura]) -> float:
    """Evaluate the tree with the given reading of each number."""
    if isinstance(nodo, _Numero):
        return letture[nodo.indice].valore
    if isinstance(nodo, _Segno):
        return -_valuta(nodo.figlio, letture)
    return OPERAZIONI[nodo.operatore](_valuta(nodo.sinistra, letture), _valuta(nodo.destra, letture))


def _formatta(valore: float, come: Lettura) -> str:
    """Write ``valore`` as the notes do: dot for thousands, comma for decimals, one digit more than ``come``."""
    if come.percentuale:
        cifre = max(come.decimali - PUNTI_PERCENTUALE_IN_PIU, 0) + CIFRE_IN_PIU_MOSTRATE
        return _con_separatori_italiani(valore * PERCENTO, cifre) + PERCENTUALE
    return _con_separatori_italiani(valore, come.decimali + CIFRE_IN_PIU_MOSTRATE)


def _con_separatori_italiani(valore: float, cifre: int) -> str:
    """Return ``valore`` with ``cifre`` decimals, ``.`` between thousands and ``,`` before the decimals."""
    scritto = f"{valore:,.{cifre}f}"
    return scritto.replace(",", "\0").replace(".", ",").replace("\0", ".")


def _mostra(espressione: str) -> str:
    """Return the equation with its white space collapsed and cut to a length a message can carry.

    The parentheses that the LaTeX translation puts around a lone number are dropped: they are
    noise in a message and the equation has already been recomputed.
    """
    compatta = PARENTESI_INTORNO_A_UN_NUMERO.sub(r"\1", " ".join(espressione.split()))
    if len(compatta) > MAX_LUNGHEZZA_ESPRESSIONE_MOSTRATA:
        return compatta[:MAX_LUNGHEZZA_ESPRESSIONE_MOSTRATA] + ELLISSI
    return compatta
