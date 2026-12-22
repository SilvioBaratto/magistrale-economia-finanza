"""Calculations behind the Gestione della Banca simulated exam 02.

Every figure the trace states as data, and every figure the solutions quote, is printed here. The
solutions copy the output; they do not recompute anything. Three questions have numbers: A.1 (how a
funding choice moves the mix and the cost of the funds), A.2 (capital ratios of a bank under three
proposals) and T.5 (a partial total of the income statement). The other questions are about content
only.

Run with the plugin launcher: ``studio-python appello_02.py``. The script writes no file.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple

# A.1: Banca Delta, amounts in millions of euro.
RACCOLTA_DETTAGLIO = 1400.0
RACCOLTA_INGROSSO = 600.0
NUOVA_RACCOLTA = 200.0
CEDOLA_OBBLIGAZIONE = 0.042
TASSO_DEPOSITI_OGGI = 0.028
TASSO_DEPOSITI_CAMPAGNA = 0.033

# A.2: Banca Gamma, amounts in millions of euro.
RWA_GAMMA = 2000.0
CET1_GAMMA = 100.0
AT1_GAMMA = 10.0
TIER2_GAMMA = 70.0
EMISSIONE_SUBORDINATI = 40.0
AUMENTO_CAPITALE = 40.0
RIDUZIONE_PRESTITI = 200.0
PRESTITI_DI_RIFERIMENTO = 100.0
RWA_PER_PRESTITI_DI_RIFERIMENTO = 150.0
MINIMO_CET1 = 0.045
MINIMO_TIER1 = 0.06
MINIMO_TCR = 0.08
# The reduced-loan scenario must clear the Tier 1 minimum by a visible margin, so that rounding
# the ratios to two decimals cannot change the verdict.
MARGINE_RELATIVO_MINIMO = 0.05

# T.5: Banca Sigma, amounts in millions of euro; costs carry a negative sign as in the schema.
INTERESSI_ATTIVI = 640.0
INTERESSI_PASSIVI = -260.0
COMMISSIONI_ATTIVE = 210.0
COMMISSIONI_PASSIVE = -30.0
DIVIDENDI = 10.0
NEGOZIAZIONE = 15.0
UTILI_DA_CESSIONE = 8.0
RETTIFICHE_DI_VALORE = -85.0
SPESE_AMMINISTRATIVE = -300.0
RISULTATO_ATTESO = 508.0

PERCENT = 100.0
TOLLERANZA = 1e-9


class ControlloFallito(Exception):
    """Raised when a statement the solutions rely on does not hold for the chosen data."""


def verifica(condizione: bool, messaggio: str) -> None:
    """Raise ``ControlloFallito`` with ``messaggio`` unless ``condizione`` holds."""
    if not condizione:
        raise ControlloFallito(messaggio)


@dataclass(frozen=True)
class Raccolta:
    """Funding mix of a bank at one moment, in millions of euro.

    Attributes:
        nome: Label of the scenario.
        dettaglio: Funds raised from households and small firms.
        ingrosso: Funds raised from institutional investors.
    """

    nome: str
    dettaglio: float
    ingrosso: float

    @property
    def totale(self) -> float:
        """Total funding."""
        return self.dettaglio + self.ingrosso

    @property
    def quota_ingrosso(self) -> float:
        """Share of the total funding raised on the wholesale market."""
        return self.ingrosso / self.totale


def scenari_raccolta() -> List[Raccolta]:
    """Return today's funding and the two ways of raising the new funds."""
    return [
        Raccolta("oggi", RACCOLTA_DETTAGLIO, RACCOLTA_INGROSSO),
        Raccolta("con l'obbligazione", RACCOLTA_DETTAGLIO, RACCOLTA_INGROSSO + NUOVA_RACCOLTA),
        Raccolta("con i depositi", RACCOLTA_DETTAGLIO + NUOVA_RACCOLTA, RACCOLTA_INGROSSO),
    ]


def costo_annuo(importo: float, tasso: float) -> float:
    """Return the yearly interest on ``importo`` at ``tasso`` once all the funds are raised."""
    return importo * tasso


