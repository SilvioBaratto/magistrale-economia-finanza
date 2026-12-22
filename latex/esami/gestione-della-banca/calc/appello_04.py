"""Calculations behind the Gestione della Banca simulated exam 04.

Only A.2 has numbers: Banca Gamma, its free capital over the minimum communicated after the SREP,
the effect of an unexpected write-down and the ways to rebuild the cushion. A.1 and the five
multiple-choice questions are about content only, so they have nothing to compute here.

Every figure the trace states as data, and every figure the solutions quote, is printed here. The
solutions copy the output and do not recompute anything.

Run with the plugin launcher: ``studio-python appello_04.py``. The script writes no file.
"""

from __future__ import annotations

from dataclasses import dataclass

# A.2: Banca Gamma, amounts in millions of euro.
RWA = 4000.0
PATRIMONIO_VIGILANZA = 480.0
TCR_MINIMO = 0.10
TCR_P2G = 0.115
# The exam text asks to compare with the single 8% threshold a hasty reader would use.
SOGLIA_PRIMO_PILASTRO = 0.08
# The trace tells the candidate to assume that a write-down cuts the capital one for one.
RETTIFICHE = 60.0
AUMENTO_MISTO = 30.0

PERCENT = 100.0
TOLLERANZA = 1e-9


def tcr(patrimonio: float, rwa: float) -> float:
    """Return the total capital ratio: supervisory capital over risk weighted assets."""
    return patrimonio / rwa


def capitale_libero_punti(patrimonio: float, rwa: float, minimo: float) -> float:
    """Return the free capital as the gap between the actual ratio and the minimum (ratio units)."""
    return tcr(patrimonio, rwa) - minimo


def capitale_libero_milioni(patrimonio: float, rwa: float, minimo: float) -> float:
    """Return the free capital as an amount: the capital above what the minimum requires."""
    return patrimonio - minimo * rwa


def aumento_per_tcr(patrimonio: float, rwa: float, obiettivo: float) -> float:
    """Return the capital to raise, with the RWA unchanged, to reach the target ratio."""
    return obiettivo * rwa - patrimonio


def rwa_per_tcr(patrimonio: float, obiettivo: float) -> float:
    """Return the RWA that make the target ratio hold with the capital unchanged."""
    return patrimonio / obiettivo


def richiedi(condizione: bool, messaggio: str) -> None:
    """Raise ``ValueError`` with ``messaggio`` when a statement the solutions rely on fails."""
    if not condizione:
        raise ValueError(messaggio)


@dataclass(frozen=True)
class PosizioneCapitale:
    """Capital position of the bank for one level of supervisory capital.

    Amounts are in millions of euro, ratios are fractions.

    Attributes:
        patrimonio: Supervisory capital.
        rwa: Risk weighted assets the capital is measured against.
        tcr: Total capital ratio, ``patrimonio / rwa``.
        libero_punti: Gap between ``tcr`` and the minimum communicated after the SREP.
        libero_milioni: Capital above what the minimum requires.
        scarto_dal_p2g: Capital above (negative: below) what the P2G level requires.
        cuscinetto_apparente: Capital above what the single first-pillar threshold requires.
    """

    patrimonio: float
    rwa: float
    tcr: float
    libero_punti: float
    libero_milioni: float
    scarto_dal_p2g: float
    cuscinetto_apparente: float


def posizione_capitale(patrimonio: float, rwa: float) -> PosizioneCapitale:
    """Return the ratio and the free-capital measures of ``patrimonio`` over ``rwa``."""
    return PosizioneCapitale(
        patrimonio=patrimonio,
        rwa=rwa,
        tcr=tcr(patrimonio, rwa),
        libero_punti=capitale_libero_punti(patrimonio, rwa, TCR_MINIMO),
        libero_milioni=capitale_libero_milioni(patrimonio, rwa, TCR_MINIMO),
        scarto_dal_p2g=capitale_libero_milioni(patrimonio, rwa, TCR_P2G),
        cuscinetto_apparente=capitale_libero_milioni(patrimonio, rwa, SOGLIA_PRIMO_PILASTRO),
    )


