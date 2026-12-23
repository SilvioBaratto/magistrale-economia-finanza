---
title: "I limiti del teorema di Modigliani-Miller: imposte personali, costi del dissesto, trade-off, ordine di scelta e segnali"
tags:
  - corso/politiche-finanziarie-aziendali
  - tipo/lezione
corso: "[[Politiche Finanziarie Aziendali]]"
source: "Lezione2_PFA.pdf"
text_layer: true
verified: true
generated: 2026-12-23
---

## Oggetto del capitolo

Il teorema di Modigliani-Miller (M&M) con imposte societarie, esposto nel [[PFA 01 Struttura Finanziaria e Modigliani-Miller|capitolo su struttura finanziaria e teorema di Modigliani-Miller]], dà $V_L = V_U + T_C D$: il valore dell'impresa cresce con il debito, e il debito ottimale risulta pari al 100%. Nella realtà tre limiti impediscono di raggiungerlo: la capienza fiscale, le imposte personali e i costi del dissesto e del fallimento. Il capitolo li esamina e ne ricava la teoria del trade-off, che cerca il livello di debito ottimale nel confronto fra beneficio fiscale e costi del dissesto.

Seguono altre due teorie sulla struttura finanziaria: la teoria dell'ordine di scelta, che stabilisce in quale ordine l'impresa attinge alle fonti, e la teoria dei segnali, secondo cui il livello di debito comunica al mercato il valore dell'impresa. La parte sulle imposte personali è ripresa e applicata al caso italiano nel [[PFA 03 Vantaggio Fiscale del Debito in Italia|capitolo sul vantaggio fiscale del debito in Italia]].

## I tre limiti del teorema con imposte

Con le imposte societarie il valore dell'impresa indebitata supera quello dell'impresa non indebitata di $T_C D$, lo scudo fiscale del debito, e cresce in modo lineare con $D$. Il modello indica perciò un debito ottimale del 100%, che sfrutta al massimo lo scudo fiscale. Tre limiti impediscono di applicarlo alla realtà.

Il primo è la capienza fiscale. Lo scudo nasce perché gli interessi riducono l'imponibile, e per sfruttarlo l'impresa deve avere un reddito imponibile sufficiente. Gli oneri finanziari vanno poi pagati, e l'impresa può sostenerne solo quanti ne consentono i suoi margini e redditi operativi: con un reddito operativo di 100 e oneri di 120 va in perdita. La sostenibilità del debito si misura con due rapporti di copertura degli oneri finanziari (OF), con soglie EBIT/OF > 3 ed EBITDA/OF > 3 o 4; l'EBITDA è il margine operativo lordo ([[PFA 04 Scelta del Mix di Risorse Finanziarie|definito nel capitolo sulla scelta del mix di risorse finanziarie]]). Nella prassi un rapporto vicino a 1 è da evitare, fra 1 e 2 la situazione va tenuta sotto controllo. Il vincolo frena anche chi presta: fatti i propri calcoli, la banca non concede nuovo debito a un'impresa già in difficoltà, salvo che il prestito sia ampiamente garantito.

Il secondo limite sono le imposte personali: interessi e dividendi sono tassati in capo a chi li percepisce, e l'effetto di questa tassazione va considerato insieme all'imposta societaria. Il terzo sono i costi del dissesto e del fallimento.

Alla base del terzo limite sta una differenza fra le due fonti di finanziamento. Il debito crea pressione: il pagamento degli interessi e il rimborso del capitale sono impegni inderogabili, e il mancato rispetto può portare al fallimento. Il capitale proprio no: gli azionisti non hanno legalmente il diritto di ricevere i dividendi, e il capitale proprio non impone lo stesso vincolo. Quando gli oneri del debito diventano troppo alti, l'impresa può rinegoziarlo con la banca, allungando le scadenze o riducendone il carico, ma non decidere da sola di non pagarli.

## Imposte personali e modello di Miller

