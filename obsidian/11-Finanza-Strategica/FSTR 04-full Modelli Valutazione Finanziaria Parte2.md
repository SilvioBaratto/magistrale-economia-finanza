---
title: "I metodi DCF: modelli analitici e valore attuale modificato"
tags:
  - corso/finanza-strategica
  - tipo/lezione
corso: "[[Finanza Strategica]]"
source: "FSTR_Slide_04-full_Modelli-Valutazione-Finanziaria-Parte2.pdf"
text_layer: true
verified: true
generated: 2026-08-30
---

## Inquadramento

Nei metodi DCF analitici il valore degli assets o dell'equity è la somma di un valore esplicito, derivato dai flussi di un piano, e di un *terminal value* attualizzato. Il capitolo tratta la durata della vita dell'impresa, il terminal value in steady state e in crescita, il suo peso sul valore, i modelli a più stadi e il valore attuale modificato (VAM), sintetico e analitico.

Flussi di riferimento (FCFF, FCFE, NOPAT) e formule sintetiche sono definiti in [[FSTR 03 Modelli Valutazione Finanziaria Parte1|i modelli DCF sintetici e i flussi finanziari]]. Il tasso $r_0$ è il costo del capitale unlevered ([[FSTR 02-full Costo del Capitale|il costo del capitale e il beta unlevered]]). Il VAM nasce come criterio per valutare i progetti ([[FSTR 01-full Progetti di Investimento|il valore attuale modificato nelle decisioni di investimento]]).

## Modelli sintetici e modelli analitici

> [!abstract] Definizione
> I metodi DCF (*Discounted Cash Flow*) hanno due famiglie di modelli.
>
> | Modello | Valore degli assets o dell'equity |
> |---------|------------------------------------------------------|
> | **Sintetico** | Formule compatte, per esempio a flussi costanti o a tasso di crescita costante. |
> | **Analitico** | Valore di un piano esplicito di 3-5 anni più il *terminal value* attualizzato, a sua volta ottenuto con un metodo sintetico. |

Di norma si usa il metodo analitico, il cui vantaggio sui sintetici emerge nei periodi di discontinuità, per esempio grossi investimenti pluriennali o abbattimento del debito. I flussi non sono allora né costanti né crescenti a tasso costante, e solo un piano esplicito li rappresenta.

## Terminal value con vita utile illimitata

> [!abstract] Definizione
> L'ipotesi sulla durata della vita utile determina l'impostazione del *terminal value* (TV). La prassi valutativa assume una **durata illimitata**: l'impresa è assimilata a una **rendita perpetua**.
>
> Con $N$ anni di previsione puntuale, il TV è riferito alla fine dell'anno $N$ ed è il valore di una rendita **posticipata** (flussi a fine anno). Può essere:
>
> - **economico**, se si ipotizza che l'impresa mantenga anche dopo l'anno $N$ una redditività superiore al costo-opportunità del capitale;
> - **di equilibrio**, se si ipotizza una redditività pari a quella minima attesa, il che esclude la creazione di valore dopo l'anno $N$.

Il rapporto tra crescita, rendimento del capitale investito e creazione di valore è in [[FSTR 05 Annotazioni sul Terminal Value|la formula del terminal value e le sue condizioni di validità]].

## Terminal value con vita utile limitata

L'ipotesi di vita illimitata è discutibile e va giudicata sui contesti aziendali reali. Si assume una durata limitata per le imprese la cui operatività ha limiti oggettivi.

> [!abstract] Definizione
> | Natura del limite | Condizione | Esempi |
> |-------------|-----------------------------|------------------------------|
> | **Normativa** | L'impresa opera in regime di autorizzazione o di concessione. | Reti autostradali, pubblici servizi. |
> | **Ambientale** | L'attività si basa sullo sfruttamento di risorse naturali. | Cave, miniere, giacimenti. |
> | **Giuridica** | L'impresa ha una vita limitata per statuto. | *Joint venture*, associazioni in partecipazione, reti d'imprese, consorzi. |

Talora anche ragioni economiche, cioè la scarsa rinnovabilità delle risorse distintive e delle capacità competitive, portano a ipotizzare una durata limitata.

### Casi di durata limitata tratti dalla stampa

