"""Calculations behind the Gestione della Banca simulated exam 01.

Every figure the trace states as data, and every figure the solutions quote, is printed here. The
solutions copy the output; they do not recompute anything. Three questions have numbers: A.1 (how
much capital to hold), A.2 (expected credit loss over 12 months and over the remaining life) and T.4
(large exposures against the Tier 1 thresholds). The other questions are about content only.

Run with the plugin launcher: ``studio-python appello_01.py``. The script writes no file.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

# A.1: Banca Alfa, amounts in millions of euro.
ATTIVO_OGGI = 1500.0
PN_OGGI = 75.0
RWA_OGGI = 900.0
ROA = 0.008
NUOVI_PRESTITI = 300.0  # added to the assets and, one for one, to the RWA
REQUISITO_PATRIMONIALE = 0.08
AUMENTO_RISK_MANAGER = 75.0
AUMENTO_INTERMEDIO = 45.0
LEVA_OGGI_ATTESA = 20.0
ROE_OGGI_ATTESO = 0.16

# A.2: one loan of the held-to-collect portfolio, amounts in euro.
EAD = 1_000_000.0
LGD = 0.40
PD_ANNUA = 0.05
EIR = 0.05
ANNI_STADIO_1 = 1
ANNI_RESIDUI = 3
GIORNI_SCADUTO = 45
SOGLIA_GIORNI_STADIO_2 = 30

# T.4: large exposures, amounts in millions of euro.
TIER_1 = 400.0
TIER_2 = 80.0
ESPOSIZIONE = 46.0
SOGLIA_GRANDE_ESPOSIZIONE = 0.10
LIMITE_GRANDE_ESPOSIZIONE = 0.25

PERCENT = 100.0
TOLLERANZA = 1e-9


@dataclass(frozen=True)
class Banca:
    """Balance-sheet figures of a bank at one moment, in millions of euro.

    Attributes:
        nome: Label of the scenario.
        attivo: Total assets.
        pn: Net equity, assumed equal to the supervisory capital.
        rwa: Risk weighted assets.
    """

    nome: str
    attivo: float
    pn: float
    rwa: float

    @property
    def leva(self) -> float:
        """Bank leverage: assets over net equity."""
        return self.attivo / self.pn

    @property
    def roe(self) -> float:
        """Return on equity with ROA constant: ROA times leverage."""
        return ROA * self.leva

    @property
    def capitale_minimo(self) -> float:
        """Capital required by the 8% requirement on the RWA."""
        return REQUISITO_PATRIMONIALE * self.rwa

    @property
    def tcr(self) -> float:
        """Total capital ratio: capital over RWA."""
        return self.pn / self.rwa

    @property
    def margine(self) -> float:
        """Capital above the requirement (negative when the requirement is missed)."""
        return self.pn - self.capitale_minimo

    @property
    def perdita_che_azzera(self) -> float:
        """Loss, as a share of assets, that wipes out the net equity."""
        return self.pn / self.attivo


def scenari_alfa() -> List[Banca]:
    """Return today's bank and the three ways of financing the new loans."""
    attivo_piano = ATTIVO_OGGI + NUOVI_PRESTITI
    rwa_piano = RWA_OGGI + NUOVI_PRESTITI
    return [
        Banca("oggi", ATTIVO_OGGI, PN_OGGI, RWA_OGGI),
        Banca("piano con debito", attivo_piano, PN_OGGI, rwa_piano),
        Banca(f"piano con aumento di {AUMENTO_RISK_MANAGER:.0f}", attivo_piano,
              PN_OGGI + AUMENTO_RISK_MANAGER, rwa_piano),
        Banca(f"piano con aumento di {AUMENTO_INTERMEDIO:.0f}", attivo_piano,
              PN_OGGI + AUMENTO_INTERMEDIO, rwa_piano),
    ]


def riga_scenario(s: Banca) -> str:
    """Return one printable line with every A.1 figure of a scenario."""
    return (
        f"  {s.nome}: attivo {s.attivo:.0f}, PN {s.pn:.0f}, RWA {s.rwa:.0f} -> "
        f"leva {s.leva:.2f}, ROE {s.roe * PERCENT:.2f}%, minimo 8% {s.capitale_minimo:.0f}, "
        f"TCR {s.tcr * PERCENT:.2f}%, margine {s.margine:+.0f}, "
        f"perdita che azzera il PN {s.perdita_che_azzera * PERCENT:.2f}% dell'attivo"
    )


def stampa_a1(scenari: List[Banca]) -> None:
    """Print the A.1 table, the shortfall of the debt-financed plan and its ROE advantage."""
    print(f"A.1  Banca Alfa (milioni di euro, ROA {ROA * PERCENT:.1f}%)")
    for scenario in scenari:
        print(riga_scenario(scenario))
    con_debito, con_aumento = scenari[1], scenari[2]
    mancano = con_debito.capitale_minimo - con_debito.pn
    print(f"  con il debito mancano {mancano:.0f} milioni per raggiungere l'8%")
    print(f"  ROE con il debito / ROE con l'aumento di {AUMENTO_RISK_MANAGER:.0f} = "
          f"{con_debito.roe / con_aumento.roe:.2f}")


