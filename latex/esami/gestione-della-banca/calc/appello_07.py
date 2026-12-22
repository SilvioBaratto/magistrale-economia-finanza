"""Checks behind the Gestione della Banca simulated exam 07.

The appello has no numeric question: A.1 and A.2 are open, T.1-T.5 are multiple choice on the
content of the notes. What a script can still verify is the key. Each option of a multiple-choice
question is reduced to the statements it makes, each statement is compared with what the notes say,
and exactly one option, the one of the key, may hold only true statements. The script also checks
that the key letters match the plan, that the four options of a question make different statements
and that, as the trace prints them, the right option is not the longest and no option is out of
proportion with the others.

Run with the plugin launcher: ``studio-python appello_07.py``. The script writes no file.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, FrozenSet, List, Tuple

CODIFICA = "utf-8"
CARTELLA_CORSO = Path(__file__).resolve().parent.parent
PERCORSO_TRACCIA = CARTELLA_CORSO / "src" / "GDB_Esame_Simulato_07.md"
PERCORSO_PIANO = CARTELLA_CORSO / "piano" / "appello-07.json"
LETTERE = ("A", "B", "C", "D")
NUMERO_OPZIONI = len(LETTERE)
RAPPORTO_MASSIMO_LUNGHEZZE = 1.6
ESITO_VERA = "vera"
ESITO_FALSA = "falsa"
MESSAGGIO_FINALE = "controlli superati"
TIPO_MULTIPLA = "multipla"
CAMPO_DOMANDE = "domande"
CAMPO_ID = "id"
CAMPO_TIPO = "tipo"
CAMPO_CHIAVE = "chiave"
CAMPO_VALORE = "valore"
INTESTAZIONE_DOMANDA = re.compile(r'heading="(?P<id>T\.\d)"')
RIGA_OPZIONE = re.compile(r"^(?P<lettera>[A-D])\.  (?P<testo>\S.*)$")

Fatti = Dict[str, FrozenSet[str]]


@dataclass(frozen=True)
class Affermazione:
    """One statement an option makes: a subject and the value the option gives it."""

    argomento: str
    valore: str


Opzione = Tuple[Affermazione, ...]


@dataclass(frozen=True)
class Domanda:
    """A multiple-choice question reduced to what the notes say and what each option claims.

    Attributes:
        identificativo: Question id, as in the trace and in the plan.
        lettera: Letter of the right option.
        fatti: For each subject, the values the notes accept.
        opzioni: The statements of each option, in the order of ``LETTERE``.
    """

    identificativo: str
    lettera: str
    fatti: Fatti
    opzioni: Tuple[Opzione, ...]


# T.1: a commercial-name account offered to a craftsman with a sole proprietorship.
ID_T1 = "T.1"
LETTERA_T1 = "C"
NATURA_CONTO = "natura del conto con nome commerciale"
SEGMENTO_ARTIGIANO = "segmento dell'artigiano con ditta individuale"
QUADRANTE_POE = "quadrante dei POE nella matrice"
QUADRANTE_SMALL_BUSINESS = "quadrante dello small business nella matrice"
VERSIONE_CONTO_CORRENTE = "versione del conto corrente"
PRODOTTO_DISTINTO = "prodotto distinto dal conto corrente"
SEGMENTO_POE = "POE"
SEGMENTO_SMALL_BUSINESS = "small business"
BASSO_BASSA = "potenziale basso, personalizzazione bassa"
ALTO_ALTA = "potenziale alto, personalizzazione alta"
ALTO_BASSA = "potenziale alto, personalizzazione bassa"
FATTI_T1: Fatti = {
    NATURA_CONTO: frozenset({VERSIONE_CONTO_CORRENTE}),
    SEGMENTO_ARTIGIANO: frozenset({SEGMENTO_POE}),
    QUADRANTE_POE: frozenset({BASSO_BASSA}),
    QUADRANTE_SMALL_BUSINESS: frozenset({ALTO_ALTA}),
}
OPZIONI_T1: Tuple[Opzione, ...] = (
    (
        Affermazione(NATURA_CONTO, PRODOTTO_DISTINTO),
        Affermazione(SEGMENTO_ARTIGIANO, SEGMENTO_POE),
        Affermazione(QUADRANTE_POE, BASSO_BASSA),
    ),
    (
        Affermazione(NATURA_CONTO, VERSIONE_CONTO_CORRENTE),
        Affermazione(SEGMENTO_ARTIGIANO, SEGMENTO_SMALL_BUSINESS),
        Affermazione(QUADRANTE_SMALL_BUSINESS, ALTO_ALTA),
    ),
    (
        Affermazione(NATURA_CONTO, VERSIONE_CONTO_CORRENTE),
        Affermazione(SEGMENTO_ARTIGIANO, SEGMENTO_POE),
        Affermazione(QUADRANTE_POE, BASSO_BASSA),
    ),
    (
        Affermazione(NATURA_CONTO, PRODOTTO_DISTINTO),
        Affermazione(SEGMENTO_ARTIGIANO, SEGMENTO_POE),
        Affermazione(QUADRANTE_POE, ALTO_BASSA),
    ),
)

# T.2: the ten points of the Retail Banking Trends Report 2023 and the first two lessons learned.
ID_T2 = "T.2"
LETTERA_T2 = "A"
PUNTO_RAPPORTO = "punto del Retail Banking Trends Report 2023"
PRIMA_LEZIONE = "natura della pressione competitiva"
SECONDA_LEZIONE = "natura della risposta delle banche commerciali"
FINTECH_MATURE = "acquisizione di fintech mature"
MIGRAZIONE_CLOUD = "migrazione al cloud"
DATI_SINTETICI = "dati sintetici"
VALUTE_DIGITALI = "valute digitali delle banche centrali"
REGOLAMENTAZIONE_BIG_TECH = "maggiore regolamentazione dei giganti tecnologici"
PRESSIONE_STRUTTURALE = "strutturale"
PRESSIONE_TEMPORANEA = "temporanea"
RISPOSTA_NON_COSMETICA = "non cosmetica"
RISPOSTA_COSMETICA = "cosmetica, limitata all'interfaccia"
DIECI_PUNTI = frozenset({
    "filiali intelligenti e banca esperienziale",
    FINTECH_MATURE,
    "sostenibilita' ed economia circolare",
    "esperienza cliente e finanza embedded",
    "consulenza per il benessere finanziario",
    "analisi dei dati per la centralita' del cliente",
    "identita' digitale",
    MIGRAZIONE_CLOUD,
    DATI_SINTETICI,
    "finanza decentralizzata",
})
FATTI_T2: Fatti = {
    PUNTO_RAPPORTO: DIECI_PUNTI,
    PRIMA_LEZIONE: frozenset({PRESSIONE_STRUTTURALE}),
    SECONDA_LEZIONE: frozenset({RISPOSTA_NON_COSMETICA}),
}
OPZIONI_T2: Tuple[Opzione, ...] = (
    (
        Affermazione(PUNTO_RAPPORTO, FINTECH_MATURE),
        Affermazione(PUNTO_RAPPORTO, MIGRAZIONE_CLOUD),
        Affermazione(PUNTO_RAPPORTO, DATI_SINTETICI),
    ),
    (
        Affermazione(PUNTO_RAPPORTO, VALUTE_DIGITALI),
        Affermazione(PUNTO_RAPPORTO, REGOLAMENTAZIONE_BIG_TECH),
    ),
    (Affermazione(PRIMA_LEZIONE, PRESSIONE_TEMPORANEA),),
    (Affermazione(SECONDA_LEZIONE, RISPOSTA_COSMETICA),),
)

# T.3: digitalization and forward looking analysis in the corporate bank.
ID_T3 = "T.3"
LETTERA_T3 = "D"
COSA_ANTICIPA = "che cosa anticipa l'analisi forward looking"
DATI_DEL_SISTEMA = "dati usati dal sistema"
EFFETTO_SULLA_RELAZIONE = "effetto sulla relazione con il cliente"
FINALITA_DEL_SISTEMA = "finalita' dell'analisi"
RISCHIO_O_OPPORTUNITA = "rischio o opportunita' prima che compaiano nei bilanci"
FLUSSI_IN_TEMPO_REALE = "flussi di cassa in tempo reale"
DATI_DI_SETTORE = "dati di settore"
BILANCI_PIU_FREQUENTI = "bilanci storici analizzati con maggiore frequenza"
RELAZIONE_PIU_INFORMATIVA = "relazione resa piu' informativa, tempestiva e predittiva"
RELAZIONE_SUPERFLUA = "relazione resa superflua"
MINORE_RISCHIO_DI_CREDITO = "riduzione del rischio di credito"
MIGLIORE_STRATEGIA_OFFERTA = "miglioramento della strategia di offerta"
NESSUNA_STRATEGIA_OFFERTA = "nessun miglioramento della strategia di offerta"
FATTI_T3: Fatti = {
    COSA_ANTICIPA: frozenset({RISCHIO_O_OPPORTUNITA}),
    DATI_DEL_SISTEMA: frozenset({FLUSSI_IN_TEMPO_REALE, DATI_DI_SETTORE}),
    EFFETTO_SULLA_RELAZIONE: frozenset({RELAZIONE_PIU_INFORMATIVA}),
    FINALITA_DEL_SISTEMA: frozenset({MINORE_RISCHIO_DI_CREDITO, MIGLIORE_STRATEGIA_OFFERTA}),
}
OPZIONI_T3: Tuple[Opzione, ...] = (
    (Affermazione(EFFETTO_SULLA_RELAZIONE, RELAZIONE_SUPERFLUA),),
    (
        Affermazione(FINALITA_DEL_SISTEMA, MINORE_RISCHIO_DI_CREDITO),
        Affermazione(FINALITA_DEL_SISTEMA, NESSUNA_STRATEGIA_OFFERTA),
    ),
    (
        Affermazione(DATI_DEL_SISTEMA, BILANCI_PIU_FREQUENTI),
        Affermazione(DATI_DEL_SISTEMA, DATI_DI_SETTORE),
    ),
    (
        Affermazione(COSA_ANTICIPA, RISCHIO_O_OPPORTUNITA),
        Affermazione(DATI_DEL_SISTEMA, FLUSSI_IN_TEMPO_REALE),
        Affermazione(DATI_DEL_SISTEMA, DATI_DI_SETTORE),
    ),
)

# T.4: threshold, origin and Italian model of private banking.
ID_T4 = "T.4"
LETTERA_T4 = "B"
SOGLIA_UN_MILIONE = "valore della soglia di un milione di dollari"
ORIGINE_PRIVATE = "luogo di origine del private banking"
LUOGO_WEALTH_MANAGEMENT = "luogo dell'evoluzione verso il wealth management"
ESITO_SOGLIE_ITALIA = "esito delle soglie di accesso abbassate in Italia"
EFFETTO_CARENZA = "effetto della carenza di professionalita' consolidata in Italia"
SOGLIA_CONVENZIONALE = "convenzionale: conta la complessita' dei bisogni"
SOGLIA_NETTA = "netta: conta l'ammontare del patrimonio"
BANCHE_SVIZZERE = "banche svizzere"
CONTESTO_ANGLOSASSONE = "contesto anglosassone"
SERVIZIO_POCO_DIFFERENZIATO = "servizio poco differenziato da quello per l'affluent"
ORIENTAMENTO_AI_PRODOTTI = "orientamento ai prodotti"
ORIENTAMENTO_ALLA_CONSULENZA = "orientamento alla consulenza"
FATTI_T4: Fatti = {
    SOGLIA_UN_MILIONE: frozenset({SOGLIA_CONVENZIONALE}),
    ORIGINE_PRIVATE: frozenset({BANCHE_SVIZZERE}),
    LUOGO_WEALTH_MANAGEMENT: frozenset({CONTESTO_ANGLOSASSONE}),
    ESITO_SOGLIE_ITALIA: frozenset({SERVIZIO_POCO_DIFFERENZIATO}),
    EFFETTO_CARENZA: frozenset({ORIENTAMENTO_AI_PRODOTTI}),
}
OPZIONI_T4: Tuple[Opzione, ...] = (
    (Affermazione(SOGLIA_UN_MILIONE, SOGLIA_NETTA),),
    (Affermazione(ESITO_SOGLIE_ITALIA, SERVIZIO_POCO_DIFFERENZIATO),),
    (
        Affermazione(ORIGINE_PRIVATE, CONTESTO_ANGLOSASSONE),
        Affermazione(LUOGO_WEALTH_MANAGEMENT, BANCHE_SVIZZERE),
    ),
    (Affermazione(EFFETTO_CARENZA, ORIENTAMENTO_ALLA_CONSULENZA),),
)

# T.5: who issues what in European and Italian supervision.
ID_T5 = "T.5"
LETTERA_T5 = "C"
TRE_AUTORITA_EUROPEE = "autorita' europee principali di vigilanza finanziaria"
VALORE_LINEE_GUIDA = "valore legale delle linee guida dell'EBA"
VIGILANZA_SIGNIFICATIVE = "vigilanza diretta sulle banche significative"
VIGILANZA_MENO_SIGNIFICATIVE = "vigilanza microprudenziale diretta sulle meno significative"
LICENZE_BANCARIE = "chi concede o ritira le licenze bancarie nell'SSM"
ESMA = "ESMA"
EIOPA = "EIOPA"
EBA = "EBA"
ESRB = "ESRB"
NESSUN_VALORE_LEGALE = "nessun valore legale"
VALORE_LEGALE = "valore legale"
BCE = "BCE"
BANCA_D_ITALIA = "Banca d'Italia"
FATTI_T5: Fatti = {
    TRE_AUTORITA_EUROPEE: frozenset({ESMA, EIOPA, EBA}),
    VALORE_LINEE_GUIDA: frozenset({NESSUN_VALORE_LEGALE}),
    VIGILANZA_SIGNIFICATIVE: frozenset({BCE}),
    VIGILANZA_MENO_SIGNIFICATIVE: frozenset({BANCA_D_ITALIA}),
    LICENZE_BANCARIE: frozenset({BCE}),
}
OPZIONI_T5: Tuple[Opzione, ...] = (
    (Affermazione(TRE_AUTORITA_EUROPEE, ESRB),),
    (Affermazione(VALORE_LINEE_GUIDA, VALORE_LEGALE),),
    (
        Affermazione(VIGILANZA_SIGNIFICATIVE, BCE),
        Affermazione(VIGILANZA_MENO_SIGNIFICATIVE, BANCA_D_ITALIA),
    ),
    (Affermazione(LICENZE_BANCARIE, EBA),),
)

DOMANDE = (
    Domanda(ID_T1, LETTERA_T1, FATTI_T1, OPZIONI_T1),
    Domanda(ID_T2, LETTERA_T2, FATTI_T2, OPZIONI_T2),
    Domanda(ID_T3, LETTERA_T3, FATTI_T3, OPZIONI_T3),
    Domanda(ID_T4, LETTERA_T4, FATTI_T4, OPZIONI_T4),
    Domanda(ID_T5, LETTERA_T5, FATTI_T5, OPZIONI_T5),
)


def affermazione_vera(affermazione: Affermazione, fatti: Fatti) -> bool:
    """Return whether the notes accept the value the statement gives to its subject.

    Raises:
        ValueError: If the notes table has no entry for the subject, which is a typo in the data.
    """
    if affermazione.argomento not in fatti:
        raise ValueError(f"no fact of the notes for the subject: {affermazione.argomento}")
    return affermazione.valore in fatti[affermazione.argomento]


def affermazioni_false(opzione: Opzione, fatti: Fatti) -> List[Affermazione]:
    """Return the statements of one option that the notes do not support."""
    return [
        affermazione for affermazione in opzione if not affermazione_vera(affermazione, fatti)
    ]


def opzioni_vere(domanda: Domanda) -> List[str]:
    """Return the letters of the options whose statements are all true."""
    return [
        lettera
        for lettera, opzione in zip(LETTERE, domanda.opzioni)
        if not affermazioni_false(opzione, domanda.fatti)
    ]


def stampa_domanda(domanda: Domanda) -> None:
    """Print each option of the question as true or false, with the statements that fail."""
    print(f"{domanda.identificativo}  chiave {domanda.lettera}")
    for lettera, opzione in zip(LETTERE, domanda.opzioni):
        false = affermazioni_false(opzione, domanda.fatti)
        print(f"  {lettera}: {ESITO_FALSA if false else ESITO_VERA}")
        for affermazione in false:
            print(f"      contro le note: {affermazione.argomento} = {affermazione.valore}")


def controlla_domanda(domanda: Domanda) -> None:
    """Raise unless the question has four distinct options and exactly one, the keyed one, holds."""
    if len(domanda.opzioni) != NUMERO_OPZIONI:
        raise ValueError(f"{domanda.identificativo}: the options must be {NUMERO_OPZIONI}")
    vere = opzioni_vere(domanda)
    if vere != [domanda.lettera]:
        raise ValueError(f"{domanda.identificativo}: the options that hold are {vere}")
    if len(set(domanda.opzioni)) != NUMERO_OPZIONI:
        raise ValueError(f"{domanda.identificativo}: two options make the same statements")


def leggi_lettere_piano(percorso: Path) -> Dict[str, str]:
    """Return the key letter the plan file gives to each multiple-choice question id."""
    piano = json.loads(percorso.read_text(encoding=CODIFICA))
    return {
        voce_piano[CAMPO_ID]: voce_piano[CAMPO_CHIAVE][CAMPO_VALORE]
        for voce_piano in piano[CAMPO_DOMANDE]
        if voce_piano[CAMPO_TIPO] == TIPO_MULTIPLA
    }


def controlla_piano(lettere_piano: Dict[str, str]) -> None:
    """Raise if a key letter of this script differs from the one of the plan."""
    for domanda in DOMANDE:
        if lettere_piano.get(domanda.identificativo) != domanda.lettera:
            raise ValueError(f"{domanda.identificativo}: the plan has a different key letter")


def leggi_lunghezze(percorso: Path) -> Dict[str, Dict[str, int]]:
    """Return, for each question id of the trace, the word count of each option as printed."""
    parole: Dict[str, Dict[str, int]] = {}
    corrente = ""
    for riga in percorso.read_text(encoding=CODIFICA).splitlines():
        intestazione = INTESTAZIONE_DOMANDA.search(riga)
        if intestazione:
            corrente = intestazione["id"]
            continue
        opzione = RIGA_OPZIONE.match(riga)
        if opzione and corrente:
            parole.setdefault(corrente, {})[opzione["lettera"]] = len(opzione["testo"].split())
    return parole


def stampa_lunghezze(parole: Dict[str, Dict[str, int]]) -> None:
    """Print the word count of each option of every question that the trace prints."""
    for domanda in DOMANDE:
        conteggi = parole.get(domanda.identificativo, {})
        print(f"  {domanda.identificativo} parole per alternativa: {conteggi}")


def controlla_lunghezze(parole: Dict[str, Dict[str, int]]) -> None:
    """Raise if the right option is the longest or the options differ too much in length."""
    for domanda in DOMANDE:
        conteggi = parole.get(domanda.identificativo, {})
        if tuple(sorted(conteggi)) != LETTERE:
            raise ValueError(f"{domanda.identificativo}: the trace does not print four options")
        if conteggi[domanda.lettera] >= max(conteggi.values()):
            raise ValueError(f"{domanda.identificativo}: the right option is the longest")
        if max(conteggi.values()) / min(conteggi.values()) > RAPPORTO_MASSIMO_LUNGHEZZE:
            raise ValueError(f"{domanda.identificativo}: the options differ too much in length")


def main() -> None:
    """Print the truth of every option and check the key, the plan and the option lengths."""
    for domanda in DOMANDE:
        stampa_domanda(domanda)
        controlla_domanda(domanda)
    controlla_piano(leggi_lettere_piano(PERCORSO_PIANO))
    parole = leggi_lunghezze(PERCORSO_TRACCIA)
    stampa_lunghezze(parole)
    controlla_lunghezze(parole)
    print(MESSAGGIO_FINALE)


if __name__ == "__main__":
    main()
