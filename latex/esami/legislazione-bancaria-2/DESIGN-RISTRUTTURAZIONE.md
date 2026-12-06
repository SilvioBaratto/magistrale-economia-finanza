# Ristrutturazione di `capire-legb-2` e del volume d'orale LEGB-2 per rami

Data: 06/12/2026. Stato: in esecuzione su richiesta di Silvio («ristruttura ora con quanto c'è fin'ora, a fine corso facciamo un altro
giro»). Non è materiale di studio.

**Due giri.** Il giro 1 (questo) lavora sulle dispense com'è oggi, punti 9-11 compresi, e punta a far studiare Silvio meglio da subito:
la fase 1 viene consegnata per prima. Il giro 2 si fa dopo il 18/12, quando le lezioni sono finite e le note 09-12 sono cambiate: si
ricontrollano le note modificate (hash in `copertura.md`), si colmano le nuove lacune e si ripete l'audit.

## 1. Perché

Oggi il volume d'orale di LEGB-2 (`src/`, 149 domande in 14 sezioni) e la skill `capire-legb-2` seguono i quattro punti del
programma ufficiale (8-11). Il punto 8 ne contiene 94, cioè il 63%, ripartite in nove sezioni da 8 a 15 domande scritte nell'ordine
in cui il docente ha fatto lezione. Silvio studia a sedute e vuole **al massimo 8 snodi per seduta**. La parte 2 della materia è più
difficile della 1, e un blocco unico da 94 snodi non si studia.

Silvio ha dato una mappa concettuale (`Moodle/04-Legislazione-Bancaria-2/mappa_concettuale_legislazione_2.png`, generata con
NotebookLM): sette rami (Basilea, forme di vigilanza nel TUB, organi di controllo e segnalazioni, adeguatezza patrimoniale e fondi
propri, contenimento dei rischi, processo di controllo prudenziale, partecipazioni detenibili). La mappa copre solo il punto 8 e ha
limiti noti, quindi la si rifà meglio (sezione 4) tenendo i suoi rami come base. Il 06/12/2026 Silvio ha approvato la struttura
della sezione 4.

Il lavoro serve a una cosa sola: preparare l'orale di LEGB-2 (primo appello 12/01/2027) con materiale che copra **tutto il corso**,
nello stile delle domande che fa l'esaminatore, a sedute da 8 snodi al massimo.

## 2. Obiettivi, non obiettivi, anti-obiettivi

**Obiettivi**
- Ogni domanda del volume sta in una sola seduta di 8 domande al massimo; le sedute sono raggruppate nei rami della mappa; i rami sono
  raggruppati nei quattro punti del programma.
- Nessun materiale perso: le 149 domande attuali restano, spostate o riformulate, mai tagliate.
- Il volume copre tutto ciò che le dispense contengono e che un esaminatore potrebbe chiedere (istituti, articoli, sentenze,
  distinzioni). Le dispense sono la base: ogni argomento delle note ha almeno una domanda, oppure è escluso per iscritto con il motivo.
- Domande di altissima qualità: stile di `latex/esami/legislazione-bancaria-1/STILE-DOMANDE-ORALE.md`, risposte verificate sul testo
  di legge da un revisore indipendente.
- `capire-legb-2` e `orale-legb-2` lavorano per rami e per sedute, e continuano a lavorare per punti e per articoli.

**Non obiettivi**
- Non si toccano LEGB-1, `src-completo/` di LEGB-2, il nucleo di articoli (`references/nucleo.md`, salvo proposte a Silvio) né i
  testi di legge estratti (`data/`).
- Non si corregge nessun errore delle dispense: si segnala (sezione 5).
- Non si costruiscono i pesi dell'orale: per LEGB-2 non esistono testimonianze, i pesi restano una stima.

**Anti-obiettivi** (il lavoro fallisce anche se tecnicamente funziona)
- Una sola domanda del volume tagliata o impoverita senza che Silvio l'abbia deciso.
- Qualunque modifica ai file protetti della sezione 3.
- Un volume che torna a essere un manuale: domande sulle fonti, su atti minori, su commi isolati, FinTech (criterio di Silvio,
  `STILE-DOMANDE-ORALE.md`).
