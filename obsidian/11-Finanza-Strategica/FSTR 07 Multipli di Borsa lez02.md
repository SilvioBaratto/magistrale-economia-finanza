---
title: "I multipli di borsa: criticità di utilizzo"
tags:
  - corso/finanza-strategica
  - tipo/lezione
corso: "[[Finanza Strategica]]"
source: "FSTR_Slide_07_Multipli-di-Borsa-lez02.pdf"
text_layer: true
verified: true
generated: 2026-08-30
---

## Introduzione

Il capitolo completa la trattazione avviata in [[FSTR 06 Multipli di Borsa lez01|il capitolo sul funzionamento e sulle tipologie dei multipli]] e ne affronta i limiti di impiego. Richiamati Enterprise Value, Equity Value e i principali indicatori di redditività, si individuano le differenze tra imprese che rendono poco confrontabili i multipli e si derivano i determinanti del P/E. Seguono i rimedi (scelta del campione, rettifiche al singolo multiplo e *value maps*, che stimano per regressione il multiplo dell'impresa da valutare a partire dalla sua redditività) e la procedura completa per valutare un'impresa non quotata.

Lettura di riferimento: capitolo 10 del testo BBS.

## Enterprise Value ed Equity Value: richiami

> [!abstract] Definizione
> Il valore di un'impresa si legge secondo due ottiche.
>
> | Ottica di bilancio | Ottica valutativa |
> |---|---|
> | **Capitale Investito Netto** = Patrimonio Netto + PFN | **Enterprise Value (EV)**: valore dell'intera azienda, cioè la sua capacità di produrre flussi di cassa |
>
> Il Capitale Investito Netto è a valori di bilancio (storici), l'EV a valori di mercato: per questo non coincidono necessariamente.

Per esempio, in ottica di bilancio l'attivo (capitale circolante netto più attivo fisso) vale 100, finanziato da 40 di posizione finanziaria netta e 60 di patrimonio netto. In ottica valutativa l'Enterprise Value vale 150: la stessa PFN di 40 più un Equity Value di 110.

![](assets/fstr-07/fig01.png)

**Figura 1** — Raccordo tra bilancio e valutazione: a parità di PFN, la differenza di 50 è il goodwill.

Il **goodwill** è la differenza tra EV e capitale investito: $150 - 100 = 50$. Poiché la PFN è la stessa nelle due ottiche, coincide anche con la differenza tra Equity Value e patrimonio netto contabile: $110 - 60 = 50$. Nell'esempio, come di norma per un'impresa che crea valore, l'Enterprise Value è maggiore del Capitale Investito (CCN più attivo fisso), e l'Equity Value è maggiore del Patrimonio Netto contabile; con $ROE < r_E$ o $ROI\,(1-t_c) < WACC$ accade il contrario. Il goodwill misura la parte del valore che il mercato riconosce alla capacità dell'impresa di generare flussi di cassa e che i valori storici di bilancio non rilevano.

## Indicatori di bilancio e di mercato: richiami

Queste grandezze servono a costruire i multipli e le relazioni successive.

> [!abstract] Definizione
> **Book value (BV)**: Patrimonio Netto riportato nel bilancio. Per azione:
> $$BV_{\text{azione}} = \frac{\text{Patrimonio Netto}}{n^\circ \text{ azioni}}$$
>
> **Capitale Investito Netto (CIN)**: valore contabile dell'attivo di bilancio, somma del Capitale Circolante Netto (CCN) e dell'Attivo Fisso.
>
> **Debito (D)**: Posizione Finanziaria Netta. Se è un debito, si assume positiva; se è negativa, l'impresa ha liquidità superiore all'indebitamento (posizione finanziaria netta attiva).
>
> **ROE**: redditività del capitale proprio, quoziente tra due valori di bilancio, l'Utile d'esercizio ($E$) e il Patrimonio Netto:
> $$ROE = \frac{E}{\text{Patrimonio Netto}}$$
>
> **ROI**: redditività del capitale investito, Reddito Operativo (EBIT) su Capitale Investito Netto:
> $$ROI = \frac{EBIT}{CIN}$$
>
> **ROS**: redditività delle vendite, Reddito Operativo (di solito l'EBIT) sui Ricavi (*Sales*):
> $$ROS = \frac{EBIT}{Sales}$$
>
> **P/BV**: prezzo di mercato di un'azione diviso il BV di un'azione.
>
> **EPS** (*earnings per share*, utili per azione): utili della società ($E$) divisi per il numero di azioni in circolazione:
> $$EPS = \frac{E}{n^\circ \text{ azioni}}$$
>
> **DPS** (*dividend per share*, dividendo per azione): quota di utile messa a disposizione come dividendo, sottratta una quota $b$ di ritenzione: è quindi l'EPS per il complemento a uno di $b$.
> $$DPS = EPS \times (1-b)$$
>
> **$r_E$**: costo del capitale proprio, cioè il rendimento atteso dagli azionisti.

Il ROI è riferito al reddito operativo e non all'utile netto. Nelle *value maps* compare infatti $ROI\,(1-t_c)$, cioè il reddito operativo al netto delle imposte (NOPAT) sul capitale investito: con l'utile netto al numeratore le imposte verrebbero dedotte due volte.

## Le criticità nell'impiego dei multipli

Le criticità si dividono in due famiglie. La prima, la comparabilità tra l'impresa da valutare e quelle del campione, riguarda crescita e redditività, leva finanziaria, leva operativa, principi contabili e profili fiscali. La seconda, la costruzione del singolo multiplo, riguarda proventi e oneri straordinari, investimenti extra, crediti fiscali, perdite, bilanci consolidati ed effetto di diluizione dei prezzi.

Si parte dalla comparabilità, con la relazione teorica tra il P/E e i suoi determinanti.

## Comparabilità: i determinanti del multiplo P/E

> [!note] Dimostrazione
> Nel **modello di Gordon** il prezzo è il valore attuale dei dividendi attesi, in crescita costante al tasso $g$, scontati al costo del capitale proprio $r_E$:
> $$P = \frac{EPS(1-b)}{r_E - g}$$
>
> Qui $b$ è la quota di utili reinvestita, $(1-b)$ quella distribuita ed $EPS$ l'utile per azione atteso nel primo esercizio.
>
> La crescita è $g = ROE \cdot b$. La seconda proposizione di Modigliani-Miller con imposte, per debito costante e perpetuo, dà:
> $$r_E = r_0 + (r_0 - r_D)(1-t_c)\frac{D}{E}$$
>
> dove $r_0$ è il costo del capitale unlevered, $r_D$ il costo del debito, $t_c$ l'aliquota fiscale e $D/E$ il rapporto Debito/Equity. Sostituendo nel modello di Gordon e dividendo per $EPS$:
> $$\frac{P}{EPS} = \frac{1-b}{r_0 + (r_0 - r_D)(1-t_c)\dfrac{D}{E} - ROE \cdot b}$$
>
> | Termine | Fonte di difformità |
> |---|---|
> | $EPS$, denominatore del multiplo | regole contabili, che determinano l'utile (per esempio leasing, *fair value* delle immobilizzazioni, svalutazione dei crediti) |
> | $r_0$ e $(r_0 - r_D)$ | rischio operativo |
> | $(1-t_c)$ | profili fiscali |
> | $D/E$ | rischio finanziario (leva finanziaria) |
> | $ROE \cdot b$ | crescita e redditività |
>
> Differenze in uno qualsiasi di questi elementi producono P/E diversi anche a parità degli altri: da qui le criticità di comparabilità.

## Rimedi alle difformità contabili, fiscali e di leva operativa

Contro le difformità di regimi contabili e fiscali si privilegiano comparable dello stesso paese, soggette alle stesse regole contabili e allo stesso sistema fiscale.

Questa scelta non elimina la difformità di leva operativa, che sussiste anche tra imprese dello stesso settore con uguali regimi. Un'impresa commerciale di profili di acciaio, con capannone in affitto, dipendenti e automezzi in leasing, ha costi fissi molto più contenuti di un produttore siderurgico con altoforno: modelli di business così diversi non sono comparabili. Si rettifica la leva operativa delle comparable in base al rapporto tra costi fissi e variabili dell'impresa da valutare. Il limite pratico è che la suddivisione spesso non è disponibile, e la rettifica risulta troppo laboriosa rispetto ai vantaggi.

## Rimedi alle difformità di crescita e redditività

Per le differenze di crescita e redditività tra comparabili esistono tre strade. La prima è rettificare il profilo di crescita delle comparable, adeguandolo a quello dell'impresa da valutare: il procedimento è complesso e il multiplo perde immediatezza. La seconda è selezionare un campione con profili di crescita e redditività simili, che però potrebbe non esistere. La terza è ricorrere alle *value maps*, fondate sulle relazioni tra redditività e multipli di borsa, che richiedono un campione di numerosità statistica adeguata.

## Value maps: le relazioni tra redditività e multipli in assenza di crescita

> [!tip] Teorema
> Le *value maps* collegano un indicatore di redditività contabile a un multiplo di mercato. In assenza di crescita:
>
> **1. ROE e P/BV (ottica equity)**
> $$\frac{P_0}{BV_0} = \frac{ROE}{r_E}$$
>
> - Se $ROE = r_E$, il valore di stima del capitale è uguale al *book value* (attività meno passività a valori contabili netti).
> - Se $ROE > r_E$, il management crea nuova ricchezza: il valore di mercato supera quello contabile.
> - Se $ROE < r_E$, il valore di mercato del capitale è minore del contabile.
>
> **2. ROI ed EV/CIN (ottica assets)**
> $$\frac{EV_0}{CIN_0} = \frac{ROI\,(1-t_c)}{WACC}$$
>
> - Se $ROI\,(1-t_c) = WACC$, il valore di stima dell'impresa è uguale al *book value* (Capitale Investito Netto).
> - Se $ROI\,(1-t_c) > WACC$, il management crea nuova ricchezza: il valore di mercato supera quello contabile.
> - Se $ROI\,(1-t_c) < WACC$, il valore di mercato è minore del contabile.
>
> **3. ROS ed EV/Sales (ottica assets)**
> $$\frac{EV_0}{Sales_0} = \frac{ROS_0\,(1-t_c)}{WACC}$$
>
> A parità di WACC (e di aliquota), l'EV/Sales dipende dal ROS.

> [!note] Dimostrazione
> Le tre relazioni discendono dalle formule in steady state (flussi costanti, nessun investimento netto), richiamate in [[FSTR 03 Modelli Valutazione Finanziaria Parte1|il capitolo sui modelli sintetici di valutazione]]. Per l'equity, $P_0 = EPS / r_E$ (caso $b = 0$ del P/E): dividendo per il book value per azione $BV_0$, con $ROE = EPS / BV_0$, si ha la prima. Per gli assets il flusso disponibile è il NOPAT: $EV_0 = NOPAT / WACC = EBIT\,(1-t_c) / WACC$; dividendo per $CIN_0$ e per $Sales_0$ si hanno le altre due.

## Value maps: stima per regressione e applicazione

Nella pratica le relazioni teoriche si stimano con regressione lineare sulle comparabili: nel diagramma a dispersione (multiplo in ordinata, redditività in ascissa) ogni impresa è un punto e si interpola una retta. Qui $\alpha$ è l'intercetta, $\beta$ il coefficiente angolare, $\varepsilon$ l'errore e *imp.* l'impresa da valutare.

![](assets/fstr-07/fig02.png)

**Figura 2** — Relazioni crescenti tra P/BV e ROE e tra EV/CIN e ROI: la retta, in rosso, dà il multiplo dell'impresa a partire dal suo ROE o ROI.

### Ottica equity: P/BV e ROE

Il multiplo si stima sul campione e si applica poi al ROE dell'impresa da valutare. Moltiplicato per il patrimonio netto contabile ($CP$, capitale proprio) dell'impresa, dà direttamente il valore del capitale:

$$P/BV = \alpha + \beta \times ROE + \varepsilon$$
$$(P/BV)_{\text{imp.}} = \alpha + \beta \times ROE_{\text{imp.}}$$
$$E_{\text{imp.}} = (P/BV)_{\text{imp.}} \times CP_{\text{imp.}}$$

### Ottica assets: EV/CIN e ROI

Il multiplo applicato al CIN dà l'Enterprise Value; sottratta la PFN, si ha il valore del capitale:

$$EV/CIN = \alpha + \beta \times ROI + \varepsilon$$
$$(EV/CIN)_{\text{imp.}} = \alpha + \beta \times ROI_{\text{imp.}}$$
$$EV_{\text{imp.}} = (EV/CIN)_{\text{imp.}} \times CIN_{\text{imp.}}$$
$$E_{\text{imp.}} = EV_{\text{imp.}} - PFN_{\text{imp.}}$$

### Ottica assets: EV/Sales e ROS

La procedura è la stessa:

![](assets/fstr-07/fig03.png)

**Figura 3** — Relazione crescente tra ROS ed EV/Sales.

$$EV/SALES = \alpha + \beta \times ROS + \varepsilon$$
$$(EV/SALES)_{\text{imp.}} = \alpha + \beta \times ROS_{\text{imp.}}$$
$$EV_{\text{imp.}} = (EV/SALES)_{\text{imp.}} \times SALES_{\text{imp.}}$$
$$E_{\text{imp.}} = EV_{\text{imp.}} - PFN_{\text{imp.}}$$

### Value maps unlevered: crescita, redditività e indebitamento insieme

L'EV/CIN delle comparable dipende anche dalla loro struttura finanziaria. Si costruisce allora la *value map* sul multiplo **EV/CIN unlevered** (UL), cioè calcolato su un Enterprise Value depurato dal valore dello scudo fiscale del debito: il ROI risolve il problema di crescita e redditività, l'unlevered quello della leva finanziaria. Il legame tra ROI e multiplo unlevered è più stretto di quello con il levered, che non dipende solo dal ROI.

![](assets/fstr-07/fig04.png)

**Figura 4** — Value map unlevered: relazione crescente tra ROI ed EV/CIN UL.

$$EV/CIN\ UL = \alpha + \beta \times ROI + \varepsilon$$
$$(EV/CIN\ UL)_{\text{imp.}} = \alpha + \beta \times ROI_{\text{imp.}}$$
$$EV\ UL_{\text{imp.}} = (EV/CIN\ UL)_{\text{imp.}} \times CIN_{\text{imp.}}$$

Per l'Enterprise Value levered si aggiunge il valore attuale dello scudo fiscale, calcolato sul debito dell'impresa da valutare:

$$EV_{\text{imp.}} = EV\ UL_{\text{imp.}} + D \times t_c$$
$$E_{\text{imp.}} = EV_{\text{imp.}} - PFN_{\text{imp.}}$$

Il valore creato dal debito è così modulato sull'impresa specifica e non sulle comparable.

> [!note] Dimostrazione
> La scomposizione in valore unlevered e scudo fiscale è richiamata in [[FSTR 04-full Modelli Valutazione Finanziaria Parte2|il capitolo sul valore attuale modificato]]. In steady state con debito $D$ costante e perpetuo, lo scudo annuo $D \cdot r_D \cdot t_c$ attualizzato al costo del debito vale $D\,t_c$, e il valore unlevered è il NOPAT capitalizzato a $r_0$:
> $$EV = \frac{EBIT\,(1-t_c)}{r_0} + D\,t_c$$
>
> Per ogni comparable, con il suo debito e la sua aliquota, $EV\ UL = EV - D \cdot t_c$. Dividendo per il capitale investito:
> $$\frac{EV\ UL}{CIN} = \frac{ROI\,(1-t_c)}{r_0}$$
> $$\frac{EV}{CIN} = \frac{ROI\,(1-t_c)}{r_0} + t_c\,\frac{D}{CIN}$$

## Impiego di un singolo multiplo: rettifiche alle criticità

Le soluzioni operative sono le seguenti.

| Criticità | Soluzione |
|---|---|
| Proventi e oneri straordinari | P/E *adjusted*; multipli in ottica *assets* |
| Investimenti extra | Rettifica «contabile» del riferimento di prezzo o di EV |
| Crediti fiscali | Rettifica «contabile» del riferimento di prezzo o di EV e simulazione dell'imposizione fiscale |
| Presenza di perdite | Multiplo EV/Sales |
| Effetto di diluizione dei prezzi | Corsi di borsa di periodi non influenzati da eventi straordinari (ad esempio un aumento di capitale) |
| Strutture di gruppo (bilanci consolidati) | Rettifica del patrimonio e delle componenti di reddito di pertinenza di terzi |

Con utili negativi il P/E perde significato, mentre l'EV/Sales, calcolato sui ricavi, resta applicabile.

## Procedura di valutazione di un'impresa non quotata con i multipli

Il procedimento di base (scelta del campione e dei multipli, media, moltiplicazione per la grandezza dell'impresa, sottrazione della PFN) è descritto in [[FSTR 06 Multipli di Borsa lez01|il capitolo sul funzionamento dei multipli]]. Con le criticità trattate sopra, la procedura completa ha otto passi.

1. Selezione delle *comparable*, possibilmente dello stesso paese.
2. Scelta dei multipli più appropriati.
3. Pulitura delle criticità del singolo multiplo.
4. Selezione di un sotto-campione con redditività e crescita simili e deleveraggio dei multipli.
5. Media dei multipli oppure, con le *value maps*, riferimento al multiplo EV/CIN unlevered.
6. Moltiplicazione del riferimento medio (o del risultato della *value map*) per la grandezza patrimoniale o economica dell'impresa da valutare.
7. Somma del valore attuale degli scudi fiscali dell'impresa da valutare ($D \times t_c$), se i multipli sono stati depurati dell'effetto della leva.
8. Se i multipli sono *asset side*, sottrazione della posizione finanziaria netta dell'impresa da valutare.

Il passo 1 attenua le difformità contabili e fiscali, i passi 2 e 3 riguardano il singolo multiplo, i passi 4 e 5 le difformità di crescita, redditività e leva finanziaria. Gli ultimi tre riportano il multiplo, o il risultato della *value map*, al valore dell'impresa, aggiungendo lo scudo fiscale e sottraendo la PFN.

### Multiplo EV/Sales unlevered dai comparabili

La stessa procedura si applica al multiplo EV/Sales. Per ogni comparabile si calcola lo scudo fiscale $PFN \times t_c$, con la sua aliquota, e il multiplo unlevered:

$$\frac{EV}{Sales}\ UL = \frac{EV - PFN \times t_c}{Sales}$$

La media dei multipli unlevered, moltiplicata per i ricavi dell'impresa da valutare, dà il suo EV unlevered. Vi si somma $D \times t_c$, con $D$ pari alla PFN dell'impresa da valutare, e si sottrae la PFN per arrivare all'equity value.
