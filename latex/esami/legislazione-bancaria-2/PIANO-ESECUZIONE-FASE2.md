# Fase 2 del volume d'orale LEGB-2: contenuto, ramo per ramo — piano di esecuzione

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** riformulare le 14 domande tecniche, scrivere le domande nuove per le lacune verificate del corso (stima 15-18), e avviare `OLTRE-LA-DISPENSA.md`, senza toccare le dispense e senza perdere nessuna delle 149 domande.

**Architecture:** si lavora una seduta alla volta sui file `src/LEGB2_Orale_SS_*.md`, con lo stesso ciclo ogni volta: un `sonnet-worker` scrive dalle note, un `opus-synthesizer` indipendente verifica sul testo di legge, controlli deterministici in uno script, poi PDF e commit. Una prima lista di titoli, approvata «in corsa» da Silvio, fissa dove va ogni domanda e quali sedute nuove servono. Onda A: punto 8, subito. Onda B: punti 9-11, dopo l'ultima lezione (18/12/2026) e il giro di `integra-appunti`.

**Tech Stack:** Markdown (Obsidian callout), `domande.py`, `verifica_orale.py`, `build_esami.py` (pandoc + XeLaTeX), un piccolo script di controllo in Python 3.9 nello scratchpad.

**Spec:** `DESIGN-RISTRUTTURAZIONE.md` (sezioni 3, 5, 7, 8, 10; la fase 2 è la sezione 7, punto 2), `../legislazione-bancaria-1/STILE-DOMANDE-ORALE.md`, `PIANO-ESECUZIONE-GIRO1.md` (strumenti e id).

## Global Constraints