### Il vantaggio fiscale relativo del debito

Il vantaggio fiscale del debito per l'impresa può essere eroso dalla tassazione personale. Gli interessi percepiti dai creditori sono tassati con l'aliquota personale $T_p$, i dividendi e le plusvalenze del capitale proprio con l'aliquota personale effettiva $T_{pe}$, e le due aliquote sono spesso diverse. Se $T_p > T_{pe}$, parte del vantaggio fiscale ottenuto a livello di impresa, con l'aliquota $T_C$, si perde a livello personale. L'impresa non può ignorare questa tassazione nello scegliere come finanziarsi: il valore in gioco è di mercato e dipende da quanto gli investitori sono disposti a pagare per i suoi titoli. Se il regime fiscale rende per loro poco conveniente il debito rispetto al capitale proprio, l'impresa che vuole emetterlo può non trovare chi lo sottoscriva. Miller (1977) misura con un indice quanto vantaggio resta al debito.

> [!abstract] Definizione
> Il **vantaggio fiscale relativo del debito** (*relative tax advantage of debt*, RTAD) è il rapporto
>
> $$\mathrm{RTAD} = \frac{1 - T_p}{(1 - T_C)(1 - T_{pe})}$$
>
> dove $T_C$ è l'aliquota dell'imposta societaria, $T_p$ l'aliquota personale sugli interessi e $T_{pe}$ l'aliquota personale effettiva sul capitale proprio.

Il rapporto confronta che cosa resta a un investitore, dopo tutte le imposte, di un euro di reddito prima delle imposte, a seconda che gli arrivi come interesse o come reddito del capitale proprio. Come interesse l'euro è deducibile per l'impresa, che non paga imposta societaria su di esso, e l'investitore ne trattiene $1 - T_p$: è il numeratore. Come reddito del capitale proprio l'impresa paga l'imposta societaria e distribuisce $1 - T_C$, di cui l'investitore trattiene la frazione $1 - T_{pe}$: è il denominatore, $(1 - T_C)(1 - T_{pe})$.

Il valore dell'indice indica quale fonte conviene:

- $\mathrm{RTAD} > 1$: il debito è ancora conveniente;
- $\mathrm{RTAD} = 1$: c'è indifferenza fra debito e capitale proprio (equilibrio di Miller);
- $\mathrm{RTAD} < 1$: è preferibile il capitale proprio.

Il beneficio netto del debito è dunque spesso inferiore a quello che la sola aliquota $T_C$ lascia attendere.

### Due scenari a confronto

Due scenari con la stessa aliquota societaria e aliquote personali diverse mostrano come cambia l'esito. I valori sono illustrativi.

> [!example] Esempio
> Con $T_C = 30\%$ in entrambi gli scenari:
>
> | Scenario | $T_p$ | $T_{pe}$ | $1 - T_p$ | $(1 - T_C)(1 - T_{pe})$ | RTAD | Esito |
> |---|---:|---:|---:|---:|---:|---|
> | A | 40% | 20% | 0,60 | 0,56 | 1,07 | il debito resta conveniente |
> | B | 45% | 10% | 0,55 | 0,63 | 0,87 | il capitale proprio è preferibile |
>
> Nello scenario A il denominatore è $0{,}70 \cdot 0{,}80 = 0{,}56$ e $\mathrm{RTAD} = 0{,}60 / 0{,}56 = 1{,}07$. Nello scenario B è $0{,}70 \cdot 0{,}90 = 0{,}63$ e $\mathrm{RTAD} = 0{,}55 / 0{,}63 = 0{,}87$.

L'esito dipende dal rapporto fra la tassazione personale sugli interessi e quella su dividendi e plusvalenze. Per ogni euro di reddito prima delle imposte, nello scenario A il debito lascia all'investitore 0,60 euro contro 0,56 del capitale proprio; nello scenario B ne lascia 0,55 contro 0,63. In A l'aliquota $T_p$ supera $T_{pe}$, ma il reddito da debito resta più conveniente. In B le due aliquote sono più lontane (45% contro 10%), e la perdita a livello personale supera il vantaggio ottenuto a livello di impresa.