def stampa_a1(scenari: List[Raccolta]) -> None:
    """Print the A.1 funding mixes, the yearly cost of the two proposals and the growth needed."""
    print(f"A.1  Banca Delta (milioni di euro, nuova raccolta {NUOVA_RACCOLTA:.0f})")
    for scenario in scenari:
        print(
            f"  {scenario.nome}: dettaglio {scenario.dettaglio:.0f}, "
            f"ingrosso {scenario.ingrosso:.0f}, totale {scenario.totale:.0f}, "
            f"quota ingrosso {scenario.quota_ingrosso * PERCENT:.2f}%"
        )
    costo_obbligazione = costo_annuo(NUOVA_RACCOLTA, CEDOLA_OBBLIGAZIONE)
    costo_depositi = costo_annuo(NUOVA_RACCOLTA, TASSO_DEPOSITI_CAMPAGNA)
    print(f"  costo annuo a regime, obbligazione al {CEDOLA_OBBLIGAZIONE * PERCENT:.1f}%: "
          f"{costo_obbligazione:.2f}")
    print(f"  costo annuo a regime, depositi al {TASSO_DEPOSITI_CAMPAGNA * PERCENT:.1f}% "
          f"(oggi {TASSO_DEPOSITI_OGGI * PERCENT:.1f}%): {costo_depositi:.2f}")
    print(f"  differenza di costo annuo: {costo_obbligazione - costo_depositi:.2f}")
    print(f"  aumento della raccolta al dettaglio necessario: "
          f"{NUOVA_RACCOLTA / RACCOLTA_DETTAGLIO * PERCENT:.2f}%")
    print(f"  aumento della raccolta all'ingrosso necessario: "
          f"{NUOVA_RACCOLTA / RACCOLTA_INGROSSO * PERCENT:.2f}%")


@dataclass(frozen=True)
class Patrimonio:
    """Capital and risk weighted assets of a bank at one moment, in millions of euro.

    Attributes:
        nome: Label of the scenario.
        cet1: Common Equity Tier 1.
        at1: Additional Tier 1.
        tier2: Supplementary capital.
        rwa: Risk weighted assets.
    """

    nome: str
    cet1: float
    at1: float
    tier2: float
    rwa: float

    @property
    def tier1(self) -> float:
        """Patrimonio di base: CET1 plus AT1."""
        return self.cet1 + self.at1

    @property
    def fondi_propri(self) -> float:
        """Patrimonio di vigilanza: Tier 1 plus Tier 2."""
        return self.tier1 + self.tier2

    @property
    def cet1_ratio(self) -> float:
        """CET1 over RWA."""
        return self.cet1 / self.rwa

    @property
    def tier1_ratio(self) -> float:
        """Tier 1 over RWA."""
        return self.tier1 / self.rwa

    @property
    def tcr(self) -> float:
        """Total capital ratio: patrimonio di vigilanza over RWA."""
        return self.fondi_propri / self.rwa

    @property
    def rispetta_tutti_i_minimi(self) -> bool:
        """Whether CET1, Tier 1 and total capital ratios are all at or above their minimum."""
        return (
            self.cet1_ratio >= MINIMO_CET1
            and self.tier1_ratio >= MINIMO_TIER1
            and self.tcr >= MINIMO_TCR
        )


def riduzione_rwa(prestiti_ceduti: float) -> float:
    """Return the RWA removed by cutting ``prestiti_ceduti`` of the risky loans."""
    return prestiti_ceduti * RWA_PER_PRESTITI_DI_RIFERIMENTO / PRESTITI_DI_RIFERIMENTO


def scenari_patrimonio() -> List[Patrimonio]:
    """Return today's bank and the three proposals, each applied alone to today's data."""
    return [
        Patrimonio("oggi", CET1_GAMMA, AT1_GAMMA, TIER2_GAMMA, RWA_GAMMA),
        Patrimonio("emissione di subordinati", CET1_GAMMA, AT1_GAMMA,
                   TIER2_GAMMA + EMISSIONE_SUBORDINATI, RWA_GAMMA),
        Patrimonio("aumento di capitale", CET1_GAMMA + AUMENTO_CAPITALE, AT1_GAMMA, TIER2_GAMMA,
                   RWA_GAMMA),
        Patrimonio("riduzione dei prestiti", CET1_GAMMA, AT1_GAMMA, TIER2_GAMMA,
                   RWA_GAMMA - riduzione_rwa(RIDUZIONE_PRESTITI)),
    ]


