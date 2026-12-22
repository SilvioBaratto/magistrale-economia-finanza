"""Calculations behind the Gestione della Banca simulated exam 05.

Every figure the trace states as data, and every figure the solutions quote, is printed here. The
solutions copy the output; they do not recompute anything. Four questions carry numbers: A.2 (weight
of one deposit on the funding), T.2 (the Capgemini figures each option quotes), T.4 (capital ratios
of one bank) and T.5 (comprehensive income). A.1, T.1 and T.3 are about content only.

Each multiple-choice option is reduced to the figures it asserts and compared with the real ones:
exactly one option, the one of the key, must be true.

Run with the plugin launcher: ``studio-python appello_05.py``. The script writes no file.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

PERCENT = 100.0
TOLLERANZA = 1e-9
SI = 1.0
NO = 0.0
MILIONI = "milioni di euro"
ESITO_VERA = "vera"
ESITO_FALSA = "falsa"
MESSAGGIO_FINALE = "controlli superati"

TITOLO_A2 = "A.2  Banca Omega"
TITOLO_T2 = "T.2  dati Capgemini prima e dopo il COVID-19 (percentuale di clienti)"
TITOLO_T4 = "T.4  coefficienti patrimoniali"
TITOLO_T5 = "T.5  redditivita' complessiva"

# A.2: funding of Banca Omega before the deposit, and the deposit offered.
RACCOLTA_PRIMA = 850.0
DEPOSITO_OFFERTO = 150.0
QUOTA_DEPOSITO_ATTESA = 0.15

# T.2: Capgemini figures of the notes, as percentages of clients.
INTERNET_PRIMA = 49.0
INTERNET_DOPO = 57.0
APP_PRIMA = 47.0
APP_DOPO = 55.0
CHATBOT_PRIMA = 15.0
CHATBOT_DOPO = 21.0
BANCA_COLLEGATA_ALTRE_PIATTAFORME = 50.0
DISPOSTI_A_PASSARE_A_BIG_TECH = 30.0
LETTERA_T2 = "D"

# T.4: capital of one bank, in millions of euro, and the minimums of the notes (no buffers).
RWA = 4000.0
CET1 = 200.0
ADDITIONAL_TIER_1 = 20.0
TIER_2 = 140.0
MINIMO_TCR = 0.08
MINIMO_TIER_1 = 0.06
MINIMO_CET1 = 0.045
LETTERA_T4 = "B"

# T.5: income of one bank, in millions of euro, with the other components net of tax.
UTILE_ESERCIZIO = 90.0
VARIAZIONE_TITOLI_DI_STATO = -30.0
VARIAZIONE_TITOLI_DI_CAPITALE = 15.0
LETTERA_T5 = "C"

# Names of the figures an option can assert.
TCR = "TCR"
TIER_1_SU_RWA = "Tier 1 / RWA"
CET1_RATIO = "CET1 ratio"
MINIMI_RISPETTATI = "tutti i minimi rispettati"
REDDITIVITA = "redditivita' complessiva"
INTERNET_BANKING = "internet banking"
APP_MOBILE = "app mobile"
CHATBOT = "chatbot e voice"
DISPOSTI_A_PASSARE = "disposti a passare a Big Tech o fintech"
PRIMA = "prima"
DOPO = "dopo"


class ControlloFallito(Exception):
    """Raised when a statement the solutions rely on does not hold."""


@dataclass(frozen=True)
class Affermazione:
    """One answer option of a multiple-choice question, reduced to the figures it asserts.

    Attributes:
        lettera: Letter of the option in the trace.
        citati: Name of a figure -> value the option asserts (a percentage, millions of euro, or
            ``SI``/``NO`` for a yes/no conclusion).
    """

    lettera: str
    citati: Dict[str, float]

    def e_vera(self, reali: Dict[str, float]) -> bool:
        """Return whether every figure the option asserts equals the real one."""
        return all(
            abs(valore - reali[nome]) < TOLLERANZA for nome, valore in self.citati.items()
        )


@dataclass(frozen=True)
class Quesito:
    """A multiple-choice question with figures: the real values, the options and the key.

    Attributes:
        titolo: Heading printed above the figures of the question.
        reali: Name of a figure -> its real value.
        opzioni: The answer options, in the order of the trace.
        lettera_giusta: Letter of the only option that must be true.
    """

    titolo: str
    reali: Dict[str, float]
    opzioni: List[Affermazione]
    lettera_giusta: str

    def lettere_vere(self) -> List[str]:
        """Return the letters of the options whose asserted figures all match the real ones."""
        return [opzione.lettera for opzione in self.opzioni if opzione.e_vera(self.reali)]


@dataclass(frozen=True)
class RapportiPatrimoniali:
    """Capital aggregates, in millions of euro, and capital ratios, in percent of the RWA.

    Attributes:
        tier_1: CET1 plus Additional Tier 1.
        patrimonio_vigilanza: Tier 1 plus Tier 2.
        cet1_ratio: CET1 over RWA.
        tier_1_su_rwa: Tier 1 over RWA.
        tcr: Patrimonio di vigilanza over RWA.
    """

    tier_1: float
    patrimonio_vigilanza: float
    cet1_ratio: float
    tier_1_su_rwa: float
    tcr: float

    @property
    def minimi_rispettati(self) -> bool:
        """Whether TCR, Tier 1 and CET1 ratio are all at or above their minimum."""
        return (
            self.tcr >= MINIMO_TCR * PERCENT
            and self.tier_1_su_rwa >= MINIMO_TIER_1 * PERCENT
            and self.cet1_ratio >= MINIMO_CET1 * PERCENT
        )


@dataclass(frozen=True)
class ComponentiReddituali:
    """Net income and the other components of comprehensive income, in millions of euro.

    Attributes:
        utile: Net income for the year (item 10).
        variazione_titoli_di_stato: Fair value change of the government bonds held at fair value
            through OCI.
        variazione_titoli_di_capitale: Fair value change of the equity securities designated at
            fair value through OCI.
    """

    utile: float
    variazione_titoli_di_stato: float
    variazione_titoli_di_capitale: float

    @property
    def altre_componenti(self) -> float:
        """Item 170: the sum of the changes recognised in OCI."""
        return self.variazione_titoli_di_stato + self.variazione_titoli_di_capitale

    @property
    def redditivita(self) -> float:
        """Item 180: net income plus the other components."""
        return self.utile + self.altre_componenti

    @property
    def somma_in_valore_assoluto(self) -> float:
        """Net income plus the absolute value of each change: the reading that ignores signs."""
        return (
            self.utile
            + abs(self.variazione_titoli_di_stato)
            + abs(self.variazione_titoli_di_capitale)
        )


def raccolta_con_deposito() -> float:
    """Return the funding of Banca Omega once the offered deposit is included (A.2)."""
    return RACCOLTA_PRIMA + DEPOSITO_OFFERTO


def quota_deposito(raccolta: float) -> float:
    """Return the weight of the offered deposit on ``raccolta``, as a ratio (A.2)."""
    return DEPOSITO_OFFERTO / raccolta


def rapporti_patrimoniali() -> RapportiPatrimoniali:
    """Return the capital aggregates and ratios of the bank of T.4."""
    tier_1 = CET1 + ADDITIONAL_TIER_1
    patrimonio_vigilanza = tier_1 + TIER_2
    return RapportiPatrimoniali(
        tier_1=tier_1,
        patrimonio_vigilanza=patrimonio_vigilanza,
        cet1_ratio=CET1 / RWA * PERCENT,
        tier_1_su_rwa=tier_1 / RWA * PERCENT,
        tcr=patrimonio_vigilanza / RWA * PERCENT,
    )


def componenti_reddituali() -> ComponentiReddituali:
    """Return the income components of the bank of T.5."""
    return ComponentiReddituali(
        UTILE_ESERCIZIO, VARIAZIONE_TITOLI_DI_STATO, VARIAZIONE_TITOLI_DI_CAPITALE
    )


def reali_t2() -> Dict[str, float]:
    """Return the Capgemini figures of the notes that the T.2 options quote."""
    return {
        f"{INTERNET_BANKING} {PRIMA}": INTERNET_PRIMA,
        f"{INTERNET_BANKING} {DOPO}": INTERNET_DOPO,
        f"{APP_MOBILE} {PRIMA}": APP_PRIMA,
        f"{APP_MOBILE} {DOPO}": APP_DOPO,
        f"{CHATBOT} {PRIMA}": CHATBOT_PRIMA,
        f"{CHATBOT} {DOPO}": CHATBOT_DOPO,
        DISPOSTI_A_PASSARE: DISPOSTI_A_PASSARE_A_BIG_TECH,
    }


def opzioni_t2() -> List[Affermazione]:
    """Return the four T.2 options: the right one and three that misquote the Capgemini data."""
    return [
        Affermazione("A", {
            f"{INTERNET_BANKING} {PRIMA}": APP_PRIMA,
            f"{INTERNET_BANKING} {DOPO}": APP_DOPO,
        }),
        Affermazione("B", {
            f"{CHATBOT} {PRIMA}": CHATBOT_DOPO,
            f"{CHATBOT} {DOPO}": CHATBOT_PRIMA,
        }),
        Affermazione("C", {DISPOSTI_A_PASSARE: BANCA_COLLEGATA_ALTRE_PIATTAFORME}),
        Affermazione("D", {
            f"{APP_MOBILE} {PRIMA}": APP_PRIMA,
            f"{APP_MOBILE} {DOPO}": APP_DOPO,
        }),
    ]


def quesito_t2() -> Quesito:
    """Return question T.2 with its real figures, options and key."""
    return Quesito(TITOLO_T2, reali_t2(), opzioni_t2(), LETTERA_T2)


def quesito_t4(rapporti: RapportiPatrimoniali) -> Quesito:
    """Return question T.4: the options read the three ratios and the minimums of ``rapporti``."""
    reali = {
        TCR: rapporti.tcr,
        TIER_1_SU_RWA: rapporti.tier_1_su_rwa,
        CET1_RATIO: rapporti.cet1_ratio,
        MINIMI_RISPETTATI: SI if rapporti.minimi_rispettati else NO,
    }
    opzioni = [
        Affermazione("A", {TCR: rapporti.tcr, MINIMI_RISPETTATI: SI}),
        Affermazione("B", {
            TCR: rapporti.tcr,
            TIER_1_SU_RWA: rapporti.tier_1_su_rwa,
            MINIMI_RISPETTATI: NO,
        }),
        Affermazione("C", {CET1_RATIO: rapporti.tier_1_su_rwa, MINIMI_RISPETTATI: SI}),
        Affermazione("D", {TCR: rapporti.tier_1_su_rwa, MINIMI_RISPETTATI: NO}),
    ]
    return Quesito(TITOLO_T4, reali, opzioni, LETTERA_T4)


def quesito_t5(componenti: ComponentiReddituali) -> Quesito:
    """Return question T.5: the options are the comprehensive income and three wrong readings."""
    reali = {REDDITIVITA: componenti.redditivita}
    opzioni = [
        Affermazione("A", {REDDITIVITA: componenti.utile}),
        Affermazione("B", {REDDITIVITA: componenti.altre_componenti}),
        Affermazione("C", {REDDITIVITA: componenti.redditivita}),
        Affermazione("D", {REDDITIVITA: componenti.somma_in_valore_assoluto}),
    ]
    return Quesito(TITOLO_T5, reali, opzioni, LETTERA_T5)


def stampa_verdetti(quesito: Quesito) -> None:
    """Print each option of ``quesito`` with the figures it asserts and its verdict."""
    for opzione in quesito.opzioni:
        citati = ", ".join(f"{nome} = {valore:g}" for nome, valore in opzione.citati.items())
        esito = ESITO_VERA if opzione.e_vera(quesito.reali) else ESITO_FALSA
        print(f"  {opzione.lettera}: {citati} -> {esito}")


def stampa_a2(raccolta: float, quota: float) -> None:
    """Print the weight of the offered deposit on the funding that includes it (A.2).

    Args:
        raccolta: Funding including the deposit, in millions of euro.
        quota: Weight of the deposit on ``raccolta``, as a ratio.
    """
    print(TITOLO_A2)
    print(f"  raccolta prima del deposito: {RACCOLTA_PRIMA:.0f} {MILIONI}")
    print(f"  deposito offerto: {DEPOSITO_OFFERTO:.0f} {MILIONI}")
    print(f"  raccolta con il deposito: {raccolta:.0f} {MILIONI}")
    print(f"  peso del deposito sulla raccolta: {quota * PERCENT:.2f}%")


def stampa_t2(quesito: Quesito) -> None:
    """Print the Capgemini variations and the verdict on each option of ``quesito`` (T.2)."""
    print(quesito.titolo)
    print(f"  {INTERNET_BANKING}: {INTERNET_PRIMA:.0f} -> {INTERNET_DOPO:.0f}")
    print(f"  {APP_MOBILE}: {APP_PRIMA:.0f} -> {APP_DOPO:.0f}")
    print(f"  {CHATBOT}: {CHATBOT_PRIMA:.0f} -> {CHATBOT_DOPO:.0f}")
    print(f"  banca primaria ben collegata ad altre piattaforme: "
          f"{BANCA_COLLEGATA_ALTRE_PIATTAFORME:.0f}")
    print(f"  {DISPOSTI_A_PASSARE}: {DISPOSTI_A_PASSARE_A_BIG_TECH:.0f}")
    stampa_verdetti(quesito)


def stampa_t4(rapporti: RapportiPatrimoniali, quesito: Quesito) -> None:
    """Print the T.4 ratios of ``rapporti`` and the verdict on each option of ``quesito``."""
    print(quesito.titolo)
    print(f"  RWA {RWA:.0f}, CET1 {CET1:.0f}, AT1 {ADDITIONAL_TIER_1:.0f}, "
          f"Tier 2 {TIER_2:.0f} ({MILIONI})")
    print(f"  Tier 1 = CET1 + AT1 = {rapporti.tier_1:.0f}; patrimonio di vigilanza = "
          f"Tier 1 + Tier 2 = {rapporti.patrimonio_vigilanza:.0f}")
    print(f"  {CET1_RATIO} = CET1 / RWA = {rapporti.cet1_ratio:.2f}% "
          f"(minimo {MINIMO_CET1 * PERCENT:.1f}%)")
    print(f"  {TIER_1_SU_RWA} = {rapporti.tier_1_su_rwa:.2f}% "
          f"(minimo {MINIMO_TIER_1 * PERCENT:.0f}%)")
    print(f"  {TCR} = patrimonio di vigilanza / RWA = {rapporti.tcr:.2f}% "
          f"(minimo {MINIMO_TCR * PERCENT:.0f}%)")
    print(f"  {MINIMI_RISPETTATI}: {rapporti.minimi_rispettati}")
    stampa_verdetti(quesito)


def stampa_t5(componenti: ComponentiReddituali, quesito: Quesito) -> None:
    """Print the income components and the verdict on each option of ``quesito`` (T.5)."""
    print(quesito.titolo)
    print(f"  utile d'esercizio (voce 10): {componenti.utile:.0f} {MILIONI}")
    print(f"  titoli di Stato al fair value OCI: {componenti.variazione_titoli_di_stato:+.0f}")
    print(f"  titoli di capitale designati al fair value OCI: "
          f"{componenti.variazione_titoli_di_capitale:+.0f}")
    print(f"  totale altre componenti reddituali (voce 170): {componenti.altre_componenti:+.0f}")
    print(f"  {REDDITIVITA} (voce 180 = 10 + 170): {componenti.redditivita:.0f}")
    stampa_verdetti(quesito)


def controlli_a2(quota: float) -> None:
    """Raise ``ControlloFallito`` unless the deposit weighs ``QUOTA_DEPOSITO_ATTESA`` (A.2)."""
    if abs(quota - QUOTA_DEPOSITO_ATTESA) > TOLLERANZA:
        raise ControlloFallito(f"quota del deposito {quota:.4f}, attesa {QUOTA_DEPOSITO_ATTESA}")


def controlli_quesito(quesito: Quesito) -> None:
    """Raise ``ControlloFallito`` unless the only true option of ``quesito`` is its key."""
    vere = quesito.lettere_vere()
    if vere != [quesito.lettera_giusta]:
        raise ControlloFallito(
            f"{quesito.titolo}: opzioni vere {vere}, attesa solo {quesito.lettera_giusta}"
        )


def main() -> None:
    """Print every figure of the appello and check the statements the solutions rely on."""
    raccolta = raccolta_con_deposito()
    quota = quota_deposito(raccolta)
    rapporti = rapporti_patrimoniali()
    componenti = componenti_reddituali()
    quesito_due = quesito_t2()
    quesito_quattro = quesito_t4(rapporti)
    quesito_cinque = quesito_t5(componenti)
    stampa_a2(raccolta, quota)
    stampa_t2(quesito_due)
    stampa_t4(rapporti, quesito_quattro)
    stampa_t5(componenti, quesito_cinque)
    controlli_a2(quota)
    for quesito in (quesito_due, quesito_quattro, quesito_cinque):
        controlli_quesito(quesito)
    print(MESSAGGIO_FINALE)


if __name__ == "__main__":
    main()
