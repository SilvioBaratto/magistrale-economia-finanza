# Ristrutturazione LEGB-2 per rami, giro 1, fasi 0-1: piano di esecuzione

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking. In this repo the implementer of each task is a `sonnet-worker` (no `model` override), without per-task reviewers: the standards gate reviews the code.

**Goal:** Spostare le 149 domande del volume d'orale LEGB-2 in 24 sedute da 8 domande al massimo, raggruppate in 13 rami, e far lavorare `domande.py`, `capire-legb-2` e `orale-legb-2` per rami e per sedute, senza cambiare una parola delle domande esistenti.

**Architecture:** `rami.yaml` (dati della skill) è la fonte unica di rami, sedute, punti e note. Uno script una tantum sposta i blocchi domanda secondo `migrazione.yaml`, verifica che il testo sia identico e scrive `mappa-id.yaml` (vecchio id → nuovo id). `domande.py` ricava la sua configurazione da `rami.yaml` e traduce il contesto di citazione e i dubbi tramite `mappa-id.yaml`.

**Tech Stack:** Python 3.12, PyYAML 6, `unittest`, pandoc/XeLaTeX via `latex/build_esami.py`.

**Spec:** `latex/esami/legislazione-bancaria-2/DESIGN-RISTRUTTURAZIONE.md` (sezioni 3, 4, 6, 8). Questo piano copre le **fasi 0-1** del giro 1. La fase 2 (riformulazioni e domande nuove, con elenco dei titoli) e la fase 3 (audit) hanno un piano a parte, da scrivere dopo che la fase 1 è in uso: dipendono dall'elenco dei titoli nuovi, che oggi non esiste.

## Global Constraints

- **File protetti, mai modificati:** `obsidian/04-Legislazione-Bancaria-2/*.md` (note `LEGB2 NN *.md` e `Legislazione Bancaria 2.md`), `dispense/04-legislazione-bancaria-2*.pdf`, `latex/sintesi/04-Legislazione-Bancaria-2-sintesi/**`. Non lanciare `latex/build.py`, `make all`, `make everything`, `export_github.py`. Il controllo degli hash (Task 0) si ripete a fine di ogni task.
- Al massimo **8 domande per seduta**; ogni domanda in una sola seduta; id `SS-Dn`, con `SS` di due cifre, eventualmente con un suffisso di una lettera minuscola per sedute aggiunte dopo (`07b`).
- Ogni domanda: solo `> [!question] Domanda` e `> [!success] Risposta ideale` (`verifica_orale.py` rifiuta `[!info]`).
- Nessuna domanda cambia di un carattere: si cambia solo il numero nell'intestazione `## Dn — titolo`.
- Ramo `feature/legb2-rami`, mai commit su `main`; messaggi di commit che dicono cosa cambia e perché, chiusi da `Co-Authored-By: Claude Sonnet 5.5 <[indirizzo rimosso]>`. Commit solo di file di questo lavoro, mai `git add -A`.
- Codice Python: docstring in stile Google per ogni funzione pubblica, commenti solo per il perché, in inglese, nessun `TODO`. Il primo edit di codice è fermato una volta dal gate: leggere `~/.claude/standards/cheatsheet.md` e i capitoli indicati, poi ripetere.
- Syncthing: spostare e cancellare file in `latex/esami/legislazione-bancaria-2/src/` si propaga alle altre due macchine (autorizzato da Silvio per questa riorganizzazione). **I PDF in `esami/legislazione-bancaria-2/` non si cancellano né si spostano**: si chiede a Silvio a fine lavoro.
- Il comportamento di `domande.py --corso 1` (LEGB-1) non cambia.
- `python3` su questa macchina è la **3.9.6** (non la 3.12): ogni file Python nuovo comincia con `from __future__ import annotations`; niente `match`, niente `X | Y` fuori dalle annotazioni, niente `zip(strict=)`. Si prova sempre con `python3`.
- Scratchpad: `/private/tmp/claude-501/s/901494651366/scratchpad`.

