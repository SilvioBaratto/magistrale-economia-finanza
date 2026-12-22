# Esercitazioni di Econometria

Esercizi di preparazione all'esame, dalle fondamenta di probabilità e statistica al livello delle domande d'appello. In `esami/econometria/esercitazioni/` ci sono **24 PDF**: per ognuno degli 8 moduli e dei 4 appelli simulati, un PDF di soli **esercizi** e uno di sole **soluzioni** (con richiamo, svolgimento, errore tipico, risposta da scrivere in esame e un grafico per ogni esercizio). Ogni numero che compare è prodotto da codice Python (dati sintetici, tabelle in stile gretl) e ricalcolato da un risolutore indipendente.
| Parte | Cartella | Esercizi | Nome dei PDF |
|---|---|---|---|
| 00 Fondamenta di probabilità e statistica | `moduli/00-*` | 14 | `ECON_Esercizi_00_Fondamenta-probabilita-statistica`, `ECON_Soluzioni_00_...` |
| 01 Introduzione e causalità | `moduli/01-*` | 6 | `..._01_Introduzione-causalita` |
| 02 Regressione semplice | `moduli/02-*` | 13 | `..._02_Regressione-semplice` |
| 03 Regressione multipla | `moduli/03-*` | 14 | `..._03_Regressione-multipla` |
| 04 Test F e restrizioni | `moduli/04-*` | 13 | `..._04_Test-f-restrizioni` |
| 05 Eteroschedasticità | `moduli/05-*` | 11 | `..._05_Eteroschedasticita` |
| 06 Modelli dinamici | `moduli/06-*` | 14 | `..._06_Modelli-dinamici` |
| 07 Cointegrazione e ECM | `moduli/07-*` | 14 | `..._07_Cointegrazione` |
| 08-11 Appelli simulati 1-4 | `appelli/01`…`04` | 2 ciascuno, 10 domande | `..._08_Appello-simulato-1` … `..._11_Appello-simulato-4` |

I moduli contano 99 esercizi in tutto (14+6+13+14+13+11+14+14); gli appelli simulati 8 esercizi e 40 domande. Il modulo 06 chiude con un esercizio di livello d'appello su ACF e PACF numeriche e previsione a un passo (Es.14); il modulo 07 con uno sull'ECM con λ positivo, dove la risposta può essere che il riassorbimento non è possibile (Es.14), e il suo Es.1 decide il test di Engle-Granger con la statistica contro il valore critico −3,34 anziché col p-value. Il modulo 02 chiude con una variazione percentuale esatta chiesta esplicitamente, con x discreta (Es.13); il modulo 03 con un coefficiente debolmente significativo, p fra 0,05 e 0,10 (Es.14); il modulo 04 con il livello-log del 16/01/2024 (Es.13); il modulo 05 con una regressione dei residui al quadrato di cui il testo dà solo la tabella (Es.11).

## Comandi

Da `latex/esami/econometria/`:

```bash
python3 -m esercitazioni.build --modulo 3 --check     # verifica un modulo, senza scrivere
python3 -m esercitazioni.build --modulo 3             # verifica e scrive i sorgenti renderizzati
python3 -m esercitazioni.build --appello 1            # un appello simulato
python3 -m esercitazioni.build --all                  # tutto, più COPERTURA.md
python3 -m esercitazioni.build --modulo 3 --blind-pack DIR   # pacchetto per il risolutore cieco
python3 -m esercitazioni.lib.compare_blind 03 cieco.json     # confronto col risolutore cieco (a01 per un appello)
python3 -m unittest discover -s esercitazioni/tests -t .     # test della libreria
```

Da `latex/`: `make esercitazioni` costruisce i sorgenti e i 24 PDF (circa venti minuti). Per un solo PDF: `python3 build_esami.py --corso econometria/esercitazioni --exam Esercizi_03`. I `.md` renderizzati stanno in `latex/build/esercitazioni-econometria/` (ignorato da git); ogni ricostruzione sostituisce quelli con un nome precedente.

## Come funziona

```
moduli/NN-nome/ex.py            banco: dati, stime, risposte, figure (una funzione per esercizio)
moduli/NN-nome/esercizi.tpl.md  testo, con segnaposto {{id.chiave}}
moduli/NN-nome/soluzioni.tpl.md soluzioni, con {{testo:id}} che ripete il testo dell'esercizio
appelli/NN/                     stessa forma, due esercizi per appello (id aNN_01, aNN_02)
TASSONOMIA.md                   tipi di domanda; COPERTURA.md li incrocia con gli esercizi
```

