---
corso: Econometria
data: 2026-12-03
fonte: Audio/econometria/econometria_2026-12-03.txt
tipo: appunti-sintetici
tags: [appunti-sintetici, econometria]
revisione: sintesi a punti degli appunti della stessa lezione
---

# Autocorrelazione parziale, modelli MA e AR(1)

## Media, varianza e covarianza nella stazionarietà

> [!question] Da verificare: la trascrizione comincia con "Dà una variabile la stessa media, quindi", frase troncata e non riportata.

- La serie storica deve essere stabile intorno a una media unica: tutte le variabili hanno la stessa media.
- In una serie in cui la media all'inizio è bassa, poi alta, poi bassa un'altra volta, è difficile pensare a un'unica media per tutte le osservazioni.

![Slide 4](../assets/econ-06/fig01.png)

> [!question] Da verificare: la trascrizione riporta "sono abbastanza sparse le applicazioni macroeconomiche", frase non chiara.

- Servirebbe una distribuzione gigante, con "una media 7 e varianza gigante", perché non sia improbabile trovare tassi del 3%; è quindi probabile che la media del processo cambi nel tempo (bassa, alta, bassa).
- La stazionarietà esclude i comportamenti di questo tipo.

> [!question] Da verificare: la trascrizione riporta "spiegare una media 7 e varianza gigante", lasciato com'è.

> [!question] Da verificare: la trascrizione riporta "la spazialità esclude i comportamenti di questo tipo", e si adotta "stazionarietà" (slide 60 e 62).

- Anche la varianza marginale è unica e costante nel tempo, non la varianza condizionale, che può muoversi: nei modelli finanziari si muove a cluster, mentre la varianza media di tutte le osservazioni è una costante.
- La covarianza tra le osservazioni nel tempo non dipende da quanto è alto il fenomeno, ma da quanto distanti sono le osservazioni; è importante per fare statistica con questi dati.

> [!question] Da verificare: la trascrizione riporta "per ragionevole può essere che sia unica", letto "può essere ragionevole che sia unica".

## Il parametro che lega presente e passato deve restare stabile

- Uno dei modelli più classici delle serie storiche regredisce $y_t$ sullo stesso fenomeno osservato ieri.
- Se la dipendenza tra ieri e oggi è di un certo tipo (per esempio 70%), vale anche tra oggi e domani e si può usare per proiettare il fenomeno nel futuro: il vettore del parametro della regressione deve essere stabile nel tempo.
- Nelle serie storiche l'errore si chiama shock: un imprevisto di oggi che non dipende dalle informazioni passate.
- ==il modello di regressione lineare si basa sul rapporto tra la correlazione tra la variabile dipendente e regressore==; qui è la covarianza tra $y_t$ e $y_{t-1}$ fratto la varianza di $y_{t-1}$.

> [!question] Da verificare: la trascrizione riporta "il modello di regressione lineare si basa sul rapporto tra la correlazione tra la variabile dipendente e regressore", lasciato com'è.

- Con un campione di dimensione $T$ (osservazioni da 1 a $T$), il numeratore di beta si calcola come covarianza delle coppie $y_t$, $y_{t-1}$ distanziate di un'unità (prima e seconda, seconda e terza, ...).

> [!question] Da verificare: la trascrizione riporta "l'ultima formula che ho detto alla prova", riferimento non chiaro.

- Se la covarianza è 0,7 all'inizio del campione e 0,1 alla fine, la media dei prodotti incrociati tra $y_t$ e $y_{t-1}$ mescola i due valori e dà 0,4: un beta che non spiega né la dipendenza di prima né quella di dopo.

> [!question] Da verificare: la trascrizione riporta "non è correlata alla spiegare la dipendenza che c'era prima e la dipendenza che c'era dopo", non ricostruibile.

- Lo stesso vale per qualsiasi ritardo: la stazionarietà debole dice che esiste un unico parametro beta che lega il presente al passato e non cambia nel tempo.
- Se cambiasse (un numero sulle osservazioni dalla prima alla centesima, un altro dalla centunesima alla trecentesima), un unico beta su tutto il dataset sarebbe un misto di due beta diversi, come per le medie senza senso logico.

> [!question] Da verificare: la trascrizione riporta "e questa qui è tanto uno" e "Questo è tutte e due un problema", lasciati com'erano.

- ==l'ipotesi che faccio sul tipo di dipendenza è esattamente dire che nel modello di regressione il parametro non cambia nel tempo==; questo è cruciale.
- Quando il parametro cambia nel tempo non si è più nell'ambito della stazionarietà; si vedrà cosa si fa.

## Analisi grafica: autocorrelogramma e autocorrelogramma parziale

- Per identificare le caratteristiche dei dati si guarda come si comportano nel tempo; per ora si ipotizza che la serie sia stazionaria (esistono vari tipi di non stazionarietà).
- L'obiettivo è la struttura di dipendenza tra osservazioni; l'analisi grafica si basa su autocorrelogramma e autocorrelogramma parziale.

> [!question] Da verificare: la trascrizione riporta "In questo momento ipotizza proprio che i miei dati siano stazionari", forse "ipotizzo".

- L'autocorrelogramma è il grafico della correlazione tra $x_t$ e $x_{t-1}$ (autocorrelazione del primo), $x_t$ e $x_{t-2}$ (del secondo), $x_t$ e $x_{t-3}$, e così via; la decima barretta è tra $x_t$ e $x_{t-10}$.
- Le barrette sono abbastanza grandi (al massimo uno); nell'esempio solo intorno a $y_{t-25}$ la dipendenza è circa zero.
- L'area verdina è l'intervallo di confidenza: una barretta al suo interno è un coefficiente non statisticamente significativo.
- ==La tendenza a zero di questo grafico, abbastanza veloce, è una caratteristica dei processi stazionari.==
- Se il processo non fosse stazionario, la correlazione tra $y_t$ e $y_{t-600}$ resterebbe significativa anche a 500-600 osservazioni.
- Nell'esempio il grafico ci mette una ventina di periodi per andare a zero, in modo liscio, non necessariamente monotono (può essere sinusoidale): quello che è successo tanto tempo fa ha ancora un effetto.
- Le barrette si calcolano con la covarianza tra $y_t$ e $y_{t-j}$ diviso la varianza del processo (formula dei software); in modo più intuitivo, con una regressione semplice.

