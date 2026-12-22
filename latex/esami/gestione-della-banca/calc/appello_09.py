"""Calculations and key checks behind the Gestione della Banca simulated exam 09.

Only T.3 has numbers: the shares of the AIPB 2016 survey of private bankers (GDB 05) that its
options quote or add up, and the averages they report. Every figure the solutions quote is
printed here and the solutions copy the output. The script then reads the trace and checks the
five multiple-choice questions: four distinct alternatives of similar length, the right one never
the longest, and the key letters equal to those of the plan. A.1, A.2, T.1, T.2, T.4 and T.5 are
about content only.

Run with the plugin launcher: ``studio-python appello_09.py``. The script writes no file.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Tuple

CODIFICA = "utf-8"
CARTELLA_ESAME = Path(__file__).resolve().parent.parent
FILE_TRACCIA = CARTELLA_ESAME / "src" / "GDB_Esame_Simulato_09.md"
FILE_PIANO = CARTELLA_ESAME / "piano" / "appello-09.json"

LETTERA_T1 = "C"
LETTERA_T2 = "A"
LETTERA_T3 = "B"
LETTERA_T4 = "D"
LETTERA_T5 = "C"
CHIAVE_TEST = {
    "T.1": LETTERA_T1,
    "T.2": LETTERA_T2,
    "T.3": LETTERA_T3,
    "T.4": LETTERA_T4,
    "T.5": LETTERA_T5,
}
LETTERE_ALTERNATIVE = ("A", "B", "C", "D")

# T.3: AIPB 2016 survey (GDB 05), shares in percent. Each class is (label, lowest value in the
# class, share). The age shares add up to 101 in the source because of rounding.
CLASSI_ETA = (
    ("meno di 30 anni", 0, 1),
    ("da 31 a 40 anni", 31, 13),
    ("da 41 a 50 anni", 41, 40),
    ("da 51 a 60 anni", 51, 38),
    ("oltre 60 anni", 61, 9),
)
CLASSI_ANZIANITA = (
    ("20 anni o più", 20, 36),
    ("da 16 a 19 anni", 16, 27),
    ("da 10 a 15 anni", 10, 25),
    ("da 6 a 9 anni", 6, 8),
    ("da 3 a 5 anni", 3, 3),
    ("da 1 a 2 anni", 1, 1),
    ("meno di 1 anno", 0, 0),
)
RUOLI_PROVENIENZA = {
    "gestore affluent": 29,
    "altro": 22,
    "direttore di filiale": 20,
    "addetto titoli": 16,
    "gestore retail": 5,
    "SGR asset manager": 4,
    "assistente-gestore": 3,
    "gestore PMI e corporate": 1,
    "agente assicurativo": 1,
}
NUCLEI_MEDI = 79
PORTAFOGLIO_MEDIO_MILIONI = 73

RUOLO_DICHIARATO_T3_A = "direttore di filiale"
ANNI_ANZIANITA_MINIMI = 16
QUOTA_ANZIANITA_T3_B = 63
ETA_SOGLIA_ANNI = 50
QUOTA_OLTRE_ETA_T3_C = 38
NUCLEI_DICHIARATI_T3_D = 73

# Alternatives whose lengths differ more than this hand the answer to a reader who counts words.
RAPPORTO_MASSIMO_PAROLE = 1.5

BLOCCO_DOMANDA = re.compile(
    r'^::::: \{\.callout kind="question" heading="(?P<id>T\.\d)"\}\n(?P<corpo>.*?)\n:::::$',
    re.MULTILINE | re.DOTALL,
)
RIGA_ALTERNATIVA = re.compile(r"^(?P<lettera>[A-D])\.  (?P<testo>\S.*)$", re.MULTILINE)

Alternative = Dict[str, str]


@dataclass(frozen=True)
class Affermazione:
    """One option of T.3.

    Attributes:
        dichiarato: The value or role the option states.
        reale: The value or role the survey data give for the same question.
    """

    dichiarato: object
    reale: object

    @property
    def vera(self) -> bool:
        """Return whether the option states what the data give."""
        return self.dichiarato == self.reale


def quota_anzianita_minima(anni: int) -> int:
    """Return the percentage of private bankers with at least ``anni`` years in the role."""
    return sum(quota for _, minimo, quota in CLASSI_ANZIANITA if minimo >= anni)


def quota_eta_oltre(anni: int) -> int:
    """Return the percentage of private bankers older than ``anni`` years."""
    return sum(quota for _, minimo, quota in CLASSI_ETA if minimo > anni)


def ruolo_piu_indicato() -> str:
    """Return the role of origin that the largest share of private bankers comes from."""
    return max(RUOLI_PROVENIENZA, key=RUOLI_PROVENIENZA.get)


def affermazioni_t3() -> Tuple[Affermazione, ...]:
    """Return the four options of T.3, in the order of the trace, with the data behind each."""
    return (
        Affermazione(RUOLO_DICHIARATO_T3_A, ruolo_piu_indicato()),
        Affermazione(QUOTA_ANZIANITA_T3_B, quota_anzianita_minima(ANNI_ANZIANITA_MINIMI)),
        Affermazione(QUOTA_OLTRE_ETA_T3_C, quota_eta_oltre(ETA_SOGLIA_ANNI)),
        Affermazione(NUCLEI_DICHIARATI_T3_D, NUCLEI_MEDI),
    )


def leggi_alternative(traccia: str) -> Dict[str, Alternative]:
    """Return ``{question id: {letter: text}}`` for the multiple-choice blocks of the trace."""
    domande: Dict[str, Alternative] = {}
    for blocco in BLOCCO_DOMANDA.finditer(traccia):
        righe = RIGA_ALTERNATIVA.finditer(blocco["corpo"])
        domande[blocco["id"]] = {riga["lettera"]: riga["testo"] for riga in righe}
    return domande


def stampa_t3(affermazioni: Tuple[Affermazione, ...]) -> None:
    """Print the T.3 survey figures that the options quote and what each option states."""
    anzianita = sum(quota for _, _, quota in CLASSI_ANZIANITA)
    eta = sum(quota for _, _, quota in CLASSI_ETA)
    primo_ruolo = ruolo_piu_indicato()
    print("T.3  private banker, dati AIPB 2016 (percentuali)")
    print(f"  anzianita': somma delle classi {anzianita}; "
          f"almeno {ANNI_ANZIANITA_MINIMI} anni = {quota_anzianita_minima(ANNI_ANZIANITA_MINIMI)}")
    print(f"  eta': somma delle classi {eta}; "
          f"oltre {ETA_SOGLIA_ANNI} anni = {quota_eta_oltre(ETA_SOGLIA_ANNI)}")
    print(f"  ruolo di provenienza piu' indicato: {primo_ruolo} "
          f"({RUOLI_PROVENIENZA[primo_ruolo]}%), "
          f"{RUOLO_DICHIARATO_T3_A} {RUOLI_PROVENIENZA[RUOLO_DICHIARATO_T3_A]}%")
    print(f"  nuclei medi {NUCLEI_MEDI}, portafoglio medio {PORTAFOGLIO_MEDIO_MILIONI} milioni")
    for lettera, affermazione in zip(LETTERE_ALTERNATIVE, affermazioni):
        print(f"  {lettera}: dichiarato {affermazione.dichiarato}, "
              f"dai dati {affermazione.reale}, vera = {affermazione.vera}")


def stampa_alternative(domande: Dict[str, Alternative]) -> None:
    """Print the word count of every alternative of every multiple-choice question."""
    print("Lunghezza delle alternative (parole)")
    for identificativo, alternative in domande.items():
        conteggi = ", ".join(
            f"{lettera} {len(testo.split())}" for lettera, testo in alternative.items()
        )
        print(f"  {identificativo} (chiave {CHIAVE_TEST.get(identificativo)}): {conteggi}")


def controlla_t3(affermazioni: Tuple[Affermazione, ...]) -> None:
    """Raise unless exactly one option of T.3 is true and it is the one of the key."""
    vere = [lettera for lettera, a in zip(LETTERE_ALTERNATIVE, affermazioni) if a.vera]
    if vere != [LETTERA_T3]:
        raise ValueError(f"T.3: the options the data confirm are {vere}, the key is {LETTERA_T3}")


def controlla_domanda(identificativo: str, alternative: Alternative, lettera_giusta: str) -> None:
    """Raise if a question breaks the rules of a well-built multiple-choice item.

    Args:
        identificativo: Id of the question, used in the error messages.
        alternative: The options of the question as ``{letter: text}``.
        lettera_giusta: The letter of the right option.
    """
    if list(alternative) != list(LETTERE_ALTERNATIVE):
        raise ValueError(f"{identificativo}: the letters found are {list(alternative)}")
    if len(set(alternative.values())) != len(alternative):
        raise ValueError(f"{identificativo}: two alternatives have the same text")
    parole = {lettera: len(testo.split()) for lettera, testo in alternative.items()}
    if max(parole.values()) / min(parole.values()) > RAPPORTO_MASSIMO_PAROLE:
        raise ValueError(f"{identificativo}: the alternatives differ too much in length {parole}")
    altre = [conteggio for lettera, conteggio in parole.items() if lettera != lettera_giusta]
    if parole[lettera_giusta] > max(altre):
        raise ValueError(f"{identificativo}: the right alternative is the longest {parole}")


def controlla_alternative(domande: Dict[str, Alternative]) -> None:
    """Raise unless the trace has every multiple-choice question and each one is well built."""
    for identificativo, lettera in CHIAVE_TEST.items():
        if identificativo not in domande:
            raise ValueError(f"{identificativo}: the question is missing from the trace")
        controlla_domanda(identificativo, domande[identificativo], lettera)


def controlla_piano() -> None:
    """Raise unless the key letters of the plan are those this script checks."""
    piano = json.loads(FILE_PIANO.read_text(encoding=CODIFICA))
    chiavi = {
        domanda["id"]: domanda.get("chiave", {}).get("valore") for domanda in piano["domande"]
    }
    for identificativo, lettera in CHIAVE_TEST.items():
        trovata = chiavi.get(identificativo)
        if trovata != lettera:
            raise ValueError(f"{identificativo}: the plan has {trovata}, not {lettera}")


def main() -> None:
    """Print every figure of the appello and check the key of the multiple-choice questions."""
    affermazioni = affermazioni_t3()
    stampa_t3(affermazioni)
    controlla_t3(affermazioni)
    domande = leggi_alternative(FILE_TRACCIA.read_text(encoding=CODIFICA))
    stampa_alternative(domande)
    controlla_alternative(domande)
    controlla_piano()
    print("controlli superati")


if __name__ == "__main__":
    main()