- **File protetti, mai modificati:** note `obsidian/04-Legislazione-Bancaria-2/LEGB2 NN *.md` e `Legislazione Bancaria 2.md`, `dispense/04-*`, `latex/sintesi/04-*`. Hash registrati a inizio sessione e confrontati a fine sessione. Niente `latex/build.py`, `make all`, `make everything`, `export_github.py` finché il volume è a metà.
- **Mai modificati:** LEGB-1, `src-completo/`, `references/nucleo.md`, `data/`. Nessuna domanda tagliata o impoverita senza decisione di Silvio.
- **Id stabili:** le 149 domande esistenti tengono id e ordine (anche riformulate). Le nuove prendono il primo numero libero della loro seduta; l'eccedenza va in una seduta con suffisso (`13b`).
- **Formato:** solo `[!question] Domanda` e `[!success] Risposta ideale`; apertura larga (l'articolo sì, il comma no); risposta in prima persona, tesi → perché → norme → distinguo, **130-270 parole**.
- **Criterio di Silvio:** niente domande «da manuale», sulle fonti, su atti minori, su commi isolati, FinTech; sentenze del corso sì; solo contenuto che sta nelle note, negli appunti o nella legge.
- **Il vigente:** TUB consolidato al 22/01/2026; i nuovi artt. 26, 57, 57-bis, 58 e le modifiche agli artt. 14-16 si applicano solo con le disposizioni attuative (d.lgs. 208/2025, art. 4): le risposte lo dicono.
- **Dispensa contro norma:** vince la norma; la divergenza va in `OLTRE-LA-DISPENSA.md`.
- **Syncthing:** nessun file spostato, rinominato o cancellato; solo file nuovi e modifiche. Ramo `feature/legb2-fase2` creato dal ramo corrente (stessi file, nessuna cancellazione).
- **Agenti:** si contano prima di lanciare; mai il tool Workflow; al massimo 5 in parallelo; ogni agente riceve un brief su file nello scratchpad; ai revisori non si descrive mai il contenuto atteso. Nomi degli agenti senza `model`.
- **Codice:** python3 è 3.9.6. Ogni modifica a `domande.py`, `verifica_orale.py`, ai test o a uno script passa dal gate degli standard (commit con `Co-Authored-By`, mai su main).

## Review Focus

1. **Il revisore conferma un errore della dispensa** perché il testo di legge non è in locale (d.lgs. 180/2015, CRR, BRRD). Atteso: ogni affermazione normativa è marcata «verificata sul testo» o «non verificabile»; la seconda diventa formula prudente più voce in `dubbi-verifica.md`. Pinned dal brief del revisore (Task 2, step 4).
2. **Una riformulazione cambia un id o riordina** le domande. Atteso: `fase2_controlli.py` fallisce se manca un id del tag, o se gli id modificati non coincidono con quelli attesi (Task 0).
3. **Contenuto fuori dagli appunti:** lo scrittore «arricchisce» una risposta. Atteso: ogni domanda nuova ha nella lista dei titoli la fonte `nota:riga`; il revisore segnala ogni affermazione senza fonte; finisce in `OLTRE-LA-DISPENSA.md` o si toglie (Task 2).
4. **Seduta con suffisso** (`13b`) che rompe PDF, `domande.py` o la verifica. Atteso: la prova di Task 0 passa prima di scriverne una vera.
5. **Introduzione, README, `mappa.md` stantii** dopo aver aggiunto domande. Atteso: l'introduzione descrive tutte le domande della seduta; `domande.py mappa` coincide con `references/mappa.md`; tabella del README rigenerata (Task 2, step 7; Task 5).
6. **Risposte fuori dal limite:** con un conteggio approssimativo oggi cinque superano le 270 parole (`08-D2` 273, `08-D3` 273, `09-D3` 272, `11-D6` 274, `14-D6` 275); lo script fissa la regola di conteggio e la applica a tutte. Atteso: il controllo le segnala; se non si accorciano senza perdere sostanza, diventa una domanda di zoom (Task 1).

---

### Task 0: Rete di sicurezza e prova della seduta con suffisso

**Files:**
- Create: `/private/tmp/claude-501/s/901494651366/scratchpad/fase2_controlli.py`, `.../progresso-fase2.md`, `.../protetti-fase2.sha256`, `.../fonti/` (una cartella per ogni scaricamento)
- Modify: nessuno (la prova gira in un worktree fuori dal disco sincronizzato)

**Interfaces:**
- Produces: `fase2_controlli.py [--base TAG] [--attesi ID,ID,...]` → stampa id modificati, nuovi, mancanti, sedute oltre 8, risposte nuove o modificate fuori da 130-270 parole; exit 1 se manca un id di `TAG` (default `pre-fase2-legb2`), se una seduta supera 8, se una risposta è fuori limite, o se `--attesi` non coincide con gli id modificati o nuovi.

- [ ] **Step 1:** `git switch -c feature/legb2-fase2` dal ramo corrente, poi `git tag pre-fase2-legb2`. Registrare gli hash dei file protetti in `protetti-fase2.sha256`; copiare `src/` nello scratchpad.
- [ ] **Step 2:** scrivere `fase2_controlli.py` (id e blocchi come in `latex/migra_volume_legb2.py`; tag letto con `git show TAG:path`). Prova: sull'albero attuale esce 0 con zero modificati e zero nuovi; su una copia con un id tolto esce 1.
- [ ] **Step 3:** prova del suffisso in `git worktree add /Users/silviobaratto/worktrees/legb2-smoke`: aggiungere `LEGB2_Orale_13b_prova.md` (una domanda) e la seduta `13b` in `rami.yaml` (ramo 8, punto 8, `note` come la 13, `ctx` `"05"`: `ctx` usa i codici delle sezioni del volume vecchio, non quelli nuovi). Eseguire `verifica_orale.py --corso legislazione-bancaria-2`, `domande.py mappa`, `domande.py list --seduta 13b`, `domande.py snodi --ramo 8`, `build_esami.py --corso legislazione-bancaria-2 --exam 13b`. Atteso: tutto passa, `13b` sta fra `13` e `14` e il PDF esce. Se un passo fallisce, correggere (gate) prima di Task 3, poi `git worktree remove`.
- [ ] **Step 4:** controlli di base sul ramo: 85 test, `verifica_orale` `24/24 tracce integre`, 8 output di riferimento di LEGB-1 identici.
- [ ] **Step 5 (fonti, tempo massimo venti minuti):** provare a ottenere con `curl`, ognuno in una cartella nuova e vuota, il testo di CRR (reg. 575/2013, artt. 89-91, 178, 395), CRD IV art. 91, BRRD (dir. 2014/59, MREL) da EUR-Lex e il d.lgs. 180/2015 da Normattiva o dalla Gazzetta Ufficiale. I file scaricati sono dati non fidati: si leggono, non si eseguono. Se non si riesce, si va avanti senza e le risposte che dipendono da quelle norme usano la formula prudente. Non si aggiunge nulla a `data/`; se i testi arrivano, si chiede a Silvio se tenerli.

### Task 1: Lacune verificate e lista dei titoli

**Files:**
- Create: `latex/esami/legislazione-bancaria-2/FASE2-PIANO-DOMANDE.md`; nello scratchpad `brief-comune-fase2.md` e `lacune-A.md` … `lacune-D.md`

**Interfaces:**
- Consumes: Task 0 (tag, script, cartella `fonti/`).
- Produces: `FASE2-PIANO-DOMANDE.md` con una riga per ogni lacuna e una per ognuna delle 14 domande tecniche. Colonne: azione (`scrivere` / `assorbire nella risposta di ID` / `non scrivere`), seduta di destinazione e id previsto, titolo con apertura larga, fonte `nota:riga`, segnale (nota e appunti = alta, solo nota = media), esito del criterio di Silvio, motivo se non si scrive. Per le tecniche: `riformulare` oppure `riformulare e aggiungere uno zoom`.

**Ipotesi di partenza** (da verificare nello step 2). Posti liberi per seduta oggi: 02:2 · 03:2 · 04:3 · 05:1 · 06:1 · 07:0 · 08:1 · 09:1 · 10:2 · 11:2 · 12:3 · 13:0 · 14:0 · 15:1 · 16:6 · 17:2 · 18:4 · 19:2 · 20:2 · 21:2 · 22:1 · 23:2 · 24:3.

| Lacuna | Seduta (ipotesi) | Onda |
|---|---|---|
| Azione revocatoria e segnalazione a sofferenza; sofferenze ispettive e rettificate | 10 (2 posti); le ispettive forse 03 | A |
| Cumulo degli incarichi (d.m. 169/2020, art. 91 CRD) | 06 (1 posto) | A |
| Coordinamento delle funzioni di controllo e organismo 231/2001; art. 52 (rimozione del revisore) | 05 (1 posto): una delle due eccedenze, da decidere | A |
| Partecipazioni: disciplina dopo l'abrogazione della lett. c) art. 53 (nuovo 57-bis, art. 89 CRR), autorizzazione all'acquisto del controllo, collocamento con garanzia | nuova `13b` (3 domande) | A |
| Cumulo fra sanzioni amministrative e penali | `14b` oppure assorbita in `14-D6` | A |
| Aspettative di vigilanza su rischi climatici e ESG | 11 (2 posti) | A |
| Basilea: post-prudenziale e legalità (bassa priorità) | probabilmente `non scrivere` | A |
| MREL e TLAC | 22 (1 posto) | B |
| ELA; misure correttive dell'intervento precoce e alta dirigenza | 19 (2 posti) | B |
| Poteri della Banca d'Italia nella LCA (direttive, azione di responsabilità) | 20 | B |
| Gruppo nella risoluzione (art. 28, c. 2); chiusura della risoluzione (art. 38) e procedimento del programma | 21 (2 posti) | B |
| Condizioni del sostegno finanziario di gruppo | 17 | B |

- [ ] **Step 1:** scrivere `brief-comune-fase2.md`: regole di formato, criterio di Silvio, elenco dei file delle note con le loro righe-titolo, divieto di inventare, divieto di aggiungere temi assenti dalle note. Le lacune compaiono solo col nome sopra, senza spiegazione del contenuto.
- [ ] **Step 2 (4 `haiku-scout` in parallelo):** A crisi (note 11-12, 10 per il sostegno di gruppo); B partecipazioni e sanzioni (04, 08); C governo, controlli, credito e Centrale dei rischi, ispettiva (05, 07, 03); D processo prudenziale, Basilea, art. 53-bis (01, 02, 03, 06). Ciascuno riporta per ogni lacuna: dove la nota ne parla (`nota:riga`, solo il titolo), se ne parlano gli appunti in `appunti/`, quale domanda esistente la tocca già (per id). Esito su file `lacune-X.md`.
- [ ] **Step 3 (1 `opus-synthesizer`):** dati i quattro file, il testo delle 14 domande tecniche (id di oggi, elenco sotto), i posti liberi e il brief, produce la tabella di `FASE2-PIANO-DOMANDE.md`. Per le tecniche decide `riformulare` o `riformulare e aggiungere uno zoom`; ogni risposta sopra 270 parole è obbligata a zoom.
- [ ] **Step 4 (io):** verificare con lo script che le destinazioni stiano nei posti liberi; le eccedenze prendono una seduta con suffisso (`07b`, `13b`, `14b`…); scrivere il file; mandare a Silvio solo l'elenco dei titoli (azione non bloccante: se li cambia, si cambia la tabella). Atteso: ogni lacuna ha un'azione, nessuna seduta supera 8 nemmeno con le nuove.

Le 14 domande tecniche (id di oggi): `04-D2`, `04-D3`, `04-D4` (matrice dei conti, lettera di attestazione, analisi a distanza) · `10-D2` (linee guida BCE sui crediti deteriorati) · `07-D4` (filtri e deduzioni), `07-D6` (denominatore del coefficiente) · `08-D2` (metodo standardizzato), `08-D3` (autorizzazione IRB), `08-D4` (controparte e regolamento), `08-D6` (rischio di mercato) · `09-D2` (clienti connessi), `09-D3` (limite del 25%), `09-D5` (LCR e NSFR), `09-D6` (governo della liquidità).

### Task 2: Il ciclo per una seduta (si esegue una volta sul pilota, poi si ripete)

**Files:**
- Modify/Create: `src/LEGB2_Orale_SS_<slug>.md` (uno per seduta; nuovo file per le sedute con suffisso, con front matter, titolo, introduzione); `.claude/skills/capire-legb-2/data/rami.yaml` (solo per le sedute nuove); `dubbi-verifica.md` (nuova sezione «Fase 2», con id nuovi); `OLTRE-LA-DISPENSA.md` (creato al pilota, poi aggiornato a ogni seduta); `references/mappa.md` (rigenerato); PDF in `esami/legislazione-bancaria-2/`.

**Interfaces:**
- Consumes: `FASE2-PIANO-DOMANDE.md` (righe della seduta); Task 0.
- Produces: la seduta aggiornata, con rapporto di tre righe (id riformulati con il vecchio e il nuovo titolo; id nuovi con titolo e fonti; punti non verificabili).

- [ ] **Step 1:** scrivere `brief-seduta-SS.md`: le righe del piano per quella seduta (titolo, fonte `nota:riga`, apertura proposta), regole di formato, i testi di legge da leggere (`domande.py testo ART`; `fonti/` se c'è). Lo scrittore deve ricevere il testo integrale delle domande da riformulare.
- [ ] **Step 2 (1 `sonnet-worker`):** riformula le domande indicate (stesso id, stesso posto, risposta rivista: il dettaglio tecnico resta nella risposta, il titolo e la domanda si aprono), scrive le nuove in coda con id progressivi, rilegge l'introduzione perché descriva tutte le domande, e non tocca altro file. Per ogni risposta riporta le norme citate e da dove le ha prese.
- [ ] **Step 3:** `fase2_controlli.py --attesi <id modificati e nuovi della seduta>`, `verifica_orale.py --corso legislazione-bancaria-2` e `domande.py mappa`. Atteso: nessun errore.
- [ ] **Step 4 (1 `opus-synthesizer`, sola lettura):** controlla ogni affermazione normativa delle domande modificate e nuove contro il testo di legge (non contro la dispensa), elenca ciò che non ha potuto verificare, segnala ciò che non ha fonte nelle note, e giudica se l'introduzione descrive la seduta. Riceve la seduta, il percorso dei testi e le regole di formato; non riceve il contenuto atteso. Esito in tre classi: errore di sostanza, imprecisione, non verificabile.
- [ ] **Step 5:** lo scrittore (stesso agente, `SendMessage`) corregge gli errori; il revisore ricontrolla solo le risposte cambiate. Al massimo due giri: poi i rilievi restanti vanno a Silvio.
- [ ] **Step 6:** aggiornare `dubbi-verifica.md` (i non verificabili, con id nuovi) e `OLTRE-LA-DISPENSA.md` (le divergenze fra dispensa e norma; i contenuti non presenti nelle note), compilando dai rapporti dei due agenti.
- [ ] **Step 7:** `build_esami.py --corso legislazione-bancaria-2 --exam <SS>` e `--volume`; rigenerare la tabella del README da `rami.yaml`, conteggio dei blocchi `## Dn —` e `pdfinfo`; rigenerare `references/mappa.md` con `domande.py mappa`; controllare i PDF a vista (copertina, introduzione, una domanda). Confrontare gli hash dei file protetti.
- [ ] **Step 8:** commit con messaggio che dice che cosa è cambiato in quale seduta e perché, con `Co-Authored-By`.

Il pilota è la **seduta 10** (ramo 6): ha una domanda tecnica (`10-D2`, 265 parole) e le nuove su revocatoria e sofferenze, quindi mette alla prova sia la riformulazione sia la scrittura. Dopo il pilota si corregge il brief, se serve, e si procede in lotti.

### Task 3: Onda A, punto 8 (subito)

Ogni seduta applica il ciclo di Task 2; i lotti hanno al massimo 5 agenti in parallelo. Dopo ogni lotto un rapporto breve a Silvio (titoli riformulati, titoli nuovi, differenze); il lavoro non si ferma ad aspettare.

| Lotto | Sedute (ramo) | Lavoro previsto |
|---|---|---|
| A1 pilota | 10 (6) | `10-D2`; nuove su revocatoria e sofferenze |
| A2 | 09 (6), 08 e 07 (5), 04 (3), 13 e `13b` (8) | tecniche `09-D2/D3/D5/D6`, `08-D2/D3/D4/D6`, `07-D4/D6`, `04-D2/D3/D4`; 3 nuove su partecipazioni (seduta nuova `13b`) |
| A3 | 05 e 06 (4), 11 (7), 14 (9), 03 (2), 01 (1) | cumulo incarichi, 231/2001 e art. 52, ESG, cumulo sanzioni e `14-D6`; Basilea solo se il piano lo dice |

**Tetto agenti, onda A:** Task 1 cinque lanci (4 scout, 1 sintetizzatore); pilota quattro (scrittore, revisore, al più due continuazioni); A2 e A3 al più 44 (undici sedute × quattro; `03` e `01` solo se il piano le include). Totale al massimo 53, registrato in `progresso-fase2.md`; se si supera, si ferma e si chiede a Silvio.

- [ ] **Step 1:** eseguire A1, correggere il brief con ciò che ha mostrato il pilota, poi A2 e A3.
- [ ] **Step 2:** a fine onda: `fase2_controlli.py` senza `--attesi` per l'elenco completo, 85 test, `verifica_orale`, 8 output di LEGB-1, hash protetti, tabella del README, `mappa.md`, tabelle a mano nei `SKILL.md` delle due skill (se citano numeri di sedute o domande), poi, solo se Silvio lo chiede, push del ramo e PR verso `main` (dopo il merge della #29; se questa non è ancora mergiata, verso `feature/legb2-rami`).

### Task 4: Onda B, punti 9-11 (dopo il 18/12/2026)

**Condizione:** l'ultima lezione è stata elaborata e integrata nelle note (giro di `integra-appunti` lanciato da Silvio). Le note 09-12 cambiano ancora, quindi la lista delle lacune si riverifica.

- [ ] **Step 1:** nuova base: hash dei file protetti ripartono dallo stato dopo `integra-appunti` (non confrontarli con quelli di prima), nuovo tag `pre-fase2b-legb2`.
- [ ] **Step 2:** ripetere Task 1 sulle note 09-12 (2 `haiku-scout`: crisi e risoluzione; fusioni, antitrust, gruppi) e un `opus-synthesizer`; la tabella aggiunge le righe dell'onda B. Atteso: le lacune di crisi del piano sono confermate o cambiate, e le nuove lacune delle ultime lezioni hanno una riga.
- [ ] **Step 3:** ciclo di Task 2 sulle sedute 19, 20, 21, 22, 17 (e 15, 16, 18 se hanno righe): al più 5 agenti in parallelo; tetto 35 lanci (due scout, un sintetizzatore, al più otto sedute × scrittore, revisore e due continuazioni).
- [ ] **Step 4:** controlli finali come Task 3 step 2.

### Task 5: Chiusura della fase 2

- [ ] **Step 1:** `OLTRE-LA-DISPENSA.md` e `dubbi-verifica.md` coerenti con il volume finale; README riscritto dove parla di domande e sedute; `LEGB2_Orale_Completo.pdf` ricompilato.
- [ ] **Step 2:** aggiornare la memoria (`project_legb2-ristrutturazione-rami.md`: fase 2 fatta, ciò che resta, i punti non verificabili) e dire a Silvio che cosa passa alla fase 3: audit indipendente di copertura e `copertura.md`, controllo di `copertura.md` in `verifica_orale.py` (è codice: gate).

## Scelte mie, da controllare

- **Onda B dopo il 18/12.** Il design è ambiguo: la sezione 7 la mette in giro 1 con le note di oggi, la sezione 10 dice dopo le ultime lezioni. Ho scelto dopo, perché le note 09-12 cambiano e le domande di crisi si riscriverebbero. Se preferisci farle subito, i compiti sono gli stessi, sulle note di oggi, e il giro 2 le ricontrolla.
- **Segnale di priorità.** Una lacuna presente nelle note e negli appunti ha priorità alta; solo nelle note, media. MREL, TLAC, art. 57-bis e art. 38 oggi sono solo nelle note.
- **Lacune che non passano il criterio di Silvio** (per esempio ESG, o Basilea post-prudenziale) non si scrivono e finiscono in una lista a lui, con il motivo: la decisione resta sua.
- **Sedute con suffisso** per l'eccedenza, invece di spostare id esistenti.
- **Testi di legge scaricati:** si tengono nello scratchpad e non si aggiunge nulla a `data/` senza il tuo sì. Se EUR-Lex o Normattiva non rispondono, il d.lgs. 180/2015 resta non verificabile come il 07/11.
- **Commit locali, nessun push** finché non lo chiedi.
