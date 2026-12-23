---
title: "I metodi DCF: modelli sintetici asset side ed equity side"
tags:
  - corso/finanza-strategica
  - tipo/lezione
corso: "[[Finanza Strategica]]"
source: "FSTR_Slide_03_Modelli-Valutazione-Finanziaria-Parte1.pdf"
text_layer: true
verified: true
generated: 2026-08-30
---

## Inquadramento

Il capitolo presenta i metodi **DCF** (Discounted Cash Flow), che portano dal valore dei singoli investimenti al valore dell'intera impresa. Al centro stanno i **modelli sintetici**, in ottica asset side ed equity side. Il riferimento è il capitolo 8 del testo BBS, fino al paragrafo 8.4.

I tassi di sconto, WACC per l'ottica assets e costo dell'equity per l'ottica equity, derivano dalle decisioni di investimento dell'impresa indebitata ([[FSTR 02-full Costo del Capitale|il costo del capitale]]). Dopo i DCF si trattano [[FSTR 06 Multipli di Borsa lez01|i multipli di borsa]], le operazioni di integrazione (crescita esterna) e la due diligence. Modelli analitici e terminal value sono in [[FSTR 04-full Modelli Valutazione Finanziaria Parte2|i metodi DCF analitici e il VAM]].

## Le grandezze di riferimento per la valutazione dell'impresa

> [!abstract] Definizione
> La valutazione d'impresa si conduce in due ottiche, **assets** ed **equity**. In ciascuna si individuano grandezze di riferimento sul piano del valore stimato, patrimoniale, reddituale, finanziario e del costo del capitale.
>
> | Dimensione | Ottica assets | Ottica equity |
> |---|---|---|
> | Valore stimato | Asset value (enterprise value, EV) | Equity value (capitalizzazione di mercato, MK CAP) |
> | Patrimoniale | CIN rettificato | Capitale proprio rettificato |
> | Reddituale | NOPAT normalizzato | Reddito di bilancio normalizzato |
> | Finanziario | FCFF (indicato anche come FCFO) | FCFE |
> | Costo del capitale | WACC | Costo dell'equity |

I dati contabili non bastano a determinare il valore effettivo dell'impresa, che spesso dipende da aspetti prospettici non riflessi nei bilanci, rivolti al passato. Nell'M&A la valutazione è invece prospettica e richiede grandezze e tassi coerenti con l'ottica scelta. In entrambe le ottiche la grandezza reddituale è normalizzata, cioè aggiustata in due diligence; il reddito di bilancio dell'ottica equity è l'ultima riga del conto economico.

In ottica asset l'azienda è osservata nella sua interezza, in ottica equity dal punto di vista di azionisti e soci, quindi non dei creditori. L'**enterprise value** è il valore del capitale investito nell'attività operativa, cioè il valore complessivo dell'azienda. Si scompone in due parti, di interessi contrapposti: il valore del capitale di rischio, degli azionisti (**equity value** o capitalizzazione di mercato, MK CAP), e il valore del debito netto, dei creditori. Quest'ultimo è la **posizione finanziaria netta** (PFN, in inglese net financial position, NFP), cioè il debito finanziario al netto della cassa:

$$EV = MK\,CAP + PFN$$

Ne segue che $MK\,CAP = EV - PFN$.

L'enterprise value dice quanto vale il business a prescindere da come è finanziato, senza guardare a debiti o liquidità. L'equity value risponde a una domanda di cassa e di regolamento: quanto si paga agli attuali soci per acquistare il 100% delle quote ed entrare in possesso dell'equity. Questo prezzo non coincide con il valore dell'azienda. Se si afferma che Riello vale 20 milioni, senza considerare debiti ed equity, la cifra è il suo enterprise value, mentre per acquisire il 100% delle quote si ragiona in logica di equity value. Nella PFN sono rappresentati i creditori: oltre ai soci, altri stakeholder ne determinano l'ammontare, anche quando è una disponibilità presso una banca.

La scomposizione dell'EV non va confusa con uno stato patrimoniale contabile, perché questo è a valori di costo, quindi contabili, e non di transazione. L'iscrizione delle immobilizzazioni al costo di acquisto o di produzione è prevista dall'art. 2426, n. 1, del Codice civile. In un'ottica di fonti e impieghi il concetto è però assimilabile: l'azienda ha un valore complessivo e gli impieghi sono sostenuti da fonti messe dai soci o dai creditori. In una compravendita siedono di solito al tavolo compratori e venditori, che ragionano sulla parte equity; accanto stanno i creditori, come la banca e altri soggetti con pretese di remunerazione.

## Relazione tra enterprise value ed equity value: esempi numerici

Gli esempi applicano $EV = MK\,CAP + PFN$ ai tre segni possibili della PFN, con valori in milioni di euro. La PFN nulla è rara: di norma è positiva o negativa.

La separazione tra equity value ed enterprise value è il tema ricorrente delle negoziazioni. Nelle transazioni la PFN è spesso negoziata: viene inclusa nel perimetro dell'operazione, e quindi nel prezzo, oppure esclusa. Per la stessa azienda l'enterprise value, cioè il valore concordato, non cambia al variare della PFN, come il valore di un immobile non dipende da mutui o ipoteche né dai beni di valore che contiene. La PFN opera come meccanismo di aggiustamento del prezzo, senza toccare il valore dell'azienda.

### Impresa indebitata (PFN > 0)

> [!example] Esempio
> | Impresa | Enterprise value (EV) | Equity value (MK CAP) | Debito (PFN) |
> |---|---|---|---|
> | Alfa | 60 | 15 | 45 |
> | Beta | 70 | 15 | 55 |
>
> Verifica: Alfa 15 + 45 = 60, Beta 15 + 55 = 70. A parità di equity value, l'EV varia in misura pari alla PFN (Beta ha PFN ed EV superiori di 10).

Con PFN positiva l'acquirente si porta dietro un debito, da rimborsare dal giorno dopo l'acquisto: per Alfa il capitale residuo è 45. Il debito di una PFN positiva, stimata dalla due diligence, si scala dal prezzo. In un esempio distinto, un'azienda valorizzata 100 con 45 milioni di debiti si paga 55.

In quest'ultimo esempio il totale attivo civilistico è 60 e comprende anche cespiti come un robot ammortizzato al 100%, iscritto a zero: rispetto all'attivo contabile l'azienda ha un plusvalore. Dal bilancio si porta il valore a 100 con i metodi di valutazione, DCF e multipli. L'importo versato dall'acquirente non coincide però con 100, perché l'aggiustamento si basa sempre sulla PFN.