- Risposte che ripetono un errore delle dispense solo perché «sta nelle dispense».

## 3. Vincoli

**File protetti, da non modificare per nessun motivo** (decisione di Silvio, 06/12/2026): le dispense di LEGB-2, cioè
`obsidian/04-Legislazione-Bancaria-2/LEGB2 NN *.md` e `Legislazione Bancaria 2.md`, i PDF `dispense/04-*` (dispensa e sintesi) e le
sorgenti `latex/sintesi/04-*`. Conseguenze:
- non lanciare `latex/build.py`, `make all` né `make everything` per questo corso; non lanciare `export_github.py` finché il volume è a
  metà (copierebbe nel repo pubblico lo stato intermedio di `esami/`, con vecchi e nuovi PDF insieme). Se parte da `appunti-lezione`,
  l'export pubblica lo stato corrente e non modifica nulla di protetto;
- gli hash dei file protetti si registrano all'inizio di ogni sessione di lavoro e si confrontano alla fine: questo lavoro non deve
  cambiarli. I giri di `integra-appunti` lanciati da Silvio cambiano le note per conto loro: dopo ciascuno si riparte da un nuovo
  riferimento (sezione 7);
- le schede della skill vanno solo in `obsidian/04-Legislazione-Bancaria-2/Schede/` (sottocartella, già prevista dalla skill) e solo
  quando Silvio le chiede; questo lavoro non ne crea.

**Via libera:** volume d'orale (`latex/esami/legislazione-bancaria-2/`), PDF in `esami/legislazione-bancaria-2/`, le due skill e lo script.

**Altri vincoli**
- *Syncthing.* La cartella è sincronizzata con altre due macchine: spostare, rinominare o cancellare file qui li sposta, rinomina e
  cancella anche là. Prima di iniziare: tag git e copia di `src/`. I vecchi PDF per sezione in `esami/legislazione-bancaria-2/` si
  cancellano solo dopo conferma esplicita di Silvio.
- *Codice.* Per `domande.py`, `verifica_orale.py`, i test e ogni script vale lo standard in `~/.claude/standards/` (ramo
  `feature/…`, mai commit su main). Le domande e le skill sono Markdown e non passano dal gate.
- *Agenti.* Il numero di agenti si conta prima di lanciare (un fan-out senza tetto ha già bruciato ~80M di token). Niente tool
  Workflow se Silvio non lo chiede. Gli scrittori sono `sonnet-worker`, i revisori `opus-synthesizer` (sola lettura), uno per seduta
  che riceve testo nuovo.
- *Formato.* Ogni domanda ha solo `[!question] Domanda` e `[!success] Risposta ideale` (il verificatore rifiuta `[!info]`); risposta
  in prima persona, tesi → perché → norme → distinguo, 130-270 parole.
- *Il vigente.* Si prepara il diritto vigente al 22/01/2026 (TUB consolidato); il nuovo art. 26 e i nuovi 57, 57-bis, 58 si applicano
  solo con le disposizioni attuative (d.lgs. 208/2025, art. 4): le risposte lo dicono.

## 4. La struttura