def perdita_attesa(anni: int) -> float:
    """Return the expected credit loss over ``anni`` yearly periods for the A.2 loan.

    Args:
        anni: Number of periods the sum runs over: 1 for the 12 months of stage 1, the whole
            remaining life for stages 2 and 3.

    Returns:
        The sum over t of PD * LGD * EAD / (1 + EIR)^t, in euro, with the same PD in every period.
    """
    return sum(termine_perdita_attesa(t) for t in range(1, anni + 1))


def termine_perdita_attesa(periodo: int) -> float:
    """Return the discounted expected loss of one yearly period of the A.2 loan, in euro."""
    return PD_ANNUA * LGD * EAD / (1 + EIR) ** periodo


def stampa_a2() -> None:
    """Print the A.2 expected losses, their difference and the 30-day stage test."""
    ecl_stadio_1 = perdita_attesa(ANNI_STADIO_1)
    ecl_vita = perdita_attesa(ANNI_RESIDUI)
    print(f"A.2  perdita attesa (EAD {EAD:.0f}, LGD {LGD * PERCENT:.0f}%, "
          f"PD {PD_ANNUA * PERCENT:.0f}% l'anno, EIR {EIR * PERCENT:.0f}%)")
    termini = [termine_perdita_attesa(t) for t in range(1, ANNI_RESIDUI + 1)]
    print("  termini annui attualizzati: " + ", ".join(f"{termine:.2f}" for termine in termini))
    print(f"  12 mesi (stadio 1): {ecl_stadio_1:.2f}")
    print(f"  vita residua, {ANNI_RESIDUI} anni (stadio 2): {ecl_vita:.2f}")
    print(f"  accantonamento in piu': {ecl_vita - ecl_stadio_1:.2f}")
    print(f"  rapporto fra le due stime: {ecl_vita / ecl_stadio_1:.2f}")
    oltre_soglia = GIORNI_SCADUTO > SOGLIA_GIORNI_STADIO_2
    print(f"  scaduto da {GIORNI_SCADUTO} giorni, soglia {SOGLIA_GIORNI_STADIO_2}: "
          f"presunzione di stadio 2 = {oltre_soglia}")


def stampa_t4() -> None:
    """Print the T.4 thresholds on Tier 1 and the trap of using the supervisory capital."""
    patrimonio_vigilanza = TIER_1 + TIER_2
    soglia = SOGLIA_GRANDE_ESPOSIZIONE * TIER_1
    limite = LIMITE_GRANDE_ESPOSIZIONE * TIER_1
    soglia_su_vigilanza = SOGLIA_GRANDE_ESPOSIZIONE * patrimonio_vigilanza
    print("T.4  grande esposizione (milioni di euro)")
    print(f"  patrimonio di vigilanza = Tier 1 + Tier 2 = {patrimonio_vigilanza:.0f}")
    print(f"  esposizione {ESPOSIZIONE:.0f}: {ESPOSIZIONE / TIER_1 * PERCENT:.2f}% del Tier 1, "
          f"{ESPOSIZIONE / patrimonio_vigilanza * PERCENT:.2f}% del patrimonio di vigilanza")
    print(f"  10% del Tier 1 = {soglia:.0f}; 25% del Tier 1 = {limite:.0f}; "
          f"10% del patrimonio di vigilanza = {soglia_su_vigilanza:.0f}")
    print(f"  grande esposizione: {ESPOSIZIONE >= soglia}; entro il limite: "
          f"{ESPOSIZIONE <= limite}")
    print(f"  sotto il 10% del patrimonio di vigilanza: {ESPOSIZIONE < soglia_su_vigilanza}")


def controlli(scenari: List[Banca]) -> None:
    """Fail loudly if a statement the solutions rely on does not hold."""
    oggi, debito, aumento, intermedio = scenari
    assert abs(oggi.leva - LEVA_OGGI_ATTESA) < TOLLERANZA
    assert abs(oggi.roe - ROE_OGGI_ATTESO) < TOLLERANZA
    assert debito.tcr < REQUISITO_PATRIMONIALE, "the debt-financed plan must miss the requirement"
    assert aumento.margine > intermedio.margine > 0
    assert aumento.roe < intermedio.roe < debito.roe
    assert perdita_attesa(ANNI_RESIDUI) > perdita_attesa(ANNI_STADIO_1)
    assert TIER_1 * SOGLIA_GRANDE_ESPOSIZIONE <= ESPOSIZIONE <= TIER_1 * LIMITE_GRANDE_ESPOSIZIONE
    assert ESPOSIZIONE < (TIER_1 + TIER_2) * SOGLIA_GRANDE_ESPOSIZIONE


def main() -> None:
    """Print every figure of the appello and check the statements the solutions rely on."""
    scenari = scenari_alfa()
    stampa_a1(scenari)
    stampa_a2()
    stampa_t4()
    controlli(scenari)
    print("controlli superati")


if __name__ == "__main__":
    main()