### Impresa non indebitata (PFN = 0)

> [!example] Esempio
> | Impresa | Enterprise value (EV) | Equity value (MK CAP) |
> |---|---|---|
> | Gamma | 95 | 95 |
> | Delta | 74 | 74 |
>
> Senza debito, enterprise value ed equity value coincidono.

Nell'esempio dell'azienda valorizzata 100 (attivo contabile 60), senza debiti né liquidità il 100% delle quote si paga 100. Senza PFN il prezzo pagato corrisponde all'enterprise value, come per Gamma (95) e Delta (74).

### Impresa non indebitata con liquidità netta (PFN < 0)

Gamma e Delta hanno la stessa attività operativa del caso precedente (immobilizzazioni 95 e 74) e in più una cassa di 10. La PFN è quindi $-10$.

> [!example] Esempio
> | Impresa | Immobilizzazioni (attivo operativo) | Cassa | PFN | Equity value (MK CAP) | EV = MK CAP + PFN |
> |---|---|---|---|---|---|
> | Gamma | 95 | 10 | -10 | 105 | 95 |
> | Delta | 74 | 10 | -10 | 84 | 74 |
>
> Per Gamma 105 - 10 = 95, per Delta 84 - 10 = 74.

La cassa aumenta di 10 il valore per gli azionisti e lascia invariato l'EV, perché non fa parte del capitale investito nell'attività operativa. Con liquidità netta, nel passare dal valore dell'attivo operativo a quello per gli azionisti si somma la cassa anziché sottrarre il debito. Chiamare enterprise value l'intero attivo, cassa compresa (105 e 84), farebbe coincidere EV ed equity value e violerebbe $EV = MK\,CAP + PFN$.

Chi acquista una catena della grande distribuzione (Aliper, PAM, Esselunga) trova liquidità, cioè PFN negativa, perché il ciclo del circolante è inverso e il circolante negativo. Il cliente paga subito alla cassa, mentre Esselunga paga il fornitore (per esempio Danone) a 60 giorni: non ha crediti verso i clienti e tiene in cassa l'incasso fino al pagamento. L'acquirente si trova così un'azienda piena di cassa per effetto del business stesso, per esempio con 10 milioni sui conti correnti.

Nell'azienda valorizzata 100, con liquidità di 10 il valore resta 100, ma il venditore può chiedere che la liquidità sia pagata oltre ai 100 oppure scorporata. Se resta dentro, il 100% delle quote costa 110, perché il denaro che resta va pagato: l'acquirente diventa socio e ne dispone.

Quando la PFN è esclusa dall'operazione, alla vigilia dell'atto notarile si lascia di solito solo una piccola provvista, il minimo per riprendere l'attività il giorno dopo. Se la liquidità è elevata (ciclo inverso, cassa generata da vent'anni, con riserve di capitale e di patrimonio come contropartita contabile), prima della vendita i soci distribuiscono un dividendo straordinario. Esso svuota la cassa e riduce le riserve, posta contabile e non disponibilità reale. Il grosso della PFN esce così dall'azienda e ci si avvicina molto al caso di PFN nulla.

![](assets/fstr-03/fig01.png)

**Figura 1** — Scomposizione dell'enterprise value in equity value (MK CAP) e posizione finanziaria netta (PFN), con blocchi proporzionali ai valori in milioni di euro. Con PFN positiva l'EV supera l'equity value della PFN, con PFN nulla coincidono. Con PFN negativa l'EV è pari alle sole immobilizzazioni (95 e 74) e l'equity value (105 e 84) lo supera della liquidità netta (10).

## Richiami: EBIT, EBITDA e NOPAT

Le grandezze reddituali si ricavano dal bilancio riclassificato: chi valuta un gruppo dall'esterno, come un CFO o un manager di private equity, parte dal bilancio e lo riclassifica per ottenere EBIT ed EBITDA.

> [!abstract] Definizione
> Il **NOPAT** (Net Operating Profit After Taxes) è l'utile netto operativo, cioè l'EBIT al netto delle imposte. Misura il profitto netto generato dalle attività caratteristiche. Poiché parte dall'EBIT, prima degli oneri finanziari, non dipende dalla struttura finanziaria dell'impresa:
> $$NOPAT = EBIT \times (1 - t_c)$$

L'EBITDA coincide con il margine operativo lordo (MOL) e si ottiene sottraendo ai ricavi i costi operativi: materie prime, servizi, personale e oneri diversi di gestione, voce che appartiene ai costi operativi e non agli ammortamenti. Il conto economico seguente mostra la sequenza dall'EBITDA al reddito netto e il calcolo del NOPAT.

> [!example] Esempio
> | Voce | Valore |
> |---|---|
> | Ricavi | 150.000 |
> | Costo del venduto | -70.000 |
> | **EBITDA** | **80.000** |
> | Ammortamenti | -25.000 |
> | **EBIT** | **55.000** |
> | Oneri finanziari | -10.000 |
> | **EBT** (risultato prima delle imposte) | **45.000** |
> | Imposte (20%) | -9.000 |
> | **Reddito netto** | **36.000** |
>
> $$NOPAT = EBIT \times (1-t_c) = 55.000 \times (1-20\%) = 44.000$$

Il NOPAT (44.000) supera il reddito netto (36.000) di 8.000, pari agli oneri finanziari al netto del risparmio d'imposta: $10.000 \times (1 - 20\%)$.

Le voci del conto economico remunerano soggetti diversi: dopo l'EBIT l'azienda paga i creditori con gli oneri finanziari, cioè gli interessi sul debito, poi lo Stato con le imposte e infine i soci con i dividendi. Dopo i costi operativi e gli ammortamenti si arriva all'EBIT, 55.000 nell'esempio; se dall'EBIT si sottrae per primo quanto dovuto allo Stato, restano due soggetti, creditori e azionisti, tra cui si divide ciò che rimane, cioè il NOPAT. Il NOPAT è il livello di marginalità da cui si vede in modo pulito la redditività di un'azienda che ha già pagato tutti, Stato compreso, a esclusione di soci e creditori. Questo risultato intermedio non esiste nel conto economico civilistico e di solito nemmeno in quello riclassificato, dove si vedono l'EBIT e, come ultima riga, l'utile o la perdita d'esercizio: il NOPAT non si legge nel conto economico ma si costruisce con la formula.

