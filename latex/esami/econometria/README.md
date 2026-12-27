# Esami di Econometria — soluzioni svolte

Soluzioni dei temi d'esame **in stile docente** (prof. Raggi): per ogni domanda il
testo integrale, una risposta breve di 3-8 righe (lunghezza dedotta dai Problem Set:
a lezione il docente non l'ha mai precisata) e una figura. Due PDF per appello: il testo
vuoto da svolgere (`ECON_Esame_<data>.pdf`) e la soluzione (`ECON_Sol_<data>.pdf`).

Il metodo è quello delle soluzioni dei Problem Set e, in primo luogo, delle soluzioni
digitate del materiale 2026-27, che nello stile del docente prevalgono in caso di
conflitto: 15/06/2023 (Es.1 ed Es.2), 13/06/2024 (Es.1, domande 1-6), 23/01/2026
(Es.1 ed Es.2) e 17/09/2026 (tutte le domande tranne la D9). Le soluzioni sono state riviste sulle lezioni del 2026: effetto marginale scritto
come Δ e «a parità di tutte le altre condizioni», decisione col p-value o col valore
critico che dà il testo oppure con l'intervallo di confidenza al 95% (±1,96·SE o ±2·SE), che il
docente usa spesso come via più veloce e che equivale al test bilaterale, un
solo test F su più vincoli lineari, ipotesi che si rifiutano o non si rifiutano e mai si
accettano, Dickey-Fuller come test unilaterale a sinistra, conversioni in percentuale
con 100·β (via approssimata, che il docente accetta: «se non ve lo chiedo esplicitamente siete
liberi di fare quello che volete»; la via esatta exp(β·Δx)−1, con la soglia ln(1+s) nei test, è la
risposta principale quando il testo la chiede e va scritta accanto all'approssimata con x discreta
o β·Δx non piccolo, altrimenti le soluzioni la danno in una «Precisazione»), soglia VIF 10 o 12 come regola
empirica, numerazione dei coefficienti come nel testo dell'esame. Ogni numero è
ricavabile dalle sole tabelle del testo d'esame. Le fonti per appello sono di tre
tipi. Per 15/06/2023, 13/06/2024 (domande 1-6), 23/01/2026 e 17/09/2026 (tranne la D9)
esistono le soluzioni digitate, scaricate da Moodle («Soluzioni suggerite»). Per 29/08/2023 e 21/12/2023 esistono
soltanto manoscritti, il secondo di un tutor studente e non del docente. Per il 16/01/2024 c'è
il manoscritto del tutor studente e, per le domande 1-6, un PDF digitato caricato nel materiale
dell'Esercitazione 5 il 03/12/2026 (`SoluzioniEx1-6_esame_01_2024.pdf`, autore non indicato), che
il tutor ha svolto in aula il 01/12/2026: corregge gli errori del manoscritto ma non è
attribuibile con certezza al docente. Per 22/12/2022, 17/01/2023 e 21/01/2025 non esiste alcuna
soluzione e lo stile è dedotto dai Problem Set, dalle soluzioni digitate e dalle lezioni. La
soluzione ufficiale del 17/09/2026 sembra scritta per una variante del testo (ha una domanda sul
ricentramento che il testo non contiene, non risponde alla D9 e nella D8 usa Δy = +0,02 contro il
−0,02 del testo e del docente in aula): nel documento la D8 segue il testo e annota la differenza,
la D9 (40%) segue la lezione del 15/12. I manoscritti servono per lo stile e mai per i numeri:
contengono errori noti, che le soluzioni non ripetono.

Le versioni lunghe, con derivazioni e richiami di teoria (circa 45 pagine ad
appello), sono nella storia di git al commit `7059143`.

## Struttura

Questa cartella contiene i **sorgenti**; i PDF escono in `esami/econometria/`
alla radice del repository. La compilazione è quella delle dispense: stesso
template (`latex/template/dispensa.latex`), stesso filtro generale
(`latex/filters/callouts.lua`), più `latex/filters/esami.lua` per i blocchi
d'esame, che gira per primo perché qui i tipi di callout hanno un altro
significato (per esempio `abstract` sono i dati, non una definizione).

```
latex/
├── build_esami.py                <- Markdown -> PDF (pandoc + latexmk)
├── testo_esame.py                <- dalla soluzione ricava il testo vuoto
├── filters/esami.lua             <- blocchi d'esame (Testo, Dati, Richiamo, Svolgimento, Risposta)
└── esami/econometria/
    ├── src/ECON_Sol_<data>.md    <- sorgente Markdown di ogni soluzione
    ├── figure/<data>/plots.py    <- script che genera TUTTE le figure di quell'esame
    ├── figure/<data>/*.pdf       <- figure vettoriali, incluse nel PDF
    ├── figure/<data>/esame/      <- ritagli dei grafici del testo d'esame (MANIFESTO-figure-esame.md)
    ├── figure/econstyle.py       <- stile e primitive grafiche condivise
    └── macros.tex                <- notazione del corso (\Var, \Cov, \Ex, \plim, \se, \betah)

esami/econometria/ECON_Esame_<data>.pdf <- il testo vuoto
esami/econometria/ECON_Sol_<data>.pdf   <- la soluzione
```

## Il testo vuoto

Non ha una sorgente propria: `latex/testo_esame.py` lo ricava da quella della soluzione,
così il testo è scritto una volta sola. Restano le intestazioni degli esercizi, i blocchi
`abstract` e `question`, le figure sotto `figure/<data>/esame/` e i comandi di
impaginazione; le intestazioni delle domande diventano «Domanda N *(k punti)*», perché il
titolo della soluzione anticipa spesso la risposta. Nel testo vuoto le figure perdono la
numerazione automatica e una domanda non comincia in fondo a una pagina (`needspace`, in
`macros.tex`). Scrivendo una sorgente, quindi:

- tutto il testo d'esame sta dentro un blocco `abstract` o `question`;
- un riassunto scritto da chi risolve va in un blocco `note`, mai `abstract`;
- la didascalia di una figura dell'originale dice quale «Figura N» del tema è;
- le figure dell'originale stanno in `figure/<data>/esame/`, quelle della soluzione fuori;
- ogni intestazione `##` è una domanda numerata, altrimenti la compilazione si ferma;
- in quei blocchi non vanno suggerimenti né rimandi a etichette della soluzione.

## Il volume unico

Oltre ai dieci PDF per appello c'è `ECON_Soluzioni_Raccolta.pdf`: gli stessi
svolgimenti in un solo documento, con un frontespizio e un indice soli,
numerazione di pagina continua e un appello per parte. Le etichette delle
equazioni e delle figure vengono **spaziate per appello** durante la
composizione (i dieci sorgenti nascono indipendenti e riusano gli stessi nomi,
`eq:d01-derivata`, `fig:d03`): senza il prefisso i rimandi punterebbero
all'appello sbagliato.

```bash
python3 build_esami.py --corso econometria --volume   # ECON_Soluzioni_Raccolta.pdf
```

## Ricompilare

Dalla cartella `latex/`:

```bash
python3 build_esami.py --corso econometria --list               # cosa c'è e cosa è già compilato
python3 build_esami.py --corso econometria --all                # ricompila testo e soluzione di ogni appello
python3 build_esami.py --corso econometria --exam 2025-01-21    # ricompila testo e soluzione di un appello
python3 build_esami.py --corso econometria --volume             # il volume unico
python3 build_esami.py --corso econometria --exam 2025-01-21 --keep   # conserva il .tex
python3 esami/econometria/figure/2025-01-21/plots.py   # rigenera le figure di un appello
make esami esami-volume                           # tutti i corsi, via make
```

Requisiti: `pandoc`, `xelatex` + `latexmk` (TeX Live), Python con
`numpy`/`scipy`/`matplotlib` (`pandas`/`statsmodels` solo per l'appello 2023-12-21,
l'unico con i dati veri).

## Che cosa c'è

| PDF | Domande | Figure | Righe di sorgente |
|---|---|---|---|
| `ECON_Sol_2022-12-22.pdf` | 10 | 12 | 342 |
| `ECON_Sol_2023-01-17.pdf` | 10 | 14 | 318 |
| `ECON_Sol_2023-06-15.pdf` | 10 | 11 | 299 |
| `ECON_Sol_2023-08-29.pdf` | 10 | 10 | 287 |
| `ECON_Sol_2023-12-21.pdf` | 10 | 12 | 287 |
| `ECON_Sol_2024-01-16.pdf` | 10 | 12 | 234 |
| `ECON_Sol_2024-06-13.pdf` | 10 | 12 | 267 |
| `ECON_Sol_2025-01-21.pdf` | 10 | 12 | 271 |
| `ECON_Sol_2026-01-23.pdf` | 10 | 12 | 270 |
| `ECON_Sol_2026-09-17.pdf` | 10 | 10 | 289 |

**100 domande, 117 figure** (100 figure `dNN`, una per domanda, più 17 ritagli dei grafici
dei testi d'esame in `figure/<data>/esame/`: la colonna Figure li conta insieme, come la
copertina di ogni PDF). Ogni domanda ha il testo integrale, la
risposta breve e la figura. Le sette soluzioni più vecchie sono state ricontrollate da
revisori indipendenti, che hanno ricalcolato i numeri dalle tabelle d'esame; per le tre
aggiunte (16/01/2024, 23/01/2026, 17/09/2026) i numeri sono stati ricalcolati con Python
dalle tabelle del testo. Le scelte dubbie (per esempio dove l'esame è incoerente con sé
stesso) sono state decise caso per caso seguendo il metodo dei Problem Set.

## Corrispondenza esame → soluzione

| Soluzione | Testo d'esame (Moodle del corso) | Domande |
|---|---|---|
| `ECON_Sol_2022-12-22` | `ECON_Esame_2022-12-22.md` | 1–10 |
| `ECON_Sol_2023-01-17` | `ECON_Esame_2023-01-17.md` | 1–10 |
| `ECON_Sol_2023-06-15` | `ECON_Esame_2023-06-15_Testo.md` (= `_Es1-v2` dom. 1–6 + `_Es1` dom. 7–10) | 1–10 |
| `ECON_Sol_2023-08-29` | `ECON_Esame_2023-08-29.md` | 1–10 |
| `ECON_Sol_2023-12-21` | `ECON_Esame_2023-12-21.md` | 1–10 |
| `ECON_Sol_2024-01-16` | `Sol_Esame_16_01_2024.pdf` (Moodle 2026-27, `06-Esercizi-di-Riepilogo/`); soluzione digitata delle domande 1-6 in `02-Esercitazioni/Esercitazione-5/SoluzioniEx1-6_esame_01_2024.pdf` | 1–10 |
| `ECON_Sol_2024-06-13` | `ECON_Esame_2024-06-13_Es1.md` + `_Es2.md` | 1–10 |
| `ECON_Sol_2025-01-21` | `ECON_Esame_2025-01-21.md` | 1–10 |
| `ECON_Sol_2026-01-23` | `esercitazione2_testo.pdf` (Es.1, dom. 1–6) + `Exam23_1_2026ex2.pdf` (Es.2, dom. 7–10), Moodle 2026-27, `05-Materiale-Tutor/` | 1–10 |
| `ECON_Sol_2026-09-17` | `esame17092026.pdf` (Moodle 2026-27, `05-Materiale-Tutor/`) | 1–10 |

Per il 16/01/2024 il testo d'esame è quello stampato nel manoscritto del tutor
studente (la cartella `Moodle/01-Econometria/Esami/` ne ha la sola Parte I, in
`ECON_Esame_2024-01-16_Soluzione.md`): per le domande 1-6 la traccia è il PDF digitato del 03/12/2026 e l'esercitazione del tutor del
01/12/2026; il manoscritto serve solo per lo stile e mai per i numeri (D2 con β2 al posto di β5,
D4 con «β5·1000» e un intervallo senza senso, D3 senza risultato). Per il 23/01/2026 e il 17/09/2026 non c'è una
trascrizione Markdown in quella cartella: il testo si legge nei PDF indicati.

## Impianto di ogni risposta

Lo stesso delle dispense (vedi `latex/README.md`): stile del template
Polimi adattato ad appunti, Latin Modern, capitoli "**N |** Esercizio" in blu,
sezioni numerate per domanda, equazioni numerate **solo** dove il testo le cita.
Le figure usano lo stesso font (`figure/econstyle.py`).

Ogni domanda è scandita da blocchi con testa a capoverso:

1. **Testa blu in neretto, corpo tondo** — testo d'esame, dati e output,
   richiami teorici, svolgimento, risposta.
2. **Testa in corsivo** — osservazioni e note.
3. **Corpo del testo** — l'impostazione e il ragionamento.

### Autosufficienza

I documenti **non rimandano ad alcun file esterno**: la formula che serve a una risposta
(effetto marginale, varianza di β̂ⱼ con il VIF, assorbimento dell'ECM) è scritta nella
risposta stessa. Le derivazioni complete restano in `_teoria/`.

## Esercitazioni

Oltre alle soluzioni dei dieci appelli veri, `esercitazioni/` contiene un banco di esercizi
sintetici per prepararsi all'esame, dalle fondamenta di probabilità e statistica al livello
delle domande d'appello: 8 moduli (00-07, 99 esercizi) e 4 appelli simulati (2 esercizi e
10 domande ciascuno), con **24 PDF** in
`esami/econometria/esercitazioni/` (esercizi e soluzioni separati per ogni parte). Ogni
numero esce da uno script e un risolutore indipendente lo ha ricalcolato dal solo testo. Il
funzionamento, i comandi e la tassonomia dei tipi di domanda sono nel README di quella
cartella.

## Avvertenza

Svolgimento personale a fini di studio: non è una soluzione ufficiale e non è stato
corretto dal docente.