### Il valore dell'impresa con le imposte personali

L'effetto delle imposte personali sul valore dell'impresa indebitata è espresso dal modello di Miller.

> [!tip] Teorema
> Modello di Miller (1977). Con le aliquote $T_C$, $T_p$ e $T_{pe}$, il valore dell'impresa indebitata è
>
> $$V_L = V_U + \left[1 - \frac{(1 - T_C)(1 - T_{pe})}{1 - T_p}\right] D$$

Il termine fra parentesi quadre è il vantaggio fiscale del debito per unità di debito, al netto delle imposte personali: moltiplicato per $D$ dà il guadagno dal debito. Il termine è positivo quando $(1 - T_C)(1 - T_{pe}) < 1 - T_p$, cioè quando $\mathrm{RTAD} > 1$; è nullo quando $\mathrm{RTAD} = 1$ e negativo quando $\mathrm{RTAD} < 1$, nel qual caso il debito riduce il valore dell'impresa.

> [!example] Esempio
> Sono dati $T_C = 30\%$ (imposta societaria), $T_{pe} = 15\%$ (imposta personale sul capitale proprio), $T_p = 26\%$ (imposta personale sul debito), $D = 1.000.000$ euro e $V_U = 5.000.000$ euro. Il vantaggio fiscale del debito si calcola in tre passaggi:
>
> $$(1 - 0{,}30)(1 - 0{,}15) = 0{,}595 \qquad \frac{0{,}595}{1 - 0{,}26} = \frac{0{,}595}{0{,}74} \approx 0{,}804 \qquad 1 - 0{,}804 = 0{,}196$$
>
> Il vantaggio fiscale netto è il 19,6% del debito. Il confronto con il modello di M&M con le sole imposte societarie è il seguente.
>
> | Modello | Guadagno dal debito (euro) | Valore $V_L$ (euro) |
> |---|---:|---:|
> | Solo imposte societarie (M&M, 1963) | 30% $\times$ 1.000.000 = 300.000 | 5.300.000 |
> | Modello di Miller (1977) | 19,6% $\times$ 1.000.000 = 196.000 | 5.196.000 |
>
> L'imposta personale sul debito riduce il beneficio da 300.000 a 196.000 euro, cioè di 104.000 euro. I valori sono arrotondati: con il fattore esatto, 19,595%, il guadagno è 195.946 euro e $V_L$ è 5.195.946 euro.

L'aliquota sugli interessi dell'esempio, 26%, supera quella sul capitale proprio, 15%, e questo riduce il guadagno rispetto al solo scudo societario. Il guadagno resta positivo perché $T_p$ non è abbastanza alta da annullarlo.

### Il punto di equilibrio di Miller

Il vantaggio fiscale del debito si azzera quando il fattore fra parentesi quadre è nullo, cioè quando $\mathrm{RTAD} = 1$:

$$1 - T_p = (1 - T_C)(1 - T_{pe}) \qquad \Longrightarrow \qquad T_p = 1 - (1 - T_C)(1 - T_{pe})$$

Con $T_C = 30\%$ e $T_{pe} = 15\%$ si ha $1 - T_p = (1 - 0{,}30)(1 - 0{,}15) = 0{,}595$, quindi $T_p = 1 - 0{,}595 = 0{,}405$, cioè il 40,5%. Per verifica, con $T_p = 40{,}5\%$ il fattore è $[1 - 0{,}595 / 0{,}595] = [1 - 1] = 0$ e il guadagno dal debito è nullo: $V_L = V_U$. La struttura finanziaria diventa neutrale, come nel modello originario di M&M (1958) senza imposte.

