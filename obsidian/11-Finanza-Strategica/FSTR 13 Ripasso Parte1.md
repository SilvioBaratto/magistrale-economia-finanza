---
title: "Riepilogo I: flussi di cassa, costo del capitale e multipli"
tags:
  - corso/finanza-strategica
  - tipo/lezione
corso: "[[Finanza Strategica]]"
source: "FSTR_Slide_13_Ripasso-Parte1.pdf"
text_layer: true
verified: true
generated: 2026-08-30
---

## Inquadramento

Il capitolo riepiloga la prima parte del corso: flussi di cassa e loro beneficiari, criteri di valutazione degli investimenti, costo del capitale e Beta, capitale investito netto e capitale circolante netto, valutazione assoluta e multipli di mercato. Le definizioni sono richiamate in sintesi, con rinvio ai capitoli che sviluppano gli argomenti.

## I flussi di cassa e i loro beneficiari

### Beneficiari e tassi di sconto

Il **FCFO** è il flusso di cassa della gestione operativa; nella forma usata per la valutazione, al netto degli investimenti in capitale fisso, è indicato anche come FCFF. Precede gli oneri finanziari, quindi non dipende da come l'attività è finanziata, e spetta a tutti i finanziatori, creditori e azionisti. Il **FCFE** è il flusso che resta dopo la gestione straordinaria, gli oneri finanziari al netto dello scudo fiscale e la variazione dei debiti finanziari, e spetta ai soli azionisti.

| Flusso | A chi spetta | Tasso di attualizzazione | Valore che ne risulta |
|---|---|---|---|
| FCFO (FCFF) | creditori e azionisti | WACC | enterprise value, $V$ |
| FCFE | azionisti | costo dell'equity, $r_E$ | equity value, $E$ |

La costruzione dei due flussi a partire dal margine operativo lordo è in [[FSTR 01-full Progetti di Investimento|i flussi FCFO e FCFE nei progetti di investimento]]. Le formule dei metodi DCF, sviluppate in [[FSTR 03 Modelli Valutazione Finanziaria Parte1|i modelli di valutazione finanziaria]], sono

$$V = \sum_{t=1}^{\infty} \frac{FCFF_t}{(1+WACC)^t} \qquad E = \sum_{t=1}^{\infty} \frac{FCFE_t}{(1+r_E)^t} \qquad E = V - PFN$$

### Il flusso adatto all'enterprise value

Per calcolare l'enterprise value, il valore del capitale investito nell'attività operativa, è appropriato il FCFO. È il flusso calcolato prima della remunerazione dei finanziatori, che il WACC sconta tenendo conto del costo sia del debito sia del capitale proprio. Il FCFE è invece già al netto degli oneri verso i creditori: scontato al costo dell'equity dà direttamente il valore del capitale proprio, non l'enterprise value. Le due grandezze sono legate da $EV = MK\,CAP + PFN$, cioè $MK\,CAP = EV - PFN$.

### La remunerazione dei creditori

I creditori sono remunerati con gli interessi, cioè gli oneri finanziari, e con il rimborso del capitale prestato. Questi flussi si attualizzano al costo del debito $r_D$, il tasso di interesse effettivo del prestito, al lordo delle imposte perché il creditore incassa interessi lordi. Lo scudo fiscale entra invece nel WACC con il fattore $(1-t_c)$. Per un debito $D$ costante e perpetuo gli interessi annui sono $D \cdot r_D$ e il loro valore attuale al tasso $r_D$ è $D \cdot r_D / r_D = D$, pari al valore del debito. Con più finanziamenti $r_D$ è la media dei tassi ponderata per il valore di ciascun debito ([[FSTR 02-full Costo del Capitale|il costo del debito]]).

## I criteri di valutazione degli investimenti: il tempo di recupero

I cinque criteri di valutazione di un progetto con investimento iniziale $I_0$ sono riassunti nella tabella; pregi, limiti e campi di applicazione sono in [[FSTR 01-full Progetti di Investimento|i criteri di valutazione dei progetti di investimento]].

| Criterio | Formula | Regola di decisione |
|---|---|---|
| Valore attuale netto (VAN) | $-I_0 + \sum_{t=1}^{N} \dfrac{FCFO_t}{(1+WACC)^t}$ | $VAN > 0$ |
| Tasso interno di rendimento (TIR) | tasso $r$ tale che $VAN(r) = 0$ | $TIR > WACC$ |
| Indice di redditività (IR) | $\dfrac{VA}{I_0}$ | $IR > 1$ |
| Tempo di recupero (TR) | minimo $t$ tale che $\sum_{i=1}^{t} FCFO_i \geq I_0$ | $t \leq$ cut-off |
| Tempo di recupero attualizzato (TRA) | minimo $t$ tale che $\sum_{i=1}^{t} \dfrac{FCFO_i}{(1+WACC)^i} \geq I_0$ | $t \leq$ cut-off |