- Un esercizio è una funzione `f(rng) -> Draft` registrata con `@exercise(id, modulo=, livello=, tipo=)`. Il seed è `zlib.crc32(id)`: cambiare l'id cambia i dati. Un appello `N` usa `modulo=7+N`.
- `tipo` è un id della tassonomia o una tupla di id; l'esercizio conta per ciascuno. Origini dei tipi: `appello` (chiesti negli appelli veri: ≥2 esercizi di cui uno di livello 3), `ripasso` (i tre ripassi di statistica) e `corso` (insegnati dalle note, a lezione o nelle esercitazioni del corso e non chiesti nei 70 quesiti da cui nasce la tassonomia, vedi `TASSONOMIA.md`): ≥1 esercizio. Due tipi nati `corso` e chiesti nel 16/01/2024 sono stati promossi ad `appello`.
- Le **risposte nelle soluzioni** sono ricalcolate dalla sola tabella stampata, con i numeri arrotondati come all'esame; la build rifiuta lo scarto oltre un'unità dell'ultima cifra.
- Ogni decisione di un test ha un `Margin`: la statistica sta a più del 15% dal valore critico. Unica eccezione, la significatività debole (p fra 0,05 e 0,10, |t| fra 1,645 e 1,96): lì `Margin(..., rel=config.MARGINE_DEBOLE)` dal 5% di entrambi i valori critici, con un'`attesa` che tenga il p-value fra 0,06 e 0,09.
- Le `attese` fissano la storia dell'esercizio e verificano numericamente le formule derivate (derivata numerica, identità esatte, simulazione).
- Le etichette dei `Quesito` ((a), (b)… negli esercizi dei moduli, `d1`…`d10c` negli appelli) devono puntare alla risposta giusta: verità e percorso studente usano le stesse chiavi, quindi un errore di mappatura lo vede solo il risolutore cieco. Nei livelli 1-2 dei moduli le etichette sono sotto-quesiti visibili; negli esercizi di livello 3 e negli appelli simulati il testo visibile è una domanda aperta come nei testi veri e le etichette stanno in commenti HTML dentro il callout (`> <!-- (a) ... -->`), uno per quesito: pandoc li scarta nel PDF, il pacchetto per il risolutore cieco li contiene, il lint non li legge ma i segnaposto al loro interno vengono espansi.
- `ols_table(res, labels=..., stats=..., p=..., dipendente=...)` stampa coefficienti ed errori standard a 6 cifre significative e la t a 4, zeri finali compresi, come gretl; con `dipendente="nome"` la tabella è preceduta dalla riga «Variabile dipendente: `nome`», che `parse_table` ignora. Negli appelli veri la SSR non è mai stampata: negli esercizi si passa `stats=("n", "r2")`. Con `stelle=True` (solo con la colonna del p-value) la tabella ha dopo il p-value la colonna senza intestazione con le stelle di gretl (`\*` sotto 0,10, `\*\*` sotto 0,05, `\*\*\*` sotto 0,01, calcolate sul p-value stampato), che `parse_table` ignora: si usa solo dove la domanda chiede di leggerle.
- I valori critici ADF ed Engle-Granger si importano da `lib/config.py` (`ADF_CRIT_COSTANTE`, `ADF_CRIT_TREND`, `EG_CRIT`), senza ridefinirli negli `ex.py`.
- Le figure ACF/PACF che compaiono nel testo di un esercizio si disegnano con `es.acf_pacf(..., mark_outside_band=False)`: gretl non colora le barre fuori banda, e colorarle darebbe la risposta. Il default (barre rosse) resta per le figure delle soluzioni.
- Il lint rifiuta decimali e interi di tre cifre scritti a mano nei template, salvo le costanti ammesse in `lib/config.py`.
- I titoli degli esercizi nei template sono a livello `#`: ogni PDF li usa come capitoli.

Una `t` con valore assoluto da 100 in su, stampata a 4 cifre significative, non regge due decimali: scegliere i `decimali` di conseguenza.

## Verifica

Per ogni modulo e appello: la build (`--check`), un risolutore cieco che riceve il solo testo (`--blind-pack`) e `compare_blind` che confronta le sue risposte con quelle del banco; infine una revisione concettuale delle soluzioni contro le note del corso. Convenzioni fissate (valori critici, segno dell'ECM, formato delle tabelle, forma d'esame dei testi e delle soluzioni, conteggio dei periodi di assorbimento) in `TASSONOMIA.md`.

## Versioni

I risultati dipendono dalle librerie: l'ultima verifica completa (19/12/2026: `build --all`, test, risolutore cieco) è stata fatta con numpy 2.5.5, scipy 1.18.1, statsmodels 0.15.0, matplotlib 3.11.2, pandas 3.1.2; le prime versioni del banco erano state tarate con numpy 1.26.4, scipy 1.13.1, statsmodels 0.14.5. Con altre versioni i dati simulati cambiano e vanno rifatti i controlli (`--check`, risolutore cieco). Servono `pandoc`, `xelatex` e `latexmk`.

## Avvertenza

Esercizi sintetici costruiti a fini di studio sul modello dei veri appelli: non sono materiale ufficiale del docente.