Il significato economico è che il risparmio fiscale societario è interamente assorbito dalla maggiore tassazione personale sul debito, e l'incentivo fiscale a indebitarsi scompare. L'aliquota $T_p = 26\%$ dell'esempio precedente è inferiore a quella di equilibrio e lascia un vantaggio positivo. Per aliquote $T_p$ più alte di 40,5%, a parità delle altre, il numeratore dell'indice scende e $\mathrm{RTAD}$ si porta sotto 1.

## La teoria del trade-off

Il terzo limite del teorema, i costi del dissesto, porta alla teoria del trade-off: il beneficio fiscale del debito si confronta con i costi del dissesto che l'indebitamento comporta, e il livello di debito ottimale è quello in cui il valore dell'impresa è massimo.

### Dissesto, fallimento e costi del dissesto

> [!abstract] Definizione
> Un'impresa è in **dissesto finanziario** quando il valore dell'attivo, $A$, è inferiore al valore del debito, $D$: $A < D$. Il **fallimento** (*bankruptcy*) è lo status legale di incapacità di pagare i debiti, nel quadro della responsabilità limitata.

Nell'una come nell'altra definizione è rilevante la scadenza del debito. In concreto il dissesto si manifesta come tensione finanziaria: i flussi non bastano a pagare fornitori, dipendenti e debito. È una fase temporanea e potenzialmente risolvibile, che precede l'eventuale fallimento. Nell'ordinamento italiano il fallimento si chiama oggi liquidazione giudiziale.

I costi del dissesto sono di due tipi. I costi diretti sono legali e amministrativi: consulenze, spese di gestione e altri pagamenti. Non sono la componente principale dei costi del dissesto. I costi indiretti sono presenti anche quando il fallimento viene evitato, perché derivano dall'incertezza operativa creata dal dissesto. Pregiudicano la capacità di proseguire l'attività, per i rapporti con clienti e fornitori: se l'impresa fatica a pagare, i fornitori possono non consegnare più le materie prime, la voce può diffondersi nel mercato e altri fornitori e clienti possono allontanarsi; il rischio è che i flussi calino mentre gli oneri restano e che il dissesto si aggravi. I costi indiretti comprendono anche i costi di agenzia: il conflitto di interessi fra creditori e azionisti porta a decisioni inefficienti.

Secondo le stime presentate nel corso, i costi del dissesto sono circa il 3% del valore contabile dell'attivo e il 20% del valore di mercato del capitale proprio nell'anno che precede il fallimento. Fra gli esempi citati figurano United Airlines, con 350 milioni di dollari, ed Enron, con 1 miliardo di dollari.

Il conflitto fra creditori e azionisti prende tre forme: il *risk shifting*, l'incentivo a sottoinvestire e il *milking the property*. Sono dette anche politiche egoistiche, perché la decisione spetta agli azionisti e non ai creditori, e può essere presa a vantaggio dei primi e a spese dei secondi.

### Risk shifting

Il *risk shifting* (trasferimento del rischio dagli azionisti ai creditori) è l'incentivo ad assumere rischi elevati. Più le imprese si avvicinano al fallimento, più tendono a compiere scelte azzardate. Un'impresa indebitata che deve scegliere fra due progetti alternativi, uno poco rischioso e uno molto rischioso, mostra il meccanismo: gli azionisti preferiscono il progetto molto rischioso.