> [!question] Da verificare: la trascrizione riporta "la covarianza tra y di t e y di t meno... Dei,", e si adotta "$y_{t-j}$" (slide 19).

- ==Ricordarsi che la correlazione non è altro che coefficiente beta di una regressione tra una variabile e un'altra.==
- $\rho_1$, l'autocorrelazione a ritardo uno, è il beta di una regressione semplice, come la prima barra del grafico.
- Anche la seconda barra: $y_t = \alpha + \theta_2 y_{t-2} + \epsilon$, dove $\theta_2$ è per costruzione l'autocorrelazione a ritardo 2; si va avanti, nell'esempio fino al ritardo 25.
- I software fanno i grafici in automatico.

> [!question] Da verificare: la trascrizione riporta "la prima vara" e "la seconda vara", letti "barra".

> [!question] Da verificare: la trascrizione riporta "fino all'età 25, poi ho scritto il grafico", forse "fino al ritardo 25".

## Autocorrelazione parziale

- L'autocorrelogramma è una correlazione marginale tra presente e passato; un'altra forma di dipendenza, utile nelle serie storiche, è l'autocorrelazione parziale.
- ==L'autocorrelazione parziale non è altro che la dipendenza tra due osservazioni al netto di quello che è successo in mezzo.==
- $Y_{t-2}$ ha un effetto su $Y_t$, ma in mezzo c'è $Y_{t-1}$, che potrebbe fare da tramite.

> [!question] Da verificare: la trascrizione riporta "Y t due, se volete, è un effetto di Y t meno due su Y t", "Y t due" non chiaro.

### Dipendenza indiretta indotta dalla ricorsione

