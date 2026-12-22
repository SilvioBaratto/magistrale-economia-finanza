"""Turning the small part of LaTeX that notes use for arithmetic into plain text an equation finder can read.

Only what changes how a number reads is translated: fractions, exponents, products, the ``{,}``
decimal comma, spacing and alignment marks. Anything else becomes a word or a placeholder, so a
formula the translation does not understand breaks the expression around it instead of being
mistaken for a sum. Every pattern has bounded repeats and no nested quantifiers: the text comes
from files the user edits by hand and may hold any line.
"""

from __future__ import annotations

import re

# Stands where a ``\text{...}`` was: prose inside a formula is never part of a number.
SEGNAPOSTO_TESTO = "¤"
# Fractions and exponents nest a few levels at most in a note; the cap also bounds the work on a
# line made of nothing but ``\frac{``.
PASSAGGI_ANNIDAMENTO = 6

_TESTO = re.compile(r"\\(?:text|textbf|textit|mathrm|mathbf|mathit|mbox|operatorname)\{[^{}]{0,200}\}")
_AMBIENTI = re.compile(r"\\(?:begin|end)\{[^{}]{0,40}\}(?:\{[^{}]{0,40}\})?")
_SOTTOSCRITTI = re.compile(r"_\{[^{}]{0,60}\}|_[A-Za-z0-9]")
_SPAZI = re.compile(r"\\[,;:! ]|\\q?quad(?![A-Za-z])|\\\\|[&~]")
_DECORAZIONI = re.compile(r"\\(?:left|right|bigl|bigr|Bigl|Bigr|big|Big)(?![A-Za-z])")
_ESPONENTE = re.compile(r"\^\{([^{}]{0,100})\}")
_FRAZIONE = re.compile(r"\\[dt]?frac\{([^{}]{0,200})\}\{([^{}]{0,200})\}")
_SIMBOLI = re.compile(r"\\(times|cdot|div|approx|simeq)(?![A-Za-z])")
_COMANDO = re.compile(r"\\([A-Za-z]+)")
_TRADUZIONE_SIMBOLI = {"times": "×", "cdot": "×", "div": "/", "approx": "≈", "simeq": "≈"}


def latex_a_testo(formula: str) -> str:
    """Return ``formula`` as plain arithmetic text.

    ``\\frac{a}{b}`` becomes ``((a)/(b))``, ``x^{n}`` becomes ``x^(n)``, ``\\times`` and ``\\cdot``
    become ``×``, ``\\approx`` becomes ``≈``, ``{,}`` becomes a comma, and subscripts, spacing
    commands, alignment marks and sizing commands disappear. ``\\text{...}`` becomes a placeholder
    and any other command becomes its bare name, which reads as a word and so as a symbol.

    Args:
        formula: The inside of a ``$...$`` or ``$$...$$`` span, or one line of a display block.

    Returns:
        The translated text; unbalanced braces stay unbalanced parentheses and are left to the reader.
    """
    testo = _TESTO.sub(f" {SEGNAPOSTO_TESTO} ", formula)
    testo = _AMBIENTI.sub(" ", testo)
    testo = testo.replace("{,}", ",").replace("{.}", ".").replace("\\%", "%")
    testo = _SOTTOSCRITTI.sub("", testo)
    testo = _SPAZI.sub(" ", testo)
    testo = _DECORAZIONI.sub("", testo)
    testo = _annida(_ESPONENTE, r"^(\1)", testo)
    testo = _annida(_FRAZIONE, r"((\1)/(\2))", testo)
    testo = _SIMBOLI.sub(lambda trovato: _TRADUZIONE_SIMBOLI[trovato[1]], testo)
    testo = _COMANDO.sub(r"\1", testo)
    return testo.replace("{", "(").replace("}", ")")


def _annida(modello: re.Pattern[str], sostituzione: str, testo: str) -> str:
    """Apply ``modello`` again and again, innermost group first, until nothing changes or the cap is hit."""
    for _ in range(PASSAGGI_ANNIDAMENTO):
        nuovo = modello.sub(sostituzione, testo)
        if nuovo == testo:
            break
        testo = nuovo
    return testo
