---
title: "Struttura finanziaria e teorema di Modigliani-Miller: leva, costo del capitale e imposte societarie"
tags:
  - corso/politiche-finanziarie-aziendali
  - tipo/lezione
corso: "[[Politiche Finanziarie Aziendali]]"
source: "Lezione1_PFA.pdf"
text_layer: true
verified: true
generated: 2026-12-23
---

## Oggetto del capitolo

Il capitolo apre la dispensa con il primo tema delle politiche finanziarie: la struttura finanziaria e il valore dell'impresa. La struttura finanziaria è la composizione delle fonti di finanziamento in debito e capitale proprio. Si tratta di stabilire se una composizione valga più di un'altra e da che cosa dipenda la differenza.

Il teorema di Modigliani-Miller (M&M) risponde in due passi. In un mondo senza imposte e senza altre frizioni la struttura finanziaria non modifica il valore dell'impresa. Con le imposte societarie il debito dà uno scudo fiscale che lo aumenta. Lungo il percorso si definiscono il costo del capitale proprio, il costo del debito e il costo medio ponderato del capitale, che tornano nei capitoli successivi. Le ipotesi del teorema che nella realtà non valgono sono il tema del [[PFA 02 Limiti di Modigliani-Miller e Teorie della Struttura Finanziaria|capitolo sui limiti del teorema]].

## Il circuito della finanza aziendale e la scelta della struttura finanziaria

L'attività dell'impresa si rappresenta come un circuito fra impieghi e fonti. Dal lato dell'attivo stanno gli impieghi: il capitale investito netto (CIN), cioè il capitale messo al lavoro nell'attività. Dal lato del passivo stanno le fonti: i debiti finanziari e il capitale proprio. Il mercato dei capitali collega le fonti dell'impresa con gli impieghi alternativi. Il circuito si chiude con l'investimento e la remunerazione: all'attivo corrispondono le attese, al passivo i diritti contingenti.

![](assets/pfa-01/fig01.png)