Il tempo di recupero è legato a un cut-off arbitrario: per decidere se il progetto sia accettabile occorre confrontarlo con un tempo limite fissato dall'impresa, che non discende da alcuna grandezza economica. La stessa arbitrarietà vale per il TRA. Le soglie degli altri criteri hanno invece un significato economico: VAN positivo, TIR superiore al WACC e IR superiore a 1 esprimono tutti un rendimento maggiore del costo-opportunità del capitale. Il TR ignora inoltre, in entrambe le forme, i flussi successivi al recupero; nella forma non attualizzata ignora anche il valore del tempo e il rischio.

> [!example] Esempio
> Un progetto richiede un esborso iniziale di 152.000 e genera 65.000 in ciascuno dei quattro anni successivi, con un WACC del 9%. È lo stesso caso dell'[[FSTR 01-full Progetti di Investimento|esempio sul tempo di recupero attualizzato]], che dà un TRA di 3 anni. Senza attualizzare, il flusso cumulato, 130.000 dopo due anni, supera 152.000 solo al terzo (195.000): anche il TR è di 3 anni.
>
> Il valore attuale dei quattro flussi è 210.582, quindi il VAN è $210.582 - 152.000 = 58.582$, positivo. Con un cut-off di due anni il progetto sarebbe respinto da entrambi i criteri di recupero, con uno di tre accettato: la conclusione dipende dalla soglia scelta e non da una proprietà del progetto.

## Il costo del capitale: premio per il rischio e Beta

### Le componenti del premio per il rischio

Il costo del capitale proprio si determina con il CAPM:

$$r_E = r_f + \beta\,(R_m - r_f)$$

Il termine $\beta\,(R_m - r_f)$ è il **premio per il rischio** richiesto all'azionista. È il prodotto del Beta, la quantità di rischio sistematico, e del premio per il rischio di mercato, che ne è il prezzo. Per un'impresa in un Paese con rischio superiore al minimo, il premio di mercato ha due componenti. Sono il **MRP** (*Market Risk Premium*) e il **Country Risk Premium** (CRP). Il primo è il premio per investire nel mercato azionario anziché in un titolo privo di rischio e si calcola sui mercati con rischio Paese molto contenuto, tipicamente gli Stati Uniti. Il secondo è il premio per il rischio del Paese, ricavato dal CDS sul debito sovrano:

$$r_E = r_f + \beta\,(MRP + CRP)$$

In questa formula, per le imprese italiane, $r_f$ è il rendimento del Bund tedesco a 10 anni. In alternativa il rischio Paese si include nel tasso privo di rischio, usando il rendimento del titolo di Stato del Paese di riferimento, e il premio coincide con il solo MRP. Le due impostazioni sono equivalenti se applicate in modo coerente: le stime tendono a convergere, anche se i numeri non coincidono in generale. La stima di MRP e CRP e il confronto fra le due impostazioni sono in [[FSTR 02-full Costo del Capitale|il costo del capitale e il rischio Paese]].

### Il Beta e la sua interpretazione

Il **Beta** misura quanto varia il rendimento di un titolo al variare del rendimento di mercato. Dipende dalla ciclicità dei ricavi, dal rischio operativo, legato al rapporto tra costi fissi e variabili, e dal rischio finanziario, legato alla leva. La formula e l'elenco completo dei settori sono in [[FSTR 02-full Costo del Capitale|il coefficiente beta]].

| Valore | Interpretazione | Settori tipici |
|---|---|---|
| $\beta > 1$ | il titolo varia più che proporzionalmente al mercato | fortemente ciclici: automotive, costruzioni, lusso, compagnie aeree |
| $\beta = 1$ | il titolo varia in proporzione al mercato | ciclici come l'economia: trasporti, assicurazioni |
| $0 < \beta < 1$ | il titolo varia meno che proporzionalmente al mercato e assorbe il ciclo economico | non ciclici: utilities a tariffe regolate, farmaceutico, beni di consumo primari |

In teoria il Beta può essere anche negativo, se il titolo tende a muoversi in senso opposto al mercato. È però un caso eccezionale, che non compare negli schemi settoriali.

## La valutazione assoluta

La **valutazione assoluta** si concentra sull'impresa: ne analizza le caratteristiche (modello di business, strategie, management, patrimonio) e ne prevede le performance economico-finanziarie future. Considera le politiche finanziarie, di finanziamento e di dividendo, e misura il rischio operativo e finanziario. Con un criterio analitico stima i **valori intrinseci**, detti anche finanziari o fondamentali, il cui significato economico poggia sul principio di convenienza economica dell'investimento in capitale di rischio aziendale. Lo strumento tipico è il DCF, che attualizza i flussi attesi a un tasso coerente con il loro rischio. La valutazione relativa confronta invece l'impresa con imprese simili e porta a valori di mercato, detti prezzi probabili. Sul piano professionale le due si associano in modo complementare. Le formule dei modelli sono in [[FSTR 03 Modelli Valutazione Finanziaria Parte1|i metodi DCF]].

