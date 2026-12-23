---
title: "La politica dei dividendi: irrilevanza, imposte, modalità di pagamento e teorie"
tags:
  - corso/politiche-finanziarie-aziendali
  - tipo/lezione
corso: "[[Politiche Finanziarie Aziendali]]"
source: "Lezione_10-11_PFA.pdf"
text_layer: true
verified: true
generated: 2026-12-23
---

## Oggetto del capitolo

Il capitolo tratta la politica dei dividendi: quanto e in che forma un'impresa distribuisce risorse agli azionisti, e se questa scelta cambi il valore dell'impresa. Il punto di partenza è il mercato perfetto, dove la politica dei dividendi è irrilevante, come lo è la struttura finanziaria nel [[PFA 01 Struttura Finanziaria e Modigliani-Miller|capitolo sul teorema di Modigliani-Miller]]. Seguono gli elementi che rendono la scelta rilevante: le imposte, la forma del pagamento, la preferenza per dividendi stabili e le teorie che spiegano perché le imprese distribuiscono, cioè segnali, clientela e *catering*.

Il [[PFA 07 Quotazione in Borsa e Aumenti di Capitale|capitolo sulla quotazione e sugli aumenti di capitale]] tratta l'operazione opposta, con cui l'impresa raccoglie capitale proprio. Il [[PFA 09 Gestione dei Rischi e Derivati|capitolo successivo]] passa alla gestione dei rischi e agli strumenti derivati.

## Tipi di dividendo, calendario di pagamento e prezzo allo stacco

Nella forma base un dividendo è una distribuzione in contanti di utili agli azionisti. Se ne distinguono tre tipi:

1. i dividendi ordinari in contanti, che riducono la liquidità dell'impresa e gli utili trattenuti e sono pagati a cadenze regolari, in Italia prevalentemente una volta l'anno e in altri mercati anche ogni semestre, trimestre o mese;
2. i dividendi straordinari, pagati a cadenze irregolari, per esempio con la liquidità recuperata in via eccezionale dalla vendita di cespiti o da altre operazioni particolari, oppure con quella prodotta da risultati particolarmente elevati: per la loro natura non inducono gli investitori ad attendersi che il pagamento sia mantenuto nel tempo;
3. i dividendi in azioni, cioè titoli emessi a favore degli azionisti, che aumentano il numero di azioni e ne riducono il valore unitario.

Ogni pagamento diretto dalla società ai propri azionisti fa parte della politica dei dividendi. Le decisioni su di essa determinano quante risorse l'impresa trattiene per reinvestirle e quante ne distribuisce. Il dividendo annuale si delibera di norma dopo la chiusura dell'esercizio, in sede di approvazione del bilancio, e dipende dagli utili dell'esercizio chiuso.

Nei modelli di valutazione delle azioni la politica dei dividendi è un'ipotesi. Per l'impresa a crescita zero, che ha già effettuato i suoi investimenti, si assume che tutti gli utili siano distribuiti; nel modello di Gordon, in cui l'impresa cresce a un tasso costante, che una parte sia trattenuta e il resto distribuito. La difficoltà di questi modelli è sapere quale sarà la politica effettiva, che è l'impresa a decidere. La si ricostruisce dai bilanci e dai pagamenti passati, e su questa base si giudica se il prezzo di mercato è coerente o se il titolo è sopravvalutato o sottovalutato.

### Il calendario

Il metodo standard di distribuzione segue quattro date. La tabella le riporta in ordine cronologico, con le date di un esempio.

| Data | Giorno | Che cosa avviene |
|---|---|---|
| Annuncio | giovedì 15 gennaio | il consiglio di amministrazione annuncia il pagamento del dividendo |
| Ex-dividend | mercoledì 28 gennaio | il titolo è negoziato ex-dividend: chi lo compra non ha diritto al dividendo |
| Registrazione | venerdì 30 gennaio | il dividendo è distribuibile agli azionisti registrati |
| Pagamento | lunedì 16 febbraio | gli importi sono accreditati agli azionisti registrati |

Un titolo è ex-dividend dalla data in cui il diritto al dividendo resta al venditore e non passa a chi compra. Nella prassi di molti mercati la negoziazione ex-dividend comincia alcuni giorni lavorativi prima della data di registrazione, in funzione del ciclo di regolamento dei titoli; nell'esempio comincia due giorni prima. Il passaggio dalla data in cui il titolo include il dividendo a quella in cui non lo include è lo stacco del dividendo. Il prezzo prima dello stacco è il prezzo cum dividendo, $P_{cum}$, quello dopo lo stacco è il prezzo ex dividendo, $P_{ex}$. La stessa coppia di prezzi compare allo stacco del diritto di opzione, trattato nel [[PFA 07 Quotazione in Borsa e Aumenti di Capitale|capitolo sugli aumenti di capitale]].

### Il prezzo allo stacco

In un mercato perfetto, quindi senza imposte, il prezzo diminuisce alla data ex-dividend di un importo pari al dividendo. Per un dividendo di 1 euro, il prezzo del titolo passa da $P+1$ al tempo $-1$, prima dello stacco, a $P$ al tempo 0, data ex-dividend.

![](assets/pfa-08/fig01.png)

**Figura 1** — Prezzo del titolo intorno alla data ex-dividend in un mercato perfetto senza imposte: vale $P+1$ prima dello stacco (tempo $-1$) e $P$ alla data ex-dividend (tempo 0), con un calo di 1 euro pari al dividendo.

