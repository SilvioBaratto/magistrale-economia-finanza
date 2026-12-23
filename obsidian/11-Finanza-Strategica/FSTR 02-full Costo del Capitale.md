---
title: "Il costo del capitale: WACC, CAPM, rischio Paese e beta unlevered"
tags:
  - corso/finanza-strategica
  - tipo/lezione
corso: "[[Finanza Strategica]]"
source: "FSTR_Slide_02-full_Costo-del-Capitale.pdf"
text_layer: true
verified: true
generated: 2026-08-30
---

## Oggetto del capitolo

Il capitolo tratta il tasso di sconto di un progetto di investimento quando l'impresa si finanzia anche con debito. È il costo medio ponderato del capitale (WACC), costruito dal costo del debito e dal costo del capitale proprio, stimato con il CAPM. Attualizza i flussi del progetto sia nel [[FSTR 01-full Progetti di Investimento|calcolo del valore attuale netto]] sia nei [[FSTR 03 Modelli Valutazione Finanziaria Parte1|metodi DCF di valutazione d'impresa]]. La collocazione nel programma è nell'[[FSTR 00 Intro Corso|introduzione al corso]]; riferimento: capitolo 7.3 del testo BBS, fino all'equazione 7.21.

## Il tasso di sconto di un progetto: Assets, Equity, Debts e WACC

L'impresa si rappresenta con tre blocchi: l'attivo (assets), finanziato da capitale proprio (equity) e debito (debts). Le due fonti hanno rischio e rendimento richiesto diversi: $r_E$ per gli azionisti e $r_D$ per i finanziatori. Per l'attivo nel suo complesso il tasso di sconto è il WACC.

![](assets/fstr-02/fig01.png)

**Figura 1** — Struttura assets, equity e debts: WACC per l'attivo, costo dell'equity stimato con il CAPM, costo del debito pari al tasso sui prestiti.

Lo schema è uno stato patrimoniale riclassificato (prospetto a fonti e impieghi), non civilistico: il capitale circolante contiene sia attività sia passività e non è né un attivo né un passivo. La riclassificazione mostra che a determinati impieghi corrispondono determinate fonti.

> [!abstract] Definizione
> Gli **assets** sono l'insieme dei beni e delle risorse economiche dell'azienda: impianti, macchinari, immobili, brevetti, capitale circolante, competenze, tecnologia. Permettono di produrre beni, erogare servizi e generare flussi di cassa, che si attualizzano al **WACC** (Weighted Average Cost of Capital).
>
> L'**equity** è la proprietà dell'azienda e sopporta l'intero rischio residuo della gestione. Riceve i flussi solo dopo che tutti i creditori sono stati soddisfatti e pretende un rendimento adeguato al rischio, $r_E$.
>
> I **debts** comprendono tutti i finanziamenti di banche, obbligazionisti e altri creditori. Hanno un costo esplicito in interessi ($r_D$) e rimborsi programmati, hanno priorità sugli azionisti nella distribuzione dei flussi e un rischio minore dell'equity.
>
> Il WACC combina i due costi, ciascuno pesato per l'incidenza della rispettiva fonte sul totale:
>
> $$WACC = r_E\,\frac{E}{E+D} + r_D(1-t_c)\,\frac{D}{E+D}$$

Il fattore $(1-t_c)$ porta il costo del debito al netto dello scudo fiscale. Gli interessi passivi sono deducibili, quindi l'aliquota $t_c$ ne riduce l'onere effettivo.

Gli assets sono di pertinenza di tutti gli stakeholders, soci o finanziatori terzi. Le fonti che fanno girare il capitale vengono da chi finanzia come socio e da chi finanzia come creditore, di solito una banca. I fornitori non sono finanziatori, perché sono già nel circolante e quindi negli assets.

Un socio può essere anche creditore: quando, anziché conferire capitale in beni o in denaro, presta denaro alla società, per quella porzione è un creditore. In alcuni bilanci il prestito compare tra le voci del passivo come "soci conto finanziamento". È frequente soprattutto quando l'azienda è provvisoriamente in tensione di liquidità: i soci prestano in via temporanea e la somma viene poi restituita.