**Figura 1** — Il circuito della finanza aziendale: l'attivo (impieghi, capitale investito netto), il passivo (fonti, debiti finanziari e capitale proprio), il mercato dei capitali che collega le fonti agli impieghi alternativi, e l'investimento con la remunerazione (attese all'attivo, diritti contingenti al passivo).

Le risorse raccolte devono essere impiegate in investimenti redditizi, perché chi le apporta si aspetta una remunerazione adeguata al rischio assunto e in linea con quella di strumenti simili sul mercato: altrimenti l'impresa non trova investitori. Se mantiene le promesse, il circuito continua a funzionare e raccogliere nuovi capitali diventa più facile; se entra in dissesto, perché non riesce a far fronte ai pagamenti sul debito, o non soddisfa gli azionisti, la raccolta può diventare più difficile e il circuito può incepparsi.

La struttura finanziaria riguarda il lato del passivo. Il problema è quale rapporto fra debito e capitale proprio l'impresa debba scegliere. Il valore di mercato dell'impresa, $V$, è la somma del valore di mercato del debito, $D$, e del valore di mercato del capitale proprio, $E$:

$$V = D + E$$

Si può immaginare $V$ come una torta divisa in due fette, $D$ ed $E$. L'obiettivo del manager è massimizzare la torta. Resta da stabilire chi ne tragga il guadagno, se i creditori o gli azionisti. Il manager deve quindi massimizzare il valore dell'impresa, e questo criterio dovrebbe guidare ogni decisione: le scelte che lo accrescono soddisfano sia gli azionisti sia i finanziatori. La vendita di un investimento per pagare un dividendo straordinario accontenta nell'immediato i soli azionisti, che ricevono liquidità, mentre l'impresa ha ceduto un'attività e la torta si è ridotta. Di norma decisioni di questo tipo non massimizzano il valore, a differenza dei nuovi investimenti con valore attuale netto positivo o delle fusioni e acquisizioni che creano valore grazie alle sinergie.

Il valore di mercato va distinto dal valore contabile, che si legge nei documenti di bilancio. Quest'ultimo deriva da come l'impresa si è dotata di capitali, da come ha investito e da come ha applicato i principi contabili, e risente quindi delle scelte di redazione del bilancio, come l'adozione di un ammortamento accelerato. Per questo non coincide necessariamente con il valore di mercato, che è il prezzo al quale si potrebbero rivendere oggi il capitale proprio, il debito o le attività dell'impresa.

Il prezzo di un titolo quotato si muove con la domanda e l'offerta e può discostarsi dal valore che un analista stima studiando l'impresa, le sue possibilità di crescita e il rischio che affronta. Se un'azione è scambiata a 15 e, con analisi e scenari corretti, risulta valere 20, il mercato la sottovaluta, e le prospettive di crescita possono renderne conveniente l'acquisto. In linea di principio, quanto più numerosi sono gli scambi, tanto più il prezzo si avvicina al valore equo, perché chi compra e chi vende hanno aspettative opposte.

## Il teorema di Modigliani-Miller senza imposte: la proposizione I

### Le ipotesi del mondo senza frizioni

Una struttura finanziaria è ottimale se massimizza il valore dell'impresa. M&M studiano se esista una struttura ottimale in un mondo senza frizioni, cioè sotto sei ipotesi:

1. assenza di imposte;
2. assenza di costi di agenzia, cioè di conflitti di interessi come quelli fra gli azionisti, che apportano il capitale, e i manager, che decidono (il disallineamento cresce nelle imprese grandi e strutturate);
3. assenza di costi di transazione, cioè di costi per partecipare al mercato, negoziare gli strumenti e accedere alle risorse finanziarie;
4. assenza di asimmetria informativa;
5. assenza di costi di dissesto;
6. accesso simmetrico al credito.

Fino alla sezione sulle imposte vale l'intero elenco. Là cade l'ipotesi 1; i costi di dissesto, i costi di agenzia e l'asimmetria informativa sono ripresi nel [[PFA 02 Limiti di Modigliani-Miller e Teorie della Struttura Finanziaria|capitolo successivo]].

### Il principio di irrilevanza

Nel mondo senza frizioni il valore dell'impresa non dipende da come è finanziata: è il risultato della prima versione del teorema, pubblicata nel 1958. Un'impresa si dice non indebitata (*unlevered*) se si finanzia solo con capitale proprio, indebitata (*levered*) se ricorre anche al debito. I pedici $U$ e $L$ indicano il valore delle due imprese.

> [!tip] Teorema
> Proposizione I di M&M, o **principio di irrilevanza**. In un mondo senza frizioni il valore di un'impresa indebitata è uguale a quello della stessa impresa non indebitata:
>
> $$V_L = V_U$$

Il valore è determinato dalle attività reali, il lato dell'attivo del circuito, e non dalla struttura finanziaria, che sta sul lato del passivo. Ne segue che le decisioni di investimento sono separate dalle decisioni di finanziamento. Il flusso di cassa generato dalle attività si può dividere fra creditori e azionisti in modi diversi, ma la somma dei flussi spettanti al debito e al capitale proprio è uguale al flusso non diviso (conservazione del valore).

Con decisioni separate, un investimento si giudica per il suo valore attuale netto (VAN), che deve essere positivo, e non per chi fornisce il denaro: nel VAN i flussi di cassa, incrementali e al netto delle imposte, sono presi al lordo degli oneri finanziari.

### L'argomento di arbitraggio

La proposizione I si dimostra con un argomento di arbitraggio: due strategie che danno gli stessi flussi futuri devono costare lo stesso.

> [!note] Dimostrazione
> Si considerano due imprese con lo stesso flusso prima degli interessi, $\mathrm{EBIT}$: l'impresa U, non indebitata, e l'impresa L, indebitata con un debito $D_L$ che paga interessi $R_D D_L$. Per U vale $V_U = E_U$; per L vale $V_L = E_L + D_L$, quindi $E_L = V_L - D_L$.
>
> Strategia 1: acquisto dell'1% di U. Il costo è $0{,}01\,V_U$ e si ottiene l'1% del capitale proprio di U, cioè il flusso $0{,}01\,\mathrm{EBIT}$.
>
> Strategia 2: acquisto dell'1% di L, cioè dell'1% del suo capitale proprio e dell'1% del suo debito. Il costo è $0{,}01\,E_L + 0{,}01\,D_L = 0{,}01\,V_L$. Il flusso è
>
> $$0{,}01\,(\mathrm{EBIT} - R_D D_L) + 0{,}01\,R_D D_L = 0{,}01\,\mathrm{EBIT}$$
>
> I due flussi sono identici. Poiché strategie con lo stesso flusso devono avere lo stesso costo iniziale, $0{,}01\,V_U = 0{,}01\,V_L$, cioè $V_U = V_L$. Se i costi fossero diversi, il bene più costoso scenderebbe di prezzo fino all'uguaglianza.

La dimostrazione usa le ipotesi del mondo senza frizioni in due punti. Senza imposte e senza costi di dissesto, l'EBIT è tutto ciò che l'impresa mette a disposizione di creditori e azionisti, qualunque sia la sua struttura finanziaria: per questo il flusso dell'impresa L, diviso fra capitale proprio e debito, somma a $\mathrm{EBIT}$. Senza costi di transazione l'investitore compra l'1% di ciascuna impresa al prezzo di mercato, senza oneri che rompano l'uguaglianza fra costi e flussi.

## Leva finanziaria e valore dell'impresa: l'esempio di Autoveloce SpA

L'uso del debito nella struttura finanziaria è la leva finanziaria (*leverage*). L'esempio di Autoveloce SpA mostra che cosa fa la leva ai rendimenti degli azionisti. L'impresa è non indebitata e valuta se emettere titoli di debito per riacquistare una parte delle proprie azioni. Gli importi sono in migliaia di euro e le azioni in migliaia; il debito costa il 10% e l'esempio non considera le imposte.

| | Struttura attuale | Struttura proposta |
|---|---:|---:|
| Attività | 8.000 | 8.000 |
| Debito | 0 | 4.000 |
| Capitale proprio (valore di mercato e contabile) | 8.000 | 4.000 |
| Valore di mercato per azione (euro) | 20 | 20 |
| Azioni in circolazione | 400 | 200 |

Il debito di 4.000 serve a riacquistare azioni al prezzo di 20 euro: sono 200 azioni, e ne restano 200. Il valore dell'impresa è 8.000 in entrambe le strutture, perché $0 + 8.000 = 4.000 + 4.000$.

L'utile dell'impresa prima degli interessi e delle imposte (EBIT) dipende da tre scenari equiprobabili: recessione 400, normale 1.200, espansione 2.000. Per confrontare le strutture servono il rendimento dell'attivo (ROA), il rendimento del capitale proprio (ROE) e l'utile per azione (UPA, *EPS*), cioè l'utile netto diviso per il numero di azioni:

$$\mathrm{ROA} = \frac{\mathrm{EBIT}}{\text{totale attivo}} \qquad \mathrm{ROE} = \frac{\text{utile netto}}{\text{capitale proprio}}$$

Struttura attuale, senza debito:

| Scenario | EBIT | ROA | Interessi | Utile netto | ROE | UPA (euro) |
|---|---:|---:|---:|---:|---:|---:|
| Recessione | 400 | 5% | 0 | 400 | 5% | 1 |
| Normale | 1.200 | 15% | 0 | 1.200 | 15% | 3 |
| Espansione | 2.000 | 25% | 0 | 2.000 | 25% | 5 |

Struttura proposta, con debito di 4.000:

| Scenario | EBIT | ROA | Interessi | Utile netto | ROE | UPA (euro) |
|---|---:|---:|---:|---:|---:|---:|
| Recessione | 400 | 5% | 400 | 0 | 0% | 0 |
| Normale | 1.200 | 15% | 400 | 800 | 20% | 4 |
| Espansione | 2.000 | 25% | 400 | 1.600 | 40% | 8 |

L'attivo e l'EBIT sono gli stessi nelle due strutture, quindi il ROA non cambia. Cambiano il ROE e l'UPA, che con il debito oscillano in un intervallo più ampio: il ROE fra 0% e 40% invece che fra 5% e 25%, l'UPA fra 0 e 8 euro invece che fra 1 e 5. Il debito peggiora il risultato degli azionisti in recessione e lo migliora in espansione. È l'effetto leva.

Lo scenario normale con debito mostra i passaggi. Gli interessi sono $10\% \cdot 4.000 = 400$, l'utile netto è $1.200 - 400 = 800$, il ROE è $800/4.000 = 20\%$ e l'UPA è $800/200 = 4$ euro. Senza debito il ROE è $1.200/8.000 = 15\%$ e l'UPA è $1.200/400 = 3$ euro. In recessione l'EBIT di 400 copre esattamente gli interessi, e agli azionisti non resta nulla.

La ragione dell'effetto è il costo del debito. L'attivo rende il ROA, e la parte dell'attivo finanziata con debito costa il 10%. Se il ROA supera il 10% la differenza va agli azionisti, se è inferiore resta a loro carico, e in entrambi i casi si distribuisce su un capitale proprio più piccolo. Indicato con $D/E$ il rapporto fra debito e capitale proprio, che qui vale $4.000/4.000 = 1$, si ha $\mathrm{ROE} = \mathrm{ROA} + (\mathrm{ROA} - 10\%)\,D/E$: 0%, 20% e 40% nei tre scenari.

L'effetto dipende dall'EBIT. Senza debito l'UPA è l'EBIT diviso per le 400 azioni; con debito è l'EBIT al netto di interessi di 400, diviso per le 200 azioni:

$$\mathrm{UPA}_{\text{senza debito}} = \frac{\mathrm{EBIT}}{400} \qquad \mathrm{UPA}_{\text{con debito}} = \frac{\mathrm{EBIT} - 400}{200}$$

Le due rette si incontrano nel punto di pareggio:

$$\frac{\mathrm{EBIT}}{400} = \frac{\mathrm{EBIT} - 400}{200} \;\Rightarrow\; \mathrm{EBIT} = 2\,(\mathrm{EBIT} - 400) \;\Rightarrow\; \mathrm{EBIT} = 800$$

In quel punto l'UPA è 2 euro. Il pareggio corrisponde a un ROA del 10%, uguale al tasso di interesse del debito. Sotto 800 il debito è uno svantaggio per gli azionisti; sopra 800 è un vantaggio. La retta con debito è più ripida e taglia l'asse verticale in $-2$.

![](assets/pfa-01/fig02.png)

**Figura 2** — Utile per azione in funzione dell'EBIT per Autoveloce SpA, senza imposte (EBIT in migliaia di euro, UPA in euro): senza debito $\mathrm{UPA} = \mathrm{EBIT}/400$, con debito $\mathrm{UPA} = (\mathrm{EBIT} - 400)/200$. Le rette si incontrano nel punto di pareggio $(800;\,2)$: a sinistra il debito è uno svantaggio per gli azionisti, a destra un vantaggio.

I dati di Autoveloce si accordano con l'argomento di arbitraggio. Con migliaia di euro come unità, l'1% dell'impresa non indebitata costa 80 e rende 4, 12 e 20 nei tre scenari. L'1% del capitale proprio dell'impresa indebitata costa 40 e rende 0, 8 e 16; l'1% del suo debito costa 40 e rende 4 in ogni scenario. I due acquisti insieme costano 80 e rendono 4, 12 e 20, come l'impresa non indebitata.

## La proposizione II e il costo medio ponderato del capitale senza imposte

Con la leva il valore dell'impresa resta uguale e cambia il rischio degli azionisti. Le tre grandezze del costo del capitale sono il costo del debito, $R_D$, il costo del capitale proprio, $R_E$, e il costo del capitale dell'impresa non indebitata, $R_0$. Il modello assume che $R_D$ non dipenda da $D/E$. È una semplificazione che regge finché l'indebitamento resta contenuto: se l'impresa si indebita troppo e diventa più rischiosa, potenzialmente insolvente, la banca può tutelarsi alzando il tasso.

> [!abstract] Definizione
> Il **costo medio ponderato del capitale** (*weighted average cost of capital*, WACC) è la media dei costi del debito e del capitale proprio, ciascuno pesato con l'incidenza della fonte sul valore dell'impresa. Poiché $V = D + E$, i pesi sono le quote di $D$ e di $E$ su $V$:
>
> $$R_{WACC} = \frac{D}{D+E}\,R_D + \frac{E}{D+E}\,R_E$$
>
> In un'impresa non indebitata, per cui $D = 0$, si ha $R_{WACC} = R_E = R_0$.

Il valore di mercato è il valore attuale dei flussi di cassa futuri attesi: quello del debito si ottiene dai flussi ai creditori scontati a $R_D$, quello del capitale proprio dai flussi agli azionisti scontati a $R_E$, quello dell'attivo dai flussi operativi (*free cash flow from operations*, FCFO), prodotti dalla gestione corrente e dagli investimenti, scontati a $R_{WACC}$. Poiché chi presta rischia meno di chi apporta capitale proprio, $R_D$ è di norma inferiore a $R_E$.

La proposizione I si legge anche in termini di costo del capitale: senza imposte il WACC non dipende dalla struttura finanziaria e, per un'impresa indebitata, è uguale a $R_0$. I flussi operativi sono infatti gli stessi con qualunque struttura: se il WACC cambiasse, gli stessi flussi scontati a tassi diversi darebbero valori di mercato diversi. Al variare di $D/E$ cambiano i pesi e possono cambiare i costi delle fonti, ma la loro media ponderata resta $R_0$. Da questa uguaglianza discende la proposizione II.

> [!tip] Teorema
> Proposizione II di M&M senza imposte. Il costo del capitale proprio cresce linearmente con il rapporto debito su capitale proprio:
>
> $$R_E = R_0 + \frac{D}{E}\,(R_0 - R_D)$$

> [!note] Dimostrazione
> Senza imposte $R_{WACC} = R_0$, quindi
>
> $$R_0 = \frac{D}{D+E}\,R_D + \frac{E}{D+E}\,R_E$$
>
> Moltiplicando i due membri per $(D+E)/E$ si ottiene $R_0\,\dfrac{D+E}{E} = \dfrac{D}{E}\,R_D + R_E$. Poiché $(D+E)/E = 1 + D/E$, risolvendo per $R_E$ resta
>
> $$R_E = R_0 + \frac{D}{E}\,R_0 - \frac{D}{E}\,R_D = R_0 + \frac{D}{E}\,(R_0 - R_D)$$

A parità di ogni altra condizione, un rapporto $D/E$ più alto aumenta $R_E$ se la differenza $R_0 - R_D$ è positiva, come di norma accade. Il rischio per gli azionisti cresce con l'indebitamento, perché gli interessi si pagano prima e agli azionisti va il residuo: maggiori oneri finanziari lasciano meno risorse per loro. Il costo del capitale proprio cresce con questo rischio. In Autoveloce lo mostra la dispersione dei rendimenti: con debito il ROE varia fra 0% e 40% nei tre scenari, senza debito fra 5% e 25%. La formula separa due componenti. Il termine $R_0$ misura il rischio operativo (*business risk*), che deriva dalla natura dell'attività. Il termine $(R_0 - R_D)\,D/E$ misura il rischio finanziario (*financial risk*), che deriva dalla scelta di struttura finanziaria.

> [!example] Esempio
> Per Autoveloce SpA il costo del debito è $R_D = 10\%$. Nello scenario normale, che coincide con il valore atteso dei tre scenari equiprobabili, il costo del capitale proprio è il rapporto fra utile netto atteso e capitale proprio.
>
> Senza debito: $R_E = \dfrac{1.200}{8.000} = 15\%$, che è anche $R_0$.
>
> Con debito: $R_E = \dfrac{800}{4.000} = 20\%$. La proposizione II dà lo stesso risultato, con $D/E = 4.000/4.000 = 1$:
>
> $$R_E = 15\% + 1\cdot(15\% - 10\%) = 20\%$$
>
> Dei 20%, 15 punti sono la componente del rischio operativo e 5 punti quella del rischio finanziario.
>
> Il WACC è 15% in entrambe le strutture:
>
> $$\frac{0}{8.000}\cdot 10\% + \frac{8.000}{8.000}\cdot 15\% = 15\% \qquad \frac{4.000}{8.000}\cdot 10\% + \frac{4.000}{8.000}\cdot 20\% = 5\% + 10\% = 15\%$$

Il debito costa meno del capitale proprio, ma il suo costo più basso è compensato dall'aumento di $R_E$ e il WACC resta invariato. Con i valori di Autoveloce la retta di $R_E$ sale di 5 punti percentuali per ogni unità di $D/E$: 15% senza debito, 20% con $D/E = 1$, 25% con $D/E = 2$, mentre il WACC resta al 15%.

![](assets/pfa-01/fig03.png)

**Figura 3** — Costo del capitale in funzione di $D/E$ senza imposte, con $R_0 = 15\%$ e $R_D = 10\%$ (valori di Autoveloce SpA): $R_E = R_0 + (R_0 - R_D)\,D/E$ parte da $R_0$ e cresce linearmente, $R_{WACC} = R_0$ e $R_D$ sono costanti. Le frecce misurano la distanza di $R_E$ da $R_{WACC}$, pari a $(R_0 - R_D)\,D/E$, e quella di $R_{WACC}$ da $R_D$, pari a $R_0 - R_D$.

> [!example] Esempio
> El Paso Corporation, che vende gas naturale, ha un rapporto $D/E$ di mercato pari a 2, $R_D = 6\%$ e $R_E = 12\%$. Emette azioni e con il ricavato ripaga parte del debito, portando $D/E$ a 1, e il costo del debito scende al 5,5%. Il mercato dei capitali è perfetto, cioè senza imposte e senza costi, e gli investimenti restano quelli di prima. Si cercano i nuovi valori di $R_E$ e del WACC.
>
> I pesi iniziali sono due terzi di debito e un terzo di capitale proprio:
>
> $$R_{WACC} = \frac{2}{3}\cdot 6\% + \frac{1}{3}\cdot 12\% = 8\% = R_0$$
>
> Il WACC resta all'8% anche dopo l'operazione, perciò la proposizione II, applicata con il nuovo costo del debito, dà direttamente il nuovo costo del capitale proprio:
>
> $$R_E = 8\% + 1\cdot(8\% - 5{,}5\%) = 10{,}5\%$$
>
> Con i nuovi pesi, un mezzo e un mezzo, si ritrova $0{,}5\cdot 5{,}5\% + 0{,}5\cdot 10{,}5\% = 8\%$. Con la leva ridotta $R_E$ scende dal 12% al 10,5%.

Il rischio operativo è presente anche nel WACC, benché i pesi vengano dalla struttura finanziaria, perché entra nei due costi che la media pondera. Nel fissare il tasso sul debito la banca guarda anche al settore in cui l'impresa opera. Il costo del capitale proprio si può misurare con il *capital asset pricing model* (CAPM):

$$R_E = R_f + \beta_i\,(R_M - R_f)$$

$R_f$ è il rendimento di un investimento privo di rischio, come i titoli di Stato; $R_M$ è il rendimento del mercato azionario di riferimento, misurato da un indice di borsa, e $R_M - R_f$ è il premio per il rischio di mercato. $\beta_i$ misura la sensibilità dei titoli dell'impresa $i$ agli andamenti del mercato e dell'economia: è basso per un'attività che ne risente poco, alto per una che vi reagisce molto.

Poiché incorpora il rischio dell'attività in corso, il WACC dell'impresa è il tasso adatto al VAN di un nuovo investimento solo se il rischio di questo è in linea con quello dell'impresa e degli investimenti fatti finora, come per un macchinario di nuova generazione destinato all'attività principale. Per un investimento che diversifica, per esempio un impianto con cui un produttore di microchip entra nel farmaceutico, il tasso deve riflettere il rischio delle imprese del nuovo settore.

## Le imposte societarie: scudo fiscale e proposizione I

Le ipotesi di M&M sono irrealistiche: nessuna imposta, nessun costo di dissesto o di agenzia, lo stesso tasso di interesse per imprese e individui. Qui si toglie la prima, come fecero gli stessi Modigliani e Miller in un lavoro successivo. L'impresa indebitata paga meno imposte di quella priva di debito, perché gli interessi riducono l'imponibile. La parte della torta che va alle imposte è un costo puro. Poiché la torta complessiva è la stessa per ogni struttura (proposizione I), il valore è massimo con la struttura finanziaria che paga meno imposte. L'aliquota dell'imposta societaria si indica con $T_C$.

La valutazione di un'impresa, a differenza di quella di un investimento con vita utile finita, presuppone che essa continui in perpetuo. Se i flussi cambiano di anno in anno, si prevedono analiticamente per un certo numero di anni, secondo le attese di crescita e il piano industriale, e oltre quell'orizzonte si assume una rendita perpetua. Il caso più semplice è l'impresa matura, in stato stazionario (*steady state*): le variazioni patrimoniali (capitale circolante, immobilizzazioni operative nette, nuovo debito, nuovo capitale proprio) sono nulle, i flussi si ricavano dal solo conto economico e il FCFO è $\mathrm{EBIT}(1 - T_C)$ (senza imposte, l'EBIT).