def riga_patrimonio(scenario: Patrimonio) -> str:
    """Return one printable line with every A.2 figure of a scenario."""
    return (
        f"  {scenario.nome}: RWA {scenario.rwa:.0f}, CET1 {scenario.cet1:.0f}, "
        f"Tier 1 {scenario.tier1:.0f}, patrimonio di vigilanza {scenario.fondi_propri:.0f} -> "
        f"CET1 ratio {scenario.cet1_ratio * PERCENT:.2f}%, "
        f"Tier 1 ratio {scenario.tier1_ratio * PERCENT:.2f}%, TCR {scenario.tcr * PERCENT:.2f}%, "
        f"tutti i minimi rispettati: {scenario.rispetta_tutti_i_minimi}"
    )


def stampa_a2(scenari: List[Patrimonio]) -> None:
    """Print the A.2 ratios of each scenario, the Tier 1 shortfall and the RWA cut closing it."""
    print(f"A.2  Banca Gamma (milioni di euro; minimi CET1 {MINIMO_CET1 * PERCENT:.1f}%, "
          f"Tier 1 {MINIMO_TIER1 * PERCENT:.0f}%, TCR {MINIMO_TCR * PERCENT:.0f}%)")
    for scenario in scenari:
        print(riga_patrimonio(scenario))
    oggi = scenari[0]
    tier1_richiesto = MINIMO_TIER1 * oggi.rwa
    print(f"  Tier 1 richiesto dal {MINIMO_TIER1 * PERCENT:.0f}% di {oggi.rwa:.0f} di RWA: "
          f"{tier1_richiesto:.0f}; mancano {tier1_richiesto - oggi.tier1:.0f}")
    rwa_massimi = oggi.tier1 / MINIMO_TIER1
    print(f"  RWA massimi compatibili con il Tier 1 di {oggi.tier1:.0f}: {rwa_massimi:.2f}; "
          f"riduzione minima {oggi.rwa - rwa_massimi:.2f}")
    print(f"  riduzione di RWA dovuta a {RIDUZIONE_PRESTITI:.0f} di prestiti in meno: "
          f"{riduzione_rwa(RIDUZIONE_PRESTITI):.0f}")


@dataclass(frozen=True)
class ContoEconomico:
    """The items of an income statement that feed the partial totals, in millions of euro.

    Revenues are positive and costs negative, as the schema of the Bank of Italy writes them in
    parentheses, so every partial total is an algebraic sum.

    Attributes:
        interessi_attivi: Item 10.
        interessi_passivi: Item 20.
        commissioni_attive: Item 40.
        commissioni_passive: Item 50.
        dividendi: Item 70.
        negoziazione: Item 80.
        utili_da_cessione: Item 100.
        rettifiche: Item 130, value adjustments for credit risk.
    """

    interessi_attivi: float
    interessi_passivi: float
    commissioni_attive: float
    commissioni_passive: float
    dividendi: float
    negoziazione: float
    utili_da_cessione: float
    rettifiche: float

    @property
    def margine_interesse(self) -> float:
        """Item 30: interest income minus interest expense."""
        return self.interessi_attivi + self.interessi_passivi

    @property
    def commissioni_nette(self) -> float:
        """Item 60: fee income minus fee expense."""
        return self.commissioni_attive + self.commissioni_passive

    @property
    def altri_ricavi(self) -> float:
        """Items 70 to 110 that are not zero in this bank."""
        return self.dividendi + self.negoziazione + self.utili_da_cessione

    @property
    def margine_intermediazione(self) -> float:
        """Item 120: net interest, net fees and items 70 to 110."""
        return self.margine_interesse + self.commissioni_nette + self.altri_ricavi

    @property
    def risultato_gestione_finanziaria(self) -> float:
        """Item 150: item 120 plus the value adjustments of item 130 (item 140 is zero)."""
        return self.margine_intermediazione + self.rettifiche


def banca_sigma() -> ContoEconomico:
    """Return the income statement of Banca Sigma used by T.5."""
    return ContoEconomico(
        INTERESSI_ATTIVI, INTERESSI_PASSIVI, COMMISSIONI_ATTIVE, COMMISSIONI_PASSIVE,
        DIVIDENDI, NEGOZIAZIONE, UTILI_DA_CESSIONE, RETTIFICHE_DI_VALORE,
    )