Il fenomeno si osserva anche nei prezzi reali. Il 15 novembre 2004 il titolo Microsoft è stato negoziato ex-dividend per un dividendo straordinario di 3 dollari per azione. Il prezzo, intorno a 30 dollari fino al venerdì 12 novembre, il lunedì 15 è sceso a circa 27,3 dollari: un calo di circa 2,7 dollari, quasi pari al dividendo.

![](assets/pfa-08/fig02.png)

**Figura 2** — Prezzo del titolo Microsoft dal 9 al 15 novembre 2004 (andamento indicativo, ricostruito dal grafico di Yahoo! Finance): circa 29,5 dollari il 9, circa 30 dollari fino al 12, circa 27,3 dollari il 15, giorno dello stacco del dividendo straordinario di 3 dollari.

## L'irrilevanza della politica dei dividendi

### Il prezzo ex dividendo e l'arbitraggio

In un mercato perfetto il dividendo è una redistribuzione di ricchezza: l'impresa paga cassa agli azionisti, e il valore dell'impresa, e con esso quello del titolo, scende dello stesso importo. Il prezzo ex dividendo è quindi il prezzo cum dividendo meno il dividendo, e nessun arbitraggio è possibile.

> [!tip] Teorema
> In un mercato perfetto il prezzo ex dividendo è uguale al prezzo cum dividendo meno il dividendo:
>
> $$P_{ex} = P_{cum} - \mathrm{Div}$$

> [!note] Dimostrazione
> Si supponga che l'uguaglianza non valga e si distinguano i due casi.
>
> Caso 1: $P_{ex} > P_{cum} - \mathrm{Div}$. Dopo lo stacco il titolo vale troppo. Un investitore compra il titolo prima dello stacco a $P_{cum}$, incassa il dividendo e lo rivende dopo lo stacco a $P_{ex}$. Il guadagno è
>
> $$P_{ex} + \mathrm{Div} - P_{cum}$$
>
> che per ipotesi è positivo e privo di rischio.
>
> Caso 2: $P_{ex} < P_{cum} - \mathrm{Div}$. Il titolo scende più del dovuto. Chi lo detiene lo vende prima dello stacco a $P_{cum}$, rinunciando al dividendo, e lo ricompra dopo lo stacco a $P_{ex}$, un prezzo troppo basso. Il guadagno è
>
> $$P_{cum} - P_{ex} - \mathrm{Div}$$
>
> anch'esso positivo e privo di rischio.
>
> In entrambi i casi gli investitori ripetono l'operazione finché il guadagno esiste, e i prezzi si fermano solo dove il guadagno si annulla, cioè in $P_{ex} = P_{cum} - \mathrm{Div}$.

### Le ipotesi di Modigliani e Miller

La politica dei dividendi è irrilevante per il valore dell'impresa sotto tre ipotesi di Modigliani e Miller (M&M):

1. mercato dei capitali perfetto: nessun costo di transazione, nessuna imposta, e il singolo investitore non influenza il prezzo. È l'ipotesi del mondo senza frizioni del [[PFA 01 Struttura Finanziaria e Modigliani-Miller|capitolo sul teorema di Modigliani-Miller]];
2. comportamento razionale: gli investitori preferiscono più ricchezza a meno ricchezza e sono indifferenti alla forma in cui la ricevono, cioè tra incassare cassa e vedere aumentare il valore delle azioni che detengono;
3. politica degli investimenti prefissata, che non dipende dalla politica dei dividendi: i dividendi sono il residuo del *free cash flow* dopo gli investimenti. L'ipotesi isola l'effetto dei dividendi: se gli investimenti cambiassero con la politica dei dividendi, cambierebbero i flussi dell'impresa, e il confronto fra due politiche misurerebbe un altro effetto.

Il prezzo di un'azione dipende dai dividendi futuri e dal loro rischio:

$$P_0 = \sum_{t=0}^{T} \frac{\mathrm{Div}_t}{(1+r)^t}$$

dove $\mathrm{Div}_t$ è il flusso distribuito come dividendo all'epoca $t$, $r$ è il tasso di attualizzazione, $T$ è l'ultima epoca considerata e $P_0$ è il prezzo cum dividendo, che include il dividendo pagato oggi ($t=0$). Per un'azione, che non ha scadenza, l'orizzonte della valutazione è infinito.

### Un esempio: la società Alpha

> [!example] Esempio
> La società Alpha ha oggi (anno 0) un *free cash flow* di 20 milioni di dollari. Dagli anni successivi il flusso è costante e pari a 48 milioni di dollari, a tempo indefinito. Il costo del capitale è 12% e le azioni sono 10 milioni.
>
> I flussi futuri valgono $48/0{,}12 = 400$ milioni di dollari, cioè 40 dollari per azione ($400/10$). Il valore complessivo oggi è $20 + 400 = 420$ milioni e il prezzo cum dividendo è $420/10 = 42$ dollari.
>
> Politica 1: Alpha distribuisce oggi 20 milioni e poi 48 milioni ogni anno. Il dividendo per azione è 2 dollari oggi e 4,8 dollari ogni anno, e
>
> $$P_0 = 2 + \frac{4{,}8}{0{,}12} = 2 + 40 = 42$$
>
> Politica 2: per offrire fin da subito un dividendo stabile, gradito agli investitori che cercano un reddito regolare, Alpha distribuisce 48 milioni già oggi, e poi 48 milioni ogni anno. Oggi il *free cash flow* è 20 milioni, quindi mancano $48 - 20 = 28$ milioni, che Alpha raccoglie emettendo nuove azioni a 42 dollari. Le nuove azioni sono $28/42 \approx 0{,}667$ milioni e il totale sale a circa 10,667 milioni. Il dividendo per azione è $48/10{,}667 \approx 4{,}5$ dollari, oggi e negli anni successivi, e
>
> $$P_0 = 4{,}5 + \frac{4{,}5}{0{,}12} = 4{,}5 + 37{,}5 = 42$$
>
> | Dividendo per azione (dollari) | Prezzo iniziale | Anno 0 | Anno 1 | Anno 2 | Anni successivi |
> |---|---:|---:|---:|---:|---:|
> | Politica 1 | 42 | 2,00 | 4,80 | 4,80 | 4,80 |
> | Politica 2 | 42 | 4,50 | 4,50 | 4,50 | 4,50 |