## Review Focus

Casi che la specifica implica e nessun test di compito esercita da solo; ciascuno ha il test nel compito indicato.
1. Id vecchi riusati con un altro significato: `07-D1` oggi è la domanda sull'art. 53-bis, dopo la migrazione `07-D1` è «Fondi propri». Nessuna traduzione silenziosa; serve `domande.py vecchio ID` (Task 4).
2. Una seduta con suffisso (`07b`) deve essere letta da `load_volume`, `--seduta`, `dubbi` e dalla verifica (Task 3).
3. Un nome di file nuovo non deve coincidere con uno di `.bozze/` (il controllo di troncamento confronta per nome) (Task 1).
4. Dubbi di verifica: ogni domanda spostata deve ritrovare i suoi dubbi storici, e una domanda senza id vecchio non deve fallire (Task 3).
5. `snodi --punto 8` non deve più stampare 94 caselle in blocco: deve raggruppare per ramo e per seduta (Task 4).

---

## Layout delle sedute (decisione già presa, da copiare in `rami.yaml` e `migrazione.yaml`)

Rami: 1 Basilea e valore degli standard · 2 Forme di vigilanza nel TUB · 3 Segnalazioni e bilancio · 4 Governo societario e organi di controllo · 5 Adeguatezza patrimoniale e fondi propri · 6 Contenimento dei rischi · 7 Processo di controllo prudenziale · 8 Partecipazioni detenibili · 9 Sanzioni · 10 Altre forme di vigilanza · 11 Gruppi e vigilanza consolidata · 12 Crisi e risoluzione · 13 Percorsi tra i rami.

`ctx` = sezione vecchia da cui una domanda nuova (senza id vecchio) eredita le regole di lettura di «art. N». `note` = numeri delle note di dispensa (`LEGB2 NN`). Le domande vecchie sono nell'ordine in cui compaiono nella seduta (da cui il nuovo `Dn`).

