# Gestione della Banca (EM2102) — appelli simulati

Dieci appelli scritti simulati, costruiti sulle istruzioni d'esame del corso e sulle note di
`obsidian/07-Gestione-della-Banca/`. Per ognuno due PDF in `esami/gestione-della-banca/`:
`GDB_Esame_Simulato_NN.pdf` (la traccia, senza risposte) e `GDB_Soluzioni_Simulato_NN.pdf` (richiamo, svolgimento,
risposta da scrivere in esame, errore tipico e chiave del test con la motivazione di ogni lettera), più due volumi con tutti
gli appelli: `GDB_Esame_Simulato_Completo.pdf` e `GDB_Soluzioni_Simulato_Completo.pdf`. **Non sono tracce ufficiali della
docente.**

Ogni appello vale 30 punti: due domande aperte da 10 punti (A.1, A.2) e cinque a risposta multipla da 2 punti (T.1-T.5).

| Appello | A.1 | A.2 | Test (unità) |
|---|---|---|---|
| 01 | capitale proprio, leva e creazione di valore | IFRS 9 e perdite attese | U05, U06, U11, U14, U15 |
| 02 | scelta fra fonti di raccolta | Tier 1 ≥ 6% e patrimonio di vigilanza | U01, U07, U08, U10, U17 |
| 03 | segmentazione per AUM e psicografica | livelli dei controlli interni | U05, U09, U12, U18, U19 |
| 04 | banca nuova contro adeguamento della banca esistente | P2R, P2G e ricostituzione del capitale | U02, U11, U16, U19, U20 |
| 05 | modello divisionale (Banca Tau) | deposito da 100 milioni (Banca Omega) | U04, U08, U11, U13, U17 |
| 06 | private banking e share of wallet | dividendo e stakeholder | U05, U06, U10, U14, U16 |
| 07 | raccolta e composizione del passivo (Banca Altavilla) | governance, modello monistico (Banca Torreforte) | U06+U07, U08, U10, U11, U12 |
| 08 | canali e costi della filiale | bilancio e ECL a due anni (3,18) | U01, U14+U05, U09, U11, U16+U15 |
| 09 | corporate banker e area d'affari (Alluminio Berica) | output floor, RWA e vigilanza (Banca Lagunare) | U04, U06, U11, U15, U19 |
| 10 | collocamento in una private bank (Banca Vela) | policrisi e gestione dei rischi (Banca Levante) | U02+U03, U08, U12, U16, U17 |

Le unità `Unn` sono quelle di `piano/blueprint.json` (20, una per tema delle note); `piano/appello-NN.json` contiene il piano
di ogni appello, la chiave e le sezioni citate.

## Da dove viene la struttura

Su Moodle non c'è nessun appello passato di questo corso. La forma è dedotta da tre fonti:
`Moodle/07-Gestione-della-Banca/Esami/GDB_Esame_Istruzioni.docx` (scritto su Moodle, 60 minuti, due domande aperte da
10 punti con consegna «decidi/valuta e motiva» e cinque a risposta multipla da 2 punti, 30 punti in tutto), la slide di
presentazione `GDB 00` (p. 14) e `Moodle/Modalita-Esame-Unive_2026-27.md`. Le istruzioni sono quelle dell'anno 2025-26 e le
domande aperte sono di tipo casistico (una banca, un dato, una scelta da motivare), non di richiamo teorico: i simulati sono
scritti in quel modo. Le istruzioni non dicono se una risposta sbagliata tolga punti: i simulati non prevedono punteggi
negativi e non hanno una soglia di sufficienza.

## Divergenze da sapere

- **I pesi non vengono da dati.** Nessun appello vero: le venti unità hanno pesi stimati, non ricavati da appelli. Otto hanno
  peso 2 (U05, U06, U08, U10, U11, U14, U16, U19) e devono comparire in almeno cinque appelli su dieci; le altre dodici hanno
  peso 1 e compaiono almeno una volta. Il piano è in `piano/blueprint.json`.
- **Modalità.** Il manifest di `prepara.py` suggerisce «orale»: è un falso positivo, perché le istruzioni d'esame e il file
  del corso dicono `scritto`. Non ci sono tracce d'orale.
- **Copertura.** Il richiesto era che all'esame non ci fossero sorprese: con i soli sei appelli del piano iniziale le sezioni
  delle note citate erano 63 su 167 (38%); con i dieci appelli sono 159 su 167 (95%). Le otto sezioni rimaste fuori lo sono
  per scelta, perché sono elenchi senza un compito che le regga: GDB 02 «I criteri di classificazione», «Composizione del
  passivo», «Tecnologia e dimensione globale»; GDB 05 «Un profilo qualitativo», «Il profilo sociodemografico», «I concetti
  chiave del documento PwC», «Il confronto tra UniCredit PB, Fideuram ISPB e UBS Wealth Management»; GDB 08 «La relazione
  sulla sostenibilità».
- **Fonti non usate.** Il laboratorio (TecnoVal, Banca Aurora, Isybank, la raccolta di casi) e le letture non sono nelle note
  del corso e non sono fonte dei simulati: un caso come TecnoVal è fuori dalla copertura finché le note non lo accolgono. Anche
  l'informazione presente solo negli appunti di lezione e non nelle note non è stata usata.
- **Lacune delle note, non colmate.** I covenant e il rapporto PFN/EBITDA (citati a lezione il 06/03) e l'affermazione «20 volte»
  sul costo di una transazione in filiale rispetto all'online (26/02) non sono nelle note, quindi non compaiono nelle domande.
  Servirebbe un passaggio `integra` o `dispensa` per portarli nelle note.