Le imposte del NOPAT sono calcolate sull'EBIT, prima di pagare gli oneri finanziari, e non coincidono con i 9.000 del conto economico dell'esempio. Pagare gli interessi ai creditori non è un'attività caratteristica, e nemmeno distribuire dividendi, mentre le imposte sul reddito sono un onere che scaturisce dall'attività: lo Stato è trattato come un qualsiasi fornitore o dipendente che emette fattura. Nella logica reddituale il NOPAT è così l'analogo dell'FCFF: in un rendiconto finanziario in ottica asset si arriva a un livello di flussi di cassa subito prima di remunerare creditori e soci, e lo stesso risultato si ricerca nel conto economico.

Il NOPAT è un'approssimazione di un flusso di cassa ricavata dal conto economico, che non sempre dà un flusso di cassa affidabile; è comunque la grandezza più simile a un flusso di cassa che il conto economico offra. Il metodo DCF muove nel tempo flussi di cassa, e l'EBITDA non li rappresenta, perché non tiene conto degli ammortamenti e delle imposte: per questo nei DCF si usa il NOPAT. Nel metodo dei multipli dell'EBITDA ci si può invece fermare all'EBITDA.

## Esercizio svolto: EBIT e NOPAT dell'azienda Alfa

L'azienda Alfa di questo esercizio è distinta dall'impresa Alfa dell'esempio sull'enterprise value.

> [!example] Esempio
> **Dati.** Fatturato di € 568.000; acquisto di materie prime € 372.000; costo del lavoro € 58.000; affitto dell'immobile produttivo € 43.000; ammortamenti € 12.000; oneri finanziari € 22.000. Il carico fiscale stimato è il 27,9%.
>
> **Richieste.** Calcolare EBITDA e NOPAT, e il reddito netto d'esercizio.
>
> **Conto economico**
>
> | Voce | Valore |
> |---|---|
> | Fatturato | 568.000 |
> | Acquisto materie prime | -372.000 |
> | Costo del lavoro | -58.000 |
> | Affitti | -43.000 |
> | **EBITDA** | **95.000** |
> | Ammortamenti | -12.000 |
> | **EBIT** | **83.000** |
> | Oneri finanziari | -22.000 |
> | **EBT** | **61.000** |
> | Imposte d'esercizio | -17.019 |
> | **Reddito netto** | **43.981** |
>
> **Calcolo del NOPAT**
>
> | Voce | Valore |
> |---|---|
> | EBIT | 83.000 |
> | Imposte sull'EBIT | -23.157 |
> | **NOPAT** | **59.843** |

Le imposte sull'EBIT (23.157, cioè $83.000 \times 27{,}9\%$) differiscono dalle imposte d'esercizio (17.019, cioè $61.000 \times 27{,}9\%$) perché è diversa la base imponibile a cui si applica l'aliquota: l'EBIT nel primo caso, l'EBT nel secondo. La differenza, 6.138, è il risparmio d'imposta sugli oneri finanziari ($22.000 \times 27{,}9\%$), detto scudo fiscale. Ne segue il raccordo tra NOPAT e reddito netto: $59.843 - 22.000 + 6.138 = 43.981$.

## Richiami: capitale investito netto e capitale circolante netto

Lo stato patrimoniale riclassificato in ottica finanziaria contrappone al capitale investito netto le fonti di finanziamento:

| Capitale investito netto | Fonti di finanziamento |
|---|---|
| Capitale circolante netto (CCN) | Patrimonio netto (equity) |
| Capitale immobilizzato netto | Posizione finanziaria netta (PFN, debt) |

> [!abstract] Definizione
> Il **capitale investito netto operativo** (CIN) è la somma del capitale circolante netto (CCN) e delle immobilizzazioni caratteristiche nette:
> $$CIN = CCN + \text{Immobilizzazioni caratteristiche nette}$$

Il circolante ha due versioni: il capitale circolante commerciale (CCC), con crediti verso clienti, debiti verso fornitori e rimanenze, e il capitale circolante netto (CCN). Nello stato patrimoniale restano ratei e risconti, crediti e debiti tributari, debiti previdenziali, altri crediti e acconti. Non sono immobilizzazioni, equity né PFN e vanno quindi per differenza nel CCN, netto anche di queste voci. Il TFR, invece, è una forma di finanziamento e va in PFN, come i debiti scaduti da molto tempo ([[FSTR 08 Financial Due Diligence|la due diligence]]). Il CCN comprende così le rimanenze e la generalità dei crediti e dei debiti operativi.

Le due colonne dello stato patrimoniale riclassificato hanno per costruzione lo stesso totale: $CIN = \text{Patrimonio netto} + PFN$. Nelle formule successive CINO è il capitale investito netto operativo, CCNO il capitale circolante netto operativo e C.P. il patrimonio netto (capitale proprio).

## La valutazione assoluta (DCF)

La **valutazione assoluta** si concentra sull'impresa. Poggia sull'analisi delle sue caratteristiche (modello di business, strategie, management, patrimonio e così via) e sulla previsione delle performance economico-finanziarie future. Considera le sue politiche finanziarie, di finanziamento e di dividendo, e misura il suo rischio operativo e finanziario. Si basa su un criterio analitico di stima: si parte dai bilanci e dai business plan dell'impresa, senza ricorrere a parametri o indicatori esterni.

Il risultato è un insieme di **valori finanziari**, detti anche valori fondamentali o **valori intrinseci**. Hanno significato economico perché fondati sul principio di convenienza economica dell'investimento in capitale di rischio aziendale.

Per rischio operativo si intende il rischio di perdite derivanti da fallimenti o inadeguatezza dei processi interni, delle risorse umane e dei sistemi tecnologici, oppure da eventi esterni. Il rischio finanziario incide sulla liquidità aziendale ed è legato all'equilibrio tra flussi monetari in entrata e in uscita. Nel beta, invece, il rischio operativo è la leva operativa, cioè il rapporto tra costi fissi e variabili, e il rischio finanziario è l'indebitamento ([[FSTR 02-full Costo del Capitale|il costo del capitale]]).

Nei DCF il valore dell'azienda dipende dalla sua capacità di generare flussi di cassa futuri, attualizzati a un certo tasso. Il principio è quello del VAN: come il VAN valuta un investimento, il DCF valuta l'azienda trattandola come se fosse il progetto. I punti di forza del metodo sono due: consente di ragionare sulla capacità prospettica dell'impresa di generare risorse e di stimare sia i flussi di cassa attesi sia il rischio associato.

