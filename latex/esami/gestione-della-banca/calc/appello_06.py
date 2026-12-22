"""Calculations behind the Gestione della Banca simulated exam 06.

Every figure the trace states as data, and every figure the solutions quote, is printed here. The
solutions copy the output; they do not recompute anything. Two questions have numbers: A.1 (share of
wallet of a private banking client) and T.4 (liquidity indicators against their minimum). The other
questions are about content only.

Run with the plugin launcher: ``studio-python appello_06.py``. The script writes no file.
"""

from __future__ import annotations

from dataclasses import dataclass

# A.1: amounts in millions of euro.
VALORE_AZIENDA = 4.2
VALORE_IMMOBILI = 0.6
PATRIMONIO_FINANZIARIO = 1.2
GESTITO_DA_BANCA_GAMMA = 0.6
PATRIMONIO_TOTALE_DICHIARATO = 6.0
SOGLIA_PRIVATE_BANKING = 1.0
QUOTA_AZIENDA_ATTESA = 0.70
SHARE_OF_WALLET_ATTESO = 0.10

# T.4: percent.
LCR_SIGMA = 135.0
NSFR_SIGMA = 94.0
MINIMO_LCR = 100.0
MINIMO_NSFR = 100.0

PERCENT = 100.0
TOLLERANZA = 1e-9


def patrimonio_totale() -> float:
    """Return the client's total wealth: company shares, properties and financial assets."""
    return VALORE_AZIENDA + VALORE_IMMOBILI + PATRIMONIO_FINANZIARIO


def share_of_wallet(gestito: float, base: float) -> float:
    """Return the share of ``base`` that the bank manages, as a fraction.

    Args:
        gestito: Amount the bank manages for the client.
        base: Denominator of the ratio. The note defines the share of wallet on the client's total
            wealth; the financial wealth alone is the common wrong base.

    Returns:
        ``gestito / base``.
    """
    return gestito / base


@dataclass(frozen=True)
class FigureA1:
    """The A.1 figures of the private banking client, in millions of euro unless stated.

    Attributes:
        totale: Total wealth: company shares, properties and financial assets.
        quota_azienda: Fraction of ``totale`` held in the company.
        share_of_wallet: Fraction of ``totale`` that the bank manages (the right base).
        share_su_finanziario: Fraction of the financial wealth alone that the bank manages
            (the typical wrong base).
    """

    totale: float
    quota_azienda: float
    share_of_wallet: float
    share_su_finanziario: float


def calcola_figure_a1() -> FigureA1:
    """Return the A.1 figures: total wealth, company weight and share of wallet on both bases."""
    totale = patrimonio_totale()
    return FigureA1(
        totale=totale,
        quota_azienda=VALORE_AZIENDA / totale,
        share_of_wallet=share_of_wallet(GESTITO_DA_BANCA_GAMMA, totale),
        share_su_finanziario=share_of_wallet(GESTITO_DA_BANCA_GAMMA, PATRIMONIO_FINANZIARIO),
    )


def stampa_a1(figure: FigureA1) -> None:
    """Print the A.1 ``figure`` with the data they come from."""
    print("A.1  Signor Ferrante (milioni di euro)")
    print(f"  azienda {VALORE_AZIENDA:.1f} + immobili {VALORE_IMMOBILI:.1f} + "
          f"finanziario {PATRIMONIO_FINANZIARIO:.1f} = patrimonio totale {figure.totale:.1f}")
    print(f"  quota dell'azienda sul patrimonio totale: {figure.quota_azienda * PERCENT:.0f}%")
    print(f"  gestito da Banca Gamma: {GESTITO_DA_BANCA_GAMMA:.1f}")
    print(f"  share of wallet (sul patrimonio totale): {figure.share_of_wallet * PERCENT:.0f}%")
    print(f"  errore tipico, sul solo patrimonio finanziario: "
          f"{figure.share_su_finanziario * PERCENT:.0f}%")
    print(f"  patrimonio finanziario {PATRIMONIO_FINANZIARIO:.1f} contro soglia di "
          f"{SOGLIA_PRIVATE_BANKING:.1f}: {PATRIMONIO_FINANZIARIO >= SOGLIA_PRIVATE_BANKING}")


def stampa_t4() -> None:
    """Print each T.4 indicator against its minimum, with the margin or the shortfall."""
    print("T.4  indicatori di liquidita' di Banca Sigma")
    print(f"  LCR {LCR_SIGMA:.0f}% contro minimo {MINIMO_LCR:.0f}%: "
          f"rispettato = {LCR_SIGMA >= MINIMO_LCR}, scarto {LCR_SIGMA - MINIMO_LCR:+.0f} punti")
    print(f"  NSFR {NSFR_SIGMA:.0f}% contro minimo {MINIMO_NSFR:.0f}%: "
          f"rispettato = {NSFR_SIGMA >= MINIMO_NSFR}, scarto {NSFR_SIGMA - MINIMO_NSFR:+.0f} punti")


def controlli(figure_a1: FigureA1) -> None:
    """Fail loudly if a statement the trace or the solutions rely on does not hold."""
    if abs(figure_a1.totale - PATRIMONIO_TOTALE_DICHIARATO) > TOLLERANZA:
        raise ValueError("the declared total wealth does not match its three components")
    if abs(figure_a1.quota_azienda - QUOTA_AZIENDA_ATTESA) > TOLLERANZA:
        raise ValueError(f"the company must be {QUOTA_AZIENDA_ATTESA * PERCENT:.0f}% "
                         f"of the total wealth")
    if abs(figure_a1.share_of_wallet - SHARE_OF_WALLET_ATTESO) > TOLLERANZA:
        raise ValueError(f"the share of wallet must be {SHARE_OF_WALLET_ATTESO * PERCENT:.0f}% "
                         f"of the total wealth")
    if PATRIMONIO_FINANZIARIO < SOGLIA_PRIVATE_BANKING:
        raise ValueError("the financial wealth must reach the private banking threshold")
    if LCR_SIGMA < MINIMO_LCR:
        raise ValueError("the LCR of the case must respect its minimum")
    if NSFR_SIGMA >= MINIMO_NSFR:
        raise ValueError("the NSFR of the case must fall short of its minimum")


def main() -> None:
    """Print every figure of the appello and check the statements the solutions rely on."""
    figure_a1 = calcola_figure_a1()
    stampa_a1(figure_a1)
    stampa_t4()
    controlli(figure_a1)
    print("controlli superati")


if __name__ == "__main__":
    main()
