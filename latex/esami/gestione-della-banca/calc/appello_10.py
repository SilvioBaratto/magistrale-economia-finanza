"""Checks behind the Gestione della Banca simulated exam 10.

The appello has no numeric question: A.1 and A.2 are open, T.1-T.5 are multiple choice on the
content of the notes. What a script can still verify is the key. Each option of a multiple-choice
question is reduced to the statements it makes, each statement is compared with what the notes say,
and exactly one option, the one of the key, may hold only true statements. The script also checks
that the key matches the plan (a letter for each multiple-choice question, a text for each open
one), that the four options of a question make different statements and that, as the trace prints
them, the right option is not the longest, no option is out of proportion with the others and no
option is made wrong by an absolute word.

Run with the plugin launcher: ``studio-python appello_10.py``. The script writes no file.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, FrozenSet, List, Tuple

CODIFICA = "utf-8"
CARTELLA_CORSO = Path(__file__).resolve().parent.parent
PERCORSO_TRACCIA = CARTELLA_CORSO / "src" / "GDB_Esame_Simulato_10.md"
PERCORSO_PIANO = CARTELLA_CORSO / "piano" / "appello-10.json"
LETTERE = ("A", "B", "C", "D")
NUMERO_OPZIONI = len(LETTERE)
RAPPORTO_MASSIMO_LUNGHEZZE = 1.6
ESITO_VERA = "vera"
ESITO_FALSA = "falsa"
MESSAGGIO_FINALE = "controlli superati"
TIPO_MULTIPLA = "multipla"
TIPO_CHIAVE_LETTERA = "lettera"
TIPO_CHIAVE_TESTO = "testo"
CAMPO_DOMANDE = "domande"
CAMPO_ID = "id"
CAMPO_TIPO = "tipo"
CAMPO_CHIAVE = "chiave"
CAMPO_VALORE = "valore"
INTESTAZIONE_DOMANDA = re.compile(r'heading="(?P<id>T\.\d)"')
RIGA_OPZIONE = re.compile(r"^(?P<lettera>[A-D])\.  (?P<testo>\S.*)$")
# A wrong option must not be wrong only because it says "always", "never" or "only".
PAROLE_ASSOLUTE = re.compile(r"\b(sempre|mai|soltanto|esclusivamente)\b", re.IGNORECASE)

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


@dataclass(frozen=True)
class VocePiano:
    """What the plan says about one question: its kind and the kind and value of its key."""

    identificativo: str
    tipo_domanda: str
    tipo_chiave: str
    valore: str


@dataclass(frozen=True)
class OpzioneTraccia:
    """One option as the trace prints it."""

    identificativo: str
    lettera: str
    testo: str

    @property
    def parole(self) -> int:
        """Return the number of words of the option."""
        return len(self.testo.split())


# Options of T.1: selection and monitoring of a borrower, and a guarantee issued for the same firm.
ID_T1 = "T.1"
LETTERA_T1 = "C"
ESAME_DEL_PROGETTO = "nome dell'esame del progetto prima del finanziamento"
CONTROLLO_SUCCESSIVO = "nome del controllo del debitore dopo l'erogazione"
NATURA_FIDEIUSSIONE = "natura della fideiussione"
POSTO_FIDEIUSSIONE = "posto della fideiussione nel bilancio"
SELEZIONE_EX_ANTE = "selezione, ex ante"
SELEZIONE_EX_POST = "selezione, ex post"
MONITORAGGIO_EX_ANTE = "monitoraggio, ex ante"
MONITORAGGIO_EX_POST = "monitoraggio, ex post"
CREDITO_DI_FIRMA = "credito di firma"
SERVIZIO_A_COMMISSIONE = "servizio a commissione"
FUORI_DALLO_STATO_PATRIMONIALE = "fuori dallo stato patrimoniale"
TRA_I_PRESTITI_DELL_ATTIVO = "tra i prestiti alla clientela dell'attivo"
FATTI_T1: Fatti = {
    ESAME_DEL_PROGETTO: frozenset({SELEZIONE_EX_ANTE}),
    CONTROLLO_SUCCESSIVO: frozenset({MONITORAGGIO_EX_POST}),
    NATURA_FIDEIUSSIONE: frozenset({CREDITO_DI_FIRMA}),
    POSTO_FIDEIUSSIONE: frozenset({FUORI_DALLO_STATO_PATRIMONIALE}),
}
OPZIONI_T1: Tuple[Opzione, ...] = (
    (
        Affermazione(CONTROLLO_SUCCESSIVO, SELEZIONE_EX_POST),
        Affermazione(NATURA_FIDEIUSSIONE, CREDITO_DI_FIRMA),
        Affermazione(POSTO_FIDEIUSSIONE, FUORI_DALLO_STATO_PATRIMONIALE),
    ),
    (
        Affermazione(ESAME_DEL_PROGETTO, MONITORAGGIO_EX_ANTE),
        Affermazione(NATURA_FIDEIUSSIONE, SERVIZIO_A_COMMISSIONE),
        Affermazione(POSTO_FIDEIUSSIONE, FUORI_DALLO_STATO_PATRIMONIALE),
    ),
    (
        Affermazione(ESAME_DEL_PROGETTO, SELEZIONE_EX_ANTE),
        Affermazione(NATURA_FIDEIUSSIONE, CREDITO_DI_FIRMA),
        Affermazione(POSTO_FIDEIUSSIONE, FUORI_DALLO_STATO_PATRIMONIALE),
    ),
    (
        Affermazione(ESAME_DEL_PROGETTO, SELEZIONE_EX_ANTE),
        Affermazione(POSTO_FIDEIUSSIONE, TRA_I_PRESTITI_DELL_ATTIVO),
    ),
)

# Options of T.2: the three trends and the hypothetical scenarios of the retail banking chapter.
ID_T2 = "T.2"
LETTERA_T2 = "D"
FINANZA_INTEGRATA = "andamento della finanza integrata tra le tendenze"
COMPLIANCE_NEL_QUARTO = "effetto della compliance nello scenario sui regolatori"
RELAZIONI_NEL_PRIMO = "chi gestisce le relazioni con i clienti nello scenario sul front-end"
RACCOLTA_NEL_QUINTO = "ruolo della raccolta bancaria nello scenario sulle valute digitali"
CRESCE = "cresce"
DECLINA = "declina"
VANTAGGIO_COMPETITIVO = "vantaggio competitivo"
SVANTAGGIO_COMPETITIVO = "svantaggio competitivo"
AZIENDE_TECNOLOGICHE = "aziende tecnologiche"
BANCHE = "banche"
RIDIMENSIONATO = "ridimensionato"
FATTI_T2: Fatti = {
    FINANZA_INTEGRATA: frozenset({CRESCE}),
    COMPLIANCE_NEL_QUARTO: frozenset({VANTAGGIO_COMPETITIVO}),
    RELAZIONI_NEL_PRIMO: frozenset({AZIENDE_TECNOLOGICHE}),
    RACCOLTA_NEL_QUINTO: frozenset({RIDIMENSIONATO}),
}
OPZIONI_T2: Tuple[Opzione, ...] = (
    (Affermazione(FINANZA_INTEGRATA, DECLINA),),
    (Affermazione(COMPLIANCE_NEL_QUARTO, SVANTAGGIO_COMPETITIVO),),
    (Affermazione(RELAZIONI_NEL_PRIMO, BANCHE),),
    (Affermazione(RACCOLTA_NEL_QUINTO, RIDIMENSIONATO),),
)

# Options of T.3: macroprudential supervision and its instruments.
ID_T3 = "T.3"
LETTERA_T3 = "B"
SCOPO_MACROPRUDENZIALE = "scopo della vigilanza macroprudenziale"
ANTICICLICA_IN_CRISI = "andamento della riserva anticiclica nelle fasi di crisi"
STRUMENTI_DEL_SINGOLO = "vigilanza di cui sono strumenti primo pilastro, ICAAP e SREP"
FUNZIONE_DEL_SYRB = "funzione della riserva per i rischi sistemici"
EVITARE_LA_PROPAGAZIONE = "evitare la propagazione della crisi al sistema"
PUO_ESSERE_RIDOTTA = "può essere ridotta"
AUMENTA_IN_CRISI = "aumenta"
MICROPRUDENZIALE = "microprudenziale"
MACROPRUDENZIALE = "macroprudenziale"
RISCHI_STRUTTURALI_O_SISTEMICI = "far fronte a rischi strutturali o sistemici"
ACCUMULO_ANTICICLICO = "accumulo nelle fasi favorevoli per le fasi avverse"
FATTI_T3: Fatti = {
    SCOPO_MACROPRUDENZIALE: frozenset({EVITARE_LA_PROPAGAZIONE}),
    ANTICICLICA_IN_CRISI: frozenset({PUO_ESSERE_RIDOTTA}),
    STRUMENTI_DEL_SINGOLO: frozenset({MICROPRUDENZIALE}),
    FUNZIONE_DEL_SYRB: frozenset({RISCHI_STRUTTURALI_O_SISTEMICI}),
}
OPZIONI_T3: Tuple[Opzione, ...] = (
    (Affermazione(ANTICICLICA_IN_CRISI, AUMENTA_IN_CRISI),),
    (Affermazione(SCOPO_MACROPRUDENZIALE, EVITARE_LA_PROPAGAZIONE),),
    (Affermazione(STRUMENTI_DEL_SINGOLO, MACROPRUDENZIALE),),
    (Affermazione(FUNZIONE_DEL_SYRB, ACCUMULO_ANTICICLICO),),
)

# Options of T.4: internal control system of a bank with the traditional model.
ID_T4 = "T.4"
LETTERA_T4 = "A"
POSIZIONE_COLLEGIO = "posizione del collegio sindacale rispetto alla banca"
POSIZIONE_SOCIETA_DI_REVISIONE = "posizione della società di revisione rispetto alla banca"
ORGANO_DELLA_REVISIONE_LEGALE = "chi svolge la revisione legale dei conti"
POSIZIONE_AUTORITA = "posizione delle autorità di vigilanza rispetto all'SCI"
QUATTRO_OBIETTIVI = "i quattro obiettivi dell'SCI"
INTERNO_E_PARTE_DELL_SCI = "interno e parte integrante dell'SCI"
ESTERNO_ALLA_BANCA = "esterno alla banca"
SOCIETA_DI_REVISIONE = "società di revisione"
COLLEGIO_SINDACALE = "collegio sindacale"
ESTERNE_ALLA_BANCA = "esterne alla banca"
PARTE_DELL_SCI = "parte dell'SCI"
OBIETTIVI_DELLE_NOTE = (
    "salvaguardia, efficacia ed efficienza, affidabilità delle informazioni, conformità"
)
OBIETTIVI_CON_REDDITIVITA = (
    "salvaguardia, efficacia ed efficienza, redditività del capitale, conformità"
)
FATTI_T4: Fatti = {
    POSIZIONE_COLLEGIO: frozenset({INTERNO_E_PARTE_DELL_SCI}),
    POSIZIONE_SOCIETA_DI_REVISIONE: frozenset({ESTERNO_ALLA_BANCA}),
    ORGANO_DELLA_REVISIONE_LEGALE: frozenset({SOCIETA_DI_REVISIONE}),
    POSIZIONE_AUTORITA: frozenset({ESTERNE_ALLA_BANCA}),
    QUATTRO_OBIETTIVI: frozenset({OBIETTIVI_DELLE_NOTE}),
}
OPZIONI_T4: Tuple[Opzione, ...] = (
    (
        Affermazione(POSIZIONE_COLLEGIO, INTERNO_E_PARTE_DELL_SCI),
        Affermazione(ORGANO_DELLA_REVISIONE_LEGALE, SOCIETA_DI_REVISIONE),
        Affermazione(POSIZIONE_SOCIETA_DI_REVISIONE, ESTERNO_ALLA_BANCA),
    ),
    (
        Affermazione(POSIZIONE_COLLEGIO, ESTERNO_ALLA_BANCA),
        Affermazione(ORGANO_DELLA_REVISIONE_LEGALE, COLLEGIO_SINDACALE),
    ),
    (Affermazione(QUATTRO_OBIETTIVI, OBIETTIVI_CON_REDDITIVITA),),
    (Affermazione(POSIZIONE_AUTORITA, PARTE_DELL_SCI),),
)

# Options of T.5: sources and documents of the financial statements of a bank and of a firm.
ID_T5 = "T.5"
LETTERA_T5 = "C"
PRINCIPI_DELLA_BANCA = "principi contabili della banca"
IAS_IFRS_DELL_IMPRESA = "principi IAS/IFRS dell'impresa industriale non quotata"
RENDICONTO_DELLA_BANCA = "rendiconto finanziario tra i documenti del bilancio della banca"
DIRIGENTE_PREPOSTO_DELLA_BANCA = "relazione del Dirigente Preposto nel bilancio della banca quotata"
FONTE_DELL_OBBLIGO_IAS = "fonte dell'obbligo IAS/IFRS delle banche"
FONTE_DELLO_SCHEMA = "fonte dello schema di bilancio delle banche"
IAS_IFRS_PER_OBBLIGO = "IAS/IFRS per obbligo"
PRINCIPI_OIC = "principi OIC"
FACOLTATIVI = "facoltativi"
OBBLIGATORI = "obbligatori"
INCLUSO = "incluso"
ESCLUSO = "escluso"
INCLUSA = "inclusa"
DECRETO_38_2005 = "D.Lgs. 38/2005"
CIRCOLARE_262_2005 = "Circolare 262/2005"
FATTI_T5: Fatti = {
    PRINCIPI_DELLA_BANCA: frozenset({IAS_IFRS_PER_OBBLIGO}),
    IAS_IFRS_DELL_IMPRESA: frozenset({FACOLTATIVI}),
    RENDICONTO_DELLA_BANCA: frozenset({INCLUSO}),
    DIRIGENTE_PREPOSTO_DELLA_BANCA: frozenset({INCLUSA}),
    FONTE_DELL_OBBLIGO_IAS: frozenset({DECRETO_38_2005}),
    FONTE_DELLO_SCHEMA: frozenset({CIRCOLARE_262_2005}),
}
OPZIONI_T5: Tuple[Opzione, ...] = (
    (
        Affermazione(PRINCIPI_DELLA_BANCA, PRINCIPI_OIC),
        Affermazione(IAS_IFRS_DELL_IMPRESA, OBBLIGATORI),
    ),
    (Affermazione(RENDICONTO_DELLA_BANCA, ESCLUSO),),
    (
        Affermazione(DIRIGENTE_PREPOSTO_DELLA_BANCA, INCLUSA),
        Affermazione(IAS_IFRS_DELL_IMPRESA, FACOLTATIVI),
    ),
    (
        Affermazione(FONTE_DELL_OBBLIGO_IAS, CIRCOLARE_262_2005),
        Affermazione(FONTE_DELLO_SCHEMA, DECRETO_38_2005),
    ),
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

    Args:
        affermazione: The statement of one option.
        fatti: The values the notes accept for each subject of the question.

    Returns:
        True when the statement's value is among the accepted ones.

    Raises:
        ValueError: If the table has no entry for the subject, which is a typo in the data.
    """
    if affermazione.argomento not in fatti:
        raise ValueError(f"no fact of the notes for the subject: {affermazione.argomento}")
    return affermazione.valore in fatti[affermazione.argomento]