Il risultato si ricava dalla composizione del FCFO. Il flusso della gestione corrente, quello del ciclo di acquisto, trasformazione e vendita, parte dal margine operativo lordo (EBITDA), cioè i ricavi meno i costi operativi monetari, e sottrae le imposte teoriche $T_C\,\mathrm{EBIT}$ e la variazione del [[PFA 04 Scelta del Mix di Risorse Finanziarie|capitale circolante netto operativo]] (CCNO). A esso si somma il flusso degli investimenti in immobilizzazioni operative, come macchinari, impianti, brevetti e marchi:

$$\text{flusso degli investimenti} = -\,\text{ammortamenti} - \Delta\,\text{immobilizzazioni operative nette}$$

Questo flusso è nullo se le immobilizzazioni nette diminuiscono soltanto degli ammortamenti, negativo se l'impresa investe e positivo se disinveste. Le variazioni si misurano fra l'ultimo esercizio e il precedente. Nello stato stazionario restano invariati il CCNO e le immobilizzazioni operative nette, che insieme formano il capitale investito netto operativo: dal margine operativo lordo si tolgono allora le imposte e gli ammortamenti, e rimane $\mathrm{EBIT}\,(1 - T_C)$. Il FCFO può essere negativo quando l'impresa investe molto, anche in circolante, ma per l'impresa in stato stazionario deve essere positivo.