> [!example] Esempio
> Le due situazioni di mercato, recessione ed espansione, hanno probabilità 0,5 ciascuna. Gli importi sono in euro. Progetto poco rischioso:
>
> | Stato | Probabilità | Valore dell'impresa | Azioni | Obbligazioni |
> |---|---:|---:|---:|---:|
> | Recessione | 0,5 | 100 | 0 | 100 |
> | Espansione | 0,5 | 200 | 100 | 100 |
> | Valore atteso | | 150 | 50 | 100 |
>
> Progetto molto rischioso:
>
> | Stato | Probabilità | Valore dell'impresa | Azioni | Obbligazioni |
> |---|---:|---:|---:|---:|
> | Recessione | 0,5 | 50 | 0 | 50 |
> | Espansione | 0,5 | 240 | 140 | 100 |
> | Valore atteso | | 145 | 70 | 75 |
>
> I valori attesi sono $V = 0{,}5 \cdot 100 + 0{,}5 \cdot 200 = 150$ e $E = 0{,}5 \cdot 0 + 0{,}5 \cdot 100 = 50$ con il primo progetto, $V = 0{,}5 \cdot 50 + 0{,}5 \cdot 240 = 145$ e $E = 0{,}5 \cdot 0 + 0{,}5 \cdot 140 = 70$ con il secondo.

Il debito ha un valore di rimborso di 100, come risulta dagli stati in cui le obbligazioni sono pagate per intero. In recessione le azioni valgono zero con entrambi i progetti, perché le obbligazioni assorbono tutto il valore dell'impresa: la perdita di valore del progetto rischioso, da 100 a 50, ricade interamente sulle obbligazioni. In espansione i 40 di valore in più del progetto rischioso (240 contro 200) vanno interamente alle azioni, perché le obbligazioni restano a 100.

Il valore atteso del capitale proprio sale da 50 a 70 e quello del debito scende da 100 a 75. Il valore dell'impresa scende da 150 a 145. Gli azionisti guadagnano 20, i creditori perdono 25 e l'impresa perde 5: gli azionisti scelgono un progetto che riduce il valore dell'impresa, una decisione inefficiente.

### Incentivo a sottoinvestire

Gli azionisti di un'impresa con elevata probabilità di fallire spesso ritengono che un nuovo investimento li danneggi a favore dei creditori. Il meccanismo è che una parte del rendimento del nuovo investimento va ai creditori e non agli azionisti. Gli azionisti hanno quindi l'incentivo a rinunciare a investimenti, cioè a sottoinvestire.

> [!example] Esempio
> Un'impresa ha un debito di 4.000 e può realizzare un progetto che costa 1.000 oggi e aggiunge 1.700 ai flussi di cassa in entrambi gli stati di mercato. Recessione ed espansione hanno probabilità 0,5 ciascuna. Senza il progetto:
>
> | Stato | Probabilità | Flussi di cassa | Azioni | Obbligazioni |
> |---|---:|---:|---:|---:|
> | Recessione | 0,5 | 2.400 | 0 | 2.400 |
> | Espansione | 0,5 | 5.000 | 1.000 | 4.000 |
> | Valore atteso | | 3.700 | 500 | 3.200 |
>
> Con il progetto:
>
> | Stato | Probabilità | Flussi di cassa | Azioni | Obbligazioni |
> |---|---:|---:|---:|---:|
> | Recessione | 0,5 | 4.100 | 100 | 4.000 |
> | Espansione | 0,5 | 6.700 | 2.700 | 4.000 |
> | Valore atteso | | 5.400 | 1.400 | 4.000 |
>
> Con il progetto il debito è pagato per intero in entrambi gli stati. Dei 1.700 aggiunti, in valore atteso 800 vanno ai creditori e 900 agli azionisti. Poiché il progetto costa loro 1.000, gli azionisti hanno l'incentivo a non realizzarlo, sebbene renda più di quanto costa.

### Milking the property

Si chiama *milking the property* la distribuzione agli azionisti di dividendi extra, o di altri pagamenti, nei periodi di dissesto finanziario, che sottrae fondi ai creditori. In questo caso il capitale è prosciugato distribuendo dividendi. La via più semplice è liquidare attività, come il magazzino o macchinari in parte obsoleti, e distribuire il ricavato invece di pagare creditori e fornitori: si tolgono risorse al rilancio e il dissesto accelera verso il fallimento.

