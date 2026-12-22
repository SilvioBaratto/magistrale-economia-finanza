"""Calculations behind the Gestione della Banca simulated exam 03.

Two questions have numbers: T.4 (Gross NPE ratio and coverage ratio NPE) and T.5 (EVA). Every
figure the trace states as data, and every figure of the four options of each question, is printed
here: the key quotes the output and does not recompute anything. A.1, A.2, T.1, T.2 and T.3 are
about content only.

Run with the plugin launcher: ``studio-python appello_03.py``. The script writes no file.
"""

from __future__ import annotations

from typing import Dict, Tuple

# T.4: one bank, amounts in millions of euro.
IMPIEGHI_CLIENTELA = 4000.0
ESPOSIZIONI_LORDE_DETERIORATE = 300.0
RETTIFICHE_DETERIORATE = 120.0
LETTERA_T4 = "C"
GROSS_NPE_ATTESO = 0.075  # worked out by hand from the data, to catch a typo in them
COVERAGE_ATTESO = 0.40

# T.5: one loan portfolio, amounts in millions of euro.
CAPITALE_INVESTITO = 400.0
RENDIMENTO_CAPITALE = 0.075
COSTO_CAPITALE = 0.095
LETTERA_T5 = "B"
EVA_ATTESO = -8.0

NUMERO_OPZIONI = 4
PERCENT = 100.0
TOLLERANZA = 1e-9
CIFRE_CONFRONTO_OPZIONI = 6

OpzioniT4 = Dict[str, Tuple[float, float]]
OpzioniT5 = Dict[str, float]


def gross_npe_ratio(esposizioni_lorde: float, impieghi: float) -> float:
    """Return the gross non-performing exposures over the loans to customers."""
    return esposizioni_lorde / impieghi


def coverage_ratio(rettifiche: float, esposizioni_lorde: float) -> float:
    """Return the value adjustments on non-performing exposures over their gross amount."""
    return rettifiche / esposizioni_lorde


def esposizioni_nette(esposizioni_lorde: float, rettifiche: float) -> float:
    """Return the non-performing exposures net of the adjustments already made."""
    return esposizioni_lorde - rettifiche


def eva(capitale: float, rendimento: float, costo: float) -> float:
    """Return the Economic Value Added: (return on capital - cost of capital) * capital."""
    return (rendimento - costo) * capitale


def opzioni_t4() -> OpzioniT4:
    """Return the (Gross NPE ratio, coverage ratio NPE) pair stated by each option of T.4.

    The wrong options are the usual confusions: the net exposures in the numerator of the gross
    ratio, the net exposures in place of the adjustments in the coverage ratio, the adjustments
    over the loans in place of the gross exposures.
    """
    nette = esposizioni_nette(ESPOSIZIONI_LORDE_DETERIORATE, RETTIFICHE_DETERIORATE)
    gross = gross_npe_ratio(ESPOSIZIONI_LORDE_DETERIORATE, IMPIEGHI_CLIENTELA)
    coverage = coverage_ratio(RETTIFICHE_DETERIORATE, ESPOSIZIONI_LORDE_DETERIORATE)
    return {
        "A": (gross_npe_ratio(nette, IMPIEGHI_CLIENTELA), coverage),
        "B": (gross, coverage_ratio(nette, ESPOSIZIONI_LORDE_DETERIORATE)),
        "C": (gross, coverage),
        "D": (gross_npe_ratio(RETTIFICHE_DETERIORATE, IMPIEGHI_CLIENTELA), coverage),
    }


def opzioni_t5() -> OpzioniT5:
    """Return the EVA stated by each option of T.5, in millions of euro.

    The wrong options are the return alone, the difference taken the wrong way round and the
    cost of capital alone, each multiplied by the invested capital.
    """
    return {
        "A": RENDIMENTO_CAPITALE * CAPITALE_INVESTITO,
        "B": eva(CAPITALE_INVESTITO, RENDIMENTO_CAPITALE, COSTO_CAPITALE),
        "C": eva(CAPITALE_INVESTITO, COSTO_CAPITALE, RENDIMENTO_CAPITALE),
        "D": COSTO_CAPITALE * CAPITALE_INVESTITO,
    }