def patrimonio_dopo_rettifiche(patrimonio: float, rettifiche: float) -> float:
    """Return the capital left after ``rettifiche``, which cut it one for one."""
    return patrimonio - rettifiche


@dataclass(frozen=True)
class PianoRicostituzione:
    """The three ways to bring the TCR back to a target, in millions of euro.

    Attributes:
        patrimonio: Supervisory capital after the write-down.
        rwa: Risk weighted assets before any cut.
        obiettivo: Target ratio the capital and the RWA must reach.
        aumento: Capital to raise, with the RWA unchanged, to reach the target.
        rwa_ridotti: RWA that reach the target with the capital unchanged.
        aumento_misto: Fixed capital increase of the mixed way.
        patrimonio_misto: Capital after ``aumento_misto``.
        rwa_misti: RWA that reach the target with ``patrimonio_misto``.
    """

    patrimonio: float
    rwa: float
    obiettivo: float
    aumento: float
    rwa_ridotti: float
    aumento_misto: float
    patrimonio_misto: float
    rwa_misti: float

    @property
    def taglio_rwa(self) -> float:
        """RWA to cut when the capital stays unchanged."""
        return self.rwa - self.rwa_ridotti

    @property
    def taglio_rwa_misto(self) -> float:
        """RWA to cut in the mixed way, after the fixed capital increase."""
        return self.rwa - self.rwa_misti


def piano_ricostituzione(
    patrimonio: float, rwa: float, obiettivo: float, aumento_misto: float
) -> PianoRicostituzione:
    """Return the capital increase, the RWA cut and the mixed way that restore ``obiettivo``.

    Args:
        patrimonio: Supervisory capital to start from.
        rwa: Risk weighted assets to start from.
        obiettivo: Target ratio to restore.
        aumento_misto: Capital increase of the mixed way, which then cuts the RWA for the rest.

    Returns:
        The plan, with the inputs kept so that it needs nothing else to be read.
    """
    patrimonio_misto = patrimonio + aumento_misto
    return PianoRicostituzione(
        patrimonio=patrimonio,
        rwa=rwa,
        obiettivo=obiettivo,
        aumento=aumento_per_tcr(patrimonio, rwa, obiettivo),
        rwa_ridotti=rwa_per_tcr(patrimonio, obiettivo),
        aumento_misto=aumento_misto,
        patrimonio_misto=patrimonio_misto,
        rwa_misti=rwa_per_tcr(patrimonio_misto, obiettivo),
    )


def raggiunge_obiettivo(patrimonio: float, rwa: float, obiettivo: float) -> bool:
    """Return whether ``patrimonio`` over ``rwa`` gives the target ratio, up to the tolerance."""
    return abs(tcr(patrimonio, rwa) - obiettivo) < TOLLERANZA


def stampa_situazione_iniziale(iniziale: PosizioneCapitale) -> None:
    """Print the TCR and the free capital of ``iniziale``, the position before the write-down."""
    print(f"A.2  Banca Gamma (milioni di euro): RWA {iniziale.rwa:.0f}, "
          f"patrimonio di vigilanza {iniziale.patrimonio:.0f}")
    print(f"  TCR iniziale = {iniziale.tcr * PERCENT:.2f}%")
    print(f"  minimo comunicato {TCR_MINIMO * PERCENT:.1f}%, P2G {TCR_P2G * PERCENT:.1f}%, "
          f"soglia unica {SOGLIA_PRIMO_PILASTRO * PERCENT:.0f}%")
    print(f"  capitale libero = {iniziale.libero_punti * PERCENT:.2f} punti = "
          f"{iniziale.libero_milioni:.0f} milioni "
          f"(perdita massima a RWA invariati senza scendere sotto il minimo)")