- Se il modello vero è $Y_t = \alpha + \beta Y_{t-1} + \epsilon_t$, con $\epsilon_t$ errore indipendente da tutto il resto, varianza costante, media zero, vale anche $Y_{t-1} = \alpha + \beta Y_{t-2} + \epsilon_{t-1}$.
- Serve che il beta sia lo stesso (oggi-ieri e ieri-l'altro ieri): è il concetto di stazionarietà.

> [!question] Da verificare: la trascrizione riporta "Iponiamo che i dati siano sta roba qua" e "impetta deve essere sempre lo stesso", letti "Ipotizziamo" e "il beta".

- Sostituendo si scrive $y_t$ in funzione di $y_{t-2}$: alpha più uno per beta, più $\beta^2 y_{t-2}$, più $\beta \epsilon_{t-1}$, più $\epsilon_t$.

> [!question] Da verificare: la trascrizione riporta "alpha più uno per beta", formula non determinata.

- L'intercetta si calcola; l'errore è una combinazione di errori con media zero e varianza calcolabile.
- Quindi $y_t$ è $\alpha^*$ più $\beta^2 y_{t-2}$ più un errore: si scrive ricorsivamente la dipendenza tra oggi e $y_{t-2}$ anche se nel modello originale non c'è.

> [!question] Da verificare: la trascrizione riporta "la media di variabili come zero", "gestiti da una dipendenza presente oggi sugli y" e "tra oggi e la proiezione", non corretti.

- La dipendenza tra $y_t$ e $y_{t-2}$ è beta alla seconda: con beta 0,5 è 0,25, il quadrato del numero precedente.
- È una dipendenza indiretta (la diretta è nell'equazione originale): presente e passato che interagiscono definiscono una regola a catena e la ricorsione induce dipendenza da osservazioni più vecchie di $y_{t-1}$.
- Un altro passo di ricorsione dà beta alla terza, poi beta alla quarta, beta alla quinta.

> [!question] Da verificare: la trascrizione riporta "È una dipendenza in cui prendo y al quadrato", forse "beta al quadrato".

- L'autocorrelogramma dice solo che c'è dipendenza e non basta a dire se è coerente con un AR(1) o se serve un modello più complesso: è coerente con la sequenza beta, beta alla seconda, beta alla terza, beta alla quarta, che per beta minore di uno converge a zero, ma non si sa se basti un solo regressore.
- La dipendenza tra $y_t$ e $y_{t-2}$ non è pura tra due variabili, è indotta da $y_{t-1}$.

> [!question] Da verificare: la trascrizione riporta "coerente con un R1", e si adotta "AR(1)" (slide 51).

### Calcolo dell'autocorrelazione parziale con la regressione multipla

- L'effetto marginale si isola dall'effetto condizionale con la correlazione parziale già vista con il teorema di Frisch-Waugh: la correlazione tra $Y$ e $X$ fissando tutto il resto, qui per vedere se dipende da una ricorsione, una regola a catena che genera i dati.

> [!question] Da verificare: la trascrizione riporta "durante il compito", forse "durante il corso".

> [!question] Da verificare: la trascrizione riporta "avevate y che funziona di x uno e x due", letto "y che è funzione di x uno e x due".

> [!question] Da verificare: la trascrizione riporta "è la correlazione tra due variabili all'interno di …, …, perché non chiamiamo quella roba correlazione parziale", "fa venire l'idea di quello fatta la differenza …" e "tra Y e X meno …", con buchi.

- Se i dati sono un processo autoregressivo del primo ordine, $y_t = \alpha + \beta y_{t-1} + \epsilon$, l'autocorrelazione parziale è la correlazione tra $y_t$ e il suo passato al netto di quello che c'è in mezzo.
- Al primo ritardo il beta della regressione semplice dà lo stesso numero dell'autocorrelazione: nella regressione semplice ci sono solo correlazioni marginali.

> [!question] Da verificare: la trascrizione riporta "e qua non ci credo", "fatta con modello lo stesso" e "non ho correlazioni parziali o comuni con la regressione".

- Nella regressione $y_t = \alpha + \beta y_{t-1} + \epsilon_t$, $\beta_1$ coincide con l'autocorrelazione parziale al ritardo uno, chiamata phi, uguale all'autocorrelazione al ritardo uno.
- Per la dipendenza tra $y_t$ e $y_{t-2}$ al netto di $y_{t-1}$ si stima un modello con $\alpha$, $\beta_1 x_{t-1}$, $\beta_2 x_{t-2}$ e $y_t$.
- Se i dati vengono dall'equazione rossa ci si aspetta $\beta_2$ uguale a zero: un parametro in più del dovuto dà zero, perché il processo che genera i dati non lo contiene.

> [!question] Da verificare: la trascrizione riporta "con due dati, quindi definisco alpha, beta1, x t meno 1, beta2, x t meno 2, e y t" e "i miei dati sono dalla propria equazione rossa", con x al posto di y.

- $\beta_2$ è la correlazione parziale tra $y_t$ e $y_{t-2}$ fissando $y_{t-1}$, e si definisce la funzione di autocorrelazione parziale al ritardo 2.
- Con un AR(1) tutte le regressioni aggiuntive hanno l'ultimo parametro, quello che lega $y_t$ a $y_{t-j}$, uguale a zero, perché nell'equazione rossa non c'è niente.

> [!question] Da verificare: la trascrizione riporta "la correlazione tra y t e x t meno 2", con x al posto di y.

- Gli indicatori sono due: l'autocorrelazione classica, che scende a zero in modo liscio ma lentamente, e l'autocorrelogramma parziale, che a un certo punto torna a zero.
- Per un autoregressivo la dipendenza è funzione di beta a un certo esponente e per beta minore di uno tende a zero: il grafico blu è coerente con l'equazione rossa.

> [!question] Da verificare: la trascrizione riporta "in realtà va a un passo", forse "va a zero dopo un passo".

- Molti modelli sono coerenti con quel grafico (con $y_{t-1}$, $y_{t-2}$, $y_{t-3}$, $y_{t-4}$); il problema è quanti ritardi inserire.
- L'autocorrelogramma parziale dà un suggerimento: finché è significativo nel processo c'è il beta; i successivi sono zero perché si aggiungono regressori senza corrispettivo.
- Nell'esempio è diverso da zero al primo ritardo e uguale a zero dal secondo in poi: serie stazionaria e un solo ritardo.
- Con un vero processo autoregressivo con tre ritardi ($y_{t-1}$, $y_{t-2}$, $y_{t-3}$) sono diversi da zero i primi tre coefficienti, dal quarto in poi sono tutti zero.

> [!question] Da verificare: la trascrizione riporta "la differenza tra presente e passato ha cpt da zero" e "per fatto un ragionamento un po' più generale".

- ==guardo l'autocorrelogramma parziale e vedo fino a che punto è diverso da zero==: da quando diventa zero non servono variabili in più.
- L'analisi congiunta dei due grafici aiuta a specificare il modello da cui cominciare; è un approccio puramente statistico, non causale.
- Che cos'è l'autocorrelazione? ==È la dipendenza lineare marginale tra $y_t$ e il suo passato.==
- Può dipendere da una dipendenza genuina o da strutture ricorsive che inducono persistenza e inerzia, misurabili in beta1, beta2; l'autocorrelazione parziale isola le due componenti e il numero di parametri che servono.

> [!question] Da verificare: la trascrizione riporta "il ragionamento più difficile dovrebbe essere un po' complesso" e "con i regressisti", forse "con i regressori".

- L'autocorrelazione è il beta di una regressione semplice, $y_t$ su $y_{t-1}$; se ne stimano 200 e il computer li calcola.
- Che cos'è l'autocorrelazione parziale? ==È la dipendenza tra la variabile e il suo passato al netto di quello che è successo in mezzo.== Si calcola con la regressione multipla scegliendo come indicatore l'ultimo parametro, che controlla per quello che è successo in mezzo.
- ==in un modello di regressione multipla il coefficiente di una variabile è la correlazione parziale==: è un nome, ma ha un significato profondo.

> [!question] Da verificare: la trascrizione riporta "È come faccia a calcolarla", letto "E come faccio a calcolarla".

> [!question] Da verificare: la trascrizione riporta "la dipendenza tra y_t e y_t-1" per l'ultimo parametro, atteso $y_{t-j}$.

> [!question] Da verificare: la trascrizione riporta "un miglioramento da ricordare", forse "un'osservazione da ricordare".

## Il white noise

- Alcuni modelli sono bizzarri e si usano perché prevedono bene, ma per la relazione causale serve un legame con un concetto economico.

> [!question] Da verificare: la trascrizione riporta "Allora i statistici ti prega a fare previsioni bene, quindi lo uso", non ricostruibile.

- Il white noise non è un vero modello ma un ingrediente per modelli più complicati: descrive gli shock che colpiscono la variabile nel tempo.
- È una sequenza di variabili indipendenti e identicamente distribuite, con media zero e varianza costante: termini d'errore indipendenti tra loro.
- Spiega l'imprevisto: non è prevedibile da nessuna informazione.
- Il nome è rumore bianco: white per qualcosa che in media non è rilevante, come un termine d'errore; rumore come il disturbo che si somma a un segnale audio e che si vuole togliere.

> [!question] Da verificare: la trascrizione riporta "white sta per qualcosa che è rilevante", forse "irrilevante".

> [!question] Da verificare: la trascrizione riporta "Se voi vi siete estratti da Google, dal concetto, non avete solo l'audio di suono, avete anche il rumore, sento che siete in un campo aperto", non ricostruibile.

- Si vuole recuperare il segnale della $Y$ ed eliminare la componente residuale.

> [!question] Da verificare: la trascrizione riporta "eliminare la componente residuale che è X", "X" non chiaro.

- Nel grafico di un white noise simulato la traiettoria oscilla in modo regolare intorno a una media, con variabilità e range sempre stabili.

![Slide 34](../assets/econ-06/fig08.png)

> [!question] Da verificare: il docente parla di "quella linea rossa", ma nella figura della slide 34 la media è nera tratteggiata.

- L'autocorrelogramma di un white noise è tutto non significativo, perché le variabili sono indipendenti.

![Slide 35](../assets/econ-06/fig09.png)

> [!question] Da verificare: la trascrizione riporta "primo esempio di serie storica reale", ma prima i dati sono simulati.

- Il grafico della serie è estremamente stabile, quindi tutto non significativo.
- Concetti visti: serie storica, ritardo, autocorrelogramma e stazionarietà.
- ==Stazionarietà è una proprietà che mi serve per poter dare un significato alle stime dei parametri di modelli statistici==, e permette di stimare il parametro con tutto il dataset.

## I modelli lineari per le serie storiche

- Esistono moltissimi modelli, lineari e non lineari; si guardano i lineari (i non lineari in finanza si vedono nel corso di risk management, il prossimo semestre).
- La variabile dipendente $y$ al tempo $t$ è regressiva rispetto a informazioni $X$, contemporanee o nel passato, non nel futuro.
- Esempio: le vendite di auto di oggi possono dipendere dal bonus fiscale di oggi, di ieri, di tre giorni fa, con inerzia.

> [!question] Da verificare: la trascrizione riporta "non si fa avanzare la sfera", senso non chiaro.

- Poiché i dati sono dipendenti nel tempo, il passato serve a prevedere il presente e il presente il futuro, perché i parametri sono costanti: se il beta tra oggi e ieri è 0,7, lo è anche tra oggi e domani.
- Il termine d'errore è tipicamente white noise, ma possono esserci anche gli shock passati, perché un imprevisto di oggi può avere ripercussioni su domani.

> [!question] Da verificare: la trascrizione riporta "prevedo Y di due", forse l'osservazione di domani.

- Esempio del petrolio: un'azione militare oggi fa salire il prezzo e crea inerzia che si ripercuote su domani.
- Lo shock di oggi non è prevedibile con le informazioni di ieri, ma crea un'aspettativa: l'effetto sorpresa nel tempo, trattabile come un regressore.

> [!question] Da verificare: la trascrizione riporta "se oggi decido di bombardare l'Iran, l'altra volta, non so come, però state pensando di bombardare", non chiara.

- Le $X$ descrivono gli effetti causali tra $Y$ e potenziali cause; poi c'è l'inerzia del sistema, dovuta alla dipendenza tra i dati (un regressore a un certo ritardo); poi gli shock presenti e passati, l'effetto sorpresa.
- I primi modelli sono i più semplici, varianti della regressione standard.

> [!question] Da verificare: la trascrizione riporta "ho presenti e passati", "sono vari di regressione standard" e "i migliori … funzionano così", non chiari.

## Il modello statico

- Il modello più semplice, a parte il white noise, è il modello statico: regressione della $y$ osservata a un certo tempo sulla $x$ osservata allo stesso tempo.
- Con beta costante su tutto l'arco temporale, la relazione vale dal primo all'ultimo giorno ed è una relazione contemporanea che rappresenta un equilibrio, l'equilibrio di lungo periodo.
- Si interpreta come un modello di regressione: con più regressori è una regressione multipla, con correlazioni parziali ed effetti marginali.

> [!question] Da verificare: la trascrizione riporta "un modello che si chiama stato", e si adotta "statico" (slide 27).

> [!question] Da verificare: la trascrizione riporta "Il beta è l'intercetta marginale", il senso è l'effetto marginale.

- Il modello descrive un equilibrio, a meno di uno shock esogeno che lo perturba solo temporaneamente: il sistema converge sempre a un equilibrio, se la posizione è dimostrata.
- I parametri si stimano con i metodi standard, anche con ipotesi più deboli della regressione classica.

> [!question] Da verificare: la trascrizione riporta "l'unica cosa che mi serve è che non ci sia l'indipendenza, ma solo", frase interrotta.

### Il CAPM come esempio di modello statico

- Il CAPM mette in relazione gli extra rendimenti di un portafoglio qualsiasi, $R$, con quelli di un portafoglio di mercato; il coefficiente angolare è il beta del portafoglio, l'esposizione al rischio di mercato.
- È un modello di regressione statico, con una $Y$ e una $X$; per passare dalle aspettative alla regressione basta togliere la media e aggiungere il termine d'errore; stimato il modello si ottiene il beta e si fa l'analisi economica.

> [!question] Da verificare: la trascrizione riporta "ho un beta, che poi l'interpretazione economica, perché non posso comprare o vendere un asset, ma il beta è del titolo, il Sharpe ratio è costante, tutte combinazioni" e "ci metto il termine...", non chiari.

- Esempio: l'S&P 500 (linea blu) dal '97 al 2006 e Boeing (linea arancione), scaricato da Yahoo Finance.

![Slide 29](../assets/econ-06/fig07.png)

> [!question] Da verificare: la trascrizione riporta "dal '97 al 2006" (la slide 30 riporta "1996:02-2006:11") e "linea blu" e "linea arancione", mentre nella figura della slide 29 l'S&P 500 è rosso e Boeing verde tratteggiato.

- Il beta della regressione è il coefficiente 0,78 circa.
- L'intercetta non è significativa e si potrebbe togliere; con il CAPM non dovrebbe esserci, perché indicherebbe una parte di premio a rischio che non dipende dal mercato; è stata aggiunta per mostrare che il modello di regressione esiste.
- ==il modello statico è un modello con dati in serie storica e con la regressione.==

*(slide 30)*

> [!question] Da verificare: la trascrizione riporta "il problema che l'intercetta non ci sia", forse "ci sia", e "quello coefficiente" e "lo aggiunta", letti "quel coefficiente" e "l'ho aggiunta".

- Si può stimare con i minimi quadrati senza nessun problema, cioè con qualche problema in realtà.

> [!question] Da verificare: la trascrizione riporta "con i millini quadrati", e si adotta "minimi quadrati" (slide 58 e 59).

## Il modello a media mobile

- I modelli dinamici sfruttano in modo diretto la dipendenza tra presente e passato; partendo dal white noise si arriva al modello a media mobile.
- Nel modello a media mobile $y_t$ dipende dallo shock $\epsilon$ al tempo $t$ e dallo shock passato: la sorpresa di ieri si ripercuote il giorno successivo; è completamente statistico ma in finanza ha un suo senso.

> [!question] Da verificare: la trascrizione riporta "a parte che lì c'è anziché y", frase incompleta, e "una sequenza di variabili indipendenti con tre quarti della...", non incluso.

### Autocovarianza di un MA a un ritardo

- Le osservazioni $y_t$ sono $\epsilon_t$ più il parametro del passato degli shock per $\epsilon_{t-1}$; si può usare la lettera greca che si vuole, anche lambda.

> [!question] Da verificare: la trascrizione riporta "ε_t, che stavolta è ε_t meno uno, t k", parametro non chiaro (la slide 36 riporta $\theta$, il docente dice "beta").

- La covarianza tra $y_t$ e $y_{t-1}$ è la covarianza tra epsilon t e beta epsilon t meno uno, con epsilon t meno uno riscalato.
- Gli epsilon sono indipendenti: i termini tra shock di tempi diversi hanno covarianza zero e resta beta per la varianza di epsilon t.

> [!question] Da verificare: la trascrizione riporta "epsilon t meno uno è dato da epsilon t meno uno, beta epsilon t meno uno", "la correlazione tra epsilon t meno uno ed epsilon t meno uno può essere uguale a zero" e "tutta volte la varianza di epsilon t".

- Riscalando per la varianza di epsilon t, l'autocorrelazione al primo ordine è in qualche modo indipendente da beta: l'autocorrelogramma è significativo a ritardo uno e il resto non lo so.
- La covarianza tra $y_t$ e $y_{t-2}$ (epsilon t, beta epsilon t meno uno, epsilon t meno due e t meno tre) è zero, quindi l'autocorrelazione è zero.

> [!question] Da verificare: la trascrizione riporta "è in qualche modo indipendente da beta" e "il resto non lo so", mentre il calcolo fa pensare a dipendenza da beta e resto zero.

> [!question] Da verificare: la trascrizione riporta "epsilon… t meno due, … volte, è solo t meno tre", con buchi.

> [!question] Da verificare: la trascrizione riporta "epsilon t-1 è correlato con questo", "sono tutti dipendenti" e "sono correlati", forse "incorrelato" e "indipendenti".

- Per i ritardi 3, 4, 5 vale lo stesso, shock ancora più lontani e indipendenti.
- Il processo ha autocorrelazione significativa solo a ritardo 1 e 0 a tutti gli altri: varianza, autocovarianza di ritardo 1, autocovarianza di ritardo 2, 3, 4 zero.
- L'autocorrelogramma è significativo solo al ritardo 1, a scalino; quello parziale è più complicato e viene da un'analisi più sofisticata.
- ==se avete una struttura di correlogramma che crolla a zero dopo un ritardo, allora potete cominciare a pensare al modello del tipo MA(1)==, moving average di ordine 1, epsilon t, epsilon t meno 1, nella spiegazione della media condizionale.

> [!question] Da verificare: la trascrizione riporta "alle stazioni immediatamente successive", forse "osservazioni".

### Mercati efficienti e dati reali

- Con la teoria dei mercati efficienti la migliore previsione del prezzo di domani è il prezzo di oggi più una componente di shock, l'imprevisto, che in media è zero.
- Le variazioni di prezzo sono quindi white noise: i rendimenti devono avere autocorrelogramma e autocorrelogramma parziale completamente non significativi, perché a destra resta solo epsilon, sequenza di variabili indipendenti.

> [!question] Da verificare: la trascrizione riporta "mi rimane a destra solo zero, epsilon e white noise", "zero" forse un'esitazione.

- Nei dati reali non vale: l'autocorrelogramma è significativo al ritardo uno e l'autocorrelogramma parziale tende a zero abbastanza lentamente, non coerente con la teoria dei mercati efficienti.

![Slide 45](../assets/econ-06/fig14.png)

> [!question] Da verificare: la trascrizione riporta "un altro programma ritardo uno" e "un altro programma parziale", forse "autocorrelogramma".

- Una struttura di dipendenza permetterebbe di prevedere il prezzo, cosa che però tutti dicono non si possa fare.
- Succede con dati ad alta frequenza: in un giorno di borsa, su un mercato liquido, si hanno anche un milione di osservazioni, quindi non è un campione strano e la teoria dei mercati efficienti non sembra credibile.

> [!question] Da verificare: la trascrizione riporta "dati a superata frequenza", forse "alta frequenza".

### Il market maker e il bid-ask spread

- L'effetto è tipico di un mercato con un market maker, che agevola il trading tra chi vuole comprare e chi vuole vendere.
- Chi vende lo fa alla banca intermediaria, che se lo tiene e lo rivende: serve a rendere liquido il mercato ed evitare che si blocchi tutto.
- La banca compra a un prezzo più basso e vende a uno più alto: lo spread, il bid-ask spread, è il suo guadagno ed è un indicatore della liquidità del mercato.
- Se lo spread è grande, tanta gente vuole vendere e poca gente vuole comprare, e la banca deve costruire una forbice di prezzi grande.

> [!question] Da verificare: la trascrizione riporta "Poca tanta gente vuole vendere, poca gente vuole comprare", non si stabilisce se poca o tanta.

- Se lo spread è piccolo, tanta gente vuole comprare a qualsiasi prezzo, così come vendere; spiegare lo spread serve a capire il grado di liquidità di un mercato.

### Il prezzo osservato e la variabile indicatrice

- Guardando il book del titolo non si osserva il prezzo effettivo, il valore dell'azione, ma un prezzo bid o un prezzo ask, in un continuum tra lower bound (bid) e upper bound (ask).
- Con il market maker non c'è un prezzo di equilibrio ma un prezzo di domanda e uno di offerta, fissati: non si può contrattare con una banca.
- La serie scaricata a alta frequenza si scrive come prezzo di equilibrio, per semplicità il prezzo medio tra bid e ask, più una variabile indicatrice che dice se la contrattazione è stata iniziata da chi vuole vendere o da chi vuole comprare.
- Chi vende vende a un prezzo più basso; chi compra compra al prezzo ask; i prezzi registrati rimbalzano tra i due; la differenza si chiama spread.

> [!question] Da verificare: la trascrizione riporta "a superata frequenza", "superalta frequenza" e "super alta frequenza", lasciati.

> [!question] Da verificare: la trascrizione riporta "una variabile dicatrice", e si adotta "indicatrice".

> [!question] Da verificare: la trascrizione riporta "un prezzo più basso del prezzo bid" e "i prezzi rimbalzeranno tra piani", non chiari (slide 44: "bid-ask bounce").

- $I_t$ vale 1 o -1 a seconda che il trade sia iniziato da chi vuole comprare o da chi vuole vendere; -1 vuol dire vendere a un prezzo più basso rispetto all'equilibrio.
- $I_t$ si moltiplica per lo spread diviso 2: i prezzi osservati in un istante non sono il prezzo medio ma P ask o P bid.
- Il prezzo ideale, quello con l'asterisco, non si osserva: si vede solo quello che fa il market maker, cioè il prezzo di equilibrio più una componente che dipende da chi comincia la trattativa.

> [!question] Da verificare: la trascrizione riporta "che cos'è p?", e si adotta $I_t$ come nella slide 42 (anche dove riporta "E[t]").

> [!question] Da verificare: la trascrizione riporta "il prezzo che possiamo" e "non sono p ask o sono p bid", non chiari.

### Rendimenti, media, varianza e covarianza

- Interessano le variazioni di prezzo; gli indicatori sono variabili casuali indipendenti tra loro: chi vende alle 9.45 e 33 secondi è indipendente da chi in Nebraska compra alle 9.45 e 48 secondi, e il tipo di contratto è imprevedibile.
- Nella variazione di prezzi $\Delta p$ la parte di equilibrio sparisce perché costante; resta la differenza tra il tipo di contratto in $t$ e in $t-1$, moltiplicata per lo spread $S$, un numero noto, costante, dato dal market maker.
- Il rendimento atteso, la media della variazione del titolo, è zero, perché $I_t$ ha media zero ed è indipendente.
- La varianza dei rendimenti è lo spread alla seconda diviso due.
- La covarianza tra i rendimenti è negativa; la covarianza tra $t$ e $t-j$, con $j$ maggiore di uno, è sempre zero.

> [!question] Da verificare: la trascrizione riporta "perché E[t] a media zero, il valore medio zero sono variabili indipendenti, quindi la media E zero per zero, che moltiplica per esso", confuso.

- ==Questo modello riproduce esattamente una struttura MA(1).==
- Le caratteristiche statistiche sono quelle di un MA(1): correlazione significativa a ritardo uno, correlazione significativa a ritardo maggiore di uno, media e varianza costanti, e una funzione dello spread (prima chiamata sigma quadro, un numero).
- Per un mercato con dati a super alta frequenza e questa microstruttura serve una parametrizzazione scura, perché non si sa in anticipo che c'è la correlazione, dovuta al market maker.

> [!question] Da verificare: la trascrizione riporta "il modello ARMA 1" e "una struttura ARMA 1" (e più avanti "un modello ARMA 1"), e si adotta "MA(1)" (slide 43).

> [!question] Da verificare: la trascrizione riporta "correlazione significativa ritardo maggiore di uno", mentre poco prima la covarianza è sempre zero.

> [!question] Da verificare: la trascrizione riporta "E poi si ha funzione dello spread, sempre. Prima l'avevo chiamata sigma quadro, va bene, e questa era un numero, però" e "una parametrizzazione scura", non chiari.

### Eliminare l'effetto del market maker

- Per eliminare questo aspetto deterministico si stima un modello MA(1) sui dati e si elimina la componente autoregressiva, l'autocorrelazione di ordine uno: non è stocastica, dipende da come è organizzato il mercato ed è prevedibile.
- Si analizza poi la parte stocastica, la più interessante per le misure del rischio e degli investimenti; il modello di shock e shock passato descrive bene come sono organizzati molti mercati.

> [!question] Da verificare: la trascrizione riporta "quel modello bufo", letto "buffo".

- Con dati ad alta frequenza (anche millisecondo) i rendimenti sono autocorrelati, ma per qualcosa deciso da un algoritmo e noto a tutti: non interessa dal punto di vista statistico o finanziario e si vuole eliminare, studiando il modello.
- È il modello di Roll: un modello statistico che ha anche un senso economico.

> [!question] Da verificare: la trascrizione riporta "i rendimenti non tendono a non essere... incorrelati, che è qualcosa che non mi aspetto", frase confusa.

> [!question] Da verificare: la trascrizione riporta "il modello GARCH statistico", mentre il contesto fa pensare a un modello MA.

- Nello stimare la volatilità con dati a super alta frequenza questa condizione crea problemi enormi con gli stimatori standard: una distorsione pesante, che porta a sovrastimare o sottostimare il rischio; l'analisi si fa più con il software che in teoria.

> [!question] Da verificare: la trascrizione riporta "il dato riproposto di lavoro" e "se adesso questo genere di cose è entrato un po' nel corso di laurea in finanza, non interessa", non chiari.

- Il modello MA è puramente statistico, l'altro puramente economico, ma hanno le stesse caratteristiche implicite, quindi si può usare per analizzare prezzi o rendimenti.
- Ogni volta che c'è un errore di misurazione su una variabile può presentarsi una situazione di questo tipo, con problemi nello stimare le variabili chiave del modello.

## Autocorrelazione parziale di un modello MA(1)

- Il modello MA(1) ha un'autocorrelazione che crolla a zero dopo il ritardo uno, mentre l'autocorrelazione parziale non è così netta e tende a zero molto lentamente.
- La ragione sta nell'invertibilità, che non si tratta molto in questo corso: un modello può essere rappresentato come dipendenza del presente dal passato con infiniti ritardi.

> [!question] Da verificare: la trascrizione riporta "indotto da un processo ARMA" (e più avanti "un modello ARMA" per il MA(2)), mentre si parla di MA.

> [!question] Da verificare: la trascrizione riporta "Perché fare quel concetto di invertibilità" e "un numero di tipo dipendenza presente dal passato con infiniti ritardi", non chiari.

- Nel MA(1) $y_t$ è funzione di $\epsilon_t$ e $\epsilon_{t-1}$; invertendo l'equazione, $\epsilon_{t-1}$ si scrive come $y_{t-1}$ meno $\epsilon_{t-2}$.
- Sostituendo, l'osservazione di oggi è funzione di quella di ieri con peso theta più shock passati; $\epsilon_{t-2}$ ha peso theta alla seconda e, iterando, compare theta al cubo.

> [!question] Da verificare: la trascrizione riporta "Otto, solo invertito" e "Questa interazione", letti "Ho solo invertito" e "Questa iterazione".

> [!question] Da verificare: la trascrizione riporta "elevato a quadrato, appeso", "voglio scrivere epsilon in funzione non tanto di epsilon, ma di epsilon_t meno qualcosa", "epsilon_t meno due è epsilon_t meno due meno qualcosa che dipende da theta_t meno uno" e "Il primo due, un errore elevato con un peso".

- Sono rappresentazioni equivalenti (si sostituiscono identità): dopo $m$ iterazioni l'MA(1) è un processo in cui presente e passato sono definiti in modo esplicito, con il peso del passato dato dal parametro elevato a una potenza; ci si aspetta theta minore di uno, così i pesi declinano nel tempo.
- L'autocorrelazione parziale è la stima di una regressione multipla che calcola questi pesi: il primo autocorrelogramma parziale è questo parametro.
- Quello di ordine due, con la regressione a due ritardi, è diverso da zero ma non è theta alla seconda, perché la regressione si dimentica il resto; anche quello a ritardo tre è diverso da zero.
- La sequenza è tutta diversa da zero e decrescente, perché la potenza di theta tende a zero.

> [!question] Da verificare: la trascrizione riporta "non è un esercizio teorico che pratico", "non è delta seconda" e "perché dipende da t", non chiari.

- Questo giustifica un autocorrelogramma significativo solo al ritardo uno e un autocorrelogramma parziale che, per la rappresentazione con infiniti ritardi, è significativo per un certo periodo e tende a zero in modo regolare: l'ultimo coefficiente della regressione multipla su $y_{t-1}$, $y_{t-2}$, $y_{t-3}$ non è zero.

> [!question] Da verificare: la trascrizione riporta "pensate che scada l'ultimo coefficiente", "tutta la seconda theta alla terza" e "potete potenziare l'attivo della regressione calcolata sulla base di questa dinamica, si è diversa da zero".

- In un modello MA l'autocorrelogramma parziale tende a zero lentamente mentre l'autocorrelogramma crolla a zero subito, perché la $y$ si scrive in funzione di tutto il suo passato con una ricorsione.

### I modelli MA di ordine superiore

- La struttura resta la stessa: per un MA di ordine p, con p uguale a 2, l'autocorrelogramma è significativo fino al ritardo 2 e oltre è zero, perché non ci sono più shock che si sovrappongono tra $y_t$ e $y_{t-3}$.
- L'autocorrelazione parziale tende a zero in modo liscio, senza effetto scalino: è il tipico comportamento di un MA(2); non è monotona, coerente con un processo MA.

![Slide 50](../assets/econ-06/fig12.png)

> [!question] Da verificare: la trascrizione riporta "qua i nuovi … di ritardo, perché capita avere la non significatività", con un buco.

- Con un processo MA di ordine $q$ l'autocorrelogramma è significativo fino al ritardo $q$ e l'autocorrelogramma parziale tende a zero in modo abbastanza lento.
- Primo insegnamento: se si vede un ==autocorrelogramma che crolla a zero a un certo ritardo, però fa un effetto scalino, non che vada a zero lentamente, pensate già a un MA==.
- Se l'autocorrelogramma parziale tende a zero in modo morbido e liscio, si può scegliere con tranquillità un processo a media mobile.
- Per MA(2), MA(3) cambia solo il ritardo da cui crolla la struttura: i primi due sono grandi, poi di colpo zero; nell'autocorrelogramma parziale la discesa richiede cinque, sei periodi.

> [!question] Da verificare: la trascrizione riporta "Se poi vedete un MA con quel moltiplicatore di ritardi", "allora scelta abbastanza tranquilli" e "cinque, sei periodi di varianza", non chiari.

- Il processo MA si rappresenta in modo equivalente come funzione di $y_t$ rispetto a tutto il passato fino all'infinito; i modelli MA sono interessanti ma, dal punto di vista operativo, casi particolari.

> [!question] Da verificare: la trascrizione riporta "ricordandovi che ogni volta che per rappresentare il processo MA come una sequenza di" e "A un certo punto l'infinito deve servire a più, però prova zero, ma giustifica il fatto che il varianza è abbastanza regolare".

## Il modello autoregressivo del primo ordine

- Il modello probabilmente più utile, almeno come benchmark in statistica, è l'autoregressivo del primo ordine, in cui il lag presente e passato viene escluso.

> [!question] Da verificare: la trascrizione riporta "per la varianza vista" e "il lag presente e passato viene escluso", non chiari.

- È un modello molto standard e il più semplice, perché la relazione tra presente e passato dipende solo dal passato; di solito funziona piuttosto bene per fare previsioni.
- L'idea è rendere esplicita la dipendenza temporale, stabile, usando l'inerzia del modello; l'errore è uno shock.

> [!question] Da verificare: la trascrizione riporta "per quel altro programma", "ed è difficile in questo modo" e "La volatilità del parametro è stabile", non chiari.

### Un'interpretazione economica: la banca centrale e il target

- Interpretazione economica: un problema macro in cui la banca centrale definisce i target (inflazione, tasso di interesse, tasso di disoccupazione).
- Per l'inflazione il target delle banche centrali delle economie avanzate è il 2%, deciso dal 2012; se l'inflazione è molto più grande (forse 5%), la banca vuole tornare al 2% con i tassi di interesse.
- Passare dal 5% al 2% richiede uno shock brutale, con ripercussioni devastanti sul sistema economico.

> [!question] Da verificare: la trascrizione riporta "quindi vorrà i tassi di interesse" e "perché quello che non piace, quello lì sono gli stessi", non chiari.

- L'idea è andare al 2% in modo regolare, adattando il target: da 5% a 4,8, poi 4,6, non una funzione a scalino.
- Con un modello autoregressivo, il tasso di interesse $i$ al tempo $t$ dipende dal tasso vecchio più una componente che dipende dallo spostamento dell'osservazione di ieri rispetto al target $\rho^*$, un numero prefissato dalla banca centrale (2%); l'obiettivo è che la serie converga a $\rho^*$.

> [!question] Da verificare: la trascrizione riporta "come la banca ritorna al target istantaneo", mentre il discorso è graduale.

- È un modello autoregressivo del primo ordine: con $i_t$ e $i_{t-1}$, l'intercetta è $\lambda$ per target (la costante, alfa) e il coefficiente di $i_{t-1}$ è uno meno $\lambda$, che si chiama beta.

> [!question] Da verificare: la trascrizione riporta "una costante che l'abbiamo alfa", forse "che chiamiamo alfa", e "coefficiente di t meno uno", scritto $i_{t-1}$.

### La convergenza al target

- La dinamica è usata anche in applicazioni macroeconomiche: la traiettoria del tasso di interesse converge al target ma non in modo brutale; è solo algebra, non serve saperla.
- Portando $i_{t-1}$ a sinistra, il modello è equivalente a uno in cui la variazione di $i$ è funzione della deviazione dal target, pesata per $\lambda$ minore di uno: dipende da quanto si era distanti ieri dal target.

> [!question] Da verificare: la trascrizione riporta "la nuova regressore" e "e lascio al succettorio", non chiari.

- $\Delta i_{t+1}$ è uguale a uno meno $\lambda$ $\Delta i_t$, la variazione osservata nel periodo precedente.
- La differenza tra $t+2$ e $t+1$ si scrive con la stessa ricorsione, regola a catena: la variazione in due periodi è uno meno lambda alla seconda per il gap iniziale.
- Iterando $m$ volte, $\Delta i_{t+m}$ ha uno meno lambda alla $m$ per il gap iniziale; a un orizzonte di $h$ periodi è uno meno lambda elevato alla $h$ per la variazione iniziale.
- Poiché lambda è minore di uno, a orizzonti lunghi quella quantità tende a zero: i tassi non si muovono più, quindi $\lambda$ per il target meno $i_{t+h-1}$ deve essere zero e i tassi convergono.
- ==Quindi ho costruito una ricorsione che mi obbliga i tassi di interesse a collassare sul target.==

> [!question] Da verificare: la trascrizione riporta "e solo elevo ad h", forse "e lo elevo ad h".

- La convergenza avviene in $h$ periodi, tanti o pochi, non in modo brutale; il valore di lambda dice quanto tempo ci vuole: se lambda è molto grande ci vuole un sacco di tempo, se è molto piccolo pochissimo.
- Stimare lambda sarà un problema; il modello potrebbe servire a una banca centrale per tornare all'equilibrio desiderato (non si va dal 10% al 3% in poco tempo).
- Domani si guardano alcune proprietà e si chiude la parte sui modelli lineari, poi si ragiona di più sui tassi.

> [!question] Da verificare: la trascrizione riporta "se lambda è molto grande vuol dire che ci vuole un sacco di tempo per convergere; se lambda è molto piccolo ci metto pochissimo", senso opposto a "uno meno lambda elevato alla h".

> [!question] Da verificare: la trascrizione riporta "poi dobbiamo portare a ragionare di più sui tassi", non chiaro.