I limiti riguardano anzitutto la previsione del futuro, che è una forte assunzione: i flussi prospettici sono attualizzati a oggi, ma nulla garantisce che si realizzino. I flussi sono inoltre specifici dell'azienda, quindi il metodo guarda l'azienda e non il settore. Se i flussi stimati non sono attendibili, la valutazione non è credibile in una trattativa, a maggior ragione quando formule come la rendita perpetua proiettano per milioni di euro flussi che non lo sono. Alla base dei DCF c'è quindi una condizione delicata: i flussi di cassa devono essere sostenibili e credibili.

Un esempio di rendiconto finanziario di un'impresa reale è quello consolidato di Brembo, in migliaia di euro, per gli esercizi chiusi al 31 dicembre 2020 e 2019.

| Voce | 31.12.2020 | 31.12.2019 |
|---|---|---|
| **Disponibilità liquide e mezzi equivalenti all'inizio del periodo** | **168.559** | **195.871** |
| Risultato prima delle imposte | 156.044 | 307.691 |
| Ammortamenti/Svalutazioni | 207.550 | 196.630 |
| Plusvalenze/Minusvalenze | -1.695 | -2.157 |
| Proventi e oneri da partecipazioni al netto dei dividendi ricevuti | -413 | -3.984 |
| Componente finanziaria dei fondi a benefici definiti e debiti per il personale | 407 | 577 |
| Accantonamenti a fondi relativi al personale | 2.423 | 2.502 |
| Altri accantonamenti ai fondi al netto degli utilizzi | 48.618 | -52 |
| Risultato derivante da attività operative cessate | -304 | -6.422 |
| **Flusso monetario generato dalla gestione reddituale** | **412.630** | **494.785** |
| Imposte correnti pagate | -48.873 | -65.961 |
| Utilizzi dei fondi relativi al personale | -4.580 | -4.813 |
| *(Aumento) diminuzione delle attività a breve:* | | |
| rimanenze | -23.913 | -7.604 |
| attività finanziarie | 136 | -5 |
| crediti commerciali | 4.387 | 14.558 |
| crediti verso altri e altre attività | -9.175 | -6.306 |
| *Aumento (diminuzione) delle passività a breve:* | | |
| debiti commerciali | 910 | -90.846 |
| debiti verso altri e altre passività | 18.382 | -26.374 |
| Effetto delle variazioni dei cambi sul capitale circolante | -16.503 | -814 |
| **Flusso monetario netto generato/(assorbito) da attività operativa** | **333.401** | **306.620** |
| *Investimenti in immobilizzazioni:* | | |
| materiali | -162.052 | -213.657 |
| di cui diritto di utilizzo beni in leasing | -37.755 | -38.165 |
| immateriali | -28.273 | -38.111 |
| finanziarie | -182.862 | -131 |
| Prezzo di realizzo, o valore di rimborso, di immobilizzazioni | 4.205 | 6.589 |
| **Flusso monetario netto generato/(assorbito) da attività di investimento** | **-368.982** | **-245.310** |
| Dividendi pagati nel periodo | 0 | -71.541 |
| Acquisto azioni proprie | 0 | -11.329 |
| Dividendi pagati nel periodo ad azionisti di minoranza | -640 | -800 |
| Variazione di fair value di strumenti derivati | 648 | -1.920 |
| Nuovi contratti per beni in leasing | 35.616 | 38.167 |
| Rimborso passività per beni in leasing | -24.826 | -24.436 |
| Mutui e finanziamenti assunti nel periodo da banche e altri finanziatori | 425.000 | 103.518 |
| Rimborso di mutui e finanziamenti a lungo termine | -122.492 | -120.205 |
| **Flusso monetario netto generato/(assorbito) da attività di finanziamento** | **313.306** | **-88.546** |
| **Flusso monetario complessivo** | **277.725** | **-27.236** |
| Effetto delle variazioni dei cambi sulle disponibilità liquide e mezzi equivalenti | -1.054 | -76 |
| **Disponibilità liquide e mezzi equivalenti alla fine del periodo** | **445.230** | **168.559** |

Il flusso monetario complessivo è la somma dei flussi dell'attività operativa, di investimento e di finanziamento: nel 2020, $333.401 - 368.982 + 313.306 = 277.725$. Aggiungendo questo flusso e l'effetto dei cambi (-1.054) alla liquidità iniziale (168.559) si ottiene la liquidità finale di 445.230.

## La valutazione relativa (multipli)

> [!abstract] Definizione
> La valutazione relativa esprime un **valore relativo** dell'impresa, fondato sul confronto con imprese simili (*comparables*). Richiede l'applicazione di moltiplicatori, i **multipli di mercato**, ricavati dai prezzi che il mercato segna per i comparables, e conduce a **valori di mercato**, detti anche **prezzi probabili**.
>
> I multipli di mercato sono rapporti tra il prezzo di mercato (quotazione) di uno strumento azionario e una data grandezza di bilancio.

La valutazione è detta relativa perché mette in relazione l'impresa con altre aziende, di cui si applicano i multipli. Per valutare Brembo con i multipli, per esempio, non si usa il suo rendiconto finanziario, come nei DCF, ma il confronto con i comparables.

### Esempio: individuazione dei comparables nel settore automotive

Il primo passo è scegliere le imprese confrontabili, spesso quotate perché per esse è disponibile molto più materiale. Per Brembo si considerano quattro imprese automotive, confrontate per sede, dimensione e valutazione.

> [!example] Esempio
> | Azienda | Attività | Sede principale | Dipendenti | Valutazione (USD) |
> |---|---|---|---|---|
> | Brembo | Freni a disco | Stezzano (IT) | 10.868 (+3%) | 3,5 miliardi |
> | Kongsberg Automotive | Prodotti per l'automotive | Zurigo (CH) | 11.234 (+3%) | 265,9 milioni |
> | Ford Otosan | Veicoli e ricambi in Turchia | Istanbul (TR) | 14.145 | n.d. |
> | Subaru | Automotive e aerospazio (già Fuji Heavy Industries) | Tokyo (JP) | 36.910 | 13,2 miliardi |
> | BorgWarner | Tecnologie per veicoli a combustione, ibridi ed elettrici | Auburn Hills (US) | 49.300 (-1%) | 9,2 miliardi |

### Esempio: P/E e P/BV di Brembo, Sogefi e Valeo

Come comparables di Brembo si confrontano poi Sogefi e Valeo, della componentistica automotive, su due multipli: il P/E (prezzo su utili) e il P/BV (prezzo su valore contabile del patrimonio netto).