def affermazioni_false(opzione: Opzione, fatti: Fatti) -> List[Affermazione]:
    """Return the statements of one option that the notes do not support."""
    return [a for a in opzione if not affermazione_vera(a, fatti)]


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


def leggi_piano(percorso: Path) -> List[VocePiano]:
    """Return what the plan says about each of its questions.

    Raises:
        ValueError: If a question has no key or a key that is not a single object.
    """
    voci: List[VocePiano] = []
    for domanda in json.loads(percorso.read_text(encoding=CODIFICA))[CAMPO_DOMANDE]:
        chiave = domanda.get(CAMPO_CHIAVE)
        if not isinstance(chiave, dict):
            raise ValueError(f"{domanda[CAMPO_ID]}: the plan has no key object")
        voci.append(VocePiano(
            domanda[CAMPO_ID], domanda[CAMPO_TIPO], chiave[CAMPO_TIPO], str(chiave[CAMPO_VALORE])
        ))
    return voci


def controlla_piano(voci: List[VocePiano]) -> None:
    """Raise if a letter differs from the plan or an open question has no text key."""
    lettere_piano = {v.identificativo: v.valore for v in voci if v.tipo_domanda == TIPO_MULTIPLA}
    for domanda in DOMANDE:
        if lettere_piano.get(domanda.identificativo) != domanda.lettera:
            raise ValueError(f"{domanda.identificativo}: the plan has a different key letter")
    for voce in voci:
        atteso = TIPO_CHIAVE_LETTERA if voce.tipo_domanda == TIPO_MULTIPLA else TIPO_CHIAVE_TESTO
        if voce.tipo_chiave != atteso or not voce.valore.strip():
            raise ValueError(f"{voce.identificativo}: the plan key must be a non-empty {atteso}")