def alternative_t5(conto: ContoEconomico) -> List[Tuple[str, float]]:
    """Return the four values T.5 offers in ascending order, each with the error behind it."""
    senza_altri_ricavi = conto.margine_interesse + conto.commissioni_nette + conto.rettifiche
    con_commissioni_lorde = (
        conto.margine_interesse + conto.commissioni_attive + conto.altri_ricavi + conto.rettifiche
    )
    alternative = [
        ("senza le voci 70-110", senza_altri_ricavi),
        ("risultato corretto (voce 150)", conto.risultato_gestione_finanziaria),
        ("con le commissioni attive invece delle nette", con_commissioni_lorde),
        ("fermandosi al margine di intermediazione (voce 120)", conto.margine_intermediazione),
    ]
    return sorted(alternative, key=lambda coppia: coppia[1])


def stampa_t5(conto: ContoEconomico) -> None:
    """Print the T.5 partial totals and the four values the alternatives offer."""
    print("T.5  Banca Sigma (milioni di euro)")
    print(f"  voce 30 margine di interesse: {conto.margine_interesse:.0f}")
    print(f"  voce 60 commissioni nette: {conto.commissioni_nette:.0f}")
    print(f"  voci 70-110 non nulle: {conto.altri_ricavi:.0f}")
    print(f"  voce 120 margine di intermediazione: {conto.margine_intermediazione:.0f}")
    print(f"  voce 150 risultato netto della gestione finanziaria: "
          f"{conto.risultato_gestione_finanziaria:.0f}")
    print(f"  spese amministrative (voce 160, dopo la voce 150): {SPESE_AMMINISTRATIVE:.0f}")
    for descrizione, valore in alternative_t5(conto):
        print(f"  alternativa {valore:.0f}: {descrizione}")


def controlli_a1(scenari: List[Raccolta]) -> None:
    """Check the statements the A.1 solution makes about the three funding mixes."""
    oggi, obbligazione, depositi = scenari
    verifica(depositi.quota_ingrosso < oggi.quota_ingrosso < obbligazione.quota_ingrosso,
             "the wholesale share must rise with the bond and fall with the deposits")
    verifica(obbligazione.totale == depositi.totale, "both proposals must raise the same total")
    verifica(CEDOLA_OBBLIGAZIONE > TASSO_DEPOSITI_CAMPAGNA > TASSO_DEPOSITI_OGGI,
             "the deposit campaign must stay cheaper than the bond and dearer than today")


def controlli_a2(scenari: List[Patrimonio]) -> None:
    """Check the statements the A.2 solution makes about the ratios under each proposal."""
    oggi, subordinati, aumento, riduzione = scenari
    verifica(oggi.tcr >= MINIMO_TCR and oggi.cet1_ratio >= MINIMO_CET1,
             "today the TCR and the CET1 ratio must be fine")
    verifica(oggi.tier1_ratio < MINIMO_TIER1, "today the Tier 1 ratio must miss its minimum")
    verifica(subordinati.tier1_ratio == oggi.tier1_ratio and subordinati.tcr > oggi.tcr,
             "the subordinated issue must raise the TCR and leave the Tier 1 ratio unchanged")
    verifica(not subordinati.rispetta_tutti_i_minimi, "the subordinated issue must not fix it")
    verifica(aumento.rispetta_tutti_i_minimi and riduzione.rispetta_tutti_i_minimi,
             "the capital increase and the loan reduction must both fix it")
    verifica(abs(subordinati.tcr - aumento.tcr) < TOLLERANZA,
             "the two issues must give the same TCR with a different Tier 1")
    verifica(riduzione.tier1_ratio >= MINIMO_TIER1 * (1 + MARGINE_RELATIVO_MINIMO),
             "the loan reduction must clear the Tier 1 minimum with a visible margin")


def controlli_t5(conto: ContoEconomico) -> None:
    """Check that the T.5 alternatives are distinct and that exactly one is the right total."""
    valori = [coppia[1] for coppia in alternative_t5(conto)]
    verifica(len(set(valori)) == len(valori), "the four alternatives must differ")
    verifica(valori.count(conto.risultato_gestione_finanziaria) == 1,
             "exactly one alternative must be the answer")
    verifica(conto.risultato_gestione_finanziaria == RISULTATO_ATTESO, "the T.5 result changed")


def main() -> None:
    """Print every figure of the appello and check the statements the solutions rely on."""
    raccolte = scenari_raccolta()
    patrimoni = scenari_patrimonio()
    conto = banca_sigma()
    stampa_a1(raccolte)
    stampa_a2(patrimoni)
    stampa_t5(conto)
    controlli_a1(raccolte)
    controlli_a2(patrimoni)
    controlli_t5(conto)
    print("controlli superati")


if __name__ == "__main__":
    main()