Alpha può pagare un dividendo più alto all'inizio, ma il dividendo per azione degli anni successivi è allora più basso, 4,5 dollari invece di 4,8. Le due politiche non cambiano il valore attuale dei dividendi e quindi non cambiano il prezzo dell'azione: 42 dollari in entrambi i casi. Con la politica 2 il valore complessivo cum dividendo sale a $10{,}667 \cdot 42 \approx 448$ milioni perché comprende i 28 milioni raccolti, e la ricchezza dei vecchi azionisti, che detengono 10 milioni di azioni da 42 dollari, resta 420 milioni. Il risultato è lo stesso a stacco avvenuto: il prezzo scende a $42 - 2 = 40$ dollari con la politica 1 e a $42 - 4{,}5 = 37{,}5$ con la politica 2, e chi detiene 1.000 azioni ha, fra titoli e dividendo incassato, $1.000 \cdot 40 + 2.000 = 42.000$ dollari nel primo caso e $1.000 \cdot 37{,}5 + 4.500 = 42.000$ nel secondo.

In un mercato perfetto, dato il livello degli investimenti, la scelta della politica dei dividendi è quindi irrilevante: il prezzo dipende dagli attivi dell'impresa e dai flussi operativi che generano, e la distribuzione non cambia la natura di quegli attivi né apporta risorse per nuovi investimenti. Nell'esempio non esiste alcun progetto a VAN positivo in cui impiegare i *free cash flow*. Il VAN (valore attuale netto) è il valore attuale dei flussi di un progetto meno l'investimento. La proposizione suggerisce che un'impresa non dovrebbe mai rinunciare a un progetto a VAN positivo per distribuire dividendi.

## Redditività degli investimenti e quota da distribuire

Se la politica degli investimenti non è data, la quota di risorse da distribuire si valuta insieme al rendimento di quelle trattenute, con due indicatori. Il primo è il rapporto fra i dividendi pagati e il *free cash flow* per gli azionisti (FCFE, *free cash flow to equity*), cioè la liquidità che può essere distribuita loro: sotto 1 l'impresa ne trattiene una parte, sopra 1 distribuisce più di quanta ne abbia disponibile. Il secondo è il confronto fra il rendimento del capitale proprio (ROE) medio, la redditività contabile che gli investimenti già fatti danno agli azionisti, e il costo del capitale di rischio $R_E$, il rendimento che gli azionisti si attendono da titoli di rischio analogo, stimato con il CAPM ([[PFA 01 Struttura Finanziaria e Modigliani-Miller|capitolo sul teorema di Modigliani-Miller]]).

Un ROE superiore a $R_E$ indica che l'impresa investe in progetti a VAN positivo, e allora può scegliere abbastanza liberamente quanto distribuire. Con un ROE inferiore a $R_E$ gli utili trattenuti non rendono abbastanza e conviene distribuirli. Trattenere e reinvestire crea valore solo se il rendimento degli investimenti supera quello richiesto dagli azionisti, come nel modello di Gordon.

> [!example] Esempio
> Per tre società si hanno i dati della tabella, con *free cash flow* per gli azionisti e dividendi in milioni. Il titolo di Stato a lungo termine rende il 6% e il premio per il rischio di mercato è del 5,5%: per la società A è quindi $R_E = 6\% + 1{,}5 \cdot 5{,}5\% = 14{,}25\%$.
>
> | Società | FCFE | Dividendi | Dividendi/FCFE | ROE medio | Beta | $R_E$ |
> |---|---:|---:|---:|---:|---:|---:|
> | A | 85 | 56 | 0,66 | 26% | 1,5 | 14,25% |
> | B | 36 | 30 | 0,83 | 9% | 1,7 | 15,35% |
> | C | 50 | 85 | 1,70 | 5% | 1,2 | 12,60% |
>
> Nella società A il ROE è molto superiore a $R_E$: gli investimenti rendono bene e una parte del flusso è trattenuta, ma l'impresa può anche distribuire di più. Nella società B il ROE è inferiore a $R_E$ e le risorse trattenute sono impiegate male: conviene distribuire di più. Nella società C il ROE è inferiore a $R_E$ e i dividendi superano il flusso disponibile: va rivista la politica degli investimenti e vanno ridotti i dividendi.

## Il ruolo della fiscalità

L'irrilevanza si basa sull'assenza di imposte. Nella realtà un azionista può preferire una politica di distribuzione a un'altra in base al livello di tassazione. I confronti da fare sono due: le imposte sui dividendi contro quelle sui capital gain, e le imposte sulle persone fisiche contro quelle sulle persone giuridiche. Il dividendo sopporta inoltre una doppia tassazione: esce da utili già tassati in capo all'impresa ed è tassato di nuovo in capo all'azionista.