def leggi_opzioni_traccia(percorso: Path) -> List[OpzioneTraccia]:
    """Return every option of every multiple-choice question as the trace prints it."""
    opzioni: List[OpzioneTraccia] = []
    corrente = ""
    for riga in percorso.read_text(encoding=CODIFICA).splitlines():
        intestazione = INTESTAZIONE_DOMANDA.search(riga)
        if intestazione:
            corrente = intestazione["id"]
            continue
        opzione = RIGA_OPZIONE.match(riga)
        if opzione and corrente:
            opzioni.append(OpzioneTraccia(corrente, opzione["lettera"], opzione["testo"]))
    return opzioni


def parole_per_lettera(opzioni: List[OpzioneTraccia], identificativo: str) -> Dict[str, int]:
    """Return the word count of each option of one question of the trace, keyed by letter."""
    return {o.lettera: o.parole for o in opzioni if o.identificativo == identificativo}


def stampa_lunghezze(opzioni: List[OpzioneTraccia]) -> None:
    """Print the word count of each option of each question, as the trace prints them."""
    for domanda in DOMANDE:
        conteggi = parole_per_lettera(opzioni, domanda.identificativo)
        print(f"  {domanda.identificativo} parole per alternativa: {conteggi}")


def controlla_lunghezze(opzioni: List[OpzioneTraccia]) -> None:
    """Raise if the right option is the longest or the options differ too much in length."""
    for domanda in DOMANDE:
        conteggi = parole_per_lettera(opzioni, domanda.identificativo)
        if tuple(sorted(conteggi)) != LETTERE:
            raise ValueError(f"{domanda.identificativo}: the trace does not print four options")
        if conteggi[domanda.lettera] >= max(conteggi.values()):
            raise ValueError(f"{domanda.identificativo}: the right option is the longest")
        if max(conteggi.values()) / min(conteggi.values()) > RAPPORTO_MASSIMO_LUNGHEZZE:
            raise ValueError(f"{domanda.identificativo}: the options differ too much in length")


def controlla_parole_assolute(opzioni: List[OpzioneTraccia]) -> None:
    """Raise if an option of the trace carries an absolute word."""
    for opzione in opzioni:
        if PAROLE_ASSOLUTE.search(opzione.testo):
            raise ValueError(f"{opzione.identificativo} {opzione.lettera}: absolute word")


def main() -> None:
    """Print the truth of every option and check the key, the plan and the option wording."""
    for domanda in DOMANDE:
        stampa_domanda(domanda)
        controlla_domanda(domanda)
    controlla_piano(leggi_piano(PERCORSO_PIANO))
    opzioni_traccia = leggi_opzioni_traccia(PERCORSO_TRACCIA)
    stampa_lunghezze(opzioni_traccia)
    controlla_lunghezze(opzioni_traccia)
    controlla_parole_assolute(opzioni_traccia)
    print(MESSAGGIO_FINALE)


if __name__ == "__main__":
    main()