Il livello più alto resta il punto del programma (lo usa `orale-legb-2` e lo usa l'esame). Sotto, i rami; sotto ancora, le sedute.
Per ogni seduta le domande attuali; le domande nuove si aggiungono nella fase 2. Il tronco logico del punto 8 è l'art. 53, comma 1,
TUB (adeguatezza patrimoniale, contenimento del rischio, governo societario e controlli, informativa al pubblico; la lett. c,
partecipazioni detenibili, è abrogata dal d.lgs. 208/2025).

| Ramo → seduta (provvisoria) | n | Domande attuali |
|---|---|---|
| **Punto 8 — Vigilanza bancaria** | | |
| 1 Basilea e valore degli standard · S1 | 8 | 01-D1…D8 |
| 2 Forme di vigilanza (artt. 51, 53, 54) · S2 Cornice | 6 | 02-D1, D2, D9 · 03-D1 · 08-D1, D2 |
| · S3 Vigilanza ispettiva | 6 | 08-D3…D8 |
| 3 Segnalazioni e bilancio · S4 | 5 | 02-D3, D4, D10, D11, D12 |
| 4 Governo societario e organi di controllo · S5 Collegio sindacale, whistleblowing, controlli interni | 7 | 02-D7, D8 · 06-D2, D6, D10, D11, D12 |
| · S6 Governo societario | 7 | 06-D1, D3, D4, D5, D7, D8, D9 |
| 5 Adeguatezza patrimoniale e fondi propri · S7 Fondi propri e requisiti | 8 | 03-D2…D6, D10…D12 |
| · S8 Requisiti per tipo di rischio | 7 | 03-D7, D13, D14 · 04-D5, D6, D14, D15 |
| 6 Contenimento dei rischi · S9 Concentrazione e liquidità | 7 | 04-D1, D3, D4, D10…D13 |
| · S10 Credito deteriorato e Centrale dei rischi | 6 | 02-D6, D13 · 04-D2, D7, D8, D9 |
| 7 Processo di controllo prudenziale · S11 SREP | 6 | 02-D5 · 03-D8, D9 · 07-D2, D4, D7 |
| · S12 Poteri di intervento (artt. 53-bis, 53-ter) | 5 | 07-D1, D3, D5, D6, D8 |
| 8 Partecipazioni detenibili · S13 | 8 | 05-D1…D8 |
| 9 Sanzioni · S14 | 8 | 09-D1…D8 |
| **Punto 9 — Altre forme di vigilanza** | | |
| 10 Altre forme di vigilanza · S15 Artt. 56-58 | 7 | 10-D1…D6, D9 |
| · S16 Antitrust bancario | 2 | 10-D7, D8 |
| **Punto 10 — Gruppi e vigilanza consolidata** | | |
| 11 Gruppi · S17 Nozione e composizione | 6 | 11-D1…D6 |
| · S18 Vigilanza consolidata | 4 | 11-D7…D10 |
| **Punto 11 — Crisi** | | |
| 12 Crisi e risoluzione · S19 Risanamento e intervento precoce | 6 | 12-D1…D6 |
| · S20 Amministrazione straordinaria e LCA | 6 | 12-D7…D12 |
| · S21 Risoluzione: principi e presupposti | 6 | 13-D1…D6 |
| · S22 Strumenti e bail-in | 7 | 13-D7…D13 |
| **Trasversale** | | |
| 13 Percorsi tra i rami · S23 | 6 | 14-D1…D6 |
| · S24 | 5 | 14-D7…D11 |

Totale 149. I numeri S1-S24 sono provvisori: il layout finale lo fissa la fase 0, dopo aver contato le domande nuove, e da quel momento
non cambia. I Percorsi (concatenano temi di punti diversi) si fanno per ultimi, come oggi. Un'unica domanda sta in una sola seduta; i
legami con le altre sedute restano affidati ai ponti (`ponti`) e ai Percorsi.

## 5. Contenuto del volume

**Copertura.** Il controllo del 06/12/2026 (quattro scout in sola lettura, note 01-12 contro le 149 domande) ha dato copertura buona
sugli istituti principali e queste lacune, da riverificare una per una prima di scrivere (un falso allarme già trovato: l'art. 136 TUB
è coperto da 05-D7 e 14-D7). Per MREL, TLAC, ELA, azione revocatoria, azione di concerto, cumulo di sanzioni, ESG, criptoattività,
sofferenze ispettive il volume non contiene il termine.
- *Crisi:* MREL e TLAC; ELA; il gruppo nella risoluzione (art. 28, c. 2, d.lgs. 180/2015); poteri della Banca d'Italia nella LCA
  (direttive, azione di responsabilità); misure correttive dell'intervento precoce e alta dirigenza; chiusura della risoluzione
  (art. 38) e procedimento del programma; condizioni del sostegno di gruppo.
- *Partecipazioni:* dopo l'abrogazione della lett. c) dell'art. 53 dove sta la disciplina (nuovo art. 57-bis: criteri, divieto di voto,
  impugnabilità; art. 89 CRR); autorizzazione all'acquisto di controllo; collocamento con garanzia.
- *Governo e controlli:* cumulo degli incarichi (d.m. 169/2020, art. 91 CRD); coordinamento delle funzioni di controllo e organismo
  231/2001; art. 52 (longa manus, rimozione del revisore).
- *Sanzioni:* cumulo fra sanzioni amministrative e penali.
- *Credito e Centrale dei rischi:* azione revocatoria e segnalazione a sofferenza; sofferenze ispettive e rettificate.
- *Processo di controllo prudenziale:* aspettative di vigilanza su rischi climatici e ESG.
- *Basilea:* post-prudenziale e legalità (bassa priorità).
Stima: 15-18 domande nuove. Il resto delle lacune (singole soglie, elenchi di esempi, dettagli minori) si assorbe nelle risposte esistenti e
non genera domande a sé.

**Domande tecniche.** Le 14 aggiunte l'08/11 (sezioni 02, 03, 04) e ogni domanda troppo da manuale si riformulano con apertura
larga (l'articolo si può citare, il comma no); il dettaglio tecnico resta nella risposta ideale. Se non ci sta nelle 270 parole, diventa
una domanda di zoom a parte, come nel volume di LEGB-1. Non si taglia niente senza decisione di Silvio.

**Qualità e fonti.** Ogni risposta nuova o riformulata parte dalla dispensa e si verifica sul testo di legge (`domande.py testo`,
TUB consolidato 22/01/2026; per d.lgs. 180/2015, CRR e circolari il testo non è in locale: formula prudente e voce in
`dubbi-verifica.md`). Dove dispensa e norma divergono, **vince la norma** e la divergenza si registra in `OLTRE-LA-DISPENSA.md`; dove
la dispensa non è verificabile, lo dice la risposta. Questa regola è una scelta mia: Silvio non ha ancora risposto alla domanda su
dispensa e norma, quindi vale finché non dice altro.

**File di accompagnamento** (tutti in `latex/esami/legislazione-bancaria-2/`, mai nelle dispense):
- `OLTRE-LA-DISPENSA.md`: (a) le domande il cui contenuto non è nelle dispense (circa venti oggi, per esempio 03-D8 con le soglie
  56%/75% degli artt. 104-bis/ter, 06-D7/D8 composizione dei comitati, 11-D10 art. 67-ter, esempi 2015/MPS in 13-D9/D11) con
  l'indicazione della fonte; (b) le divergenze tra dispensa e norma (già trovate: nota 04 r. 94 contro nota 03 r. 363 su portafoglio
  immobilizzato; 06-D1 attribuisce la lett. d) alla l. 217/2011, la nota 05 r. 36 cita solo le direttive).