> [!example] Esempio
> | Azienda | P/E | P/BV |
> |---|---|---|
> | Brembo | 16,48 | 2,02 |
> | Sogefi | 51,53 | 0,54 |
> | Valeo | 22,99 | 1,09 |

Brembo ha il P/E più basso (16,48 contro 51,53 e 22,99) e il P/BV più alto (2,02 contro 0,54 e 1,09). Nello stesso settore i multipli possono quindi differire molto, e in senso opposto a seconda del multiplo considerato.

### Esempio: multiplo dell'EBITDA nel settore alimentare

> [!example] Esempio
> In questa tabella il multiplo dell'EBITDA è calcolato come capitalizzazione su EBITDA; il multiplo EV/EBITDA è invece un multiplo di ottica assets. Importi in migliaia di euro.
>
> | Azienda | Capitalizzazione | EBITDA | Multiplo EBITDA |
> |---|---|---|---|
> | Conagra Foods Inc. | 17.383.003 | 1.391.339 | 12,49 |
> | General Mills Inc. | 35.364.038 | 2.999.013 | 11,79 |
> | Kellogg Co. | 24.665.300 | 2.319.281 | 10,63 |
> | Marr S.p.A. | 1.269.299 | 105.674 | 12,01 |
> | Tyson Foods Inc. | 19.542.863 | 2.479.693 | 7,88 |
>
> Il valore medio del multiplo nel gruppo è $(12{,}49 + 11{,}79 + 10{,}63 + 12{,}01 + 7{,}88)/5 = 10{,}96$.

![](assets/fstr-03/fig02.png)

**Figura 2** — Multiplo EBITDA nel settore alimentare: da 7,88 (Tyson Foods) a 12,49 (Conagra Foods), media semplice 10,96. Sotto la media si collocano Kellogg e Tyson Foods.

Moltiplicando il multiplo (per esempio la media del gruppo) per l'EBITDA dell'impresa da valutare se ne stima il valore per analogia con i comparables. In senso stretto il numeratore dei multipli della tabella è la capitalizzazione di mercato, mentre l'EBITDA è calcolato prima degli oneri finanziari. Un rapporto coerente con l'EBITDA avrebbe al numeratore l'enterprise value (multiplo EV/EBITDA). Il tema è ripreso in [[FSTR 06 Multipli di Borsa lez01|l'ottica assets e l'ottica equity nei multipli]].

L'applicazione del multiplo è un'operazione aritmetica elementare, come moltiplicare un EBITDA per 3,2: la difficoltà sta a monte, perché occorrono un multiplo e un EBITDA rappresentativi. L'EBITDA viene quindi normalizzato con la due diligence e il multiplo deve essere il più appropriato.

Il multiplo non è univoco: tra i cinque operatori del food occorre scegliere, per esempio, tra Kellogg e General Mills, e ampliando la ricerca si trovano molti altri comparables, tutti diversi. Le imprese del gruppo sono in larga parte statunitensi. Si consideri un'impresa padovana di cereali. Tra le americane del gruppo, General Mills e Kellogg producono cereali e sono comparabili per prodotto, ma occorre valutare come li producono. Negli Stati Uniti il costo del personale può essere molto diverso e il mercato finale è diverso, perché prevale il consumo interno. Cereal Docks, grande operatore veneto dei derivati dei cereali, ha invece un EBITDA influenzato dal sistema Italia. Applicare all'impresa padovana il multiplo di Kellogg proietta su di essa le prospettive di crescita di imprese americane, ipotesi non scontata.

Il multiplo dell'EBITDA è il più diffuso, ma molto approssimativo. A chi chiede quanto vale un'azienda con un EBITDA di un milione, un advisor può rispondere che nel fashion il multiplo è 8, quindi 8 milioni, ma il contratto di compravendita non si fonda su quel prodotto. Si approfondiscono sia l'EBITDA sia il multiplo, e nessuna trattativa si conclude sul solo multiplo dell'EBITDA, che va sempre accompagnato da altri metodi.

Il multiplo dà comunque un'indicazione prospettica, perché sintetizza le prospettive di sviluppo che il mercato attribuisce ai comparables. Se un'impresa dei sistemi frenanti ha un EBITDA di 10 milioni e le comparabili dello stesso mercato sono valutate 4,5 volte l'EBITDA, l'impresa, allineata a esse, ha un valore stimato di $4{,}5 \times 10 = 45$ milioni.

Il multiplo dell'EBITDA è uno tra molti, e con i comparables se ne considerano sempre diversi. Con costi fissi elevati può non essere il più appropriato, perché non tiene conto degli ammortamenti. Per un'azienda come Ilva, che vive di altoforni, un multiplo senza ammortamenti non rappresenta il capitale investito e ne trascura una parte rilevante. Il multiplo dell'EBITDA è invece utilizzabile per un'azienda che non si basa interamente su un altoforno o sullo sfruttamento di una miniera.

Per un'azienda come Zara, che realizza fatturato sui volumi di vendita, conta più la capacità potenziale di sviluppare vendite che la redditività netta dell'EBITDA: servono multipli ancorati alle sales e non agli ammortamenti. Con la rete di negozi in affitto pesano personale, magazzino, utenze e pubblicità. Con l'IFRS 16, però, anche i negozi in locazione sono iscritti come diritti d'uso e ammortizzati, e gli ammortamenti non sono trascurabili.

## Valutazione assoluta e valutazione relativa: un approccio complementare

Nella professione si ritiene oggi più corretto associare le valutazioni assolute e relative, che differiscono per il sistema di osservazione. Con i multipli si guarda all'esterno, ai multipli osservati sul mercato; con il DCF si resta dentro l'impresa e si osserva quanta cassa genera o genererà. L'uso **complementare** dei multipli serve a individuare le **leve del valore** e le **leve di prezzo** (variabili di contesto) che guidano i prezzi del mercato finanziario e a coprire meglio le informazioni rilevanti per la valutazione.

Nella prassi, accanto ai DCF e ai multipli dell'EBITDA, si usa talvolta, anche come confronto, un terzo metodo, il **patrimonio netto rettificato**. Consiste nella ricognizione degli asset aziendali e nella stima, con perizie giurate, del loro valore commerciale, soprattutto per gli immobili.