| Cod. | Slug (nome file `LEGB2_Orale_<cod>_<slug>.md`) | Titolo | Ramo | Punto | Note | ctx | Domande vecchie, in ordine |
|---|---|---|---|---|---|---|---|
| 01 | Basilea-e-Valore-degli-Standard | Basilea e il valore degli standard | 1 | 8 | 1 | 01 | 01-D1…D8 |
| 02 | Forme-di-Vigilanza-La-Cornice | Le forme di vigilanza: informativa, regolamentare, ispettiva | 2 | 8 | 2,3,7 | 02 | 02-D1, 02-D2, 03-D1, 08-D1, 08-D2, 02-D9 |
| 03 | Vigilanza-Ispettiva | La vigilanza ispettiva | 2 | 8 | 7 | 08 | 08-D3…D8 |
| 04 | Segnalazioni-e-Bilancio | Segnalazioni di vigilanza e bilancio | 3 | 8 | 2 | 02 | 02-D3, 02-D10, 02-D11, 02-D12, 02-D4 |
| 05 | Organi-di-Controllo-e-Controlli-Interni | Organi di controllo, whistleblowing e controlli interni | 4 | 8 | 2,5 | 06 | 06-D2, 06-D10, 06-D11, 06-D12, 06-D6, 02-D7, 02-D8 |
| 06 | Governo-Societario | Il governo societario | 4 | 8 | 5 | 06 | 06-D1, 06-D4, 06-D5, 06-D7, 06-D8, 06-D9, 06-D3 |
| 07 | Fondi-Propri | Fondi propri e requisiti patrimoniali | 5 | 8 | 3 | 03 | 03-D2, 03-D3, 03-D10, 03-D11, 03-D4, 03-D12, 03-D5, 03-D6 |
| 08 | Requisiti-per-Tipo-di-Rischio | I requisiti per tipo di rischio | 5 | 8 | 3 | 03 | 03-D7, 03-D13, 03-D14, 04-D14, 04-D5, 04-D15, 04-D6 |
| 09 | Concentrazione-e-Liquidita | Concentrazione e liquidità | 6 | 8 | 3 | 04 | 04-D1, 04-D12, 04-D13, 04-D3, 04-D10, 04-D11, 04-D4 |
| 10 | Credito-Deteriorato-e-Centrale-dei-Rischi | Credito deteriorato e Centrale dei rischi | 6 | 8 | 2,3 | 04 | 02-D6, 02-D13, 04-D2, 04-D7, 04-D8, 04-D9 |
| 11 | SREP-e-Processo-Prudenziale | Lo SREP e il processo di controllo prudenziale | 7 | 8 | 2,3,6 | 02 | 02-D5, 03-D9, 03-D8, 07-D4, 07-D2, 07-D7 |
| 12 | Poteri-di-Intervento | I poteri di intervento (artt. 53-bis e 53-ter) | 7 | 8 | 6 | 07 | 07-D1, 07-D3, 07-D5, 07-D6, 07-D8 |
| 13 | Partecipazioni-Detenibili | Le partecipazioni detenibili | 8 | 8 | 4 | 05 | 05-D1…D8 |
| 14 | Sanzioni | Il sistema sanzionatorio | 9 | 8 | 8 | 09 | 09-D1…D8 |
| 15 | Fusioni-Cessioni-e-Modifiche-Statutarie | Modifiche statutarie, fusioni e cessioni (artt. 56-58) | 10 | 9 | 9 | 10 | 10-D1, 10-D2, 10-D3, 10-D4, 10-D6, 10-D5, 10-D9 |
| 16 | Antitrust-Bancario | L'antitrust bancario | 10 | 9 | 9 | 10 | 10-D7, 10-D8 |
| 17 | Gruppo-Bancario | Il gruppo bancario | 11 | 10 | 10 | 11 | 11-D1…D6 |
| 18 | Vigilanza-Consolidata | La vigilanza consolidata | 11 | 10 | 10 | 11 | 11-D7…D10 |
| 19 | Crisi-Risanamento-e-Intervento-Precoce | La crisi, il risanamento e l'intervento precoce | 12 | 11 | 11 | 12 | 12-D1…D6 |
| 20 | Amministrazione-Straordinaria-e-LCA | Amministrazione straordinaria e liquidazione coatta | 12 | 11 | 11 | 12 | 12-D7…D12 |
| 21 | Risoluzione-Principi-e-Presupposti | La risoluzione: principi e presupposti | 12 | 11 | 12 | 13 | 13-D1…D6 |
| 22 | Strumenti-di-Risoluzione-e-Bail-in | Strumenti di risoluzione e bail-in | 12 | 11 | 12 | 13 | 13-D7…D13 |
| 23 | Percorsi-I | Percorsi fra gli argomenti (I) | 13 | — | — | 14 | 14-D1…D6 |
| 24 | Percorsi-II | Percorsi fra gli argomenti (II) | 13 | — | — | 14 | 14-D7…D11 |

Punti attraversati dai Percorsi (per id nuovo): `23-D1` 8,11 · `23-D2` 11 · `23-D3` 8 · `23-D4` 8 · `23-D5` 8 · `23-D6` 8 · `24-D1` 8,10 · `24-D2` 10 · `24-D3` 11 · `24-D4` 11 · `24-D5` 10,11.

---

### Task 0: Preparazione e linea di base (la fa l'orchestratore)

**Files:** nessuno nel repo; scratchpad.