I creditori razionali sanno che, con un dissesto imminente, non possono aspettarsi nulla dagli azionisti. Se possibile, si proteggono aumentando il tasso di interesse sul debito. Il maggior tasso pesa così sull'impresa stessa, a cominciare dal debito a breve, le cui condizioni vengono rinegoziate, e innesca una spirale.

### Il controllo dei costi del debito: i covenant

I costi del debito si controllano con le clausole di protezione (*covenant*), a cui l'impresa si impegna verso i creditori. I covenant positivi individuano le operazioni che l'impresa si impegna a effettuare o le situazioni che si impegna a mantenere:

- mantenere il proprio capitale circolante netto operativo (CCNO, [[PFA 04 Scelta del Mix di Risorse Finanziarie|definito nel capitolo sulla scelta del mix di risorse finanziarie]]) a un livello minimo;
- fornire ai creditori un rendiconto finanziario periodico, che li informa su come è gestita la liquidità.

I covenant negativi limitano o vietano operazioni che la società può compiere:

- limitare l'ammontare massimo di dividendi distribuibili;
- non dare in garanzia le proprie attività ad altri creditori;
- impedire fusioni con un'altra impresa;
- non vendere né affittare le proprie attività senza l'approvazione dei creditori;
- impedire l'emissione di ulteriore debito a lunga scadenza.

Il limite ai dividendi distribuibili risponde al *milking the property*. Il limite a nuovo debito protegge chi ha già prestato da un aumento degli oneri e della probabilità di insolvenza, ed è un altro freno all'indebitamento. Nella scelta delle clausole va considerato il rapporto fra il costo dei contratti e la loro completezza.

### Il livello ottimale di debito

Con l'aumento del rapporto di indebitamento i benefici fiscali crescono, e con essi il valore dell'impresa. Crescono anche i costi del dissesto attesi, cioè i costi del dissesto moltiplicati per la probabilità di fallimento (Kraus e Litzenberger, 1973): con più debito gli impegni inderogabili sono maggiori, e il fallimento diventa più probabile. Il valore dell'impresa indebitata è allora

$$V_L = V_U + \mathrm{VA}(\text{benefici fiscali}) - \mathrm{VA}(\text{costi del dissesto})$$

dove $\mathrm{VA}$ indica il valore attuale. Con flussi perpetui e debito perpetuo, come nel capitolo precedente, il valore attuale dei benefici fiscali, cioè dello scudo fiscale, è $T_C D$. Esiste quindi una struttura finanziaria ottimale: è il livello di debito $D^*$, o il corrispondente rapporto di indebitamento $(D/E)^*$, che rende massimo $V_L$.

Il livello $D^*$ è però difficile da stimare. Per $D < D^*$, aumentando il debito il beneficio fiscale cresce più del valore attuale dei costi del dissesto, e $V_L$ aumenta. Per $D > D^*$ cresce di più il valore attuale dei costi del dissesto, e $V_L$ decresce. Il massimo è in $D^*$, dove i due effetti si compensano. La figura riporta il valore dell'impresa in funzione del debito e, in modo qualitativo, gli andamenti del costo medio ponderato del capitale, $R_{WACC}$, e del costo del debito al netto delle imposte, $R_D(1 - T_C)$.

![](assets/pfa-02/fig01.png)

**Figura 1** — Valore dell'impresa $V$ in funzione del debito $D$. La retta $V_L = V_U + T_C D$ parte dal livello $V_U$ (linea orizzontale) e la sua distanza da $V_U$ è il valore attuale dello scudo fiscale. La curva sotto la retta è il valore dell'impresa al netto dei costi del dissesto: la distanza fra retta e curva è il loro valore attuale, che cresce con $D$, e il valore dell'impresa è massimo in $D^*$ (tratteggio). In basso, $R_{WACC}$ decresce fino a $D^*$ e poi cresce; $R_D(1 - T_C)$ è costante e poi cresce. Solo la retta deriva da una formula: la curva del valore e quelle di $R_{WACC}$ e di $R_D(1 - T_C)$ sono schemi qualitativi, senza scala numerica.