I multipli dell'EBITDA e i DCF si basano sulle prospettive di guadagno, ricavate da dati esterni o dai flussi di cassa dell'azienda: in entrambi i casi non si considera il patrimonio né emerge il valore di mercato di asset importanti. Si consideri un'azienda che taglia la lamiera con un robot laser da un milione di euro invece che con una taglierina azionata da un operaio: né i DCF né i multipli rilevano la differenza. Il bilancio dice ancora meno: il robot è probabilmente ammortizzato secondo le tabelle fiscali al 25%, quindi in quattro anni arriva a zero, ma può tagliare per altri dieci.

Emerge così il disallineamento tra il valore netto contabile, calcolato con i principi contabili, e un valore di mercato, di recupero o di realizzo. Per questo la valutazione d'azienda comprende la rettifica del patrimonio, cioè la sua riconduzione a valori di mercato, soprattutto per le immobilizzazioni. Un fabbricato iscritto al costo storico (di acquisto) vale poco a bilancio ma può essersi apprezzato nel tempo. Lo stesso vale per le location dei negozi, le aree rivalutate, le città turistiche e le zone riqualificate o raggiunte da una nuova metropolitana.

Si supponga che la sede di un'azienda sia una casa ringhiera di Milano, vicino al Bosco Verticale, comprata vent'anni prima a 300.000 euro e che ora vale 3 milioni. A bilancio il valore cala con l'ammortamento (al 3% annuo, del 30% in dieci anni). Nessuno la venderebbe al costo d'acquisto né al valore di libro, ma i multipli dell'EBITDA e i DCF non considerano quanto vale una sede in quella posizione.

## I metodi DCF: formule generali