> [!example] Esempio
> La società D&E ha aliquota $T_C = 35\%$ e un EBIT di 1.000.000 euro all'anno. Tutti gli utili netti sono distribuiti come dividendi. Nel Piano I non ha debito; nel Piano II ha un debito $D = 4.000.000$ euro, con costo $R_D = 10\%$. Si cerca il flusso di cassa totale per azionisti e creditori nei due piani.
>
> | Euro | Piano I | Piano II |
> |---|---:|---:|
> | EBIT | 1.000.000 | 1.000.000 |
> | Interessi ($R_D D$) | 0 | 400.000 |
> | Utile ante imposte (EBT) | 1.000.000 | 600.000 |
> | Imposte (35%) | 350.000 | 210.000 |
> | Utile netto (EAT), agli azionisti | 650.000 | 390.000 |
> | Flusso ai creditori | 0 | 400.000 |
> | Flusso totale | 650.000 | 790.000 |
>
> Con il debito il flusso totale è maggiore di 140.000 euro, pari a $R_D\,D\,T_C = 0{,}10 \cdot 4.000.000 \cdot 0{,}35$. È il minor pagamento di imposte: da 350.000 a 210.000 euro. In entrambi i piani il flusso totale più le imposte fa 1.000.000 euro, cioè l'EBIT (650.000 + 350.000, 790.000 + 210.000): il debito lascia invariato il totale e riduce la parte che va allo Stato.