## L'aliquota fiscale nella valutazione

L'aliquota da impiegare dipende dall'uso che se ne fa.

| Impiego | Aliquota |
|---|---|
| Margini | IRES (24%) più IRAP (3,9%), in totale 27,9% |
| WACC | Solo IRES (24%) |

Indicare l'aliquota con $t_c$ semplifica il carico fiscale effettivo: il reddito d'esercizio di una SRL o di una SPA è tassato con IRES e IRAP, su basi imponibili diverse, e il calcolo dell'imponibile spetta al commercialista. Negli esercizi e nei business plan si semplifica assumendo un carico del 28 o del 30% sull'utile ante imposte, e nelle proiezioni su più anni lo si stima tra il 27 e il 30%. Gli esempi del capitolo usano le aliquote della tabella.

Nel WACC si usa la sola IRES, perché è l'imposta che consente di dedurre gli interessi passivi sui finanziamenti, abbassando l'imponibile. Lo scudo fiscale è dunque legato agli interessi passivi e, tramite questi, all'IRES: si calcola con il risparmio del 24%.

## Il costo del debito

> [!abstract] Definizione
> Il **costo del debito** $r_D$ è il rendimento richiesto da chi presta denaro all'impresa, cioè il tasso di interesse effettivo del prestito. Compensa il valore del tempo e il rischio che l'impresa non rimborsi il finanziamento.