## Capitale investito netto e capitale circolante netto

### Definizioni

Il **capitale circolante netto** (CCN) è il capitale impegnato nella gestione corrente. Nelle sue grandezze principali, che formano il capitale circolante commerciale, è

$$CCN = \text{crediti commerciali} + \text{rimanenze} - \text{debiti verso fornitori}$$

Il **capitale investito netto** (CIN) comprende il CCN e anche il capitale immobilizzato:

$$CIN = CCN + \text{immobilizzazioni caratteristiche nette}$$

La differenza tra i due aggregati è quindi il capitale fisso: il CCN è una componente del CIN. Dal lato delle fonti il CIN è uguale a patrimonio netto più PFN. La composizione completa del CCN è in [[FSTR 03 Modelli Valutazione Finanziaria Parte1|i richiami su capitale investito e circolante]].

### L'effetto del CCN sulla liquidità

Una variazione del CCN modifica la liquidità generata dalla gestione con segno opposto. Indicata con $\Delta CCN$ la differenza tra il CCN di fine e di inizio esercizio, il flusso di cassa della gestione corrente, prima delle imposte operative, è

$$\text{Cash flow gestionale lordo} = MOL - \Delta CCN$$

Se il CCN aumenta, a parità del resto, la liquidità generata si riduce dello stesso importo, perché ci sono più crediti da incassare o scorte da finanziare. Una riduzione del CCN libera invece liquidità. Se, a parità di crediti commerciali e rimanenze, aumentano i debiti verso fornitori, il CCN diminuisce: i fornitori finanziano parte dell'attività e la liquidità generata aumenta. Se, a parità di crediti commerciali e debiti verso fornitori, aumentano le rimanenze, il CCN cresce e la liquidità generata diminuisce. Il circolante si verifica anche nelle imprese da acquisire, controllandone andamento e stagionalità ([[FSTR 08 Financial Due Diligence|il CCN nella financial due diligence]]).

### Esempi svolti

> [!example] Esempio
> **Primo caso.** L'EBITDA è 1.000 e il CCN nell'anno è aumentato di 300. Il flusso di cassa operativo è
>
> $$1.000 - 300 = 700$$
>
> **Secondo caso.** L'EBITDA è $-200$ e il CCN nell'anno è diminuito di 700, quindi $\Delta CCN = -700$. Il flusso di cassa operativo è
>
> $$-200 - (-700) = 500$$
>
> Nel secondo caso il flusso è positivo nonostante l'EBITDA negativo, perché la riduzione del CCN libera 700 di liquidità: per esempio si incassano crediti, si smobilizzano scorte o aumentano i debiti verso fornitori. Nei dati non figurano imposte operative, per cui i risultati corrispondono al cash flow gestionale lordo.

## I multipli di mercato

Un multiplo è il rapporto tra un valore osservato, di assets o di equity, e una grandezza economica o patrimoniale di riferimento, e appartiene alla valutazione relativa. I multipli si dividono in base all'aggregato di valore posto al numeratore. Nell'ottica assets è il valore d'impresa (EV/Sales, EV/EBITDA, EV/EBIT, EV/CIN). Nell'ottica equity è il prezzo o la capitalizzazione (P/E, P/cash flow reddituale, P/E adjusted, P/BV). Il procedimento per le imprese non quotate è in [[FSTR 06 Multipli di Borsa lez01|il funzionamento dei multipli di borsa]].

### Multipli di borsa e multipli delle transazioni concluse

I multipli di borsa non coincidono con quelli delle transazioni concluse. I primi vengono dai prezzi di borsa e riflettono numerose transazioni di minoranza. Ciascuno dei secondi viene da una singola compravendita di aziende, di un pacchetto di maggioranza o di minoranza qualificata. I prezzi dei pacchetti di controllo incorporano i benefici del controllo (si veda [[FSTR 11 Le Sinergie|il premio di controllo e i benefici privati]]), per cui le due categorie non sono intercambiabili nella valutazione di un'impresa.

### Le versioni del denominatore

Il denominatore del multiplo può essere storico (*current*), previsionale (*leading*) o cumulato dei dodici mesi precedenti (*trailing* o LTM, *last twelve months*). La versione *trailing* è quindi riferita a una grandezza cumulata e consuntiva, non previsionale: ha senso solo per i dati economici, che sono flussi. Si ottiene per esempio sommando i risultati dei quattro trimestri più recenti.