Il risultato vale in generale. Il flusso di cassa si indica con $CF$, con pedice $E$ per gli azionisti e $D$ per i creditori.

> [!note] Dimostrazione
> Nell'impresa non indebitata l'imponibile è l'EBIT e il flusso per gli azionisti è $\mathrm{EBIT}\,(1 - T_C)$. Nell'impresa indebitata l'imponibile è $\mathrm{EBIT} - R_D D$ e i flussi sono
>
> $$CF_E = (\mathrm{EBIT} - R_D D)(1 - T_C) \qquad CF_D = R_D D$$
>
> Sommandoli:
>
> $$CF_E + CF_D = \mathrm{EBIT}(1 - T_C) - R_D D + T_C R_D D + R_D D = \mathrm{EBIT}(1 - T_C) + T_C R_D D$$
>
> Il flusso totale dell'impresa indebitata supera quello dell'impresa non indebitata di $T_C R_D D$, perché il debito riduce l'imponibile di $R_D D$.

> [!abstract] Definizione
> Lo **scudo fiscale** (*tax shield*) del debito è il risparmio di imposta societaria dovuto alla deducibilità degli interessi: $T_C R_D D$ all'anno.

Si assumono flussi perpetui e debito perpetuo: l'EBIT è costante e dura per sempre, il debito $D$ non viene mai rimborsato, e gli interessi $R_D D$, con lo scudo che ne deriva, si pagano ogni anno senza scadenza. Il valore dello scudo è allora il valore attuale di una perpetuità, scontata al costo del debito, perché lo scudo esiste in quanto esiste il debito e ne ha il rischio:

