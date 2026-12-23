# Politiche Finanziarie Aziendali (EM0010) — simulazioni scritte

Venti simulazioni dello scritto, sul modello delle due simulazioni ufficiali 2026-27 e sulle note di
`obsidian/15-Politiche-Finanziarie-Aziendali/`. Per ognuna due PDF in `esami/politiche-finanziarie-aziendali/`:
`PFA_Esame_Simulato_NN.pdf` (la traccia, senza risposte) e `PFA_Soluzioni_Simulato_NN.pdf` (lettera corretta, calcolo o
motivo, perché le altre tre sono sbagliate, sezione delle note). Due volumi le raccolgono tutte:
`PFA_Esame_Simulato_Completo.pdf` e `PFA_Soluzioni_Simulato_Completo.pdf`. **Non sono tracce ufficiali della docente.**

Ogni simulazione ha 15 domande a risposta multipla con quattro alternative, una sola corretta, da fare in 25 minuti:
+1 per risposta corretta, -0,25 per errata, 0 se non data. La prova è superata con almeno 9 su 15.

| Simulazione | Calcolo | Teoria | Casi | Unità non toccate |
|---|---|---|---|---|
| 01 | 8 | 5 | 2 | U02, U08, U12, U13, U19 |
| 02 | 8 | 5 | 2 | U02, U03, U09, U12, U15 |
| 03 | 8 | 6 | 1 | U05, U06, U07, U12, U13 |
| 04 | 8 | 2 | 5 | U03, U06, U07, U12, U15 |
| 05 | 8 | 6 | 1 | U05, U07, U12, U15, U18 |
| 06 | 8 | 5 | 2 | U05, U07, U11, U15, U18 |
| 07 | 8 | 6 | 1 | U05, U06, U09, U11, U15 |
| 08 | 8 | 4 | 3 | U03, U05, U07, U12, U13 |
| 09 | 8 | 4 | 3 | U05, U08, U12, U14, U18 |
| 10 | 8 | 4 | 3 | U03, U06, U09, U11, U14 |
| 11 | 8 | 6 | 1 | U02, U06, U07, U09, U15, U19 |
| 12 | 8 | 6 | 1 | U02, U05, U08, U09, U18 |
| 13 | 8 | 6 | 1 | U03, U06, U08, U15, U19 |
| 14 | 8 | 5 | 2 | U05, U09, U11, U18, U20 |
| 15 | 8 | 3 | 4 | U03, U08, U11, U15, U19 |
| 16 | 8 | 6 | 1 | U03, U10, U12, U13, U19 |
| 17 | 8 | 4 | 3 | U01, U05, U08, U12, U16, U20 |
| 18 | 8 | 5 | 2 | U06, U11, U12, U13, U18 |
| 19 | 8 | 3 | 4 | U06, U07, U09, U13, U19 |
| 20 | 8 | 5 | 2 | U03, U05, U09, U14, U19 |

Le unità `Unn` (20) sono in `piano/blueprint.json`; `piano/appello-NN.json` contiene il piano, la chiave e le sezioni
citate di ogni simulazione. In tutto sono 300 domande, da 10 a 22 per unità; U04 (trade-off), U10 (allineare i flussi) e
U17 (dividendi e imposte) sono in tutte le venti prove. Ogni sezione delle note è citata almeno una volta, salvo le nove
introduzioni «Oggetto del capitolo».

## Da dove viene la struttura

Dalle due simulazioni ufficiali copiate da Moodle il 23/12/2026
(`Moodle/15-Politiche-Finanziarie-Aziendali-2026-27/05-Simulazioni/`) e dalla guida introduttiva del corso, §5: 15 domande,
25 minuti, punteggio, soglia, prova via Moodle con SEB. Il voto dipende solo dall'orale, lo scritto vale idoneo o non
idoneo: per questo il file del corso in `.studio/corsi/` dichiara `orale`. Qui c'è solo lo scritto, non ci sono tracce
d'orale. Con due sole simulazioni la forma è ricalcata, mentre il peso di ogni argomento è una stima dalle note.

## Divergenze da sapere

- **Soglia per distribuire.** Nella Simulazione 2, domanda 10, l'impresa investe dove il TIR supera il WACC e distribuisce
  il resto (regola scritta nel testo). La nota PFA 08 misura invece la redditività confrontando ROE e costo del capitale
  proprio. T.15 della simulazione 14 segue la regola dichiarata nella traccia.
- **APV.** La Simulazione 1, domanda 15, usa il nome «APV», che le note non contengono: il calcolo è la formula di PFA 02,
  «Il livello ottimale di debito».
- **Difficoltà.** Per i revisori le prime dieci sono più vicine alla Simulazione 1 che alla 2. Dalla 11 in poi agli autori
  è stato chiesto, dove il piano lo consente, che almeno tre calcoli abbiano tre passaggi dipendenti, come nella 2.

## Come è stato controllato

- **Un solutore cieco per simulazione** ha risolto la sola traccia con le note, senza vedere chiave, piano né rapporto
  dell'autore: 15 risposte su 15 uguali alla chiave in tutte le venti (per la 14 ripetuto dopo la riscrittura di T.15).
- **Un revisore indipendente per simulazione** ha riletto le domande contro le note, in sola lettura: alla fine tutte PASS.
  La 01 al primo giro era FAIL per la spiegazione falsa di un distrattore, corretta. I rilievi di forma sono applicati,
  salvo pochi facoltativi (nella 08 lo schema delle lettere; nella 09 T.9 e T.11 usano la stessa formula di Miller; nella 14
  T.8 suggerisce un passo di T.12, e T.3 e T.7 sono facili).
- **Dopo il solutore cieco** i ritocchi chiesti dai revisori su testi e alternative non sono stati risolti di nuovo alla
  cieca. I più sostanziosi: in 15 T.8 sono cambiati i numeri, perché riusavano quelli di una domanda ufficiale (li ricalcola
  lo script); in 17 T.4 è nuovo un distrattore; in 20 T.11 la domanda dà ora i dati delle due offerte di prestito.
- **Ogni numero esce da uno script**, `calc/appello_NN.py`.
- **`controlla.py scritto`:** 0 errori e 0 avvisi. **`studio.py controlla --solo igiene,numeri`:** come prima del giro; restano
  due errori di notazione che erano già nella nota PFA 07 (righe 253 e 301).
- **Copie.** Fra le 300 domande non ci sono testi identici; con le simulazioni ufficiali le sole sequenze di otto parole in
  comune sono quattro formule tecniche.

## Comandi

```bash
sh plugin/studio/bin/studio-python latex/build_esami.py --corso politiche-finanziarie-aziendali --all
sh plugin/studio/bin/studio-python latex/build_esami.py --corso politiche-finanziarie-aziendali --exam PFA_Esame_Simulato_03
sh plugin/studio/bin/studio-python latex/build_esami.py --corso politiche-finanziarie-aziendali --volume
sh plugin/studio/bin/studio-python plugin/studio/skills/esami/scripts/controlla.py scritto politiche-finanziarie-aziendali
sh plugin/studio/bin/studio-python latex/esami/politiche-finanziarie-aziendali/calc/appello_03.py
```

Sorgenti: `src/PFA_Esame_Simulato_NN.md` e `src/PFA_Soluzioni_Simulato_NN.md`. Formato:
`plugin/studio/skills/esami/references/formato-scritto.md`.