- [ ] **Step 1: Creare il ramo e il tag.** `cd "/Volumes/External SSD/Unive" && git switch -c feature/legb2-rami && git tag pre-rami-legb2`. Atteso: ramo creato dallo stesso commit di `main`, nessun file cambia.
- [ ] **Step 2: Copia di sicurezza.** `cp -R latex/esami/legislazione-bancaria-2 "$SCRATCH/legb2_backup_pre_rami"` e `cp -R esami/legislazione-bancaria-2 "$SCRATCH/legb2_pdf_backup_pre_rami"` (con `SCRATCH` = lo scratchpad).
- [ ] **Step 3: Hash dei protetti.** Scrivere in `$SCRATCH/protetti.sha256` l'output di `shasum -a 256` su: `find obsidian/04-Legislazione-Bancaria-2 -maxdepth 1 -type f -name '*.md'`, `find dispense -maxdepth 1 -type f -name '04-legislazione-bancaria-2*'`, `find latex/sintesi/04-Legislazione-Bancaria-2-sintesi -type f`. Il controllo è `shasum -a 256 -c "$SCRATCH/protetti.sha256"`: atteso `OK` per ogni riga. Se un giro di `integra-appunti` lanciato da Silvio cambia le note (lo si vede in `git log`), rigenerare il file e annotarlo.
- [ ] **Step 4: Linea di base.** `python3 -m unittest discover -s .claude/skills/capire-legb-2/tests -p 'test_*.py'` → `Ran 12 tests … OK`; `python3 latex/verifica_orale.py --corso legislazione-bancaria-2 --quiet` → `14/14 tracce integre`. Salvare in `$SCRATCH/golden_legb1/` l'output di: `domande.py --corso 1 list --punto 3`, `--corso 1 snodi --punto 5`, `--corso 1 ponti --punto 2,4`, `--corso 1 fonti 02-D1`, `--corso 1 pick --punto 7 --exclude 08-D1` (per `pick` il seme è casuale: usare `list` al suo posto se l'output varia).

### Task 1: Dati dei rami e della migrazione

**Files:**
- Create: `.claude/skills/capire-legb-2/data/rami.yaml`
- Create: `latex/esami/legislazione-bancaria-2/migrazione.yaml`
- Test: `.claude/skills/capire-legb-2/tests/test_rami.py`

**Interfaces:**
- Produces `rami.yaml`: `rami: [{id: int, nome: str}]` e `sedute: [{codice: str, slug: str, titolo: str, ramo: int, punto: int|null, note: [int], ctx: str}]` (campi presi dalla tabella sopra), più `percorso_punti: {id nuovo: [int]}` (per i Percorsi).
- Produces `migrazione.yaml`: `sedute: [{codice: str, domande: [id vecchio], intro: str}]`, con `intro` di 60-100 parole per seduta che dice solo quali domande seguono e come si collegano: nessuna affermazione giuridica nuova, nessun numero di articolo.

- [ ] **Step 1: Test.** In `test_rami.py` (`unittest`, carica i due YAML con `yaml.safe_load`): `test_every_old_question_is_assigned_exactly_once` (l'insieme degli id vecchi in `migrazione.yaml` coincide con l'insieme atteso, costruito dalle dimensioni congelate delle 14 sezioni vecchie `{01: 8, 02: 13, 03: 14, 04: 15, 05: 8, 06: 12, 07: 8, 08: 8, 09: 8, 10: 9, 11: 10, 12: 12, 13: 13, 14: 11}` e senza duplicati: 149. Mai dai file correnti di `src/`, che dopo il Task 3 hanno altri id); `test_no_seduta_has_more_than_eight_questions`; `test_codes_match_between_the_two_files`; `test_every_seduta_belongs_to_a_known_ramo`; `test_slugs_do_not_collide_with_drafts_folder` (nessun `LEGB2_Orale_<cod>_<slug>.md` uguale a un nome in `latex/esami/legislazione-bancaria-2/.bozze/`); `test_percorso_punti_covers_every_question_of_sedute_23_and_24`.
- [ ] **Step 2: Vederlo fallire** (`python3 -m unittest .claude/skills/capire-legb-2/tests/test_rami.py` non trova i file).
- [ ] **Step 3: Scrivere i due YAML** copiando la tabella; scrivere le 24 `intro` (testo nuovo, stile del volume: prosa italiana semplice).
- [ ] **Step 4: Rieseguire:** tutti i test di `test_rami.py` passano.
- [ ] **Step 5: Commit** dei tre file: «Aggiunge rami.yaml e migrazione.yaml: layout delle 24 sedute di LEGB-2».