$$\frac{T_C R_D D}{R_D} = T_C D$$

Nell'esempio di D&E lo scudo di 140.000 euro all'anno vale, scontato al 10%, 1.400.000 euro, cioè $0{,}35 \cdot 4.000.000$. Il valore dell'impresa non indebitata, con le stesse ipotesi, è il flusso $\mathrm{EBIT}(1 - T_C)$ scontato a $R_0$. Il flusso dell'impresa indebitata si compone di questo flusso e dello scudo, e quindi il suo valore è la somma dei due valori.

> [!tip] Teorema
> Proposizione I di M&M con imposte societarie, con flussi perpetui e debito perpetuo:
>
> $$V_U = \frac{\mathrm{EBIT}\,(1 - T_C)}{R_0} \qquad V_L = \frac{\mathrm{EBIT}\,(1 - T_C)}{R_0} + \frac{R_D D\,T_C}{R_D} = V_U + T_C D$$

Con le imposte, dunque, $V_L = V_U$ non vale più: $V_L$ supera $V_U$ di $T_C D$. Il maggior valore viene dallo scudo fiscale del debito e va agli azionisti. Il costo del debito è fissato nel contratto quando il debito è negoziato, e i creditori non ricevono di più se l'impresa vale di più: dalla sua crescita ricavano la maggiore sicurezza di essere rimborsati. Agli azionisti restano invece titoli di un'impresa che vale di più, con un prezzo più elevato. Il valore dell'impresa indebitata si scompone in $V_U$ e nella parte $T_C D$, e il tutto si ripartisce fra $D$ ed $E$. La parte preponderante è di norma $V_U$, che dipende solo dai flussi e dal rischio operativi. Al crescere del debito il valore cresce linearmente: la retta ha intercetta $V_U$ e pendenza $T_C$.