def stampa_t4(opzioni: OpzioniT4) -> None:
    """Print the T.4 data, the exposures net of the adjustments and the four options."""
    nette = esposizioni_nette(ESPOSIZIONI_LORDE_DETERIORATE, RETTIFICHE_DETERIORATE)
    print("T.4  qualita' del credito (milioni di euro)")
    print(f"  impieghi {IMPIEGHI_CLIENTELA:.0f}, esposizioni lorde deteriorate "
          f"{ESPOSIZIONI_LORDE_DETERIORATE:.0f}, rettifiche {RETTIFICHE_DETERIORATE:.0f}")
    print(f"  esposizioni deteriorate nette = {nette:.0f}")
    for lettera, (gross, coverage) in opzioni.items():
        print(f"  {lettera}: Gross NPE ratio {gross * PERCENT:.1f}%, "
              f"coverage ratio NPE {coverage * PERCENT:.1f}%")


def stampa_t5(opzioni: OpzioniT5) -> None:
    """Print the T.5 data, the spread between return and cost, and the four options."""
    print("T.5  EVA (milioni di euro)")
    print(f"  capitale investito {CAPITALE_INVESTITO:.0f}, "
          f"rendimento {RENDIMENTO_CAPITALE * PERCENT:.1f}%, "
          f"costo del capitale {COSTO_CAPITALE * PERCENT:.1f}%")
    spread = RENDIMENTO_CAPITALE - COSTO_CAPITALE
    print(f"  rendimento - costo = {spread * PERCENT:+.1f} punti percentuali")
    for lettera, valore in opzioni.items():
        print(f"  {lettera}: {valore:+.1f}")


def controlla_t4(opzioni: OpzioniT4) -> None:
    """Raise if T.4 has no single right option or two options state the same pair."""
    corrette = [
        lettera for lettera, (gross, coverage) in opzioni.items()
        if abs(gross - GROSS_NPE_ATTESO) < TOLLERANZA
        and abs(coverage - COVERAGE_ATTESO) < TOLLERANZA
    ]
    if corrette != [LETTERA_T4]:
        raise ValueError(f"T.4: the options that match the right pair are {corrette}")
    coppie = {
        (round(gross, CIFRE_CONFRONTO_OPZIONI), round(coverage, CIFRE_CONFRONTO_OPZIONI))
        for gross, coverage in opzioni.values()
    }
    if len(coppie) != NUMERO_OPZIONI:
        raise ValueError("T.4: two options state the same pair")


def controlla_t5(opzioni: OpzioniT5) -> None:
    """Raise if T.5 has no single right option, a repeated value or a non-negative spread."""
    corrette = [
        lettera for lettera, valore in opzioni.items() if abs(valore - EVA_ATTESO) < TOLLERANZA
    ]
    if corrette != [LETTERA_T5]:
        raise ValueError(f"T.5: the options that match the right EVA are {corrette}")
    valori = {round(valore, CIFRE_CONFRONTO_OPZIONI) for valore in opzioni.values()}
    if len(valori) != NUMERO_OPZIONI:
        raise ValueError("T.5: two options state the same value")
    if RENDIMENTO_CAPITALE >= COSTO_CAPITALE:
        raise ValueError("T.5: the return must be below the cost of capital for a negative EVA")


def main() -> None:
    """Print every figure of the appello and check that each option set has one right answer."""
    opzioni_quattro = opzioni_t4()
    opzioni_cinque = opzioni_t5()
    stampa_t4(opzioni_quattro)
    stampa_t5(opzioni_cinque)
    controlla_t4(opzioni_quattro)
    controlla_t5(opzioni_cinque)
    print("controlli superati")


if __name__ == "__main__":
    main()
