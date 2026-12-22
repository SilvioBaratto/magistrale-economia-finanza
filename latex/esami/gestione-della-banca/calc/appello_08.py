"""Calculations behind the Gestione della Banca simulated exam 08.

Three questions carry figures: T.2 (what the FITD reimburses) and the two numeric parts of A.2
(how the net equity grew between two dates, and the expected credit loss of two loans). T.1, T.3,
T.4 and T.5 have no figures: each one is checked as a set of propositions, so that exactly one
option is true and no two options say the same. A.1 is about content only.

Run with the plugin launcher: ``studio-python appello_08.py``. The script writes no file.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Tuple

PERCENT = 100.0
NUMERO_OPZIONI = 4
DECIMALI_MILIONI = 2
PRIMO_PERIODO = 1
MAX_STESSA_LETTERA = 2

# T.2: deposits and bonds of one depositor, in euro. The first three sit at the failing bank.
CONTO_CORRENTE_BANCA_IN_CRISI = 60_000
DEPOSITO_RISPARMIO_BANCA_IN_CRISI = 30_000
OBBLIGAZIONI_SUBORDINATE_BANCA_IN_CRISI = 40_000
CONTO_CORRENTE_ALTRA_BANCA = 50_000
MASSIMALE_FITD = 100_000
LETTERA_T2 = "B"

# A.2: net equity at two dates and two balance-sheet items to read, in millions of euro.
FONDI_RISCHI_ONERI_T0 = 40.0
FONDI_RISCHI_ONERI_T1 = 150.0
AVVIAMENTO = 350.0
VARIAZIONE_PATRIMONIO_ATTESA = 120.0
CRESCITA_RISERVE_VALUTAZIONE_ATTESA = 90.0
QUOTA_RISERVE_VALUTAZIONE_ATTESA = 0.75

# A.2: two loans with a residual life of two yearly periods.
STADIO_1 = 1
STADIO_2 = 2
PERIODI_STADIO_1 = 1
TASSO_INTERESSE_EFFETTIVO = 0.05
PERDITA_IN_CASO_DEFAULT = 0.50
PERDITA_ATTESA_X_ATTESA = 0.57
PERDITA_ATTESA_Y_ATTESA = 2.61
PERDITA_ATTESA_TOTALE_ATTESA = 3.18
PERDITA_ATTESA_X_VITA_RESIDUA = 0.98
PERDITA_ATTESA_TOTALE_ERRATA = 3.59

# T.4: shares of private bankers who rate a quality 7 or 8 (AIPB 2016), in percent.
QUOTA_INTERPRETARE_BISOGNI = 93
QUOTA_NUOVA_CLIENTELA = 84

LETTERA_T1 = "C"
LETTERA_T3 = "D"
LETTERA_T4 = "A"
LETTERA_T5 = "C"
CHIAVE_TEST = {
    "T.1": LETTERA_T1,
    "T.2": LETTERA_T2,
    "T.3": LETTERA_T3,
    "T.4": LETTERA_T4,
    "T.5": LETTERA_T5,
}

Proposizioni = Tuple[str, ...]
OpzioniPerProposizioni = Dict[str, Proposizioni]


@dataclass(frozen=True)
class PatrimonioNetto:
    """Net equity at one balance-sheet date, in millions of euro, by component."""

    capitale: float
    riserve: float
    riserve_valutazione: float
    utile_esercizio: float

    @property
    def totale(self) -> float:
        """Return the sum of the four components."""
        return self.capitale + self.riserve + self.riserve_valutazione + self.utile_esercizio


@dataclass(frozen=True)
class Finanziamento:
    """A loan and the yearly estimates behind its expected credit loss.

    Attributes:
        nome: Label used in the trace.
        stadio: IFRS 9 stage of credit quality (1, 2 or 3).
        esposizioni: Exposure at default of each yearly period, in millions of euro.
        probabilita_default: Probability that the default happens in each yearly period.
    """

    nome: str
    stadio: int
    esposizioni: Tuple[float, ...]
    probabilita_default: Tuple[float, ...]


PATRIMONIO_T0 = PatrimonioNetto(
    capitale=800.0, riserve=650.0, riserve_valutazione=30.0, utile_esercizio=40.0
)
PATRIMONIO_T1 = PatrimonioNetto(
    capitale=800.0, riserve=690.0, riserve_valutazione=120.0, utile_esercizio=30.0
)
FINANZIAMENTO_X = Finanziamento("X", STADIO_1, (60.0, 30.0), (0.02, 0.03))
FINANZIAMENTO_Y = Finanziamento("Y", STADIO_2, (80.0, 40.0), (0.04, 0.06))

VERE_T1 = frozenset({
    "il portafoglio su misura e' un servizio di investimento",
    "il portafoglio su misura puo' essere gestito da una SIM",
    "il fondo comune e' gestione collettiva",
    "la SICAV e' gestione collettiva",
})
OPZIONI_T1: OpzioniPerProposizioni = {
    "A": (
        "il portafoglio su misura e' gestione collettiva",
        "il fondo comune e' un servizio di investimento",
        "la SICAV e' un servizio di investimento",
    ),
    "B": (
        "il portafoglio su misura e' un servizio di investimento",
        "il portafoglio su misura e' riservato alle SGR",
        "il fondo comune e' gestione collettiva",
        "la SICAV e' gestione collettiva",
    ),
    "C": tuple(sorted(VERE_T1)),
    "D": (
        "il portafoglio su misura e' un servizio di investimento",
        "il portafoglio su misura puo' essere gestito da una SIM",
        "il fondo comune e' un servizio di investimento",
        "la SICAV e' gestione collettiva",
    ),
}

VERE_T3 = frozenset({
    "la banca e' nel quarto stadio dello schema di Caselli",
    "la differenza fra corporate e retail e' qualitativa",
})
OPZIONI_T3: OpzioniPerProposizioni = {
    "A": (
        "la banca e' nel terzo stadio dello schema di Caselli",
        "la differenza fra corporate e retail e' di scala",
    ),
    "B": (
        "la banca e' nel quarto stadio dello schema di Caselli",
        "la differenza fra corporate e retail e' di scala",
    ),
    "C": (
        "la banca e' nel terzo stadio dello schema di Caselli",
        "la differenza fra corporate e retail e' qualitativa",
    ),
    "D": tuple(sorted(VERE_T3)),
}

VERE_T4 = frozenset({
    "il single family office serve una famiglia, il multi family office piu' famiglie",
    "gli operatori di private banking sono raggruppati in tre categorie",
    "la qualita' indicata dalla quota piu' alta e' la lettura dei bisogni del cliente",
    "l'offerta comprende prodotti finanziari, non finanziari e il family office",
})
OPZIONI_T4: OpzioniPerProposizioni = {
    "A": ("il single family office serve una famiglia, il multi family office piu' famiglie",),
    "B": ("gli operatori di private banking sono raggruppati in due categorie",),
    "C": ("la qualita' indicata dalla quota piu' alta e' l'acquisizione di nuova clientela",),
    "D": ("l'offerta comprende solo prodotti finanziari e non finanziari, senza family office",),
}

VERE_T5 = frozenset({
    "nelle imprese non finanziarie i controlli si basano su best practices",
    "la Circolare 285 e' stata adottata dalla Banca d'Italia",
    "la revisione interna e' collegata agli organi di amministrazione e controllo",
    "i controlli di primo livello sono svolti dalle funzioni operative",
})
OPZIONI_T5: OpzioniPerProposizioni = {
    "A": ("la Circolare 285 e' stata adottata dall'EBA",),
    "B": ("la revisione interna e' collegata all'alta direzione e non agli organi",),
    "C": ("nelle imprese non finanziarie i controlli si basano su best practices",),
    "D": ("i controlli di primo livello sono svolti dalla funzione di compliance",),
}


def variazione_patrimonio(prima: PatrimonioNetto, dopo: PatrimonioNetto) -> float:
    """Return how much the net equity grew between two dates."""
    return dopo.totale - prima.totale


def crescita_riserve_valutazione(prima: PatrimonioNetto, dopo: PatrimonioNetto) -> float:
    """Return how much the valuation reserves grew between two dates."""
    return dopo.riserve_valutazione - prima.riserve_valutazione


def crescita_da_utile(dopo: PatrimonioNetto) -> float:
    """Return the growth of the net equity owed to the profit of the year.

    Holds only under the assumptions of the case (no capital increase, no dividend, previous
    profit moved entirely to reserves): the transfer to reserves leaves the total unchanged, so
    what is left is the profit of the new year. ``controlla_patrimonio`` verifies the assumptions.
    """
    return dopo.utile_esercizio


def rimborso_fitd(depositi_banca_in_crisi: int) -> int:
    """Return what the FITD reimburses: the deposits at the failing bank, up to the ceiling."""
    return min(depositi_banca_in_crisi, MASSIMALE_FITD)


def opzioni_t2() -> Dict[str, int]:
    """Return the amount stated by each option of T.2, in euro.

    The wrong options are the usual slips: only the current account, the bonds counted among the
    covered items, the deposits of both banks added up with no ceiling.
    """
    depositi = CONTO_CORRENTE_BANCA_IN_CRISI + DEPOSITO_RISPARMIO_BANCA_IN_CRISI
    con_obbligazioni = depositi + OBBLIGAZIONI_SUBORDINATE_BANCA_IN_CRISI
    return {
        "A": CONTO_CORRENTE_BANCA_IN_CRISI,
        "B": rimborso_fitd(depositi),
        "C": rimborso_fitd(con_obbligazioni),
        "D": depositi + CONTO_CORRENTE_ALTRA_BANCA,
    }


def periodi_da_stimare(finanziamento: Finanziamento) -> int:
    """Return how many yearly periods the expected loss sums over.

    Stage 1 counts only the 12 months after the balance-sheet date, stages 2 and 3 the whole
    residual life.
    """
    if finanziamento.stadio == STADIO_1:
        return PERIODI_STADIO_1
    return len(finanziamento.esposizioni)


def termine_perdita_attesa(finanziamento: Finanziamento, periodo: int) -> float:
    """Return PD(t) * LGD * EAD(t) / (1 + EIR)^t for the yearly period ``periodo`` (first is 1)."""
    indice = periodo - PRIMO_PERIODO
    perdita = (
        finanziamento.probabilita_default[indice]
        * PERDITA_IN_CASO_DEFAULT
        * finanziamento.esposizioni[indice]
    )
    return perdita / (1 + TASSO_INTERESSE_EFFETTIVO) ** periodo


def perdita_attesa(finanziamento: Finanziamento, periodi: int) -> float:
    """Return the expected credit loss of a loan summed over its first ``periodi`` periods."""
    return sum(
        termine_perdita_attesa(finanziamento, periodo)
        for periodo in range(PRIMO_PERIODO, periodi + PRIMO_PERIODO)
    )


def perdita_attesa_dello_stadio(finanziamento: Finanziamento) -> float:
    """Return the expected loss over the horizon that the stage of the loan prescribes."""
    return perdita_attesa(finanziamento, periodi_da_stimare(finanziamento))


def perdita_attesa_vita_residua(finanziamento: Finanziamento) -> float:
    """Return the expected loss over the whole residual life, whatever the stage."""
    return perdita_attesa(finanziamento, len(finanziamento.esposizioni))


def totale_perdita_attesa() -> float:
    """Return the expected loss of the two loans, each over the horizon of its own stage."""
    return perdita_attesa_dello_stadio(FINANZIAMENTO_X) + perdita_attesa_dello_stadio(
        FINANZIAMENTO_Y
    )


def totale_su_vita_residua() -> float:
    """Return the total if both loans were summed over the whole residual life, ignoring stages."""
    return perdita_attesa_vita_residua(FINANZIAMENTO_X) + perdita_attesa_vita_residua(
        FINANZIAMENTO_Y
    )


def opzione_vera(proposizioni: Proposizioni, vere: FrozenSet[str]) -> bool:
    """Return whether every proposition an option states is among the true ones."""
    return all(proposizione in vere for proposizione in proposizioni)


def lettere_vere(opzioni: OpzioniPerProposizioni, vere: FrozenSet[str]) -> List[str]:
    """Return the letters of the options whose propositions are all true."""
    return [lettera for lettera, props in opzioni.items() if opzione_vera(props, vere)]


def stampa_t2(opzioni: Dict[str, int]) -> None:
    """Print the T.2 data, the covered amount and the four options."""
    banca = CONTO_CORRENTE_BANCA_IN_CRISI + DEPOSITO_RISPARMIO_BANCA_IN_CRISI
    print("T.2  FITD (euro)")
    print(f"  conto corrente {CONTO_CORRENTE_BANCA_IN_CRISI}, deposito a risparmio "
          f"{DEPOSITO_RISPARMIO_BANCA_IN_CRISI}, obbligazioni subordinate "
          f"{OBBLIGAZIONI_SUBORDINATE_BANCA_IN_CRISI} nella banca in crisi")
    print(f"  conto corrente nell'altra banca {CONTO_CORRENTE_ALTRA_BANCA}, "
          f"massimale {MASSIMALE_FITD}")
    print(f"  depositi nella banca in crisi = {banca}")
    print(f"  depositi e obbligazioni nella banca in crisi = "
          f"{banca + OBBLIGAZIONI_SUBORDINATE_BANCA_IN_CRISI}")
    for lettera, importo in opzioni.items():
        print(f"  {lettera}: {importo}")


def stampa_patrimonio() -> None:
    """Print the net equity at both dates, its growth by cause and the two items to read."""
    crescita = variazione_patrimonio(PATRIMONIO_T0, PATRIMONIO_T1)
    riserve = crescita_riserve_valutazione(PATRIMONIO_T0, PATRIMONIO_T1)
    utile = crescita_da_utile(PATRIMONIO_T1)
    print("A.2  patrimonio netto (milioni di euro)")
    print(f"  T0 = {PATRIMONIO_T0.totale:.0f}, T1 = {PATRIMONIO_T1.totale:.0f}, "
          f"variazione = {crescita:.0f}")
    print(f"  da riserve da valutazione = {riserve:.0f} ({riserve / crescita * PERCENT:.0f}%)")
    print(f"  da utile dell'esercizio T1 = {utile:.0f} ({utile / crescita * PERCENT:.0f}%)")
    print(f"  fondi per rischi e oneri: {FONDI_RISCHI_ONERI_T0:.0f} -> {FONDI_RISCHI_ONERI_T1:.0f} "
          f"(variazione {FONDI_RISCHI_ONERI_T1 - FONDI_RISCHI_ONERI_T0:.0f})")
    quota_avviamento = AVVIAMENTO / PATRIMONIO_T1.totale * PERCENT
    print(f"  avviamento {AVVIAMENTO:.0f} = {quota_avviamento:.0f}% del patrimonio netto T1")


def stampa_finanziamento(finanziamento: Finanziamento) -> None:
    """Print the yearly terms, the horizon and the expected loss of one loan."""
    anni = range(PRIMO_PERIODO, len(finanziamento.esposizioni) + PRIMO_PERIODO)
    termini = ", ".join(
        f"{termine_perdita_attesa(finanziamento, anno):.{DECIMALI_MILIONI}f}" for anno in anni
    )
    stadio = perdita_attesa_dello_stadio(finanziamento)
    vita = perdita_attesa_vita_residua(finanziamento)
    print(f"  {finanziamento.nome} (stadio {finanziamento.stadio}): termini per anno {termini}; "
          f"periodi {periodi_da_stimare(finanziamento)}; "
          f"perdita attesa {stadio:.{DECIMALI_MILIONI}f}; "
          f"su tutta la vita residua {vita:.{DECIMALI_MILIONI}f}")


def stampa_perdita_attesa() -> None:
    """Print the data of the two loans, each term of the expected loss and the total."""
    print("A.2  perdita attesa (milioni di euro)")
    print(f"  LGD {PERDITA_IN_CASO_DEFAULT * PERCENT:.0f}%, "
          f"EIR {TASSO_INTERESSE_EFFETTIVO * PERCENT:.0f}%")
    stampa_finanziamento(FINANZIAMENTO_X)
    stampa_finanziamento(FINANZIAMENTO_Y)
    print(f"  totale = {totale_perdita_attesa():.{DECIMALI_MILIONI}f}")
    print(f"  totale se X fosse sommato su tutta la vita residua (errore) = "
          f"{totale_su_vita_residua():.{DECIMALI_MILIONI}f}")


def stampa_t4_quote() -> None:
    """Print the two AIPB shares that the options of T.4 and the key quote."""
    print("T.4  quote di private banker che assegnano 7 o 8 (AIPB 2016, percentuale)")
    print(f"  interpretare i bisogni del cliente {QUOTA_INTERPRETARE_BISOGNI}, "
          f"acquisire nuova clientela {QUOTA_NUOVA_CLIENTELA}")


def controlla_ipotesi_patrimonio() -> None:
    """Raise if the net equity breaks the assumptions of the case (stated in the trace)."""
    if PATRIMONIO_T1.capitale != PATRIMONIO_T0.capitale:
        raise ValueError("A.2: the case assumes no capital increase")
    if PATRIMONIO_T1.riserve != PATRIMONIO_T0.riserve + PATRIMONIO_T0.utile_esercizio:
        raise ValueError("A.2: the profit of T0 must be moved entirely to reserves")


def controlla_patrimonio() -> None:
    """Raise if the growth by cause or the figures quoted in the solution do not hold."""
    controlla_ipotesi_patrimonio()
    crescita = variazione_patrimonio(PATRIMONIO_T0, PATRIMONIO_T1)
    riserve = crescita_riserve_valutazione(PATRIMONIO_T0, PATRIMONIO_T1)
    cause = crescita_da_utile(PATRIMONIO_T1) + riserve
    if crescita != cause:
        raise ValueError(f"A.2: growth {crescita} differs from its two causes {cause}")
    if crescita != VARIAZIONE_PATRIMONIO_ATTESA:
        raise ValueError(f"A.2: growth is {crescita}, the key says {VARIAZIONE_PATRIMONIO_ATTESA}")
    if riserve != CRESCITA_RISERVE_VALUTAZIONE_ATTESA:
        raise ValueError(f"A.2: valuation reserves grew {riserve}")
    if riserve / crescita != QUOTA_RISERVE_VALUTAZIONE_ATTESA:
        raise ValueError("A.2: the valuation reserves must be the stated share of the growth")


def controlla_perdita_attesa() -> None:
    """Raise if the quoted losses differ from the computed ones, or if rounding breaks the sum."""
    x_stadio = round(perdita_attesa_dello_stadio(FINANZIAMENTO_X), DECIMALI_MILIONI)
    y_stadio = round(perdita_attesa_dello_stadio(FINANZIAMENTO_Y), DECIMALI_MILIONI)
    totale = round(totale_perdita_attesa(), DECIMALI_MILIONI)
    attese = (PERDITA_ATTESA_X_ATTESA, PERDITA_ATTESA_Y_ATTESA, PERDITA_ATTESA_TOTALE_ATTESA)
    if (x_stadio, y_stadio, totale) != attese:
        raise ValueError(f"A.2: losses {x_stadio}, {y_stadio}, {totale} differ from the key")
    if round(x_stadio + y_stadio, DECIMALI_MILIONI) != totale:
        raise ValueError("A.2: the rounded losses do not add up to the rounded total")
    x_vita = round(perdita_attesa_vita_residua(FINANZIAMENTO_X), DECIMALI_MILIONI)
    errata = round(totale_su_vita_residua(), DECIMALI_MILIONI)
    if (x_vita, errata) != (PERDITA_ATTESA_X_VITA_RESIDUA, PERDITA_ATTESA_TOTALE_ERRATA):
        raise ValueError(f"A.2: trap values {x_vita}, {errata} differ from the key")
    if x_vita <= x_stadio:
        raise ValueError("A.2: the stage 1 horizon must be shorter than the residual life")


def controlla_t2(opzioni: Dict[str, int]) -> None:
    """Raise if T.2 has no single right option, a repeated amount or a ceiling that binds."""
    depositi = CONTO_CORRENTE_BANCA_IN_CRISI + DEPOSITO_RISPARMIO_BANCA_IN_CRISI
    corrette = [lettera for lettera, importo in opzioni.items() if importo == depositi]
    if corrette != [LETTERA_T2]:
        raise ValueError(f"T.2: the options that state the covered deposits are {corrette}")
    if len(set(opzioni.values())) != NUMERO_OPZIONI:
        raise ValueError("T.2: two options state the same amount")
    if depositi >= MASSIMALE_FITD:
        raise ValueError("T.2: the covered deposits must stay below the ceiling")
    if depositi + OBBLIGAZIONI_SUBORDINATE_BANCA_IN_CRISI <= MASSIMALE_FITD:
        raise ValueError("T.2: counting the bonds must push the total over the ceiling")


def controlla_proposizioni(
    codice: str, opzioni: OpzioniPerProposizioni, vere: FrozenSet[str], lettera: str
) -> None:
    """Raise if the true option is not the single one of the key or two options are the same."""
    corrette = lettere_vere(opzioni, vere)
    if corrette != [lettera]:
        raise ValueError(f"{codice}: the options with all propositions true are {corrette}")
    if len({frozenset(props) for props in opzioni.values()}) != NUMERO_OPZIONI:
        raise ValueError(f"{codice}: two options state the same propositions")


def controlla_t4_quote() -> None:
    """Raise if the quality the C option names does not rank below the one the note ranks first."""
    if QUOTA_NUOVA_CLIENTELA >= QUOTA_INTERPRETARE_BISOGNI:
        raise ValueError("T.4: acquiring new clients must rank below reading the client's needs")


def controlla_chiave() -> None:
    """Raise if a letter of the multiple-choice key appears more often than the limit."""
    for lettera, volte in Counter(CHIAVE_TEST.values()).items():
        if volte > MAX_STESSA_LETTERA:
            raise ValueError(f"key: letter {lettera} appears {volte} times")


def main() -> None:
    """Print every figure of the appello and check that each question has one right answer."""
    opzioni = opzioni_t2()
    stampa_t2(opzioni)
    stampa_patrimonio()
    stampa_perdita_attesa()
    stampa_t4_quote()
    controlla_t2(opzioni)
    controlla_patrimonio()
    controlla_perdita_attesa()
    controlla_proposizioni("T.1", OPZIONI_T1, VERE_T1, LETTERA_T1)
    controlla_proposizioni("T.3", OPZIONI_T3, VERE_T3, LETTERA_T3)
    controlla_proposizioni("T.4", OPZIONI_T4, VERE_T4, LETTERA_T4)
    controlla_proposizioni("T.5", OPZIONI_T5, VERE_T5, LETTERA_T5)
    controlla_t4_quote()
    controlla_chiave()
    print("controlli superati")


if __name__ == "__main__":
    main()