![](assets/pfa-01/fig04.png)

**Figura 4** — Valore dell'impresa indebitata in funzione del debito: $V_L = V_U + T_C D$, retta con intercetta $V_U$ e pendenza $T_C$. La distanza dalla retta orizzontale $V_U$ è la parte $T_C D$; il disegno non ha scala numerica.

## La proposizione II e il WACC con imposte

L'intuizione della proposizione II vale anche con le imposte societarie: il costo del capitale proprio cresce con l'indebitamento. La pendenza è però minore, perché il termine del rischio finanziario è moltiplicato per $1 - T_C$.

> [!tip] Teorema
> Proposizione II di M&M con imposte societarie, con flussi perpetui e debito perpetuo:
>
> $$R_E = R_0 + \frac{D}{E}\,(1 - T_C)\,(R_0 - R_D)$$

Il valore del capitale proprio è il valore attuale del flusso perpetuo degli azionisti, $CF_E$, scontato a $R_E$:

$$E = \frac{(\mathrm{EBIT} - R_D D)(1 - T_C)}{R_E}$$

> [!note] Dimostrazione
> Dalla definizione di $V_U$ si ha $\mathrm{EBIT}\,(1 - T_C) = R_0 V_U$. Per la proposizione I con imposte, $V_U = V_L - T_C D = E + D - T_C D$, quindi
>
> $$\mathrm{EBIT}\,(1 - T_C) = R_0\,E + R_0\,D\,(1 - T_C)$$
>
> Il flusso per gli azionisti è allora
>
> $$CF_E = \mathrm{EBIT}\,(1 - T_C) - R_D D\,(1 - T_C) = R_0\,E + (R_0 - R_D)\,D\,(1 - T_C)$$
>
> Poiché $R_E = CF_E/E$, dividendo per $E$ si ottiene la formula.

Anche il WACC cambia. Gli interessi sono deducibili a livello societario, quindi il costo del debito entra al netto dell'imposta, $R_D(1 - T_C)$. I dividendi non sono deducibili, quindi il costo del capitale proprio entra senza correzione:

$$R_{WACC} = \frac{E}{D+E}\,R_E + \frac{D}{D+E}\,R_D\,(1 - T_C)$$

Con flussi perpetui e debito perpetuo il valore dell'impresa indebitata è il flusso $\mathrm{EBIT}(1 - T_C)$ scontato al WACC:

$$V_L = \frac{\mathrm{EBIT}\,(1 - T_C)}{R_{WACC}}$$

Confrontando questa espressione con $\mathrm{EBIT}\,(1 - T_C) = R_0 V_U$ e con $V_U = V_L - T_C D$ si ricava il WACC in funzione di $R_0$:

$$R_{WACC} = R_0\,\frac{V_U}{V_L} = R_0\left(1 - T_C\,\frac{D}{V_L}\right) \qquad \frac{D}{V_L} = \frac{D/E}{1 + D/E}$$

Con il debito il WACC è quindi minore di $R_0$, e diminuisce al crescere del peso del debito $D/V_L$, cioè di $D/E$. L'aumento dell'indebitamento riduce il WACC e quindi aumenta il valore.