Prestano denaro le banche, gli obbligazionisti (se l'azienda ha emesso obbligazioni), altre istituzioni finanziarie ed enti statali o parastatali che finanziano crescita e investimenti a costo agevolato, come Invitalia e Simest. Rientra nel costo del debito anche il finanziamento soci, se è fruttifero.

> [!example] Esempio
> Su un finanziamento di 1 milione di euro al 5% annuo ($r_D = 5\%$) gli interessi sono 50.000 euro. Poiché sono deducibili, con IRES al 24% l'imposta si riduce di 12.000 euro: l'onere netto è di 38.000 euro, il 3,8% del finanziamento.
>
> $$r_D^{\,\text{post-tax}} = 5\% \times (1-24\%) = 3{,}8\%$$

Nella situazione contabile di un'azienda compaiono più finanziamenti, ciascuno con il proprio tasso: per esempio un anticipo export, un mutuo a 5 anni, un mutuo a 30 anni, il debito verso Simest per un macchinario. Con una semplificazione, $r_D$ è la media ponderata del costo di tutti i debiti, con pesi pari al valore di ciascun finanziamento sul totale:

$$r_D = \frac{\sum_i (\text{Debito}_i \times \text{tasso}_i)}{\sum_i \text{Debito}_i}$$

$$r_D^{\,\text{post-tax}} = r_D \times (1-t_c)$$

Se un'azienda ha un mutuo da 20 milioni di euro al 5% e un finanziamento da 500.000 euro all'1%, $r_D$ è molto più vicino al 5% che alla media semplice dei due tassi. Si considerano sempre i debiti finanziari, che maturano interessi, e non i debiti verso i fornitori. Per esempio, con IRES al 24% un tasso medio del 4,70% corrisponde, dopo lo scudo fiscale, a un costo effettivo del 3,57%.

Se i tassi dei singoli finanziamenti non sono noti ma si dispone del bilancio, $r_D$ si stima come rapporto tra gli oneri finanziari dell'esercizio e l'indebitamento medio. Questo è la media tra la posizione finanziaria netta (PFN, il debito finanziario al netto della cassa) di inizio periodo e quella di fine periodo:

$$r_D = \frac{\text{Oneri finanziari}}{\text{PFN media}}$$

Se mancano anche i dati di bilancio e l'unico tasso disponibile è il rendimento del titolo di Stato usato come tasso privo di rischio nel CAPM, si assume quel rendimento come $r_D$.

## Il costo del capitale proprio

> [!abstract] Definizione
> Il **costo del capitale proprio** $r_E$ è il rendimento che l'azionista si aspetta dall'investimento nell'impresa, come compenso del rischio a cui si espone. È l'obiettivo di rendimento che l'impresa deve garantire ai proprietari affinché accettino di investire capitale rischioso.

Il capitale proprio non ha garanzie e assorbe i rischi operativi, finanziari e di mercato: l'azienda è esposta ogni giorno a mercato, decisioni aziendali, concorrenza, vicende interne e sviluppo dei prodotti. Se l'azienda chiude o fallisce, il capitale conferito è perso.

In liquidazione gli azionisti vengono dopo tutti. Nella liquidazione giudiziale il ricavato paga prima i crediti prededucibili, poi quelli assistiti da privilegio, pegno o ipoteca nell'ordine fissato dalla legge, poi i chirografari, comprese le banche prive di garanzie. Sui beni mobili i crediti di lavoro dei dipendenti vengono subito dopo le spese di giustizia e prima di quelli tributari dello Stato. Agli azionisti va solo l'eventuale residuo: essendo ultimi nel rimborso, assorbono tutto il rischio rispetto agli altri soggetti, e per questo $r_E$ è quasi sempre più elevato di $r_D$.

In prima approssimazione $r_E$ si scompone in un elemento certo e in un elemento di rischiosità. Il primo è il tasso privo di rischio, che non dipende dal fatto di essere un'azienda ma dal vincolo di somme per un periodo: remunera il valore del tempo. Per esempio, 100 euro oggi valgono più di 100 euro tra un anno, e 100 euro tra un anno oggi ne valgono 98.

Al tasso privo di rischio si aggiunge un premio per il rischio, con due componenti: il rischio sistematico, misurato dal beta, e il rischio del Paese in cui l'impresa opera. Il rischio dipende quindi dal settore (per esempio industria pesante, telecomunicazioni, aerospaziale) e dal luogo in cui si esercita il business.

## Il CAPM

> [!abstract] Definizione
> Il **Capital Asset Pricing Model** (CAPM) dà il costo del capitale proprio come tasso privo di rischio più compenso per il rischio:
>
> $$r_E = r_f + \beta\,(R_m - r_f)$$
>
> | Componente | Nome | Interpretazione |
> |---|---|---|
> | $r_E$ | Costo del capitale proprio | Rendimento richiesto dagli investitori |
> | $r_f$ | Tasso privo di rischio | «Valore del tempo» |
> | $\beta$ | Moltiplicatore del rischio sistematico | «Quantità di rischio» |
> | $(R_m - r_f)$ | Premio per il rischio di mercato | «Prezzo del rischio» |
>
> Il termine $\beta\,(R_m - r_f)$ nel suo insieme è il **premio per il rischio**.

Il beta caratterizza l'impresa o il settore; il premio di mercato dipende dal mercato, cioè dal Paese dell'investimento. Per fissare $r_f$ e il premio occorre quindi considerare il rischio Paese.

## Il rischio Paese nel CAPM

Il **rischio Paese** è la componente di rischiosità del Paese a cui l'investimento si riferisce: per un'azienda o un progetto situati in Italia si ragiona sulla rischiosità dell'Italia. Dipende da solidità dei conti pubblici, debito sovrano, affidabilità delle istituzioni, stabilità politica (guerre civili, conflitti armati, governi che cambiano spesso) e corruzione. Vi concorrono anche l'efficienza del sistema giudiziario, la qualità delle infrastrutture, il rating, lo spread sovrano e i CDS. Sono gli aspetti che le società di rating valutano, per esempio confermando il rating dell'Italia: più il Paese è rischioso, più alto è il rendimento richiesto.

Il rischio Paese va misurato accanto al premio per il rischio di mercato, sia per un progetto di investimento sia per il business di un'azienda, come l'apertura di una filiale o l'acquisizione di un'azienda in quel Paese. Un'impresa veneta, per esempio, ha una controllata produttiva in Ucraina, dove un missile ha distrutto il capannone adiacente. Investire in un'azienda nella zona industriale di Kiev non comporta lo stesso rischio che investire nella periferia di Berlino o negli Stati Uniti.

Conta il Paese in cui si svolgono effettivamente le operations, non la sede legale, che può non coincidere con il luogo del core business. Una società con sede legale a Milano, dove c'è solo un ufficio, e tutti gli impianti produttivi in Congo ha il rischio in Africa.

Il rischio Paese si può incorporare nel CAPM in due modi: nel tasso privo di rischio (Alternativa 1) o nel premio per il rischio (Alternativa 2). Entrambe sono corrette; l'importante è la coerenza, cioè applicarne una sola lungo tutta la stima.

Una misura del rischio Paese è il Country Risk Assessment, pubblicato ogni anno da Coface, multinazionale attiva in gran parte nell'assicurazione dei crediti delle imprese. L'azienda cliente paga un premio per assicurare il monte dei crediti e, se per determinati motivi non ne incassa uno, viene rimborsata: più il credito è rischioso, più alto è il premio. Coface valuta il rischio di credito medio delle imprese di un Paese a partire da dati macroeconomici, finanziari e politici, e colloca i Paesi in una scala di classi.

| Classe | Giudizio (Coface) | Rischio Paese |
|---|---|---|
| A1 | Very low | Molto basso |
| A2 | Low | Basso |
| A3 | Satisfactory | Soddisfacente |
| A4 | Reasonable | Ragionevole |
| B | Fairly high | Abbastanza alto |
| C | High | Alto |
| D | Very high | Molto alto |
| E | Extreme | Estremo |

La mappa di Coface mostra che il rischio Paese varia sensibilmente da un'area all'altra, dal verde scuro (A1, very low) al viola più scuro (E, extreme). I Paesi in verde scuro sono pochi e l'Italia è nella classe B (fairly high): per questo il premio per il rischio Paese va considerato nella stima del costo del capitale.

Quella di Coface non è l'unica mappa del rischio Paese né un riferimento mondiale. Allianz ne pubblica una con altri colori (verde, giallo, arancio e viola) e altri parametri: i verdi sono molto simili a quelli di Coface, quindi le conclusioni sono più o meno le stesse, e in questa l'Italia è verde.

## Il tasso privo di rischio

> [!abstract] Definizione
> Come riferimento per il **tasso privo di rischio** $r_f$ si usa il rendimento dei bond governativi a rischio minimo nel Paese o nell'area di riferimento dell'impresa da valutare, il più prossimo in termini geografici. Per le imprese italiane è il **Bund tedesco a 10 anni** (esempio: 2,20%).
>
> I BTP italiani non sono privi di rischio: il loro rendimento incorpora già il rischio Paese dell'Italia.

La probabilità che la Germania non restituisca il Bund fra dieci anni è prossima a zero. Il BTP, anche nella variante BTP Valore, è proposto ai risparmiatori italiani come titolo a rendimento certo, ma è meno certo di un titolo tedesco. Da qui lo spread, il differenziale di rendimento rispetto al Bund, che per l'Italia misura il rischio, seppur minimo, di essere in Italia.

La tabella riporta il rendimento dei titoli di Stato decennali di venti Paesi e lo spread rispetto al Bund, in punti percentuali, al 10 novembre 2025; la Germania è il benchmark, con spread nullo per definizione. Il BTP rende il 3,45% contro il 2,71% del Bund, con uno spread di +0,74 punti percentuali. Gli spread, riportati come nella fonte, a volte differiscono di un centesimo dalla differenza tra i rendimenti arrotondati. A novembre 2026 il Bund decennale rendeva circa il 3,37-3,38% e lo spread dell'Italia era di 1,05 punti percentuali.

| Paese | Rendimento | Spread vs Bund |
|---|---|---|
| Australia | 4,43% | +1,73 |
| Austria | 2,99% | +0,29 |
| Belgio | 3,25% | +0,54 |
| Canada | 3,26% | +0,55 |
| Danimarca | 2,60% | -0,11 |
| Finlandia | 3,06% | +0,36 |
| Francia | 3,45% | +0,75 |
| Germania | 2,71% | (riferimento) |
| Grecia | 3,35% | +0,64 |
| Irlanda | 2,91% | +0,20 |
| Italia | 3,45% | +0,74 |
| Giappone | 1,77% | -0,93 |
| Paesi Bassi | 2,86% | +0,15 |
| Nuova Zelanda | 4,25% | +1,54 |
| Portogallo | 3,04% | +0,34 |
| Spagna | 3,21% | +0,50 |
| Svezia | 2,66% | -0,04 |
| Svizzera | 0,17% | -2,54 |
| Regno Unito | 4,57% | +1,87 |
| Stati Uniti | 4,13% | +1,42 |

I valori degli esempi di questo capitolo (BTP al 4,40%, Bund al 2,20%) sono indicativi e non coincidono con quelli della tabella.

## Alternativa 1: il rischio Paese nel tasso privo di rischio

Il tasso privo di rischio è il rendimento dei bond governativi del Paese di riferimento dell'impresa da valutare, comprensivo del rischio Paese (esempio: BTP italiano a 10 anni, 4,40%). Il premio di mercato è quello base, dei Paesi con rischio Paese minimo (esempio: Stati Uniti, 4,12%).

## Alternativa 2: il rischio Paese nel premio per il rischio

Il tasso privo di rischio è quello puro (il Bund) e il premio per il rischio di mercato ha due componenti.

> [!abstract] Definizione
> Il **Market Risk Premium** (MRP), o premio per il rischio «base», è il premio per investire nel mercato azionario invece che in un titolo privo di rischio. Si calcola su mercati a rischio Paese molto contenuto, tipicamente gli Stati Uniti, e riflette il rischio sistematico globale, non specifico del Paese. Deriva da serie storiche di rendimenti azionari e obbligazionari; Damodaran lo aggiorna ogni anno.
>
> Il **Country Risk Premium** (CRP), o spread di rischio specifico del Paese, è il premio richiesto per un Paese più rischioso di quelli di riferimento. Si ricava dal CDS (Credit Default Swap) sul debito sovrano, per esempio il CDS Italia, che misura il rischio percepito dagli investitori che lo Stato non onori i suoi impegni finanziari. Riflette la percezione sul debito pubblico e le condizioni politiche ed economiche ed è comparabile a uno spread. Il CDS, o lo spread legato al rating, viene «azionarizzato», cioè moltiplicato per un coefficiente che corregge la volatilità relativa, e diventa CRP.

In Damodaran il coefficiente è il rapporto tra la volatilità del mercato azionario del Paese e quella dei suoi titoli di Stato:

$$CRP = \text{spread sovrano} \times \frac{\sigma_{\text{azioni}}}{\sigma_{\text{obbligazioni}}}$$

Con i valori di Damodaran (2024), l'MRP è l'Equity Risk Premium degli Stati Uniti, 4,12%, e il CRP dell'Italia, ricavato dal CDS, è l'1,08%. Il premio per il rischio di mercato applicabile all'Italia è la loro somma:

$$4{,}12\% + 1{,}08\% = 5{,}20\%$$

## Esempio: il costo del capitale proprio per un'impresa italiana

> [!example] Esempio
> Il CAPM si applica a un'impresa italiana con i metodi corrispondenti alle due alternative.
>
> **Metodo 1** (Alternativa 1):
>
> $$r_E = \underbrace{r_{BTP}}_{4{,}40\%} + \beta\,\underbrace{MRP_{USA}}_{4{,}12\%} = 4{,}40\% + 4{,}12\%\,\beta$$
>
> **Metodo 2** (Alternativa 2):
>
> $$r_E = \underbrace{r_{Bund}}_{2{,}20\%} + \beta\,(\underbrace{MRP_{USA}}_{4{,}12\%} + \underbrace{CRP_{Italia}}_{1{,}08\%}) = 2{,}20\% + 5{,}20\%\,\beta$$

I due metodi usano lo stesso beta. Il premio degli Stati Uniti misura il solo rischio generico di mercato, che non dipende dall'essere in Italia ma dall'essere sul mercato: è quello di un portafoglio di tutte le imprese in un Paese a rischio minimo. Nel primo metodo il rischio Paese dell'Italia è già incluso nel BTP; nel secondo il Bund non viene maggiorato e il rischio specifico dell'Italia, rappresentato dal CDS, si somma al premio degli Stati Uniti. In un quesito a risposta multipla i due metodi sono presentati come alternative equivalenti.

I due metodi collocano lo stesso rischio Paese in punti diversi della formula: le stime tendono a convergere, senza coincidere in generale. La differenza è

$$(4{,}40\% - 2{,}20\%) - 1{,}08\%\,\beta = 2{,}20\% - 1{,}08\%\,\beta$$

perché nel primo lo spread tra BTP e Bund (2,20 punti percentuali) entra per intero nel tasso privo di rischio, mentre nel secondo il rischio Paese (1,08%) è moltiplicato per il beta. Le stime coincidono solo per $\beta = 2{,}20/1{,}08 \approx 2{,}037$; per beta inferiori il primo metodo dà il valore più alto. La tabella mostra alcuni beta illustrativi.

| $\beta$ | Metodo 1 | Metodo 2 | Differenza (punti percentuali) |
|---|---|---|---|
| 0,50 | 6,46% | 4,80% | 1,66 |
| 1,00 | 8,52% | 7,40% | 1,12 |
| 1,50 | 10,58% | 10,00% | 0,58 |
| 2,037 | 12,79% | 12,79% | 0,00 |

Con i dati di novembre 2026 (BTP al 4,42%, Bund al 3,38%, CDS dell'Italia poco superiore all'1%, premio di mercato degli Stati Uniti), i due metodi danno valori abbastanza simili. Si sceglie l'alternativa in base ai dati disponibili.

## Il coefficiente beta

> [!abstract] Definizione
> Il **beta** misura quanto varia il rendimento di un titolo al variare del rendimento di mercato:
>
> $$\beta = \frac{COV(R_t;\,R_m)}{VAR(R_m)}$$
>
> dove $R_t$ è il rendimento del titolo valutato e $R_m$ quello del mercato.

La covarianza misura quanto i rendimenti del titolo si muovono insieme a quelli del mercato (è affine alla correlazione), e la varianza la variabilità dei rendimenti di mercato. Si usano i rendimenti, giornalieri o settimanali, di un indice di mercato (per esempio FTSE MIB o S&P) e del titolo, sugli ultimi due o cinque anni.

Il beta è stimato sui rendimenti dei titoli quotati, e le tavole di Damodaran ne riportano i valori per settore, calcolati dal 1999 sulle società quotate americane: per questo si parla sempre di rendimento del titolo. In Italia il ragionamento si presta meno, perché le società con titoli quotati sono poche. Per l'applicazione si può assumere, al posto del singolo titolo, il settore dell'impresa.

Le quotazioni dei tassi dei bond (i BTP) e le tavole di Damodaran sul premio per il rischio sono dati pubblici. Per il beta le tavole di Damodaran o simili riportano sia il beta del settore, dato dai beta delle singole imprese, sia quello della singola impresa. I due non coincidono, perché il secondo risente di fattori più specifici: per esempio, il beta dell'ILVA differisce da quello del settore metallurgia. Entrambi risentono del diverso grado di indebitamento, quindi sono beta levered. Nelle formule del CAPM si usa il beta di settore delle tavole, non il beta dell'impresa che i siti finanziari riportano nel profilo di una società quotata. Quest'ultimo è un beta rettificato, cioè il beta di settore ponderato con le peculiarità dell'azienda.

Il beta dipende da tre grandezze: ciclicità dei ricavi, leva operativa e indebitamento. La ciclicità dei ricavi è propria di alcuni settori e delle loro imprese, ed è più evidente nei sottosegmenti che nelle categorie generali come food and beverage. I produttori di gelati hanno una stagionalità annuale dei ricavi simile tra loro, diversa da quella di un'impresa di abbigliamento o automobilistica. Alcune imprese sono inoltre più esposte: chi vende sciroppi per la tosse concentra la pubblicità in autunno, mentre i prodotti per il mal di testa si pubblicizzano a giugno-luglio e gennaio-marzo, tra chiusure di bilancio ed esami.

La leva operativa, o rischio operativo, è la proporzione tra costi fissi e variabili. Un call center vive di personale e ha quasi solo costi variabili, mentre un'impresa siderurgica come l'ILVA ha quasi solo costi fissi: chiudere un altoforno non è come chiudere un call center.

Il terzo fattore è l'indebitamento, o rischio finanziario (la leva), che nelle imprese italiane sposta il peso sul beta e distorce in parte il ragionamento. Le PMI italiane sono tipicamente sottocapitalizzate: se ogni fabbisogno è coperto dalla banca, il passivo si gonfia di debiti e il capitale di rischio resta scarso. L'indebitamento comporta lo scudo fiscale. Si considerino due imprese con 100 euro di capitale, la prima finanziata per il 60% con debito bancario e per il 40% con equity, la seconda solo con equity. Solo la prima ha lo scudo fiscale sui 60 euro di debito: le due non sono nella stessa condizione, perché quella indebitata sfrutta un risparmio fiscale.

Tra imprese dello stesso settore ciclicità dei ricavi e rischio operativo possono differire poco, perché il settore determina struttura dei costi e ciclicità dei ricavi, mentre l'indebitamento può essere molto diverso. Per questo, tra imprese con leve diverse, il beta osservato va rettificato per la leva finanziaria, tanto più in Italia, dove le imprese sono molto indebitate. La rettifica si ottiene con il beta unlevered, descritto più avanti.

La tabella associa i valori del beta ai settori tipici.

| Valore | Interpretazione | Settori tipici |
|---|---|---|
| $\beta > 1$ | Il titolo (l'azienda) varia più che proporzionalmente al variare del mercato | Settori fortemente ciclici: automotive, costruzioni e materiali edili, lusso e alta moda, turismo, compagnie aeree, high-tech |
| $\beta = 1$ | Il titolo (l'azienda) varia proporzionalmente al variare del mercato | Settori ciclici al pari dell'economia: trasporti e logistica, assicurazioni, GDO |
| $0 < \beta < 1$ | Il titolo (l'azienda) varia meno che proporzionalmente al variare del mercato e assorbe il ciclo economico | Settori non ciclici: energie rinnovabili, utilities, farmaceutico, healthcare, gestione rifiuti, telecomunicazioni, beni di consumo primari |

Con $\beta > 1$ le variazioni del mercato sono amplificate: con $\beta = 1{,}5$, se il mercato sale dell'1% il titolo sale dell'1,5%. In fasi di crescita e prosperità le persone cambiano la macchina, viaggiano di più o comprano casa: per questo automotive, compagnie aeree, costruzioni e materiali edili amplificano l'andamento del mercato. Con $\beta = 1$, o molto vicino a uno, il titolo sale e scende come il mercato.

Con $0 < \beta < 1$ i titoli seguono il mercato in maniera meno amplificata: sono i settori delle utilities, dei farmaceutici e dei beni essenziali. Qui non si acquista per impulso, euforia o un picco di reddito disponibile, e i settori sono più indifferenti al mercato quando sale e scende. I settori non ciclici hanno in comune contratti pluriennali, tariffe regolate (nelle utilities) e abbonamenti periodici.

Il caso $\beta < 0$, un titolo che va nella direzione opposta al mercato, non compare nella classificazione. È talmente eccezionale che il beta si considera tecnicamente quasi sempre maggiore di zero.

## Il beta unlevered e il tasso di sconto di un progetto

Usare un tasso di sconto per valutare un progetto pone tre criticità:

1. la struttura finanziaria del progetto (quanto equity e quanto debito) non è nota al momento della valutazione, mentre il beta incorpora per definizione la leva finanziaria;
2. l'impresa può non essere quotata, quindi difficilmente confrontabile. I beta disponibili vengono da tavole americane di imprese quotate, con molto capitale proprio e poco di terzi. Per un'impresa italiana come Diadora, con capitale di terzi enorme rispetto all'equity, si userebbe il beta americano di shoes o sportswear, formato da imprese poco indebitate;
3. il progetto può essere realizzato in un settore diverso da quello abituale dell'impresa, e il beta disponibile può non corrispondergli.

La soluzione è usare il **beta unlevered** del settore in cui il progetto viene lanciato. Si ipotizza cioè che il progetto sia finanziato interamente con equity: il costo del capitale proprio in assenza di debito, $r_{E,D=0} = r_0$, si ottiene con il beta unlevered:

$$r_0 = r_f + \beta_U\,(R_m - r_f)$$

dove $r_f$ e il premio di mercato seguono una delle due alternative sul rischio Paese. Senza l'effetto del debito il beta rappresenta la ciclicità del settore, a prescindere dal fatto che il progetto o l'impresa siano molto o poco indebitati. La scelta si giustifica anche perché un progetto dovrebbe essere accettato o respinto a prescindere dai benefici derivanti dalla politica finanziaria: il debito riduce il costo delle fonti, ma è un effetto della struttura finanziaria e non del progetto.

Il beta osservato sul titolo di un'impresa comparabile, che riflette la sua struttura finanziaria, è il beta levered $\beta_L$; il beta unlevered $\beta_U$ è quello depurato dall'effetto della leva. Con più comparabili quotate si calcola il $\beta_U$ di ciascuna e si assume la media dei valori. La formula (7.19 bis e 7.20 del testo BBS) dipende dal segno della PFN della comparabile; $E$ è il valore di mercato del capitale proprio.

> [!abstract] Definizione
> Se la PFN è **positiva**, l'attivo è finanziato da equity e debito (Assets = Equity + Debts):
>
> $$\beta_U = \frac{\beta_L}{1 + \dfrac{PFN}{E}(1-t_c)}$$
>
> Se la PFN è **negativa**, la cassa supera il debito e l'attivo, sommato alla cassa, è finanziato interamente dal capitale proprio (Assets + Cash = Equity):
>
> $$\beta_U = \beta_L\,\frac{E}{E+PFN}$$
>
> In entrambe le formule il beta del debito è implicitamente considerato pari a zero.

![](assets/fstr-02/fig02.png)

**Figura 2** — Struttura finanziaria e formula del beta unlevered con PFN positiva e con PFN negativa, a beta del debito nullo.

A PFN nulla le due formule danno $\beta_U = \beta_L$. Con PFN positiva $\beta_U < \beta_L$: il debito accresce il beta dell'equity rispetto a quello delle attività. Con PFN negativa $\beta_U > \beta_L$: la cassa, trattata come debito negativo con beta nullo, riduce il beta dell'equity, e le sole attività operative hanno un beta più alto di quello osservato.

Con PFN negativa non compare $(1 - t_c)$: chi ha cassa e non debito non paga interessi e quindi non ha lo scudo fiscale sugli interessi. Per coerenza il beta si depura anche dall'effetto della cassa, perché il progetto va accettato o respinto a prescindere dal fatto che l'impresa abbia debito o cassa.

Se il progetto è finanziato anche con debito, il rendimento atteso dagli azionisti non è più $r_0$, che vale in assenza di debito, ma $r_E$. Si ricava da $r_0$ con la relazione 7.14 del testo BBS:

$$r_E = r_0 + (r_0 - r_D)(1-t_c)\,\frac{D}{E}$$

dove $D/E$ è il rapporto tra debito e capitale proprio con cui il progetto è finanziato. Il WACC del progetto si calcola poi con questo $r_E$ e con $r_D$.