def stampa_dopo_le_rettifiche(dopo: PosizioneCapitale) -> None:
    """Print the TCR, the free capital and the gaps of ``dopo``, the position after the loss."""
    print(f"  dopo rettifiche di {RETTIFICHE:.0f}: patrimonio {dopo.patrimonio:.0f}, "
          f"TCR = {dopo.tcr * PERCENT:.2f}%")
    print(f"  capitale libero = {dopo.libero_punti * PERCENT:.2f} punti = "
          f"{dopo.libero_milioni:.0f} milioni")
    print(f"  sopra il minimo: {dopo.tcr > TCR_MINIMO}; "
          f"sopra il livello P2G: {dopo.tcr > TCR_P2G}")
    print(f"  distanza dal livello P2G = {-dopo.scarto_dal_p2g:.0f} milioni di capitale")
    print(f"  cuscinetto apparente sull'{SOGLIA_PRIMO_PILASTRO * PERCENT:.0f}% unico: "
          f"{dopo.cuscinetto_apparente:.0f} milioni")


def stampa_ricostituzione(piano: PianoRicostituzione) -> None:
    """Print the three ways of ``piano`` to restore its target TCR: capital, RWA, or both."""
    print(f"  per riportare il TCR al {piano.obiettivo * PERCENT:.1f}%:")
    print(f"    solo capitale (RWA invariati): aumento di {piano.aumento:.0f} milioni")
    print(f"    solo RWA (capitale invariato): RWA a {piano.rwa_ridotti:.0f}, "
          f"riduzione di {piano.taglio_rwa:.0f} milioni "
          f"({piano.taglio_rwa / piano.rwa * PERCENT:.1f}% degli RWA)")
    print(f"    via mista: aumento di {piano.aumento_misto:.0f} milioni "
          f"(patrimonio {piano.patrimonio_misto:.0f}), RWA a {piano.rwa_misti:.0f}, "
          f"riduzione di {piano.taglio_rwa_misto:.0f} milioni")


def controlli_ricostituzione(piano: PianoRicostituzione) -> None:
    """Raise ``ValueError`` unless each way of ``piano`` really restores the target ratio."""
    richiedi(raggiunge_obiettivo(piano.patrimonio + piano.aumento, piano.rwa, piano.obiettivo),
             "the capital increase does not restore the target ratio")
    richiedi(raggiunge_obiettivo(piano.patrimonio, piano.rwa_ridotti, piano.obiettivo),
             "the RWA reduction does not restore the target ratio")
    richiedi(raggiunge_obiettivo(piano.patrimonio_misto, piano.rwa_misti, piano.obiettivo),
             "the mixed way does not restore the target ratio")


def controlli(iniziale: PosizioneCapitale, dopo: PosizioneCapitale) -> None:
    """Fail loudly if a statement the trace or the solutions rely on does not hold."""
    soglia = f"{SOGLIA_PRIMO_PILASTRO * PERCENT:.0f}%"
    richiedi(iniziale.tcr > TCR_P2G > TCR_MINIMO > SOGLIA_PRIMO_PILASTRO,
             f"the initial ratio must sit above the P2G level, the minimum and the {soglia}")
    richiedi(TCR_MINIMO < dopo.tcr < TCR_P2G,
             "after the write-down the ratio must stay above the minimum and below the P2G level")
    richiedi(dopo.tcr > SOGLIA_PRIMO_PILASTRO,
             f"the {soglia} reading of the finance director must look reassuring")
    richiedi(0 < dopo.libero_milioni < RETTIFICHE,
             "the cushion left must be positive and smaller than the loss just absorbed")


def main() -> None:
    """Print every figure of the appello and check the statements the solutions rely on."""
    iniziale = posizione_capitale(PATRIMONIO_VIGILANZA, RWA)
    dopo = posizione_capitale(patrimonio_dopo_rettifiche(PATRIMONIO_VIGILANZA, RETTIFICHE), RWA)
    piano = piano_ricostituzione(dopo.patrimonio, RWA, iniziale.tcr, AUMENTO_MISTO)
    stampa_situazione_iniziale(iniziale)
    stampa_dopo_le_rettifiche(dopo)
    stampa_ricostituzione(piano)
    controlli(iniziale, dopo)
    controlli_ricostituzione(piano)
    print("controlli superati")


if __name__ == "__main__":
    main()