- `copertura.md`: per ogni argomento delle note 01-12 (`nota:riga`) gli id che lo coprono, oppure «esclusa» con il motivo. È la
  prova della copertura ed è ancorata all'hash di ciascuna nota al momento del controllo: dopo un giro di `integra-appunti` si
  ricontrollano solo le note cambiate (il volume copre la dispensa com'è alla data dell'ultimo controllo).
- `mappa-id.yaml`: vecchio id → nuovo id, per tradurre riferimenti passati (memorie, scratchpad, `dubbi-verifica.md`).
- `dubbi-verifica.md` e `README.md` riscritti con le nuove sedute.

## 6. Dati, strumenti e skill

**Fonte unica: `rami.yaml`** in `.claude/skills/capire-legb-2/data/`: per ogni ramo nome, punto, descrizione; per ogni seduta titolo,
file, note di dispensa di provenienza; per i Percorsi i punti attraversati. `domande.py` ne ricava `sez_punti`, `sez_note`,
`percorso_punti` e le liste che oggi sono scritte a mano nella classe `Corso`, così non si possono scostare. Le euristiche che oggi
dipendono dalla sezione (`crr_sections`, `dlgs_sections`, `crr_bare`, `note_ctx`: come leggere un «art. N» nudo, se CRR, TUB o d.lgs.
180/2015) passano a un attributo per domanda, che ogni domanda spostata porta con sé dalla sezione di origine: le sedute S2, S8,
S10 e S11 mescolano domande con abitudini di citazione diverse. Una vista leggibile dell'albero sta in `references/mappa.md`.