Oltre l'ottimo le due curve di costo salgono perché il debito rende l'impresa più rischiosa sia per gli azionisti sia per i creditori, che chiedono una remunerazione maggiore, e il beneficio fiscale non basta più a compensarla.

L'ottimo può non essere fissato una volta per tutte. L'impresa cambia, cresce e ha sempre bisogno di nuove risorse, e il livello di debito che le conviene può muoversi nel tempo. Può anche essere un target da raggiungere per gradi, passando per strutture finanziarie intermedie in cui i manager ricorrono al debito o al capitale proprio secondo la convenienza del momento.

### La torta del valore dell'impresa

Il valore totale dell'impresa, che si può rappresentare come una torta divisa fra i soggetti che ne hanno diritto, è la somma di quattro elementi:

$$V = E + D + G + L$$

| Termine | Valore di | Destinatari |
|---|---|---|
| $E$ | azioni | azionisti |
| $D$ | debito | creditori |
| $G$ | imposizione fiscale | governo, sotto forma di imposte |
| $L$ | quanto ricevono alcuni soggetti quando l'impresa è in fallimento | avvocati e altri soggetti coinvolti nel processo fallimentare |

Il simbolo $L$ indica qui il valore dei soggetti del fallimento e non va confuso con il pedice di $V_L$, che indica l'impresa indebitata (*levered*). Per un dato $V$, ciò che va a $G$ e a $L$ non va agli azionisti né ai creditori. Si distingue inoltre il valore dei diritti negoziabili da quello dei diritti non negoziabili.

## L'ordine di scelta e i segnali

La teoria dell'ordine di scelta stabilisce una gerarchia fra le fonti di finanziamento; la teoria dei segnali legge nel livello di debito un'indicazione del valore dell'impresa.

### La teoria dell'ordine di scelta

La teoria dell'ordine di scelta (*pecking order theory*, Myers, 1984) muove dall'osservazione di come si finanziavano le imprese statunitensi: quelle di settori affini non mostravano livelli di debito simili, e la maggior parte degli investimenti, circa il 60%, era coperta con risorse generate internamente. La teoria si basa su due regole:

1. usare il finanziamento interno: non occorre preoccuparsi dello scetticismo dei finanziatori esterni quando non è necessario rivolgersi a loro;
2. emettere prima i titoli più sicuri: in caso di necessità è meglio emettere debito prima del capitale proprio.

Lo scetticismo dei finanziatori esterni deriva dall'asimmetria informativa: gli investitori esterni dispongono di meno informazioni dell'impresa sul suo valore.

Il caso tipico di questo scetticismo è l'emissione di azioni. Ai manager conviene emetterle quando il titolo è scambiato sopra il suo valore equo, perché raccolgono più risorse. Un investitore razionale anticipa questo comportamento e legge l'annuncio come segnale di sopravvalutazione: è la selezione avversa studiata da Myers e Majluf (1984). Il prezzo può scendere, chi già possiede il titolo può venderlo e le nuove azioni possono non trovare sottoscrittori. Neppure per le società quotate i bilanci periodici e le comunicazioni agli investitori eliminano il divario informativo. Per questo il capitale proprio è l'ultima fonte: il valore delle azioni è molto sensibile a ciò che i manager sanno e gli investitori no, quello del debito sicuro lo è poco.