Il valore dell'impresa indebitata si ottiene così per due strade. Il metodo disaggregato somma le due componenti, il valore operativo $V_U$, cioè i flussi operativi scontati a $R_0$, e il valore attuale degli scudi fiscali, $T_C D$. Il metodo aggregato sconta i flussi operativi direttamente al WACC, che tiene già conto della struttura finanziaria. Se i calcoli sono corretti i due risultati coincidono, e la scelta dipende dai dati disponibili.

> [!example] Esempio
> La società Omega ha flussi operativi costanti e perpetui pari a 750, $R_0 = 8{,}5\%$, costo del debito $R_D = 5{,}2\%$ e aliquota $T_C = 27{,}5\%$. Il rapporto $D/E$ sale da 1 a 2, e si assume che il costo del debito resti invariato. La variazione riguarda solo la struttura finanziaria, quindi i flussi operativi non cambiano. Si cercano gli effetti su $V_L$ e sul valore di mercato del capitale proprio, $E$.
>
> L'ammontare di $D$ non è dato, quindi $T_C D$ non si calcola direttamente e si usa il metodo aggregato, $V_L = \mathrm{FCFO}/R_{WACC}$: prima $R_E$ dalla proposizione II con imposte, poi il WACC. Il rapporto $750/R_E$ non darebbe $E$, perché a $R_E$ si scontano i flussi agli azionisti e non i flussi operativi. $E$ si ricava invece come quota di $V_L$: metà con $D/E = 1$, un terzo con $D/E = 2$.
>
> Con $D/E = 1$:
>
> $$R_E = 8{,}5\% + 1\cdot(1 - 0{,}275)\,(8{,}5\% - 5{,}2\%) = 10{,}89\%$$
>
> $$R_{WACC} = \frac{1}{2}\cdot 5{,}2\%\,(1 - 0{,}275) + \frac{1}{2}\cdot 10{,}89\% = 7{,}33\%$$
>
> Lo stesso procedimento con $D/E = 2$ e pesi di due terzi e un terzo dà la seconda colonna ($V_L$ ed $E$ si calcolano con i WACC arrotondati come in tabella):
>
> | | $D/E = 1$ | $D/E = 2$ |
> |---|---:|---:|
> | $R_E$ | 10,89% | 13,29% |
> | $R_{WACC}$ | 7,33% | 6,943% |
> | $V_L = 750/R_{WACC}$ | 10.232 | 10.802 |
> | $E$ | 5.116 | 3.601 |
>
> Con più debito $R_E$ sale, il WACC scende, $V_L$ cresce ed $E$ si riduce. Queste direzioni, note prima di calcolare, servono a controllare la coerenza dei risultati.

Rispetto a $D/E$, in sintesi: $R_D$ è costante per l'ipotesi del modello; $R_0$ è costante, perché il valore dell'impresa non indebitata, $V_U$, non dipende da $D/E$; $R_E$ aumenta con $D/E$; $R_{WACC}$ diminuisce con $D/E$ per effetto del maggiore scudo fiscale.

La tabella confronta i costi del capitale senza e con imposte per quattro valori di $D/E$. I valori sono illustrativi: $R_0 = 15\%$ e $R_D = 10\%$ sono quelli di Autoveloce SpA, $T_C = 35\%$ quello di D&E.

| $D/E$ | $R_E$ senza imposte | $R_E$ con imposte | WACC senza imposte | WACC con imposte |
|---:|---:|---:|---:|---:|
| 0 | 15% | 15% | 15% | 15% |
| 0,5 | 17,5% | 16,625% | 15% | 13,25% |
| 1 | 20% | 18,25% | 15% | 12,375% |
| 2 | 25% | 21,5% | 15% | 11,5% |

Senza imposte il WACC resta al 15% per ogni $D/E$. Con le imposte scende fino all'11,5% per $D/E = 2$, e la differenza è $R_0\,T_C D/V_L$, dovuta allo scudo fiscale. Anche $R_E$ cresce meno con le imposte: per $D/E = 2$ vale 21,5% contro il 25% senza imposte.

Con $D/E = 1$ i pesi di debito e capitale proprio sono 0,5 e 0,5, e il costo del capitale proprio è $R_E = 15\% + 0{,}65 \cdot 5\% = 18{,}25\%$. Il WACC è $0{,}5 \cdot 18{,}25\% + 0{,}5 \cdot 10\% \cdot 0{,}65 = 12{,}375\%$, lo stesso valore che dà la formula in funzione di $R_0$: $15\% \cdot (1 - 0{,}35 \cdot 0{,}5)$.

![](assets/pfa-01/fig05.png)

**Figura 5** — Costo del capitale in funzione di $D/E$ con imposte societarie, con valori illustrativi $R_0 = 15\%$, $R_D = 10\%$ e $T_C = 35\%$: $R_E = R_0 + (R_0 - R_D)(1 - T_C)\,D/E$ cresce, $R_0$ e $R_D(1 - T_C)$ sono costanti, $R_{WACC}$ decresce.