**Volume.** Un file per seduta, `LEGB2_Orale_SS_<slug>.md`, `SS` = 01..N; id `SS-Dn` (stesso formato di oggi, quindi regex e PDF
non cambiano). Front matter con titolo e sottotitolo «Punto P — Ramo — Seduta». Una breve introduzione nuova per ogni file. La
numerazione si fissa una volta sola alla fine della fase 0; le domande nuove prendono il numero libero successivo nella loro seduta,
per non spostare gli id esistenti.

Gli slug delle sedute devono differire da quelli delle vecchie sezioni: il controllo di troncamento di `verifica_orale.py` confronta
ogni file con quello di `.bozze/` che ha lo stesso nome. `domande.py` serve anche LEGB-1 (`--corso 1`, importato da
`capire-legb-1/scripts/articolo.py`): il comportamento per LEGB-1 non cambia.

**Spostamento senza riscrittura.** Uno script una tantum legge i file vecchi, sposta i blocchi domanda per id secondo `rami.yaml`
e verifica che nessun blocco manchi, si duplichi o cambi un solo carattere. Solo dopo, le riformulazioni.

**`domande.py`** (ID e logica da adattare): nuovi filtri `--ramo` e `--seduta` per `list`, `snodi`, `pick`, `ponti`; `snodi` per punto
mostra i rami e propone da dove cominciare, non 94 caselle; `snodi --ramo` dà la checklist con le sedute; la chiave `--punto`
resta. `verifica_orale.py`: ogni id sta in `rami.yaml`, nessuna seduta supera 8, id progressivi, `copertura.md` coerente. Test
(`tests/test_domande_corso.py`) aggiornati ai nuovi insiemi di sezioni e ai nuovi filtri. `build_esami.py` non richiede modifiche
(il pattern `LEGB2_Orale_*.md` è generico): produce un PDF per seduta e il volume completo.

**`capire-legb-2`.** Le invocazioni nuove: `ramo <nome|numero>`, `seduta <N>`, o il nome di un ramo («fondi propri», «partecipazioni»,
«SREP»). Un numero nudo da 8 a 11 resta un punto (retrocompatibile); i numeri dei rami non si usano da soli perché si
confonderebbero con i punti e con gli articoli 8-11 di LEGB-1. La modalità «capitolo intero» diventa «ramo intero»: checklist per
seduta, una seduta alla volta, segnalibro nella scheda. Per un punto, la skill elenca i rami e fa scegliere. Schede: `Scheda LEGB2 -
<ramo o seduta>.md` in `Schede/`, solo su richiesta. Punti, più punti, istituti e articoli funzionano come oggi.

**`orale-legb-2`.** Resta per punto; aggiunge `--ramo` per interrogare un ramo e mantiene il sorteggio che pesa i punti, così il
punto 8 non domina l'orale.

## 7. Fasi e punti di controllo

0. **Piano delle domande nuove.** Riverifica di ogni lacuna sul testo; elenco dei titoli nuovi e degli eventuali zoom delle 14
   domande tecniche, ciascuno con la seduta di destinazione; le sedute già piene che ne ricevono (S1, S7, S13, S14 hanno 8 domande)
   si dividono qui; layout finale delle sedute e `rami.yaml`. Dopo la fase 0 nessun id esistente cambia: se poi serve una seduta in
   più, prende il numero libero successivo e `rami.yaml` ne decide il posto nel ramo (come ordinare il volume completo lo stabilisce il
   piano). **Controllo non bloccante:** l'elenco dei titoli va a Silvio e il lavoro prosegue; se Silvio li cambia, si aggiusta `rami.yaml`.
1. **Riorganizzazione meccanica.** Backup, spostamento, `rami.yaml`, adattamento di script e skill, test, PDF per seduta. Il materiale è
   subito usabile con le due skill.