### Dividendi e capital gain

Il capital gain (plusvalenza) è il guadagno realizzato vendendo il titolo a un prezzo superiore a quello di acquisto. L'azionista paga le imposte sui dividendi quando li riceve e quelle sui capital gain quando vende il titolo. Se le aliquote sono diverse, può preferire il dividendo oppure il capital gain. Si indicano con $t_o$ l'aliquota personale sul reddito ordinario, cioè sui dividendi, e con $t_{cg}$ l'aliquota personale sui capital gain. Il momento in cui la plusvalenza è tassata, e quindi il differimento, è trattato per l'Italia nel [[PFA 03 Vantaggio Fiscale del Debito in Italia|capitolo sul vantaggio fiscale del debito in Italia]].

> [!example] Esempio
> L'imposta sui dividendi è $t_o = 30\%$ e quella sui capital gain è $t_{cg} = 20\%$. Un'azione acquistata a 40 dollari ha al tempo $t$ un prezzo cum dividendo di 45 dollari.
>
> 1. La società distribuisce un dividendo di 5 dollari. Il dividendo netto è $5\,(1 - 0{,}30) = 3{,}5$ dollari.
> 2. La società non distribuisce. L'investitore vende a 45 dollari e realizza un capital gain di $45 - 40 = 5$ dollari. Il flusso netto che costruisce in questo modo è $5\,(1 - 0{,}20) = 4$ dollari.
>
> Poiché $4 > 3{,}5$, l'investitore preferisce il capital gain.

La vendita di azioni con cui l'investitore si procura la cassa che l'impresa non distribuisce è il dividendo fatto in casa (*homemade dividend*). Chi vende, però, non riceve più alcun flusso futuro dalle azioni cedute.

### Un'impresa senza liquidità per distribuire dividendi

Emettere nuove azioni per distribuire come dividendo la somma raccolta è, senza imposte, un'operazione senza effetti (*wash transaction*): gli investitori versano il denaro e lo ricevono indietro. Con un'imposta personale del 25% sui dividendi, invece, di 100 raccolti e distribuiti agli investitori tornano 75, e 25 vanno al fisco.

Se una società non ha risorse sufficienti per distribuire dividendi e le imposte sui dividendi superano quelle sui capital gain, non ha convenienza a emettere nuove azioni per procurarsi le risorse necessarie. Dovrebbe offrire agli investitori un rendimento prima delle imposte più alto, per dare loro lo stesso rendimento dopo le imposte.

Con $t_o = 30\%$ e $t_{cg} = 20\%$, una società che non distribuisce offre un rendimento lordo del 10% sotto forma di capital gain, pari a $10\% \cdot (1 - 0{,}20) = 8\%$ netto. Per dare l'8% netto sotto forma di dividendo serve un rendimento lordo

$$\frac{8\%}{1 - 0{,}30} \approx 11{,}4\%$$

La politica ottimale è quindi non pagare dividendi quando l'imposta sui dividendi è superiore a quella sui capital gain. Nella realtà gli investitori preferiscono un dividendo stabile, e le società emettono nuove azioni per mantenerlo costante anche quando i flussi sono insufficienti, nonostante lo svantaggio fiscale.

### Un'impresa con risorse in eccesso

Una società con risorse in eccesso può distribuirle come dividendi oppure investirle e usare i flussi per pagare dividendi in futuro. La scelta dipende dalla differenza fra le aliquote che gravano sulle persone giuridiche e su quelle fisiche. Se l'impresa distribuisce subito, il rendimento del reinvestimento è tassato in capo agli azionisti con l'aliquota personale. Se trattiene e investe, è tassato in capo all'impresa con l'aliquota societaria.

> [!example] Esempio
> Regional Electric ha un *free cash flow* $F$ di 1.000 dollari e un'aliquota societaria $T_C = 30\%$. L'aliquota sui dividendi è $t_o = 15\%$. Il rendimento lordo di un titolo privo di rischio è $r_f = 10\%$. Le strategie sono due.
>
> Strategia 1: distribuire subito. Gli azionisti incassano il dividendo e lo reinvestono per 5 anni in un titolo privo di rischio analogo, il cui rendimento è tassato al 28% come reddito personale, $T_p = 28\%$, aliquota diversa da quella sui dividendi.
>
> Strategia 2: l'impresa investe i 1.000 dollari per 5 anni in un BOT, titolo privo di rischio con rendimento 10% tassato al 30% come reddito societario, e distribuisce alla fine del periodo.
>
> | | Strategia 1 | Strategia 2 |
> |---|---:|---:|
> | Dividendo netto all'inizio (dollari) | $1.000 \cdot (1 - 0{,}15) = 850$ | |
> | Rendimento netto annuo | $10\% \cdot (1 - 0{,}28) = 7{,}2\%$ | $10\% \cdot (1 - 0{,}30) = 7\%$ |
> | Valore dopo 5 anni (dollari) | $850 \cdot 1{,}072^5 = 1.203{,}35$ | $1.000 \cdot 1{,}07^5 = 1.402{,}55$ |
> | Dividendo netto alla fine (dollari) | | $1.402{,}55 \cdot (1 - 0{,}15) = 1.192{,}17$ |
>
> La strategia 1 vale 1.203,35 dollari, la strategia 2 vale 1.192,17 dollari: conviene distribuire subito.