> [!abstract] Definizione
> Le formule generali dei metodi DCF dipendono dall'ottica di valutazione.
>
> Ottica assets (il valore dell'attività operativa è la somma dei FCFF attualizzati al WACC):
>
> $$V = \sum_{t=1}^{\infty} \frac{FCFF_t}{(1 + WACC)^t}$$
>
> Ottica equity (il valore del capitale proprio è la somma dei FCFE attualizzati al costo dell'equity):
>
> $$E = \sum_{t=1}^{\infty} \frac{FCFE_t}{(1 + r_E)^t}$$
>
> I due valori sono legati da
>
> $$E = V - D$$
>
> dove $D$ è il valore del debito finanziario netto (PFN).

Per usare tassi di sconto stabili, WACC e $r_E$ costanti nel tempo, i metodi assumono costanti nel tempo il rischio operativo e il rischio finanziario. Nelle formule va inserito un tasso di sconto, WACC oppure $r_E$, dato dal costo del capitale. Per il valore complessivo si considerano i flussi di cassa che residuano immediatamente prima di remunerare creditori e soci.

Nel rendiconto finanziario tale flusso è l'FCFF, che resta dopo tutte le voci della gestione, compresi investimenti e area tributaria. Manca solo l'area finanziaria (rimborso e accensione di finanziamenti, interessi, dividendi), che remunera creditori e soci. L'FCFF è il flusso adatto perché idealmente è quello che interessa a creditori e azionisti insieme.

Un flusso di pertinenza sia dei creditori sia degli azionisti, cioè di debito ed equity, si attualizza al WACC, che rappresenta le aspettative di entrambi. La formula è compatta, con la forma di una rendita perpetua (somma da uno all'infinito): non richiede di sviluppare i flussi e si applica molto rapidamente. Attualizzato al WACC e proiettato nel tempo, l'FCFF dà l'enterprise value, il valore dell'azienda a beneficio di tutti, creditori e azionisti.

Agli azionisti interessa l'FCFE. I creditori sono pagati prima, nell'area finanziaria, e l'FCFE è l'ultima riga del rendiconto, il flusso che residua per gli azionisti. La loro aspettativa è il tasso $r_E$, e il valore dell'equity si ottiene con una rendita perpetua che proietta all'infinito il loro flusso.

Il limite è l'ipotesi di un flusso costante per un orizzonte illimitato: affermare che l'azienda vale tanto in base all'FCFE 2025 del bilancio depositato e a $r_E$ non ha fondamento, perché nulla indica che il flusso resti uguale. L'uso dei flussi di cassa non rende quindi di per sé attendibile il metodo. Con il solo bilancio, il tasso di crescita $g$ può essere ricavato dalla crescita prevista del settore (ricerche di mercato, studi annuali delle associazioni di categoria). Essendo costante e applicato a una rendita perpetua, va assunto con molta cautela ed è soggetto al limite della crescita nominale di lungo periodo dell'economia.

## I flussi finanziari di riferimento: dal MOL a FCFF e FCFE

Il flusso rilevante per le valutazioni si costruisce a cascata dal MOL attraverso cinque aree: gestione corrente, investimenti, straordinaria, capitale di terzi e capitale proprio.

> [!abstract] Definizione
> | Area | Voce | Flusso intermedio |
> |---|---|---|
> | Gestione corrente | MOL | |
> | | - Variazione CCNO | |
> | | | **Cash flow gestionale lordo** |
> | | - Flusso fiscale operativo (imposte + scudi - variazione dei debiti per imposte) | |
> | | | **Cash flow gestionale netto** |
> | Investimenti | -/+ Investimenti/disinvestimenti in capitale fisso | |
> | | | **Free cash flow to the firm (FCFF)** |
> | Straordinaria | +/- Proventi/oneri straordinari | |
> | Capitale di terzi | - Oneri finanziari netti | |
> | | + Scudo fiscale sugli oneri finanziari | |
> | | +/- Aumento/riduzione dei debiti finanziari | |
> | Capitale proprio | | **Free cash flow to equity (FCFE)** |

L'FCFF è il flusso disponibile per tutti i finanziatori, equity e debito. L'FCFE è il flusso residuo dei soli azionisti.

Nei rendiconti delle quotate i nomi variano (flusso di cassa delle attività operative, della gestione caratteristica o FCGC, free cash flow operativo). L'OIC dà indicazioni di massima sullo schema del rendiconto ma non sui nomi, a differenza dello stato patrimoniale civilistico.

Qualunque sia il nome (FCF, FCFO, FCGC), nel rendiconto di AIDA o di una quotata interessa il flusso che residua prima di remunerare il capitale di terzi e il capitale proprio. Restano da togliere l'area del capitale di terzi e quella dei soci, cioè i dividendi. Le componenti straordinarie, qui trascurate, sono diventate residuali con i nuovi principi contabili.

L'area dei finanziamenti comprende la variazione dei debiti finanziari e gli interessi pagati. Essendo flussi, possono essere entrate (nuovo indebitamento) o uscite (rimborsi, che riducono i debiti finanziari, e interessi). Nelle formule compare inoltre, con segno positivo, lo scudo fiscale, che non figura nei rendiconti perché non è una voce da valorizzare. Conta però in ottica M&A: è un risparmio di denaro legato all'indebitamento.

## I metodi DCF: modelli sintetici e modelli analitici

> [!abstract] Definizione
> | Modello sintetico | Modello analitico |
> |---|---|
> | Il valore degli assets o dell'equity si ottiene con **formule compatte**, che prevedono per esempio flussi costanti oppure flussi che crescono a un tasso costante. | Il valore degli assets o dell'equity si ottiene come somma di un **valore frutto di un piano esplicito** (3-5 anni) e di un **terminal value** attualizzato, calcolato con un metodo sintetico. |

Di norma si usa il metodo analitico, il cui vantaggio sui sintetici emerge nei periodi di discontinuità (per esempio grandi investimenti pluriennali o abbattimento del debito). In queste fasi i flussi non sono né costanti né crescenti a tasso costante e solo un piano esplicito può rappresentarli. Il terminal value è a sua volta ottenuto con un modello sintetico. Il metodo analitico è trattato in [[FSTR 04-full Modelli Valutazione Finanziaria Parte2|i metodi DCF analitici]] e il terminal value in [[FSTR 05 Annotazioni sul Terminal Value|le annotazioni sul terminal value]].

Le formule sintetiche sono approssimate perché hanno la forma della rendita perpetua, che proietta all'infinito un flusso costante o crescente a tasso costante. Il margine sulla crescita è limitato: la formula è una sola e il tasso si applica sempre in avanti.

Il piano esplicito evita di forzare le formule, perché la crescita si costruisce con un business plan invece che con un tasso costante. Copre almeno tre o quattro anni. Dove possibile nasce da una simulazione informatica o dalle proiezioni di ricavi, costi e altre voci chieste a tutte le aree aziendali, così da prevedere il business con ragionevole certezza. Un piano a sette anni è poco attendibile, perché con l'incertezza geopolitica una previsione così lunga è molto azzardata.

La durata del piano deve rappresentare la realtà dell'impresa: per un'impresa che avvia un'attività il piano copre i primi anni, con flussi molto particolari e obiettivi di crescita. Le ipotesi sono fissate da chi redige il piano e comprendono le analisi di scenario, di norma tre (normale, ottimistico, pessimistico). Poiché determinano il valore, devono essere coerenti con il mercato: una crescita dei ricavi del 5% in un settore che non cresce è un errore. La crescita dei costi va fissata tenendo conto dell'inflazione. Per i ricavi va stabilito se la crescita viene dai volumi o dai prezzi, che possono salire anche a parità di volumi; per i costi, quali voci pesano di più, come trasporti ed energia.

Dal business plan si ricava il rendiconto finanziario previsionale. Se si disponesse del piano di Brembo e l'ultimo rendiconto fosse del 2025, il previsionale avrebbe le colonne 2026-2029 o 2030, cioè quattro o cinque FCFF, come nei progetti di investimento. Sono flussi ragionevolmente certi, perché stimati nel dettaglio dagli analisti o dall'azienda.

Al quinto o sesto anno il piano finisce e non si hanno più dati: ci si affida a stime ricavate dai bilanci, con le relative incertezze, e si proiettano i flussi fino alla fine della vita dell'impresa. Questa proiezione è il terminal value. Flussi del piano e terminal value si riportano entrambi al tempo zero.

## FCFF e FCFE in steady state e in steady growth

Le formule del flusso di cassa si semplificano in due ipotesi limite: flussi costanti (steady state) e flussi che crescono a tasso costante $g$ (steady growth).

### Steady state

> [!abstract] Definizione
> | Formula generale | Steady state |
> |---|---|
> | MOL | MOL |
> | - Variazione CCNO | 0 (variazione nulla) |
> | Cash flow gestionale lordo | → MOL |
> | - Flusso fiscale operativo | - Imposte operative |
> | Cash flow gestionale netto | → MOL netto |
> | -/+ Investimenti/disinvestimenti in capitale fisso | -/+ Ammortamenti |
> | Free cash flow to the firm (FCFF) | → **NOPAT** |
> | +/- Proventi/oneri straordinari | +/- Proventi/oneri straordinari |
> | - Oneri finanziari netti | - Oneri finanziari netti |
> | + Scudo fiscale sugli oneri finanziari | + Scudo fiscale sugli oneri finanziari |
> | +/- Aumento/riduzione dei debiti finanziari | 0 (nessuna variazione) |
> | Free cash flow to equity (FCFE) | → **Reddito di bilancio** |

In steady state il capitale circolante non varia, gli investimenti in capitale fisso reintegrano soltanto gli ammortamenti e il debito finanziario resta costante. Il MOL al netto di imposte operative e ammortamenti è il NOPAT, quindi il **FCFF coincide con il NOPAT**. Aggiungendo oneri finanziari, scudo fiscale e componenti straordinarie si arriva al reddito di bilancio, quindi il **FCFE coincide con il reddito di bilancio**. Il nome steady state deriva dall'ipotesi, abbastanza improbabile, che l'impresa replichi se stessa per sempre.

### Steady growth

> [!abstract] Definizione
> | Formula generale | Steady growth |
> |---|---|
> | MOL | MOL × (1+g) |
> | - Variazione CCNO | - g × CCNO |
> | Cash flow gestionale lordo | → MOL × (1+g) - g × CCNO |
> | - Flusso fiscale operativo | - Imposte operative × (1+g) |
> | Cash flow gestionale netto | → MOL netto × (1+g) - g × CCNO |
> | -/+ Investimenti/disinvestimenti in capitale fisso | - (g × C.F. + Amm. × (1+g)) |
> | Free cash flow to the firm (FCFF) | → **NOPAT × (1+g) - g × CINO** |
> | +/- Proventi/oneri straordinari | +/- Proventi/oneri straordinari × (1+g) |
> | - Oneri finanziari netti | - Oneri finanziari netti × (1+g) |
> | + Scudo fiscale sugli oneri finanziari | + Scudo fiscale × (1+g) |
> | +/- Aumento/riduzione dei debiti finanziari | + g × Debiti finanziari |
> | Free cash flow to equity (FCFE) | → **Reddito di bilancio × (1+g) - g × C.P.** |

Se l'impresa cresce per esempio dell'1% all'anno, questo 1% è il tasso di crescita $g$: ogni anno la dimensione è quella dell'anno precedente moltiplicata per $1 + g$. L'ipotesi è più vicina alla realtà dello steady state, ma la crescita si applica a un valore già cresciuto e, nella proiezione all'infinito, il valore cambia molto. Scegliere $g$ all'1% o all'1,8% dà risultati molto diversi.

Le grandezze economiche (MOL, imposte operative, ammortamenti, oneri finanziari, scudo fiscale) e patrimoniali (CCNO, capitale fisso C.F., debiti finanziari) sono quelle dell'ultimo esercizio e crescono a $g$, con alcune semplificazioni. Se l'impresa cresce dell'1%, anche il MOL cresce dell'1% ogni anno, ma per crescere servono più magazzino, crediti e denaro immobilizzato. Si assume che a una performance di $1 + g$ corrispondano rimanenze e crediti di $1 + g$. La liquidità bloccata erode una parte del MOL cresciuto, e $g \times CCNO$ esprime questa quota di circolante assorbita. Si assume anche che non si cresca senza investire in nuovi impianti, per cui ammortamenti e investimenti in capitale fisso salgono di $g$, amplificando anche la parte patrimoniale: ogni voce dipende da $g$. Un'impresa che cresce dell'1% può però non aver bisogno di nuovi impianti per due o tre anni: in tal caso le ipotesi forzano il ragionamento.

Al MOL netto $\times (1+g)$ si sottraggono gli ammortamenti $\times (1+g)$ e resta il $NOPAT \times (1+g)$. Vanno poi sottratti $g \times CCNO$ e $g \times C.F.$, che insieme valgono $g \times CINO$, perché $CINO = CCNO + C.F.$ Ne risulta $FCFF = NOPAT \times (1+g) - g \times CINO$.

Per il FCFE, il debito finanziario cresce anch'esso a $g$ e produce nuova raccolta $g \times D$. Poiché $CINO - D = C.P.$, il FCFE diventa:

$$FCFE = \text{Reddito di bilancio} \times (1+g) - g \times CINO + g \times D = \text{Reddito di bilancio} \times (1+g) - g \times C.P.$$

## Le formule dei modelli sintetici

Le formule compatte si ottengono sostituendo questi flussi nelle formule generali e sommando la serie: un flusso costante $F$ scontato al tasso $i$ vale $F/i$. Un flusso che cresce ogni anno al tasso $g$, con primo flusso $F_1$, vale $F_1/(i-g)$, purché $g < i$.

> [!abstract] Definizione
> **Steady state**
> $$V = \frac{NOPAT}{WACC}$$
> $$E = \frac{R.BILANCIO}{r_E}$$
>
> **Steady growth**
> $$V = \frac{NOPAT(1+g) - CINO \cdot g}{WACC - g}$$
> $$E = \frac{R.BILANCIO(1+g) - C.P. \cdot g}{r_E - g}$$
>
> Nelle formule $V$ è il valore in ottica assets (enterprise value), $E$ il valore in ottica equity (equity value), $g$ il tasso di crescita costante, $CINO$ il capitale investito netto operativo, $C.P.$ il capitale proprio, $WACC$ il costo medio ponderato del capitale e $r_E$ il costo dell'equity, cioè il rendimento atteso dagli azionisti.

Le formule servono quando mancano i flussi di cassa del rendiconto finanziario e si parte dal conto economico. In steady state si attualizzano NOPAT e reddito di bilancio, al posto di FCFF e FCFE, come una rendita perpetua. In steady growth entrambi crescono del fattore $(1+g)$, ma la crescita degli asset erode margine: in ottica assets il NOPAT è ridotto di $CINO \cdot g$, in ottica equity il reddito di bilancio di $C.P. \cdot g$.

## Esempio steady state: valutazione dell'impresa Alfa

> [!example] Esempio
> **Dati.** Dall'esercizio sull'azienda Alfa: NOPAT 59.843 e reddito netto 43.981; WACC stimato 5,8% e rendimento atteso dagli azionisti ($r_E$) 7,5%. Si chiede il valore in ottica assets e in ottica equity.
>
> **Ottica assets.**
>
> $$EV = \frac{NOPAT}{WACC} = \frac{59.843}{5{,}8\%} = 1.031.776$$
>
> **Ottica equity.**
>
> $$E = \frac{R.BILANCIO}{r_E} = \frac{43.981}{7{,}5\%} = 586.413$$
>
> **Posizione finanziaria netta implicita.** Dalla relazione $E = EV - PFN$:
>
> $$PFN = EV - E = 1.031.776 - 586.413 = 445.363$$
>
> | Grandezza | Valore |
> |---|---|
> | Enterprise value (ottica assets) | 1.031.776 |
> | Equity value (ottica equity) | 586.413 |
> | PFN implicita | 445.363 |

In steady state il FCFE coincide con il reddito netto: NOPAT meno oneri finanziari più scudo fiscale ($59.843 - 22.000 + 6.138 = 43.981$).

## Esempio steady growth: valutazione dell'impresa Alfa

> [!example] Esempio
> **Dati.** Stessi NOPAT (59.843), reddito netto (43.981), WACC (5,8%) e $r_E$ (7,5%). CINO € 760.000, capitale proprio € 302.000, crescita costante prevista $g$ = 2,0%.
>
> **Ottica assets.**
>
> $$EV = \frac{NOPAT(1+g) - CINO \cdot g}{WACC - g}$$
>
> Numeratore: $59.843 \times 1{,}02 - 760.000 \times 0{,}02 = 61.039{,}86 - 15.200 = 45.839{,}86 \approx 45.840$.
>
> Denominatore: $5{,}8\% - 2{,}0\% = 3{,}8\%$.
>
> $$EV = \frac{45.839{,}86}{3{,}8\%} = 1.206.312$$
>
> **Ottica equity.**
>
> $$E = \frac{R.BILANCIO(1+g) - C.P. \cdot g}{r_E - g}$$
>
> Numeratore: $43.981 \times 1{,}02 - 302.000 \times 0{,}02 = 44.860{,}62 - 6.040 = 38.820{,}62 \approx 38.821$.
>
> Denominatore: $7{,}5\% - 2{,}0\% = 5{,}5\%$.
>
> $$E = \frac{38.820{,}62}{5{,}5\%} = 705.829$$
>
> **PFN implicita.**
>
> $$PFN = EV - E = 1.206.312 - 705.829 = 500.483$$
>
> | Grandezza | Valore |
> |---|---|
> | Enterprise value (ottica assets) | 1.206.312 |
> | Equity value (ottica equity) | 705.829 |
> | PFN implicita | 500.483 |