2. **Contenuto, ramo per ramo.** Riformulazione delle domande tecniche e scrittura delle nuove, con scrittore e revisore
   indipendente (uno per seduta toccata, circa dieci sedute; si conta prima di lanciare). Ordine: prima i rami del punto 8, che le
   lezioni hanno già chiuso (partecipazioni, credito e Centrale dei rischi, governo e controlli, poi il resto), poi i punti 9-11 con le
   note di oggi. Le lezioni durano fino al 18/12 (17 in tutto, appunti fino al 4/12) e cambieranno ancora le note 09-12: le lacune
   trovate lì oggi (MREL, ELA, gruppo nella risoluzione) valgono per le note attuali e il giro 2 le riverifica. Dopo ogni ramo un rapporto breve a Silvio (titoli riformulati e nuovi, riassunto delle differenze); il lavoro non si
   ferma ad aspettare, ma Silvio può fermarlo o correggere in qualsiasi momento.
3. **Audit finale.** Un nuovo controllo di copertura, fatto da agenti indipendenti sul volume finale; `copertura.md`,
   `OLTRE-LA-DISPENSA.md`, `dubbi-verifica.md`, README; ricompilazione dei PDF; verifica degli hash dei file protetti.
   **Controllo: Silvio conferma prima che i vecchi PDF per sezione vengano cancellati.**

## 8. Criteri di accettazione

1. Nessuna seduta ha più di 8 domande; ogni domanda sta in una sola seduta; ogni id è in `rami.yaml`.
2. Le 149 domande originali sono presenti: spostate senza modifiche (fase 1, verificato dallo script) o riformulate (diff riassunto a
   Silvio); nessuna tagliata senza sua decisione.
3. `copertura.md` assegna a ogni argomento delle 12 note almeno una domanda o un'esclusione motivata; l'audit finale indipendente non trova
   lacune importanti.
4. Ogni domanda nuova o riformulata ha avuto una revisione indipendente sul testo di legge; ciò che non si è potuto verificare è in
   `dubbi-verifica.md`.
5. `verifica_orale.py` e i test passano; i PDF si ricompilano.
6. `domande.py` risponde a `snodi/list/pick/ponti` con `--ramo` e `--seduta`, e a `--punto`; le due skill funzionano con le tre modalità.
   Per LEGB-1 un campione di comandi dà lo stesso output di prima.
7. Gli hash dei file protetti, confrontati dentro ogni sessione di lavoro, sono identici.

## 9. Lasciato al builder

Nomi dei file e degli slug delle sedute; l'ordine interno di ogni seduta; il numero esatto di domande nuove; i nomi dei flag e il
formato di `rami.yaml`; titoli delle introduzioni; se le sedute sottili (S16, S18) si fondono con una vicina dopo le domande nuove
(solo se la seduta risultante resta entro 8 e nello stesso ramo); come tenere insieme la numerazione dei PDF; il testo dettagliato delle
istruzioni delle due skill.

## 10. Scelte mie, da controllare

- L'approccio: file per seduta e id rinumerati, con `rami.yaml` come fonte unica. Alternative scartate: (A) un solo strato di rami sopra
  il volume, senza toccare id e file, che lascia i PDF in sezioni da 13-15 domande e non rispetta il tetto di 8 per seduta; (C)
  riscrivere il volume da zero per rami, che butta la revisione del 07-08/11 e rischia nuovi errori.
- Dispensa contro norma: vince la norma, con registro delle divergenze.
- Le domande con contenuto oltre la dispensa restano, elencate in `OLTRE-LA-DISPENSA.md`.
- I numeri nudi 8-11 restano punti; i rami si invocano per nome o con `ramo`.
- Le domande nuove si aggiungono in coda alla seduta per non spostare gli id.
- Fase 2 senza blocchi: rapporto breve dopo ogni ramo, Silvio può intervenire quando vuole. I punti 9-11 si fanno dopo le ultime lezioni.
- Zoom e sedute piene si decidono in fase 0, così il layout si congela una volta sola.
- Le euristiche di citazione (CRR, TUB, d.lgs. 180) passano da sezione a domanda.