L'imposta sui dividendi colpisce entrambe le strategie, all'inizio nella prima e alla fine nella seconda, e non decide il confronto. Con orizzonte di 5 anni, il valore finale della strategia 1 è $(1 - t_o)\,F\,[1 + r_f(1 - T_p)]^5$ e quello della strategia 2 è $F\,[1 + r_f(1 - T_C)]^5 (1 - t_o)$. Il rapporto fra i due è

$$\frac{(1 - t_o)\,F\,[1 + r_f(1 - T_p)]^5}{F\,[1 + r_f(1 - T_C)]^5\,(1 - t_o)} = \left(\frac{1 + r_f(1 - T_p)}{1 + r_f(1 - T_C)}\right)^5$$

perché $t_o$ e $F$ si semplificano. A parità di rendimento e di orizzonte dipende solo dall'aliquota societaria $T_C$ e dall'aliquota personale $T_p$ sul reddito da reinvestimento. Nell'esempio vale $(1{,}072/1{,}07)^5 \approx 1{,}0094$, che è anche $1.203{,}35/1.192{,}17$. Il rapporto supera 1 quando $1 - T_p > 1 - T_C$, cioè quando $T_C > T_p$. Le tre situazioni sono:

- $T_C > T_p$: conviene pagare i dividendi subito (nell'esempio $30\% > 28\%$);
- $T_C < T_p$: conviene pagarli in futuro;
- $T_C = T_p$: le due strategie danno lo stesso risultato.

### L'indifferenza dell'investitore in presenza di imposte

Si consideri un'azione che sta per pagare un dividendo $\mathrm{Div}$ noto con certezza, acquistata al prezzo $P$ e tenuta per molti anni. Con $P_{cum}$ e $P_{ex}$ si indicano i prezzi prima e dopo lo stacco, con $t_o$ e $t_{cg}$ le aliquote sul reddito ordinario e sui capital gain. L'investitore può vendere l'azione prima dello stacco, a $P_{cum}$, oppure dopo, a $P_{ex}$, incassando in questo caso anche il dividendo.

> [!note] Dimostrazione
> Il flusso di cassa vendendo prima dello stacco è il prezzo meno l'imposta sul capital gain:
>
> $$CF_{cum} = P_{cum} - (P_{cum} - P)\,t_{cg}$$
>
> Vendendo dopo lo stacco l'investitore incassa il prezzo ex, paga l'imposta sul capital gain e incassa il dividendo al netto dell'imposta sul reddito ordinario:
>
> $$CF_{ex} = P_{ex} - (P_{ex} - P)\,t_{cg} + \mathrm{Div}\,(1 - t_o)$$
>
> In equilibrio l'investitore è indifferente fra le due strategie: se una valesse di più, gli investitori la sceglierebbero tutti e i prezzi si aggiusterebbero fino a rendere uguali i due flussi. Quindi $CF_{cum} = CF_{ex}$:
>
> $$P_{cum} - (P_{cum} - P)\,t_{cg} = P_{ex} - (P_{ex} - P)\,t_{cg} + \mathrm{Div}\,(1 - t_o)$$
>
> Il termine $P\,t_{cg}$ compare in entrambi i membri e si semplifica. Raccogliendo $t_{cg}$ nei termini rimasti si ottiene
>
> $$P_{cum}\,(1 - t_{cg}) - P_{ex}\,(1 - t_{cg}) = \mathrm{Div}\,(1 - t_o)$$
>
> cioè $(P_{cum} - P_{ex})(1 - t_{cg}) = \mathrm{Div}\,(1 - t_o)$. Si divide per $\mathrm{Div}\,(1 - t_{cg})$:
>
> $$\frac{P_{cum} - P_{ex}}{\mathrm{Div}} = \frac{1 - t_o}{1 - t_{cg}}$$

Il rapporto fra la caduta del prezzo e il dividendo dipende solo dalle due aliquote. Senza imposte, o con $t_o = t_{cg}$, vale 1 e si ritrova la caduta del prezzo pari al dividendo, come per le persone fisiche in Italia, dove oggi le due aliquote coincidono. Con $t_o > t_{cg}$ è minore di 1: il prezzo scende meno del dividendo. Con $t_o < t_{cg}$ è maggiore di 1 e il prezzo scende più del dividendo.

## Modalità di pagamento dei dividendi

Una società può pagare dividendi monetari o non monetari. I dividendi monetari sono la distribuzione diretta dei flussi di cassa in eccesso e il riacquisto di azioni proprie (*buyback*). Quelli non monetari sono i dividendi in azioni, i frazionamenti azionari, la distribuzione di beni aziendali e l'assegnazione agli azionisti delle azioni di una controllata (*spin-off*).

### Il riacquisto di azioni proprie

Il riacquisto di azioni proprie può avvenire in tre modi, la cui disciplina cambia con la legislazione del mercato in cui l'impresa opera:

1. *open market purchase*: l'impresa acquista le azioni sul mercato come un investitore qualsiasi;
2. *tender offer*: offerta pubblica di acquisto a un prezzo e per un numero di azioni annunciati;
3. *targeted repurchase*: riacquisto negoziato con i singoli azionisti.

> [!example] Esempio
> Alpha usa i 20 milioni di dollari per riacquistare azioni al prezzo di mercato di 42 dollari. Acquista $20/42 \approx 0{,}476$ milioni di azioni e ne restano $10 - 0{,}476 = 9{,}524$ milioni.
>
> | | Prima | Dopo il buyback |
> |---|---:|---:|
> | Valore del capitale proprio (milioni di dollari) | 420 | 400 |
> | Azioni in circolazione (milioni) | 10 | 9,524 |
> | Prezzo per azione (dollari) | 42 | 42 |

Il prezzo per azione non cambia, perché il valore del capitale proprio, che diminuisce di 20 milioni, e il numero di azioni, che diminuisce del 4,76%, scendono nella stessa proporzione. Se gli stessi 20 milioni fossero distribuiti come dividendo di 2 dollari per azione, il prezzo scenderebbe da 42 a 40 dollari, ma l'azionista incasserebbe 2 dollari: in entrambi i casi la ricchezza per azione è 42 dollari. In un mercato perfetto è indifferente ricevere dividendi o realizzare capital gain.

### Riacquisto o dividendo

Le ragioni per preferire il riacquisto al dividendo, o il contrario, sono cinque.

- Flessibilità. Le imprese con flussi stabilmente elevati preferiscono i dividendi, quelle con flussi temporaneamente elevati preferiscono il riacquisto. Il riacquisto non impegna a ripeterlo: l'impresa lo attua quando lo ritiene opportuno, anche per stabilizzare il prezzo con la propria domanda di titoli.
- Remunerazione dei manager. Con le *stock option* i riacquisti sono preferiti perché, a differenza dei dividendi, non riducono il valore delle azioni. Esercitare l'opzione conviene solo se il prezzo di mercato supera quello di esercizio, e lo stacco di un dividendo abbassa il prezzo di mercato.
- Compensazione della diluizione. Il riacquisto compensa la diluizione dovuta all'esercizio delle *stock option*. Se l'esercizio richiede di emettere nuove azioni, un riacquisto contemporaneo può ritirarne altrettante e mantenere invariato il numero in circolazione. Le azioni riacquistate possono anche restare nel portafoglio dell'impresa ed essere poi assegnate ai manager, senza un nuovo aumento di capitale.
- Sottovalutazione. Un'impresa che si ritiene sottovalutata riacquista azioni proprie.
- Imposte. Il riacquisto può avere vantaggi fiscali: l'imposizione è differita e colpisce solo chi vende.

### Dividendi in azioni e frazionamenti azionari

Con il dividendo in azioni la società paga in titoli anziché in contanti. Ogni investitore detiene più azioni, ma poiché le azioni in circolazione aumentano, il valore di ciascuna è minore. Il frazionamento azionario (*stock split*) è simile al dividendo in azioni ma non è espresso in percentuale: ogni titolo è frazionato per creare azioni aggiuntive. In un frazionamento 3 per 1, da ogni azione vecchia se ne ricavano 3 nuove.

> [!example] Esempio
> Un'impresa non indebitata ha un valore di mercato complessivo di 660.000 euro e 10.000 azioni, quindi un prezzo di 66 euro. Con un dividendo in azioni del 10% le azioni salgono a 11.000 e ognuna vale $660.000/11.000 = 60$ euro. Con un frazionamento $2\times 1$ le azioni diventano 20.000 e ognuna vale $660.000/20.000 = 33$ euro.
>
> | | Azioni | Valore di mercato (euro) | Prezzo per azione (euro) |
> |---|---:|---:|---:|
> | Situazione iniziale | 10.000 | 660.000 | 66 |
> | Dividendo in azioni del 10% | 11.000 | 660.000 | 60 |
> | Frazionamento $2\times 1$ | 20.000 | 660.000 | 33 |

Nel frazionamento $2\times 1$ il numero di azioni raddoppia e il prezzo si dimezza. L'emissione gratuita non cambia il valore di mercato delle attività e delle passività né quello del capitale proprio.

### La distribuzione di beni aziendali

Con la distribuzione di beni aziendali, per esempio gli immobili di una società immobiliare, il valore dell'impresa diminuisce, perché si riduce il valore delle attività, mentre il numero di azioni resta costante. Come per i dividendi in contanti, la distribuzione di beni riduce il valore del capitale proprio dell'importo distribuito. I dividendi in azioni e i frazionamenti, invece, non modificano il valore dell'impresa: cambiano soltanto il numero di azioni e il prezzo unitario. Servono a portare il prezzo al livello desiderato e a rendere il titolo più appetibile per gli investitori piccoli. La distribuzione di beni è più frequente nelle imprese più piccole, che talvolta hanno vantaggi fiscali.

## Stabilità dei dividendi e motivazioni dei dividendi elevati

### Dividendo nominale costante e payout ratio costante

Le imprese tendono a stabilizzare i dividendi, e gli investitori preferiscono un dividendo stabile. Il rapporto fra dividendo e utile per azione è il payout ratio.

> [!abstract] Definizione
> Il **payout ratio** è il rapporto fra il dividendo per azione e l'utile per azione (UPA):
>
> $$\text{payout ratio} = \frac{\mathrm{Div}}{\mathrm{UPA}}$$

Lintner (1956), con interviste a dirigenti, documenta che le imprese fissano un payout ratio di riferimento, il *payout target* o payout obiettivo, e stabilizzano i dividendi, aggiustandoli lentamente verso questo obiettivo. Un livello costante di dividendi ha due significati:

1. lo stesso dividendo nominale, e allora i dividendi sono slegati dagli utili e il payout ratio varia;
2. lo stesso payout ratio, e allora i dividendi seguono l'andamento degli utili.

La tabella confronta le due politiche su cinque periodi, con 100 azioni in circolazione. Nella riga «Dividendo nominale costante» il dividendo è fisso a 0,40. Nella riga «Dividendo con payout ratio costante» il dividendo è il 40% dell'utile per azione.

| Tempo | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Utili | 100 | 130 | 80 | 150 | 120 |
| UPA | 1,00 | 1,30 | 0,80 | 1,50 | 1,20 |
| Dividendo nominale costante | 0,40 | 0,40 | 0,40 | 0,40 | 0,40 |
| Payout ratio, dividendo nominale costante | 0,40 | 0,31 | 0,50 | 0,27 | 0,33 |
| Dividendo con payout ratio costante (40%) | 0,40 | 0,52 | 0,32 | 0,60 | 0,48 |
| Payout ratio, payout costante | 0,40 | 0,40 | 0,40 | 0,40 | 0,40 |

Con il dividendo nominale costante il payout ratio si muove in senso opposto agli utili: quando gli utili calano, da 130 a 80 fra il secondo e il terzo periodo, il payout ratio sale da 0,31 a 0,50, e quando crescono scende. A fronte della stabilità dei pagamenti, questa politica toglie risorse all'impresa quando gli utili calano e porta ad accumularne negli anni di crescita.

Con il payout ratio costante gli azionisti ricevono un dividendo che varia con i risultati, per esempio da 0,52 a 0,32 fra il secondo e il terzo periodo. Il vantaggio è che i flussi di dividendi seguono gli utili e non creano pressioni sulle risorse dell'impresa. Il prezzo è l'incertezza sul valore nominale del dividendo futuro. La scelta fra le due politiche dipende da quale l'impresa ritiene di poter sostenere e dalle preferenze dei suoi investitori.

### Le motivazioni dei dividendi elevati

Tre motivazioni spiegano dividendi elevati in contrasto con l'irrilevanza di M&M. La prima riguarda i costi di intermediazione e di negoziazione: in loro presenza gli individui preferiscono un reddito immediato. Le altre due derivano dai costi di agenzia.

Fra azionisti e creditori: i manager, che agiscono per gli azionisti, possono aumentare dividendi e riacquisti invece di accumulare liquidità, e sottrarre così ricchezza ai creditori. Il conflitto fra azionisti e creditori, di cui il *milking the property* è una forma, è trattato nel [[PFA 02 Limiti di Modigliani-Miller e Teorie della Struttura Finanziaria|capitolo sui limiti del teorema]].

Fra azionisti e manager: il consiglio di amministrazione può usare dividendi e riacquisti per ridurre la liquidità a disposizione dei manager, che tendono a sprecare risorse.

## Le teorie sui dividendi

### La teoria dei segnali

La teoria dei segnali parte dall'asimmetria informativa: i manager sanno più degli investitori sul futuro dell'impresa, e le decisioni sui dividendi trasmettono questa informazione. La stessa logica applicata al livello di debito è trattata nel [[PFA 02 Limiti di Modigliani-Miller e Teorie della Struttura Finanziaria|capitolo sui limiti del teorema]].

Il livello dei dividendi cambia di rado. Un cambiamento informa il mercato sul futuro. Il management aumenta i dividendi solo se è convinto di poterli mantenere, cioè se si aspetta una crescita dei flussi di cassa, quindi un aumento è un segnale positivo. Un taglio del payout segnala invece attese di riduzione dei flussi di cassa. Anche il riacquisto di azioni proprie è un segnale positivo: avviene quando l'azienda è sottovalutata o vicina al suo valore equo (*fair value*), perché altrimenti sarebbe troppo costoso e non verrebbe fatto.

### La stabilizzazione dei dividendi e il modello di Lintner

Nella teoria dei segnali la stabilizzazione dei dividendi ha una ragione: i segnali, positivi o negativi, sono costosi. Un aumento crea l'aspettativa di mantenerlo, e un successivo taglio sarebbe un segnale negativo. Il modello di Lintner descrive la stabilizzazione: a ogni periodo il dividendo si avvicina al dividendo obiettivo, dato dal payout obiettivo per l'utile per azione, di una frazione $s$ del divario:

$$\Delta\mathrm{Div}_t = \mathrm{Div}_t - \mathrm{Div}_{t-1} = s\,\big(\text{payout obiettivo} \cdot \mathrm{UPA}_t - \mathrm{Div}_{t-1}\big)$$

dove $s$ è la velocità di aggiustamento.

> [!example] Esempio
> La società CGI ha un payout obiettivo di 0,30. L'anno scorso l'utile per azione era 10 euro e il dividendo 3 euro. Quest'anno l'utile per azione è 20 euro, quindi il dividendo obiettivo è $0{,}30 \cdot 20 = 6$ euro. I manager non credono che l'aumento dell'utile sia stabile e non portano subito il dividendo a 6 euro. Con $s = 0{,}5$ l'incremento è
>
> $$0{,}5\,(6 - 3) = 1{,}50 \text{ euro}$$
>
> e il nuovo dividendo è $3 + 1{,}50 = 4{,}50$ euro. L'anno successivo, con l'utile per azione ancora a 20 euro, l'incremento è
>
> $$0{,}5\,(6 - 4{,}50) = 0{,}75 \text{ euro}$$
>
> e il dividendo è $4{,}50 + 0{,}75 = 5{,}25$ euro.

Poiché $s = 0{,}5$ e l'utile per azione resta a 20 euro, ogni anno il divario dal dividendo obiettivo si dimezza: da 3 euro a 1,5 e a 0,75.

### Il modello di Lintner cinquant'anni dopo

Brav, Graham, Harvey e Michaely (2005) riprendono l'indagine di Lintner nei primi anni Duemila e chiedono come si decidano dividendi e riacquisti e che cosa pensino i manager delle teorie sul payout. Si basano su un questionario compilato da 384 manager finanziari di imprese quotate e non quotate (le quotate sono 256) e su 23 interviste approfondite, contro la trentina di grandi imprese di Lintner. Il questionario riguarda sia i dividendi sia i riacquisti, così che le due scelte si possano confrontare.

Al tempo di Lintner la distribuzione passava quasi solo per i dividendi in contanti. Il riacquisto di azioni proprie, allora praticamente assente, è diventato un'alternativa molto usata, in pratica un sostituto del dividendo. È cambiata anche la variabile da cui parte la decisione: il payout ratio obiettivo non è più centrale, e contano il livello del dividendo per azione in termini monetari o la sua crescita. Gli utili, la loro crescita e la loro stabilità futura restano un riferimento, perché utili stabili sostengono la continuità del dividendo e i suoi aumenti graduali.

Resta la prudenza di allora: un dividendo in contanti, una volta deciso, non si taglia inaspettatamente. Il suo livello è per i manager una priorità al pari degli investimenti, e pur di mantenerlo preferiscono raccogliere capitale esterno, vendere attività o rinunciare a progetti a VAN positivo: gli investimenti finiscono così per dipendere dai dividendi, contro la terza ipotesi di M&M. Da un taglio i manager si attendono una reazione del mercato immediata e pesante, più forte di quella favorevole a un aumento. I riacquisti sono invece residuali, seguono gli investimenti e si attuano quando c'è liquidità in eccesso. Per la sua rigidità il dividendo in contanti è guardato con un certo sospetto, e le imprese preferiscono la flessibilità.

La gradualità con cui il dividendo si adegua agli utili si misura con una regressione:

$$\Delta\mathrm{Div}_t = \alpha + \beta_1\,\mathrm{Div}_{t-1} + \beta_2\,\mathrm{UPA}_t + \varepsilon_t$$

dove $\alpha$ è una costante e $\varepsilon_t$ l'errore. Nel modello di Lintner il coefficiente di $\mathrm{Div}_{t-1}$ è $-s$ e quello di $\mathrm{UPA}_t$ è il prodotto di $s$ per il payout obiettivo, quindi $s = -\beta_1$ e il payout obiettivo è $-\beta_2/\beta_1$. Fra le imprese che pagano dividendi entrambe le stime si sono ridotte dagli anni Cinquanta ai primi anni Duemila: il dividendo si adegua agli utili più lentamente, verso un obiettivo più basso.

### L'effetto clientela

Le imposte personali favoriscono una politica di bassi dividendi, per esempio per la doppia tassazione. Altri fattori favoriscono dividendi elevati. Secondo l'effetto clientela i due effetti si compensano: le imprese con dividendi alti attraggono investitori il cui scaglione d'imposta è vantaggioso per i dividendi, e le altre imprese soddisfano i rimanenti. Oltre che dalle imposte, le preferenze di una clientela possono dipendere dalla natura degli investitori e dal mercato, e l'impresa può scegliere la propria politica per soddisfarle.

### Le teorie alla prova dei manager

Nell'indagine del 2005 le risposte dei manager sostengono le teorie sul payout in misura diversa. La teoria fiscale, per cui i dividendi sono penalizzati quando sono tassati più dei capital gain, ha un sostegno solo parziale: le imposte sono un fattore di secondo ordine. Sono deboli le conferme sia dell'effetto clientela, cioè della scelta di distribuire per soddisfare categorie di investitori, tipicamente gli istituzionali, sia della disciplina dei manager ottenuta riducendo la liquidità a loro disposizione. Anche il dividendo come segnale costoso, un impegno con cui l'impresa mostra di essere solida e di contare di restarlo, trova poco sostegno.

Dividendi e riacquisti trasmettono comunque al mercato informazione sulle politiche di distribuzione e rafforzano l'immagine dell'impresa. Fra le spiegazioni messe a confronto, le due che i manager confermano di più sono questa informazione e la scelta del momento del riacquisto, da effettuare quando il titolo è sottovalutato. L'ipotesi che asimmetrie informative e costi di agenzia pesino di più nelle imprese quotate che in quelle non quotate ha un sostegno parziale.

### La catering theory

Secondo la *catering theory* (Baker e Wurgler, 2004; dall'inglese *to cater*, «servire» la domanda degli investitori) la politica dei dividendi dipende dai prezzi di mercato e dalla domanda degli investitori, e non dai fondamentali dell'impresa. Poggia su tre ipotesi:

1. la domanda degli investitori è variabile: in certi periodi gli investitori vogliono dividendi, per una preferenza psicologica, per un reddito sicuro o per il *sentiment*, in altri preferiscono imprese che non distribuiscono dividendi, per esempio quelle orientate alla crescita o ai riacquisti;
2. esistono limiti all'arbitraggio: il capitale arbitrale non basta ad annullare subito le differenze di prezzo, quindi il *mispricing*, cioè lo scostamento del prezzo dal valore, può persistere;
3. i manager sono razionali e servono il mercato: pagano dividendi quando sono premiati e non li pagano quando non lo sono.

> [!abstract] Definizione
> Il **premio al dividendo** misura la domanda di dividendi: è la differenza fra il rapporto *market-to-book* (valore di mercato su valore contabile) delle imprese che pagano dividendi e quello delle imprese che non li pagano.

Quando il premio al dividendo è positivo e alto più imprese cominciano a distribuire; quando è negativo o basso più imprese smettono o non cominciano.