### Task 2: Script di migrazione (provato su una copia)

**Files:**
- Create: `latex/migra_volume_legb2.py`
- Test: `.claude/skills/capire-legb-2/tests/test_migrazione.py`

**Interfaces:**
- Produces `parse_blocks(path: Path) -> list[Block]`, con `Block = {old_id: str, titolo: str, corpo: str}` (`corpo` = tutto ciò che segue la riga `## Dn — titolo`, fino alla domanda successiva, byte per byte).
- Produces `build_files(spec: dict, rami: dict, blocks: dict[str, Block]) -> tuple[dict[str, str], dict[str, str]]`: `(file nuovi, mappa id)`; file nuovi = nome file → contenuto (front matter con `title: «titolo»` e `subtitle: «Punto P del programma — Ramo R: nome»` (per i Percorsi «Punti 8-11 del programma — Ramo 13: …»), un solo `# titolo`, la `intro`, poi `## D{n} — titolo` rinumerati da 1 + `corpo`).
- Produces `migrate(src: Path, spec_path: Path, rami_path: Path, out: Path) -> dict[str, str]`: scrive i file nuovi in `out`, scrive `mappa-id.yaml` (`{id vecchio: id nuovo}`) accanto a `out`, restituisce la mappa. Non cancella nulla.
- CLI: `python3 latex/migra_volume_legb2.py` senza argomenti lavora su una cartella temporanea e stampa il riepilogo («149 domande in 24 file»); con `--apply` scrive i file nuovi in `src/` e `mappa-id.yaml` accanto a `src/`. I vecchi file non li cancella lo script: li rimuove il Task 3 con `git rm` (restano nella cronologia e nel tag `pre-rami-legb2`).