La cronaca recente mostra casi in cui la vita dell'impresa non può essere assunta come illimitata. La terza colonna indica il tipo di limite.

| Caso | Fatti riportati | Limite riconducibile a |
|--------------|------------------------------------------|------------------|
| Parcheggio Europa | L'amministrazione non rinnova le concessioni a terzi sui parcheggi e li affida in gestione diretta alla partecipata APS; dieci posti a rischio. | Normativa (concessione non rinnovata) |
| Freudenberg, Rho (12 novembre 2025) | Sistemi di filtraggio industriali: avviato il licenziamento collettivo di 42 lavoratori, motivato con i dazi statunitensi, senza crisi aziendale; produzione spostata negli Stati Uniti. | Economica (dazi) |
| Gac-Fca (aggiornamento dell'8 luglio 2025) | Un tribunale della provincia cinese dello Hunan dichiara bancarotta e liquidazione della Gac-Fiat Chrysler Automobiles, *joint venture* nata nel 2009 tra Fiat e Guangzhou Automobile Group per rilanciare Fiat in Cina. | Giuridica (*joint venture*) |
| Ssense (29 agosto 2025) | Rivenditore di moda: istanza di fallimento sotto il peso delle tariffe statunitensi. | Economica (tariffe) |

In questi casi l'ipotesi di vita illimitata va verificata caso per caso e il terminal value riconsiderato di conseguenza. Altri esempi di durata limitata sono una società nata per un evento, come Expo 2015, e l'impresa incaricata di demolire il relitto della Costa Concordia: finito il lavoro non ha senso una rendita perpetua, e il terminal value è il valore di liquidazione del patrimonio. Lo stesso vale per Mercatone Uno: l'impresa è entrata in amministrazione straordinaria e il marchio è cessato, per cui non si può ipotizzare una rendita illimitata.

### Valore terminale contabile e di liquidazione

Se si ipotizza una durata limitata, è più corretto inserire nella valutazione il valore di liquidazione dell'azienda. Il valore terminale assume allora uno di due significati.

> [!abstract] Definizione
> - **Valore terminale contabile**: dipende dal valore contabile di attività e passività del patrimonio aziendale al termine della previsione analitica.
> - **Valore terminale di liquidazione**: è funzione dei valori di cessione delle attività e di estinzione delle passività del patrimonio aziendale.

## Impostazione generale dei modelli DCF analitici

> [!abstract] Definizione
> Nell'ottica assets il valore (operativo) dell'impresa somma i flussi di cassa operativi della previsione esplicita, attualizzati al WACC, e il valore attuale del TV:
>
> $$V = \sum_{t=1}^{N} \frac{FCFF_t}{(1+WACC)^t} + \frac{TV}{(1+WACC)^N}$$
>
> Nell'ottica equity il valore del capitale proprio somma i flussi per gli azionisti, attualizzati al costo dell'equity $r_E$, e il valore attuale del TV:
>
> $$E = \sum_{t=1}^{N} \frac{FCFE_t}{(1+r_E)^t} + \frac{TV}{(1+r_E)^N}$$

Il secondo addendo è il valore attuale del TV, cioè il TV di fine anno $N$ diviso per il fattore di sconto. Il risultato economico di base per il primo periodo del TV può richiedere una normalizzazione.

## Terminal value con flussi in steady state

> [!abstract] Definizione
> Se si ipotizza che dopo la previsione esplicita i flussi si stabilizzino in **steady state**, cioè senza crescita, il TV è il valore di una rendita perpetua del NOPAT (ottica assets) o del reddito netto (ottica equity).
>
> **Ottica assets**
>
> $$V = \sum_{t=1}^{N} \frac{FCFF_t}{(1+WACC)^t} + \underbrace{\frac{NOPAT}{WACC}}_{TV} \cdot \frac{1}{(1+WACC)^N}$$
>
> **Ottica equity**
>
> $$E = \sum_{t=1}^{N} \frac{FCFE_t}{(1+r_E)^t} + \underbrace{\frac{ReddNetto}{r_E}}_{TV} \cdot \frac{1}{(1+r_E)^N}$$

In steady state il FCFF coincide con il NOPAT e il FCFE con il reddito netto. Il passaggio si ricava in [[FSTR 03 Modelli Valutazione Finanziaria Parte1|i flussi in steady state e in steady growth]].

### Esempio: schema temporale del terminal value

> [!example] Esempio
> La data di riferimento è il bilancio «actual» al 31/12/2025, $t_0$. Il business plan prevede il flusso di cassa operativo di tre anni: $FCFO_{2026}$ in $t_1$, $FCFO_{2027}$ in $t_2$ e $FCFO_{2028}$ in $t_3$, quindi $N = 3$. I FCFO del piano sono i FCFF della formula.
>
> Al termine dell'orizzonte si calcola il $NOPAT_{2028}$, il NOPAT dell'ultimo anno esplicito, che da $t_3$ all'infinito è la base del terminal value. Con crescita annua costante oltre l'orizzonte, il flusso base si moltiplica per $(1+g)$.
>
> Con $N = 3$ la formula dell'ottica assets diventa:
>
> $$V = \frac{FCFO_{2026}}{1+WACC} + \frac{FCFO_{2027}}{(1+WACC)^2} + \frac{FCFO_{2028}}{(1+WACC)^3} + \frac{NOPAT_{2028}}{WACC} \cdot \frac{1}{(1+WACC)^3}$$

![](assets/fstr-04/fig01.png)

**Figura 1** — Schema temporale del terminal value.

## Terminal value con flussi in crescita

> [!abstract] Definizione
> Se si ipotizza che dopo la previsione esplicita i flussi crescano a un tasso costante $g$, il TV è il valore di una rendita perpetua crescente, che tiene conto anche della crescita del capitale investito (o del capitale proprio).
>
> **Ottica assets**
>
> $$V = \sum_{t=1}^{N} \frac{FCFF_t}{(1+WACC)^t} + \frac{NOPAT(1+g) - CINO \cdot g}{WACC - g} \cdot \frac{1}{(1+WACC)^N}$$
>
> **Ottica equity**
>
> $$E = \sum_{t=1}^{N} \frac{FCFE_t}{(1+r_E)^t} + \frac{ReddNetto(1+g) - CP \cdot g}{r_E - g} \cdot \frac{1}{(1+r_E)^N}$$
>
> $NOPAT$, $ReddNetto$, $CINO$ (capitale investito netto operativo) e $CP$ (capitale proprio) si riferiscono all'ultimo anno di previsione esplicita.

Il numeratore è il flusso del primo anno del TV. Parte dal NOPAT (o dal reddito netto) dell'ultimo anno esplicito, lo fa crescere di $g$ e sottrae il capitale aggiuntivo necessario a sostenere la crescita, $CINO \cdot g$ (o $CP \cdot g$). La crescita dei flussi economici va infatti finanziata da un corrispondente aumento del capitale investito. Per $g = 0$ le formule coincidono con quelle dello steady state. La rendita converge solo se $g < WACC$ nell'ottica assets e $g < r_E$ nell'ottica equity. Sulla scomposizione in NOPAT e investimento netto si vedano [[FSTR 03 Modelli Valutazione Finanziaria Parte1|i flussi in steady growth]].

## Peso del terminal value e altri sanity check

Per valutare correttezza e convenienza di un metodo analitico si quantifica il peso del terminal value, rapporto tra valore attuale del TV e valore complessivo degli assets o dell'equity:

$$\frac{TV_{Assets}}{V_{Assets}} \qquad \frac{TV_{equity}}{Equity}$$

Valori elevati, superiori all'85-90%, possono indicare tre situazioni:

- errori nella stima dei flussi della previsione esplicita;
- una previsione esplicita troppo breve, che per esempio non coglie l'intero rientro dall'investimento;
- l'inutilità di una stima analitica: il periodo esplicito non coglie discontinuità o fenomeni rilevanti, come investimenti importanti, e conviene un metodo sintetico.

Altri sanity check sono la coerenza tra evoluzione del fatturato e del capitale fisso, l'evoluzione del rapporto MOL / ricavi di gestione e il confronto del valore con quello contabile, per esempio dell'enterprise value con il capitale investito netto. Un plusvalore molto ampio richiede di accertare se rifletta effettivamente la crescita dell'impresa. Due esempi, con TV al 75% e all'88% del valore, sono in [[FSTR 05 Annotazioni sul Terminal Value|il calcolo del peso del terminal value]].

## Modelli multi-step per il terminal value

Una crescita del business superiore a quella generale dell'economia è difficile da mantenere a lungo: prima o poi ogni business giunge a maturità. Anche una crescita dell'impresa superiore a quella del suo business è difficile da sostenere e presupporrebbe insieme quattro condizioni:

- un forte vantaggio competitivo;
- risorse ingenti investite per alimentare lo sviluppo;
- una concorrenza incapace di reagire;
- barriere all'entrata che scoraggiano i nuovi competitor attratti dagli alti tassi di crescita.

Una crescita perpetua superiore al tasso di sviluppo di lungo periodo dell'economia è poco realistica. Da qui i modelli *multi-step*, che trattano diversamente la crescita nelle fasi di sviluppo dell'impresa, secondo gli assunti valutativi.

### Modello a due stadi

> [!abstract] Definizione
> Il modello a due stadi (o fasi) distingue:
>
> - una fase iniziale di crescita superiore alla normalità ($g^h$), cioè alla media del settore di riferimento;
> - una fase successiva di crescita normale ($g^{lt}$), sostenibile nel lungo periodo.
>
> Si applica a imprese con vantaggi peculiari (brevetti, barriere all'entrata e simili) destinati a svanire dopo un periodo limitato.

### Modello a tre stadi

Il modello a tre stadi aggiunge, fra la crescita elevata e quella normale, un periodo intermedio di transizione.

> [!abstract] Definizione
> | Periodo | Crescita | Caratteristiche |
> |----------|----------|--------------------------------------|
> | Iniziale ($t$) | Sostenuta | Ricavi in rapida espansione, alti margini di profitto, contenuta distribuzione dei dividendi, elevata attrattività degli investimenti. |
> | Di transizione ($t_1$) | In diminuzione | Minori opportunità di investimento, margini di profitto in riduzione, *pay out* più elevato. |
> | Stabilizzato ($t_2$) | Stabilizzata | Vengono meno le opportunità di investire a rendimenti eccedenti; *pay out* e ROE divengono stabili. |

## Il modello del valore attuale modificato (VAM)

Il Valore Attuale Modificato (VAM) scompone il valore dell'impresa in valore unlevered e valore attuale dello scudo fiscale.

### Derivazione del VAM sintetico in steady state

In steady state il flusso per tutti i finanziatori somma gli oneri finanziari (ai creditori) e il reddito netto (agli azionisti). Poiché il reddito netto è pari al NOPAT meno gli oneri finanziari più lo scudo fiscale, la somma si riduce a NOPAT più scudo fiscale.

> [!note] Dimostrazione
> Il flusso per tutti è
>
> $$Flusso\ per\ tutti = \underbrace{EBIT(1-t_c)}_{NOPAT} + \underbrace{Oneri\ finanziari \cdot t_c}_{SCUDO\ FISCALE}$$
>
> dove lo scudo fiscale è il beneficio fiscale della deducibilità degli oneri finanziari.
>
> Il NOPAT si attualizza al costo del capitale unlevered $r_0$, lo scudo fiscale al costo del debito $r_D$:
>
> $$Valore\ per\ tutti = \frac{EBIT(1-t_c)}{r_0} + \frac{Oneri\ finanziari \cdot t_c}{r_D}$$
>
> Gli oneri finanziari sono pari a $D \cdot r_D$, debito per il suo costo:
>
> $$= \frac{EBIT(1-t_c)}{r_0} + \frac{D \cdot r_D \cdot t_c}{r_D}$$
>
> Semplificando $r_D$ nel secondo termine:
>
> $$= \frac{EBIT(1-t_c)}{r_0} + D\,t_c$$
>
> Il valore si scompone quindi in
>
> $$V = V_U + V_{TS}$$
>
> dove $V_U$ è il valore unlevered e $V_{TS}$ il valore attuale dello scudo fiscale (*tax shield*), pari a $D\,t_c$ per un debito $D$ costante e perpetuo.

### Vantaggi del VAM rispetto agli altri metodi

Il VAM ha tre vantaggi. Non richiede il valore di mercato dell'equity, quindi si adatta alle imprese non quotate. Il tasso $r_0$ non dipende dall'indebitamento e non va rideterminato se la politica di indebitamento cambia. Infine è trasparente: valore operativo unlevered e valore dello scudo sono addendi distinti, che evidenziano i driver del valore.

### VAM sintetico in steady growth

> [!abstract] Definizione
> Nell'ipotesi di **steady growth** tutte le variabili aziendali (margini, flussi e grandezze patrimoniali) crescono allo stesso tasso $g$, costante e perpetuo. Il valore è
>
> $$V = \frac{EBIT_N(1-t_c)(1+g) - g \cdot CIN_N}{r_0 - g} + \frac{D_N r_D t_c}{r_D - g}$$
>
> dove $N$ è l'ultimo anno prima della crescita costante, $EBIT_N$ l'EBIT di quell'anno, $CIN_N$ il capitale investito netto e $D_N$ il debito a fine anno $N$.

Poiché $CIN_N$ e $D_N$ sono riferiti alla fine dell'anno $N$, il primo flusso successivo comprende l'investimento netto $g \cdot CIN_N$ e gli oneri finanziari $D_N r_D$, su cui si calcola lo scudo. Per $g = 0$ si ritrova $V = V_U + D\,t_c$ dello steady state. La rendita converge se $g < r_0$ e $g < r_D$.

Se lo stesso $g$ si usa per i flussi operativi e per il debito, può avere senso scontare anche i benefici fiscali a $r_0$ anziché a $r_D$. È la **versione di Ruback** (*capital cash flow*):

$$V = \frac{EBIT_N(1-t_c)(1+g) - g \cdot CIN_N}{r_0 - g} + \frac{D_N r_D t_c}{r_0 - g}$$

I due addendi hanno lo stesso denominatore: il flusso operativo più lo scudo fiscale è attualizzato in blocco a $r_0$.

### VAM analitico: le componenti del valore

> [!abstract] Definizione
> Ipotizzando una crescita $g$ per il *terminal value*, il VAM dà il valore dell'impresa come somma di quattro componenti:
>
> $$V = V_{U,Pr.esplicita} + V_{TS,Pr.esplicita} + TV_U + TV_{TS}$$

La prima è il valore unlevered della previsione esplicita, cioè la somma degli FCFO dei primi $N$ anni attualizzati a $r_0$:

$$V_{U,Pr.esplicita} = \sum_{i=1}^{N} \frac{FCFO_i}{(1+r_0)^i}$$

La seconda è lo scudo fiscale degli oneri finanziari dei primi $N$ anni, attualizzato a $r_D$:

$$V_{TS,Pr.esplicita} = \sum_{i=1}^{N} \frac{Oneri\ finanziari_i \cdot t_c}{(1+r_D)^i}$$

La terza è il terminal value unlevered, rendita perpetua crescente del NOPAT dell'anno $N$, al netto dell'investimento che fa crescere il capitale investito netto, attualizzata a $r_0$:

$$TV_U = \frac{EBIT_N(1-t_c)(1+g) - g \cdot CIN_N}{r_0 - g} \cdot \frac{1}{(1+r_0)^N}$$

La quarta è il terminal value dello scudo fiscale, rendita perpetua crescente del beneficio fiscale sul debito a fine anno $N$, attualizzata a $r_D$:

$$TV_{TS} = \frac{D_N r_D t_c (1+g)}{r_D - g} \cdot \frac{1}{(1+r_D)^N}$$

La componente 3 è il primo addendo del VAM sintetico in steady growth, portato al tempo 0 con il fattore di sconto dell'anno $N$. La componente 4 porta al numeratore il fattore $(1+g)$, che il secondo addendo sintetico non ha, perché le due formule collocano diversamente il primo flusso di oneri dopo il piano: la versione analitica lo calcola su un debito già cresciuto, $D_N(1+g)$, quella sintetica su $D_N$. Per $g \neq 0$ i due risultati differiscono: nel VAM analitico si applica la formula a quattro componenti, con $(1+g)$. Con $g = 0$ il TV dello scudo si riduce a $D_N t_c / (1+r_D)^N$.

Il debito $D_N$ è la PFN alla fine del piano. Se non è dato, si parte dalla PFN dell'ultimo bilancio e si sommano le variazioni di PFN previste negli anni del piano.