Dalle due regole discendono tre implicazioni. Non esiste un ammontare target di leva finanziaria: la leva dipende dall'ordine con cui l'impresa copre i propri fabbisogni, non da un obiettivo. Le imprese redditizie usano meno debito, perché dispongono di più finanziamento interno, che la prima regola fa usare per primo. Le imprese preferiscono una capacità finanziaria in eccesso (*financial slack*). Si tratta della liquidità di cui l'impresa dispone, cui si può aggiungere il debito privo di rischio, che però nella pratica quasi non esiste. È preziosa perché non risente dell'asimmetria informativa: con la liquidità un progetto a valore attuale netto (VAN) positivo viene sempre accettato. Se invece occorre emettere azioni a un prezzo troppo basso e il valore ceduto ai nuovi soci supera il VAN, i manager, a tutela dei vecchi azionisti, possono abbandonare il progetto, e l'impresa sottoinveste.

> [!example] Esempio
> Un'impresa deve finanziare un nuovo investimento. Attinge alle fonti in quest'ordine:
>
> 1. autofinanziamento: utili trattenuti e liquidità già disponibile in azienda;
> 2. debito sicuro: prestiti bancari e obbligazioni senior a basso rischio;
> 3. debito rischioso e ibridi: mezzanine e obbligazioni convertibili;
> 4. capitale proprio: l'aumento di capitale, ultima risorsa.
>
> L'impresa ricorre al capitale proprio solo quando le fonti precedenti sono esaurite. Anche all'interno del debito l'ordine segue il rischio: prima il debito sicuro, poi quello rischioso e gli ibridi, in applicazione della seconda regola.

Nella teoria del trade-off il debito serve a bilanciare scudo fiscale e rischio di fallimento, e le azioni sono lo strumento ordinario di bilanciamento; nell'ordine di scelta, che non ha un target, il debito assorbe il deficit fra risorse interne e nuovi investimenti. Le due teorie fanno anche previsioni opposte sulle imprese redditizie: per il trade-off, avendo più capienza, dovrebbero indebitarsi di più, e la realtà mostra il contrario. Possono comunque coesistere: l'ordine di scelta descrive come le imprese scelgono le fonti, mentre i costi del dissesto restano un limite al debito che l'impresa può assumere una volta esaurite le risorse interne.

### La teoria dei segnali

La teoria dei segnali (Ross, 1977) individua una struttura finanziaria ottimale quando il sussidio fiscale marginale del debito è uguale al costo marginale dell'indebitamento. La logica parte da un'impresa razionale, che aumenta il debito quando prevede che i suoi profitti cresceranno. Gli investitori si aspettano un aumento del valore dell'impresa a seguito dell'aumento di debito, e per questo la loro visione del debito è un segnale del valore dell'impresa: non conoscono direttamente il valore, e lo deducono dal livello di debito.

I manager hanno però un incentivo a ingannare. Sono portati a inviare segnali al mercato aumentando l'indebitamento, con l'obiettivo di convincere gli investitori che il valore dell'impresa è maggiore del valore reale, e quindi di influenzarne le decisioni.

Se il segnale funziona, la strategia va a buon fine e il prezzo delle azioni aumenta; gli investitori assumono una quota aggiuntiva del debito dell'impresa. Per questo l'annuncio dell'emissione di nuovo debito è un segno positivo in merito all'impresa. Il limite è che la strategia ha comunque dei costi: se il mercato percepisce che il debito supera il livello ottimale, cioè che il sussidio fiscale marginale è inferiore al costo marginale, il prezzo delle azioni diminuisce bruscamente.

> [!example] Esempio
> Due imprese annunciano lo stesso aumento di debito. I valori sono illustrativi: mostrano la direzione dell'effetto, non la sua entità reale.
>
> | | Impresa A | Impresa B |
> |---|---|---|
> | Prospettive di crescita degli utili | reali | assenti |
> | Annuncio | aumento del debito per finanziarle | aumento del debito, comunque |
> | Segnale | credibile: il mercato crede al segnale | non credibile: il mercato percepisce una leva eccessiva |
> | Prezzo delle azioni | $+8\%$ | $-12\%$ |
>
> L'impresa A è il caso in cui il segnale funziona. L'impresa B è il caso del limite: il mercato percepisce un debito oltre il livello ottimale, e il prezzo delle azioni cala.