- **L'unità U11 compare in otto appelli su dieci** (private banking, peso 2): come domanda aperta in 06 e 10, come test negli
  altri sei, ogni volta da un angolo diverso della stessa area di `GDB 05`.
- **Domande con due unità** (07-10): dove un caso richiede due temi (per esempio output floor e vigilanza in 09 A.2) la domanda
  è assegnata a entrambe le unità nel piano.

## Convenzioni

- **Probabilità di default nelle perdite attese.** Ogni PD riguarda il solo anno indicato e si attualizza a fine anno
  (t = 1 per il primo anno); questa lettura è dichiarata nella traccia di 08 A.2 e la chiave è 3,18.
- **Obbligazioni subordinate.** Sono raccolta obbligazionaria nelle domande di raccolta e Tier 2 in quelle di patrimonio: dove
  conta, la traccia dichiara a che titolo.
- **Sigle degli enti.** Come nelle note del corso (BCE, ecc.): per questo corso non si usano le sigle inglesi.
- **Il test.** Una sola alternativa è corretta; le alternative hanno lunghezza simile, e le motivazioni della chiave citano le
  lettere e la sezione delle note che reggono la risposta.

## Come è stato controllato

- **Un solutore cieco per appello** ha risolto la sola traccia con le note, senza vedere chiave, piano né rapporto
  dell'autore. Le cinque lettere coincidono con la chiave in tutti e dieci gli appelli; i numeri confrontabili di 08
  coincidono (12 su 14, gli altri due sono risposte aperte).
- **Un revisore indipendente per appello** ha riletto le domande aperte e le chiavi contro le note, in sola lettura. Tutti i
  rilievi di forma sono stati applicati, salvo pochi facoltativi (per esempio uno che aggiungeva informazione presente solo negli
  appunti). Due appelli hanno avuto un FAIL con un rilievo vincolante ciascuno: 04 (A.2: il «livello di prima» è il TCR al
  valore iniziale, in punti percentuali) e 09 (A.1: citazione e sezione); entrambi corretti e non riletti da un secondo
  revisore.
- **Ogni numero esce da uno script.** `calc/appello_NN.py` calcola i numeri della traccia e della soluzione; 07 e 10 non hanno
  quesiti numerici e verificano che la chiave coincida con il piano. Tutti gli script escono con 0 e stampano «controlli
  superati».
- **`controlla.py scritto gestione-della-banca`:** formato, punti, id, assenza di risposte nella traccia, citazioni delle note,
  doppioni, bilanciamento delle lettere, copertura. Esito: 0 errori e 0 avvisi. `studio.py controlla gestione-della-banca
  --solo igiene,numeri`: 0 errori e 0 avvisi, come prima del giro.
- **Revisione dello standard di codice.** Il gate ha chiuso le richieste dopo sei giri: **non c'è un verdetto PASS sullo stato
  finale degli script**. Ciò che è stato rivisto: `appello_01.py` e la voce `Course` in `latex/build_esami.py` hanno un PASS (con
  rilievi preferenziali); gli script 02-06 sono passati per due giri con rilievi vincolanti (funzioni oltre 30 righe, calcolo e
  stampa nella stessa funzione, costanti senza nome), tutti corretti con stdout identico a prima, ma senza un PASS sul risultato;
  `appello_07.py` ha avuto due rilievi vincolanti (`controlla_piano` leggeva il file e controllava, `controlla_lunghezze` stampava
  dentro un controllo), corretti da me senza rilettura; `appello_08.py`, `appello_09.py` e `appello_10.py` non sono stati
  rivisti dal gate (solo un controllo mio con AST: funzioni sotto 30 righe, niente `assert`, niente righe oltre 100).
  Rilievi preferenziali non applicati: quattro modi diversi di segnalare un controllo fallito nei vari script, `PERCENT` e
  `TOLLERANZA` ripetute, nessun test automatico per gli script; in `build_esami.py` il blocco `Course` duplicato e un test
  mancante per la nuova voce in `latex/tests/test_config_build.py`.

## Limiti noti

- La struttura è dedotta dalle istruzioni 2025-26, non da un appello vero: la forma delle domande aperte (lunghezza attesa,
  numero di consegne per domanda) è una stima.
- Le risposte aperte di tutti gli appelli sono controllate da un revisore e dal solutore cieco ma non confrontate a macchina:
  restano risposte modello, non l'unica risposta possibile.
- I simulati sono 10, ben oltre i sei di default: il costo è stato circa 620 mila token per appello nel pilota, e il totale è
  molto sopra la stima iniziale.
- Il confronto automatico copre le lettere dei test e i numeri della chiave; le risposte aperte le ha lette solo il revisore.

## Comandi

```bash
python3 latex/build_esami.py --corso gestione-della-banca --all             # tutti i PDF
python3 latex/build_esami.py --corso gestione-della-banca --exam GDB_Esame_Simulato_03  # un appello (traccia)
python3 latex/build_esami.py --corso gestione-della-banca --volume          # i due volumi «Completo»
python3 plugin/studio/skills/esami/scripts/controlla.py scritto gestione-della-banca
python3 latex/esami/gestione-della-banca/calc/appello_03.py                 # i numeri dell'appello 03
```

Sorgenti: `src/GDB_Esame_Simulato_NN.md` e `src/GDB_Soluzioni_Simulato_NN.md`; piano e chiave: `piano/appello-NN.json` e
`piano/blueprint.json`. Formato: `plugin/studio/skills/esami/references/formato-scritto.md`.