- [ ] **Step 1: Fixture e test.** Copiare i 14 file vecchi dal tag (`git show pre-rami-legb2:latex/esami/legislazione-bancaria-2/src/<nome>`) in `.claude/skills/capire-legb-2/tests/fixtures/volume_vecchio/` e committarli: i test non devono dipendere da `src/`, che dopo il Task 3 ha altri file. Test (scrivono in `tempfile.TemporaryDirectory`): `test_each_body_is_preserved_byte_for_byte` (per ogni id vecchio, il `corpo` del blocco nuovo è identico); `test_149_questions_in/out`; `test_new_headings_are_sequential_per_file`; `test_mappa_id_round_trips` (la mappa è iniettiva e ha 149 chiavi); `test_generated_files_pass_verifica_orale` (esegue `verifica_orale.py --corso legislazione-bancaria-2` su una copia: l'API è il modulo `latex/verifica_orale.py`; se non ha una funzione per una cartella arbitraria, aggiungerne una `controlla_cartella(src: Path) -> list[str]` che il suo `main` già usa).
- [ ] **Step 2: Vederli fallire** (modulo assente).
- [ ] **Step 3: Implementare** le tre funzioni e la CLI. Il `corpo` si conserva con un taglio a livello di riga, senza riscritture di testo.
- [ ] **Step 4: Test verdi.** Poi `python3 latex/migra_volume_legb2.py` (senza `--apply`): atteso «149 domande in 24 file».
- [ ] **Step 5: Commit:** «Aggiunge lo script che sposta le domande di LEGB-2 nelle 24 sedute».

### Task 3: Applicare la migrazione e adattare il nucleo di `domande.py`

**Files:**
- Modify: `latex/esami/legislazione-bancaria-2/src/` (24 file nuovi; i 14 vecchi con `git rm`)
- Create: `latex/esami/legislazione-bancaria-2/mappa-id.yaml` (prodotto dallo script)
- Modify: `.claude/skills/capire-legb-2/scripts/domande.py` (classe `Corso`, `load_volume`, `punti_of`, `dubbi_items`, `dubbi_for`, i sei punti che chiamano `citations(…, b["sez"])`)
- Test: `.claude/skills/capire-legb-2/tests/test_domande_corso.py`

**Interfaces:**
- Consumes `rami.yaml`, `mappa-id.yaml`.
- Produces in `domande.py`: `load_rami(path: Path) -> dict`; `Corso.rami: Path | None = None` (LEGB-2: `SKILL/"data"/"rami.yaml"`; LEGB-1: `None`); `Corso.percorsi` diventa `frozenset[str]` (LEGB-1: `frozenset({"11"})`; LEGB-2: `{"23","24"}`) e i confronti `== percorsi` diventano `in`; `percorso_punti` è per id completo per LEGB-2 (LEGB-1 invariato, chiave `"D1"`: `punti_of` prova prima l'id completo, poi `block["d"]`); `sez_punti`, `sez_note`, `percorsi`, `percorso_punti` di LEGB-2 derivano da `rami.yaml`; `load_mappa_id() -> dict[str, str]` (`{}` se il file non c'è, per LEGB-1); `ctx_of(block: dict) -> str | None`: sezione vecchia della domanda via mappa inversa, altrimenti `ctx` della seduta; `dubbi_for` traduce l'id nuovo nell'id vecchio e legge i dubbi storici della sezione vecchia; `crr_sections`, `dlgs_sections`, `crr_bare` restano indicizzati per sezione **vecchia** (invariati).

- [ ] **Step 1: Test (da rendere falliti subito).** In `test_domande_corso.py`: `test_ctx_of_follows_the_old_section` (la domanda nuova che era `04-D5` ha `ctx_of == "04"`; `08-D2`, che era `03-D13`, ha `"03"`: ricavarne gli id dalla mappa, non a mano); `test_dubbi_follow_the_moved_question` (`dubbi_for` della domanda che era `07-D4` restituisce gli stessi elementi di prima: i riferimenti sono gli output di `domande.py dubbi --id ID` per `07-D4`, `07-D1`, `03-D8`, `13-D9`, `12-D6` salvati nel Task 0 in `$SCRATCH/golden_dubbi_vecchio/`, da copiare in `tests/fixtures/dubbi_vecchio/` in questo step; confronto fra insiemi di righe `- …`); `test_question_without_old_id_has_no_historical_dubbi_and_does_not_fail` (blocco finto con id `11b-D1`: `dubbi_for` restituisce `([], 0)` senza eccezioni); `test_suffix_section_is_loaded` (cartella temporanea con un file `LEGB2_Orale_07b_Prova.md`: `load_volume` produce `sez == "07b"` e `--seduta 07b` lo trova); `test_every_seduta_is_in_rami_and_percorsi_have_punti`. Aggiornare i test esistenti che assumono sezioni `01…14` (insiemi attesi: i codici di `rami.yaml`).
- [ ] **Step 2: Eseguire i test e vederli fallire.**
- [ ] **Step 3: Applicare la migrazione:** `python3 latex/migra_volume_legb2.py --apply`; `git rm` dei 14 file vecchi di `src/`. Atteso: 24 file in `src/`, `mappa-id.yaml` con 149 voci, `verifica_orale.py` → `24/24 tracce integre`.
- [ ] **Step 4: Implementare** le interfacce sopra in `domande.py`. `dubbi-verifica.md` **non si modifica**: resta il registro storico per id vecchi.
- [ ] **Step 5: Test verdi, golden di LEGB-1 identici** (confrontare con `$SCRATCH/golden_legb1/`), `shasum -a 256 -c` dei protetti.
- [ ] **Step 6: Commit:** «Sposta le 149 domande di LEGB-2 in 24 sedute e fa derivare la configurazione di domande.py da rami.yaml». Due commit separati (volume; codice) se il gate lo chiede.

### Task 4: Comandi per ramo e per seduta

**Files:**
- Modify: `.claude/skills/capire-legb-2/scripts/domande.py`
- Test: `.claude/skills/capire-legb-2/tests/test_domande_corso.py`

**Interfaces:**
- Produces in `domande.py`: `parse_rami(spec: str) -> list[int]` (come `parse_punti`: `5`, `5,7`, `5-7`, `5 e 7`; errore leggibile fuori da 1-13; per LEGB-1 `sys.exit("LEGB-1 non ha rami")`); flag `--ramo` e `--seduta` (alias di `--sezione`, accetta suffissi) su `list`, `pick`; `snodi` accetta `--punto P` oppure `--ramo R` oppure `--seduta S` (uno obbligatorio); `ponti` accetta `--ramo A,B` (almeno due) oltre a `--punto`; nuovi sottocomandi `mappa` (stampa l'albero punto → ramo → seduta con numero di domande) e `vecchio ID` (stampa «ID (vecchio) → nuovo id» e il titolo nuovo; errore leggibile se l'id non è nella mappa).
- Comportamento: `snodi --punto N` raggruppa per ramo e per seduta (intestazioni `RAMO R — nome (k snodi in m sedute)`), non una lista piatta; `snodi --ramo R` dà la checklist del ramo, e chiude con «Percorsi del punto P: `snodi --punto P`»; nessun comando stampa risposte tranne `show`.

- [ ] **Step 1: Test:** `test_list_by_ramo_returns_only_its_sedute` (`--ramo 6` → id con codici `09` e `10`, 13 domande); `test_snodi_punto_8_is_grouped_by_ramo` (l'output contiene `RAMO 1` e `RAMO 9` e, fra due intestazioni di seduta, mai più di 8 righe di domanda); `test_snodi_ramo_has_at_most_eight_per_seduta`; `test_parse_rami_errors_outside_range`; `test_ponti_by_ramo_needs_two`; `test_vecchio_maps_old_to_new` (per due coppie lette dalla mappa); `test_vecchio_unknown_id_fails_cleanly`; `test_mappa_command_lists_24_sedute`; `test_pick_by_ramo_stays_in_ramo` (seme fisso se `pick` lo accetta; altrimenti 20 estrazioni, tutte nelle sedute del ramo); golden di LEGB-1 ancora identici.
- [ ] **Step 2: Vederli fallire. Step 3: Implementare. Step 4: Test verdi** e `python3 .claude/skills/capire-legb-2/scripts/domande.py mappa`.
- [ ] **Step 5: Commit:** «Aggiunge a domande.py i filtri per ramo e per seduta, mappa e vecchio».

### Task 5: Controlli della verifica

**Files:**
- Modify: `latex/verifica_orale.py`
- Test: `.claude/skills/capire-legb-2/tests/test_verifica_rami.py`

**Interfaces:**
- Produces `controlla_rami(src: Path, rami: dict) -> list[str]` (problemi, come le altre funzioni del file): file senza codice in `rami.yaml`; codice di `rami.yaml` senza file; seduta con più di 8 domande; id non progressivi. Chiamata da `main` solo per `legislazione-bancaria-2`.

- [ ] **Step 1: Test** su cartelle temporanee: 9 domande in un file → un problema che nomina il file e il numero; codice sconosciuto; file mancante; caso valido → `[]`.
- [ ] **Step 2-4:** fallire, implementare, verde; `verifica_orale.py --corso legislazione-bancaria-2` → `24/24` e nessun problema.
- [ ] **Step 5: Commit:** «Fa controllare a verifica_orale i rami e il tetto di 8 domande per seduta».

### Task 6: Le due skill

**Files:**
- Modify: `.claude/skills/capire-legb-2/SKILL.md`, `.claude/skills/orale-legb-2/SKILL.md`
- Create: `.claude/skills/capire-legb-2/references/mappa.md` (output di `domande.py mappa`)
- Test: `.claude/skills/capire-legb-2/tests/test_domande_corso.py` (`test_mappa_md_matches_command_output`)

- [ ] **Step 1: Test:** il contenuto di `references/mappa.md` è uguale all'output di `mappa` (si rigenera con il comando, non a mano).
- [ ] **Step 2: Riscrivere `capire-legb-2/SKILL.md`** (ogni sezione numerata resta, con questi cambi): frontmatter (`argument-hint` e `description`: `ramo`, `seduta`, nomi dei rami); §1 (tabella dei 13 rami con numero di sedute e note, invocazioni: numero nudo 8-11 = punto; `ramo N`, `seduta N` e i nomi dei rami; un punto chiede da quale ramo partire); §3-quater «Un capitolo intero» diventa «Un ramo intero» (checklist da `snodi --ramo`, una seduta alla volta, segnalibro nella scheda); §3-bis `ponti --ramo`; §5 nome scheda `Scheda LEGB2 - <ramo o seduta>.md` in `obsidian/04-Legislazione-Bancaria-2/Schede/`, solo su richiesta; elenco comandi con `mappa` e `vecchio`; avvertenza che gli id vecchi (`07-D1`) hanno oggi un altro significato e si traducono con `vecchio`; togliere ogni riferimento a «94 snodi» e alle sezioni 01-14. Il testo non descrive la ristrutturazione: descrive la skill com'è.
- [ ] **Step 3: Aggiornare `orale-legb-2/SKILL.md`:** `--ramo` in `pick` e in `list`; «sezioni» → «sedute»; il sorteggio per punto resta e se ne dice il perché (il punto 8 è il 63% delle domande); `vecchio`.
- [ ] **Step 4:** eseguire dalla radice ogni riga di comando dei due blocchi bash delle skill con argomenti d'esempio: tutte escono con codice 0 (tranne `show`, che non si lancia). Test di Step 1 verde.
- [ ] **Step 5: Commit:** «Adatta capire-legb-2 e orale-legb-2 ai rami e alle sedute».

### Task 7: README, PDF e consegna (la fa l'orchestratore)

**Files:**
- Modify: `latex/esami/legislazione-bancaria-2/README.md`
- Genera: PDF in `esami/legislazione-bancaria-2/`

- [ ] **Step 1: README:** sostituire l'elenco delle 14 sezioni con le 24 sedute (generato da `domande.py mappa`), aggiungere i rimandi a `DESIGN-RISTRUTTURAZIONE.md` e `mappa-id.yaml`. Non toccare le sezioni sul perché.
- [ ] **Step 2: Compilare:** `python3 latex/build_esami.py --corso legislazione-bancaria-2 --all --volume`. Atteso: 24 PDF nuovi e `LEGB2_Orale_Completo.pdf` rigenerato, nessun errore pandoc; `python3 latex/build_esami.py --list --corso legislazione-bancaria-2` mostra `pdf:si` per tutte le 24.
- [ ] **Step 3: Controlli finali:** test, `verifica_orale.py`, golden di LEGB-1, `shasum -a 256 -c "$SCRATCH/protetti.sha256"`, `git status` (nessun file protetto modificato).
- [ ] **Step 4: Commit** di README e PDF nuovi. Chiedere a Silvio se spostare i 14 PDF per sezione vecchi in `esami/legislazione-bancaria-2/_vecchie-sezioni/` (si propaga alle altre macchine); finché non risponde restano dove sono.
- [ ] **Step 5: Consegna:** dire a Silvio che da ora si studia con `/capire-legb-2 ramo …` o `seduta …` e che gli id vecchi sono stati rinumerati (`domande.py vecchio ID`).
