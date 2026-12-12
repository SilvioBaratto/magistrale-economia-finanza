---
corso: Econometria
data: 2026-12-10
fonte: Audio/econometria/econometria_2026-12-10.txt
tipo: appunti-sintetici
tags: [appunti-sintetici, econometria]
revisione: sintesi a punti degli appunti della stessa lezione
---

# Break strutturali, random walk e test di Dickey-Fuller

## Stazionarietà: che cosa vedremo oggi

- Oggi si continua sulla stazionarietà, anche in senso generale, con test specifici per verificarla.

> [!question] Da verificare: la trascrizione riporta "Parleremo della pratica, … sulla sua …"; frase monca, non si completa.

- Quando si pensa alla stazionarietà, la relazione tra due variabili non ha più un parametro costante e con un unico parametro si stima una miscela di effetti non necessariamente quello che interessa.
- I momenti dei dati non hanno una corrispondenza uno a uno col parametro del modello: vale per la media marginale, la varianza, la correlazione tra due variabili.

> [!question] Da verificare: la trascrizione riporta "quando si pensa alla stazionarietà"; dal contesto probabilmente "quando manca la stazionarietà".

## Lezioni extra di esercitazione

- Il 17 e 18 ci sono lezioni extra di sole esercitazioni, durante l'orario delle giornate di recupero; non è obbligatorio, ma può essere utile.
- Alcune esercitazioni anche martedì prossimo: oggi si va avanti sulla stazionarietà, poi si chiude con l'ultimo argomento.

> [!question] Da verificare: la trascrizione riporta "Sono Ander." e altre frasi monche, non si completano.

## Break strutturali

- Il break strutturale si ha quando un parametro, in un istante preciso, cambia in maniera drammatica, cioè significativa.
- Succede perché i dati, soprattutto macroeconomici, si osservano su intervalli molto lunghi: il crash di ottobre dell'87, il crash del '29 in borsa, il crollo del '70.
- Cambia la dinamica congiunta delle variabili e quindi il parametro che le lega dal prima al dopo.
- Senza tenerne conto la regressione stima una media dei due effetti, prima e dopo, non soddisfacente; conviene dividere il campione in due parti e fare analisi separate.
- Ci possono essere più break in una serie di cent'anni; il COVID può avere un impatto sistematico da quel momento in poi.

> [!question] Da verificare: la trascrizione riporta "tante cose da adeguare mondiali al ... COVID"; restano solo le parole chiare.

### Il test di Chow

- Il trucco inventato da Chow permette di vedere statisticamente se i parametri sono cambiati dal prima al dopo.

> [!question] Da verificare: la trascrizione riporta "Tsao"; la slide 66 riporta "il test di Chow" e si adotta questa forma.

- Si prende un modello qualsiasi (il docente un modello a ritardi distribuiti) con parametri alfa, β1, $\delta_0$, $\delta_1$ e ci si chiede se sono rimasti costanti prima e dopo una data.

> [!question] Da verificare: la trascrizione riporta "alpha, beta uno, theta zero, delta uno"; la slide 65 riporta β0, β1, $\delta_0$, $\delta_1$: si adottano β1, $\delta_0$, $\delta_1$ e "alfa" per la costante. Resta fuori una frase non leggibile.

- Si costruisce una dummy che vale zero prima della data tau (per esempio aprile '98) e uno successivamente; il modello è l'originale più lo stesso modello moltiplicato per la dummy, con parametri diversi.

> [!question] Da verificare: la trascrizione riporta "una variabile dummy che ho chiamato tau"; la slide 66 riporta D_t($\tau$), 0 per t ≤ $\tau$ e 1 per t > $\tau$, ma non basta a stabilire che cosa abbia detto il docente.

- Se i parametri della seconda riga sono tutti zero, la dummy non ha effetto e i parametri non sono cambiati.
- Prima del break la regressione ha parametri alfa, β1, $\delta_0$, $\delta_1$; dopo, gli stessi shiftati rispetto a gamma0, gamma1, gamma2, gamma3 rispettivamente.
- Se tutti i gamma sono zero non c'è stato un break; se almeno uno è diverso da zero un effetto marginale è cambiato, i parametri non sono stabili e probabilmente si violano le condizioni di stabilità, in media per esempio.

> [!question] Da verificare: la trascrizione riporta "alpha, beta1, beta0, beta2"; le slide 65 e 67 riportano β0, β1, $\delta_0$, $\delta_1$ più $\gamma_0$, $\gamma_1$, $\gamma_2$, $\gamma_3$: si adottano queste forme, con "alfa" per la costante.

- Il test: si identifica una data, si costruisce la dummy, si costruisce la regressione completa e si fa un test F sui parametri aggiuntivi.
- Se il test ha un valore piccolo e quindi ==il p-value del test è potenzialmente grande, è un test F, ricordatevi, allora vuol dire che il break non c'è stato== perché le variazioni di parametro non sono significativamente diverse da zero.
- Se il test ha valori alti almeno un parametro è diverso da zero: è un test F sulla regressione.

### Esempio: il CAPM di Exelon

- CAPM per un asset dello Standard & Poor's 500, stimando il beta con una regressione standard sui rendimenti.
- Nei prezzi Exelon fino al '98 la serie è abbastanza stabile, poi ha un incremento notevole intorno all'inizio del '98, con cambio di pendenza.
- Le serie hanno una componente tendenziale: si calcolano i rendimenti, variazioni percentuali, cioè la differenza dei logaritmi dei prezzi.

> [!question] Da verificare: la trascrizione riporta "in Excel" e "prezzi di Nasdaq"; la slide 69 riporta Exelon e S&P 500, ma non basta a scioglierli.

- Nel menu Aggiungi, differenze logaritmiche delle variabili selezionate, per Exelon e per l'indice: due serie di rendimenti.
- ==ricordatevi che tipicamente la variabile dipendente sono i rendimenti==; gli extra rendimenti cambiano poco dal punto di vista numerico.
- Il modello regredisce i rendimenti di Exelon su quelli di Standard & Poor's; non si spiega come si fanno "quelle serie storiche" per mancanza di tempo, ma risolvono eteroschedasticità e potenziale autocorrelazione degli epsilon.

> [!question] Da verificare: la trascrizione riporta "Excel", "Exor" ed "Exxon" per il titolo; la slide 69 riporta Exelon e si adotta questa forma.

- Il beta è zero, con livello del 93% del test di significatività: numero strano, perché non ci sarebbe correlazione con il mercato.
- O il beta è zero, oppure è cambiato nel tempo e mediando i due beta si trova qualcosa senza significato; il test permette di vedere se è cambiato.

*(slide 70)*

- Secondo i giornali dell'epoca, ad aprile '98 una turbolenza finanziaria ha cambiato le relazioni tra Exelon e il mercato.

> [!question] Da verificare: la trascrizione riporta "secondo le scelte giornali dell'epoca"; passaggio poco leggibile, restano le parti chiare.

- Dall'output della regressione, opzione Chow test strutturale: si indica aprile '98 e Gretl genera la dummy, 0 prima di aprile '98 e 1 da aprile '98 in poi.
- Split dummy, coefficiente della dummy che modifica la costante, è statisticamente significativo; il coefficiente di gap, del prodotto tra dummy e rendimento di Standard & Poor's 500, è statisticamente significativo.
- Il test F congiunto su gamma0 e gamma1, ultime due righe della tabella, ha p-value circa 0.

> [!question] Da verificare: la trascrizione riporta "l'approssimazione per chi sufficientemente grande"; passaggio non leggibile (forse chi quadro).

- Si rifiuta l'ipotesi nulla: almeno uno dei parametri ha modificato la relazione tra le variabili prima e dopo, e ad aprile '98 la società ha avuto un cambio di relazione rispetto al portafoglio di mercato approssimato dallo Standard & Poor's.

> [!question] Da verificare: la trascrizione riporta "quello che dicevo sul box di Giurna"; non leggibile, non compare.

- Split dummy (0 prima, 1 dopo) modifica l'intercetta del modello originale; split time coefficient, del prodotto tra dummy e rendimento di Standard & Poor's 500, modifica il beta.
- Il beta prima di aprile '98 è 0,58; post break è 0,58 meno 1,06, più o meno meno 0,5; la media dei due viene più o meno zero.
- Il coefficiente d'intercetta, l'alfa di Jensen, è significativo: è cambiato nel tempo, come il beta del portafoglio.

> [!question] Da verificare: la trascrizione riporta "quel coefficiente delta 1 che avevo definito nel..."; la slide 66 riporta $\gamma_0$, $\gamma_1$, $\gamma_2$, $\gamma_3$ e si riporta ciò che ha detto il docente.

- Per l'analisi separata si usano i dati da gennaio '91 fino a marzo '98, il mese prima del break atteso; ridurre il campione non cancella niente.

> [!question] Da verificare: il docente dice "gennaio '91"; la slide 72 riporta 1991:02-1998:03, cioè da febbraio 1991; si riporta ciò che ha detto il docente.

- Nel primo periodo il beta è positivo e significativo: più o meno ha senso.

*(slide 72)*

- Da aprile '98 a dicembre 2000 il beta è meno 0,5 invece che meno 0,48, magnitudine simile ma segno inverso, significativo al livello del 2%.
- Il beta è cambiato di unità, tantissimo: la relazione è cambiata in modo statisticamente significativo, con implicazioni finanziarie ed economiche, perché un beta positivo o negativo è importante per il portafoglio.

*(slide 73)*

> [!question] Da verificare: la trascrizione riporta "meno 0,5 invece che meno 0,48" e "Il livello è del 2%"; la slide 73 riporta -0.483655 con p-value 0.15079 e β non significativo; si riporta ciò che ha detto il docente e il dubbio resta aperto.

- ==non è detto che il coefficiente che stimo abbia un senso, perché potrebbe essere cambiato nel tempo==: è il primo punto; il secondo riguarda il test di Chow, abbastanza facile.

> [!question] Da verificare: la trascrizione chiude con "una regressione sia stata effettuata nel …" e riapre con "della data."; frase monca.

### Data del break sconosciuta

- Non sempre si sa la data del break, quindi non si definisce il tau della dummy.
- Soluzione artigianale: il test di Chow per ogni data tra la prima e l'ultima osservazione; con 100 osservazioni, tolte le ultime dieci e un po' di osservazioni prima e dopo, restano 70 possibili date, 70 test di Chow, di cui si prende il massimo.
- Se il massimo è molto grande, superiore alla soglia di significatività, almeno un break c'è stato (ce ne può essere più di uno), perché il test di Chow è una statistica F; se è molto piccolo non c'è stato un break neanche nel caso peggiore.
- La distribuzione del massimo non è F e non è neanche un t quadrato; Quandt ne ha trovato un'approssimazione, quindi i p-value sono approssimati e la soglia è diversa da quella del test F. Non è che vuol dire che potete prendere, per fare un test del genere, … anche adesso potete farvi 200 test di Chow, guardarvi i p-value e poi decidere. Cioè, è molto meglio che quello fatto manualmente, è solo più definitivo.

> [!question] Da verificare: la trascrizione riporta "Se ne calcolo 80" dopo aver parlato di 70 date; le slide non risolvono il numero.

- Si stima il modello originale e dal menu Test si sceglie il test QLR, di Quandt, il massimo del test strutturale: calcola tutti i test di Chow dal primo giorno all'ultimo.
- Il picco è intorno ad aprile '98, dove c'è il massimo; il p-value dice che ad aprile '98 c'è stato un break, trovato senza saperlo a priori. Probabilmente anche a maggio '98 il valore è molto alto.

*(slide 71)*

> [!question] Da verificare: la trascrizione riporta "test ULR, super-quant"; le slide 68 e 71 riportano "QLR" e "Quandt" e si adottano.

- Con tanti picchi grandi, per esempio uno all'inizio e uno alla fine, si spezza in sottocampioni e si calcola il beta in ciascuno per vedere se i parametri sono stabili; senza accorgersi dei break si stima un misto di effetti senza senso.
- ==Quando studiate un modello di regressione, quando fate serie storica, fate sempre un'analisi per vedere se i parametri sono stabili o meno.==

> [!question] Da verificare: la trascrizione riporta "né per descrivere dentro, dentro questi post..."; passaggio non leggibile, non compare.

## Trend deterministico e trend stocastico

- Il break, cioè i cambi della media, è una causa di non stazionarietà facile da pensare; altre forme sono più sottili e hanno conseguenze sulla capacità di fare inferenza.
- Dipendono soprattutto dalla potenziale presenza di trend nei dati, che crea un problema operativo in un modello di regressione classico.

> [!question] Da verificare: la trascrizione riporta "mentre prestrutturale, proprio perché è una stazione più vivo"; resta solo il resto della frase.

- I trend sono di due tipi: il deterministico, un problema finto, e lo stocastico, una particolarità interessante che potrebbe invalidare …

> [!question] Da verificare: la trascrizione riporta "potrebbe invalidare."; frase monca.

### Il trend deterministico

- È una serie stabile intorno a una funzione del tempo, una retta per esempio: la linea verde oscilla intorno alla retta rossa, il trend deterministico.

> [!question] Da verificare: la trascrizione riporta "della lira verde" (si legge "linea verde"); la slide 102 non basta a stabilire che sia quella mostrata in aula, quindi nessuna figura.

- La serie è stazionaria intorno al trend, ma la media marginale cresce nel tempo; tolto il trend resta una serie stabile, per esempio un AR di ordine due o tre.
- Il valore del trend è esatto a ogni data, quindi prevedibile: a marzo 2020 è 12,7, non è una stima. Cambia la media marginale.

> [!question] Da verificare: la trascrizione riporta "serve con stazionarietà, serve con stabilità"; dal contesto probabilmente il trend è in contrasto con la stazionarietà.

- Un altro esempio è una parabola perturbata da un disturbo: funzione prevedibile del tempo più shock imprevisto.

![Slide 75](../assets/econ-06/fig19.png)

- Stimato il trend, la componente stocastica è un white noise, inseribile nel modello di regressione classico.

> [!question] Da verificare: la trascrizione riporta "che solo non essere scordato dal punto di vista della statistica"; non leggibile.

- Stimare alfa zero, alfa uno, alfa due è semplice con i minimi quadrati; il grafico non sembra stabile, come quello stocastico. I trend stocastici sono particolarmente frequenti in applicazioni economiche.

> [!question] Da verificare: la trascrizione riporta "tre stocastici" (nel testo "i trend stocastici", lettura non confermata); un passaggio non leggibile non compare.

### Il trend stocastico

- Il trend stocastico è più interessante dal punto di vista economico: l'inerzia è estremamente persistente e dipende dagli shock passati, che si cumulano.
- Nella rappresentazione MA infinita gli shock più vecchi non hanno peso decrescente: quello di cent'anni fa pesa come quello di ieri; il trend è guidato dal passato e non è stabile.
- I modelli per trend stocastico sono AR(1) con coefficiente autoregressivo esattamente uguale a uno.

> [!question] Da verificare: la trascrizione riporta "Se io una rappresentazione MA è finito" (si legge "infinita", ipotesi non confermata dalle slide).

- Il random walk è un caso speciale di AR(1); per la stazionarietà dell'AR(1) si era fatta un'ipotesi in più sul beta, che garantiva media costante, varianza costante e dipendenza solo dai ritardi.

> [!question] Da verificare: la trascrizione riporta sul beta "fosse negativo"; la slide 63 riporta |β1| < 1 e si riporta ciò che ha detto il docente.

- La serie dei prezzi mensili di Standard & Poor's cresce sistematicamente per cinque anni, si stabilizza per qualche anno, poi cresce ancora: il trend è cambiato nel tempo e non è descrivibile da una funzione deterministica.
- Il random walk in finanza fa riferimento alla teoria dei mercati efficienti: la migliore previsione del prezzo è il prezzo precedente, a meno di uno shock white noise non prevedibile.
- Perché non sia stazionario sarà chiaro fra un attimo.

> [!question] Da verificare: la trascrizione riporta "Descrivere del traiettorio non stazionario" e "la mia previsione sarà..."; passaggi monchi, restano le parti chiare.

### L'autocorrelogramma del random walk

- Nei dati simulati la serie è stabile, poi decresce, poi cresce: forte irregolarità e oscillazioni enormi che aumentano nel tempo.
- L'autocorrelazione a 50 ritardi è praticamente uguale a uno; la parziale è significativa solo al primo ritardo: un AR(1) non stazionario, perché non c'è calo regolare e l'autocorrelazione rimane ancorata a uno.
- Il piccolissimo calo dipende dal metodo di stima: al ritardo uno si usano 199 osservazioni, a 200 ritardi si buttano le prime 200 e si hanno 800 osservazioni.

> [!question] Da verificare: la trascrizione riporta "utilizzate 199 osservazioni" e "avete 800"; i numeri non sono coerenti e si riportano come detti.

- Un tale autocorrelogramma fa pensare a un random walk, un AR(1), con un'unica barretta.
- Esempio reale: Standard & Poor's 500 giornaliero dal 1970 al 2007; con menu Variabile, Correlogramma, 400 ritardi (circa due anni), la dipendenza è pesantemente significativa fino al 400 e oltre; il calo è fisiologico.

### Perché il random walk non è stazionario

- Con $Y_t = Y_{t-1} + \epsilon_t$ la varianza è $\mathrm{Var}(Y_t) = \mathrm{Var}(Y_{t-1}) + \sigma^2$: la stazionarietà richiede varianze uguali, ma non è possibile, a meno che rho sia uguale a zero.

> [!question] Da verificare: la trascrizione riporta "da dove viene la nostra stazionarietà" (probabilmente "non stazionarietà"); la slide 80 riporta che l'uguaglianza vale solo se Var($\epsilon$t) = 0, impossibile poiché Var($\epsilon$t) = σ².

- Se il moto comincia il giorno 1, y1 è epsilon 1; al giorno 2 si osserva la somma di epsilon 1 e epsilon 2.

> [!question] Da verificare: la trascrizione riporta "quando io premo a terra"; passaggio non leggibile.

- Oggi si osserva la somma di tutti gli shock passati, tutti con lo stesso peso: un MA; questa somma si chiama trend stocastico, generato dal cumularsi di incertezza.
- La serie sale, si stabilizza, scende perché il trend è guidato da shock stocastici, cioè un numero sufficiente di previsti che vanno in un'unica direzione per un certo periodo.

> [!question] Da verificare: la trascrizione riporta "un numero sufficiente di previsti" (probabilmente "imprevisti"); un altro passaggio non è leggibile.

- La varianza di Yt, con processo che comincia dal giorno 1, è quella di una somma di shock indipendenti con varianza costante, e si accumula: domani, Yt+1, la varianza sarà t più uno al quadrato, più sigma quadro, che vuol dire t più uno per sigma quadro.
- Il primo giorno la varianza è sigma quadro, il secondo due volte, il terzo tre volte: il processo si disperde, la varianza non è costante e il random walk è il tipico processo non stazionario.

*(slide 81)*

> [!question] Da verificare: la trascrizione riporta "t+1 al quadrato, più sigma quadro, che vuol dire t+1 per sigma quadro"; i membri non coincidono e la slide 81 riporta Var(Yt) = tσ². Si riporta ciò che ha detto il docente.

### Il random walk con drift

- Esclusa la costante, la media di Yt è la media di una somma di zeri e il processo sta intorno a zero; con alfa, anziché $Y_t = Y_{t-1} + u_t$, ci si aspetterebbe una serie stabile intorno ad alfa.
- Ma Y1 è alfa più epsilon 1; Y2 è 2 alfa più epsilon 1 più epsilon 2; Y3 è 3 volte alfa più epsilon 1 più epsilon 2 più epsilon 3; in generale Yt è t volte 3 alfa più la somma per j che va da 1 a t degli epsilon j.

*(slide 82)*

> [!question] Da verificare: la trascrizione usa "x" al posto di Y; la slide 82 riporta β0 t + Y0 + somma degli ε, quindi il "3" non compare e si legge "t volte alfa"; nel testo si lascia "t volte 3 alfa" come detto.

- Questo è il solito trend stocastico più la componente di drift, indotta dalla dinamica stocastica tramite la costante nel random walk.
- ==Quindi, se aggiungo un parametro intercetta a un random walk, non è che semplicemente lo alzo di alfa, lo abbasso di alfa.== Si introduce una componente tendenziale non deterministica, sottoprodotto del processo stocastico: è il random walk con drift, processo non stazionario interessante dal punto di vista empirico.

> [!question] Da verificare: la trascrizione riporta "Mi dà definition trend" e "lo abbasso di alfa, seconda carta, se ho capito"; si omettono i frammenti non leggibili.

- Nel grafico simulato c'è una tendenza unica e dominante, il drift, con oscillazioni non stazionarie attorno e più marcate.

![Slide 83](../assets/econ-06/fig23.png)

- L'autocorrelogramma avrebbe più o meno la stessa struttura.

> [!question] Da verificare: la trascrizione riporta "È una componente, la parte sopra, di una componente autoregressiva"; non leggibile, non compare.

### Regressione spuria

- Con dati random walk le stime funzionano forse bene, ma non esistono tabelle dei limiti centrali per questi dati: non vale il teorema dei limiti centrali, usato per la statistica t e la sua distribuzione, e la legge dei grandi numeri forse sì, ma va controllato.
- Se i dati sono random walk i test di ipotesi non si possono fare.

> [!question] Da verificare: la trascrizione riporta "Quindi tutti i test vanno, test ipotesi vanno"; passaggi monchi, non si completano.

- Esempio: due random walk indipendenti simulati su due computer diversi, y e x, senza legame; regredendo y su x ci si aspetta beta uguale a zero, perché con dati indipendenti la correlazione è zero.

> [!question] Da verificare: la trascrizione riporta "una y e una y1" (nel testo "una y e una x") e "dati semi-indipendenti", frase omessa.

- Le serie sembrano vicine solo perché partono da zero. Il coefficiente è meno 0,89, standard error 0,04, intervallo di confidenza tra meno 0,98 e meno 0,82.
- La statistica esclude lo zero, ma a priori si sa che il coefficiente è zero: il software usa l'inferenza basata su Gauss e sul test t, ma con dati non stazionari il p-value basato sulla normale o sulla t non funziona più.

> [!question] Da verificare: la trascrizione riporta "o, diciamo, che non devono essere stazionari" (probabilmente "devono essere stazionari"); la slide 88 riporta per un altro esempio simulato -0.792102 con errore standard 0.0829947 e non si allinea.

- Con dati non stazionari la distribuzione della statistica t è una di queste due curve.

![Slide 85](../assets/econ-06/fig24.png)

- La verdina è la normale 0,1, usata per il p-value in un test standard: il software ha rifiutato l'ipotesi nulla basandosi su di essa. Con dati non stazionari la distribuzione è la rossa, per niente normale, simulata stimando migliaia di volte su migliaia di campioni indipendenti.
- Con i valori critici della rossa la statistica t cade nella pancia della distribuzione: non si rifiuta, che è la decisione corretta; con le tavole verdi si sbaglia.

> [!question] Da verificare: la trascrizione riporta "Ha preso la curva 2" (probabilmente la verde), "Non potete rifiutare sulla base della curva rossa meno 11" e "Qua non rifiuteremo mai troppo spesso"; poco leggibili.

- Si chiama regressione spuria: i minimi quadrati stimano bene i coefficienti, si mostra che è consistente, ma non si conosce la distribuzione della statistica t perché non vale il teorema del limite centrale.
- Le decisioni su significatività sono sistematicamente sbagliate: le code della t sono le rosse, quindi intervalli di confidenza e valori critici devono essere molto più grandi; l'inferenza diventa impossibile.
- ==Quindi, se avete dati non stazionari, non va bene per la regressione==, tranne nel caso particolare dell'ultima lezione, il regalo di fine anno, la cointegrazione.
- Grandi numeri e limite centrale funzionano solo con dati abbastanza stabili; nella non stazionarietà la statistica classica non funziona ed è tutta diversa, senza entrare nei dettagli.

> [!question] Da verificare: la trascrizione riporta "In generale bisogna avere qualcosa di più della stazionarietà... è il caso limite"; poco leggibile, si riporta come nel parlato.

### Come trattare i dati non stazionari

- Se i dati di input di una regressione sono random walk, si trasformano: i prezzi sono approssimabili da un random walk, ma si guardano i rendimenti.
- Se $Y_t = Y_{t-1} + \epsilon_t$, le variazioni $Y_t - Y_{t-1}$ sono epsilon t, abbastanza regolari, più o meno white noise.

> [!question] Da verificare: la trascrizione riporta "guai noise" (si legge "white noise") e "con una sequenza algebricamente correlata"; una frase finale è omessa.

## Verifica della non stazionarietà

- Serve una procedura per dire se i dati sono stazionari; si mostra il modello più classico per decidere se una serie è assimilabile a un random walk.
- Se lo è, i dati non vanno in una regressione; se si rifiuta la non stazionarietà, vanno senza problema.
- Sono test preliminari sulla natura dei dati: se non sono stabili si trasformano, per esempio con differenze.

### Il test di Dickey-Fuller

- Si parte dal modello benchmark, l'autoregressivo del primo ordine: se beta è minore di uno il processo è stazionario; se beta è esattamente uguale a uno è un random walk non stazionario.
- Si stima beta 1 e si testa se è uguale a 1: se uguale, random walk; se minore, processo stazionario, perché un AR(1) con beta minore di 1 è stazionario. È il test di Dickey-Fuller.

*(slide 93)*

- Si testa l'uguaglianza contro un'alternativa sinistra, perché interessa non stazionarietà contro stazionarietà.

> [!question] Da verificare: la trascrizione riporta "contro un'alternativa che è l'eteroschedasticità"; la slide 93 riporta H0: β1 = 1 contro H1: β1 < 1; si omette "che è l'eteroschedasticità".

- Un test ipotizza vera la nulla, calcola la distribuzione della statistica t sotto la nulla e vede la distanza dell'osservazione; finora si basava su grandi numeri e limite centrale, con t asintoticamente normale.
- Sotto la nulla beta uno è uguale a uno e non vale la legge dei grandi numeri: non si possono usare i valori critici della normale né un test bilaterale a sinistra basato su normale o t, perché la statistica t non è né normale né t di Student.

> [!question] Da verificare: la trascrizione riporta "test bilaterale a sinistra"; la slide 98 riporta l'alternativa unilaterale (H1: $\delta$ < 0); si riporta ciò che ha detto il docente.

### Valori critici del test

- Dickey e Fuller hanno dimostrato come calcolare i valori critici del test t sotto la nulla: la normale non funziona.
- Il valore critico dipende dal modello usato per il test, per esempio con la costante o senza; la verde è la normale 0,1, valida sotto l'alternativa.

> [!question] Da verificare: la trascrizione riporta "i Fisher" e "di Keefler"; la slide 93 riporta il test di Dickey-Fuller e si adotta "Dickey e Fuller". Resta fuori "per fortuna c'è quello che...".

![Slide 96](../assets/econ-06/fig26.png)

- Senza intercetta, y uguale a beta x, la t per beta uguale a uno contro beta minore di uno ha distribuzione più o meno la rossa, con un valore critico al 95% diverso da quello della normale.
- Il docente dice: "Questo numero qua dovrebbe essere meno 2,85, no, meno … Alla normale meno 1,64, meno 1,95 è questo punto qua."

> [!question] Da verificare: la slide 96 riporta al 5% -1.64 per la normale, -1.95 per il DF senza drift e -2.85 per il DF con drift; si riportano i numeri come detti e si omette "si è molto vicina al 90%".

- Con l'intercetta la distribuzione è la blu e il valore critico si sposta; il software usa la rossa o la blu secondo il modello scelto; ci sono altre casistiche.
- La normalità vale solo se i dati sono stazionari: non si possono usare i valori critici della normale. Se la statistica di Dickey-Fuller è minore del valore critico prescelto, è più probabile l'alternativa: beta minore di 1, processo stazionario.

> [!question] Da verificare: la trascrizione riporta "la curva 2 e la curva rossa" (probabilmente la blu) e "il valore onore"; passaggi omessi o lasciati monchi.

- Se non si rifiuta la nulla, beta uguale a 1, i dati probabilmente sono non stazionari e, a meno di un caso eccezionale, non si mettono in una regressione: prima si fa questo test.
- I valori critici cambiano con l'input: costante o no; con la componente di trend serve più struttura e le distribuzioni sono più spostate a sinistra; il computer lo gestisce, restano piccole scelte a monte.
- ==se avete dati non stazionari, se l'ipotesi nulla, che nei test assumo sia vera, allora la normale non la posso utilizzare==: servono la rossa, la blu o altre, secondo la componente deterministica del modello.

> [!question] Da verificare: la trascrizione riporta "componente di train" (si legge "trend") e "se l'ipotesi nulla è che i test assumo sia vera" (lieve aggiustamento); "devo utilizzare ..." resta monco.

- Dickey e Fuller hanno trovato i valori critici per tutte queste distribuzioni, senza definirle in maniera esatta, il che basta in pratica.
- Il modello di base ha epsilon incorrelati, e valgono le curve rosse e blu; con errori autocorrelati, per una componente media mobile, salta tutto, ma si risolverà.
- Spesso il test non si calcola su questa regressione: se lo mettete nella regressione alfa, avete la curva rossa; se lo mettete, avete la curva blu; è una scelta vostra. Gli shock incorrelati possono essere restrittivi per le serie storiche.

> [!question] Da verificare: la trascrizione riporta "se voi lo mettete nella regressione alfa, avete la curva rossa; se lo mettete, avete la curva blu"; la slide 96 riporta i casi β0 = 0 (DF) e β0 $\neq$ 0 (DF con drift); si riporta ciò che ha detto il docente.

### La regressione equivalente in differenze

- Da $Y_t = \alpha + \beta Y_{t-1} + u_t$, sottraendo $Y_{t-1}$ a destra e a sinistra, la dipendente è la variazione della y, data da alfa più beta meno uno: la stessa regressione.
- I software calcolano questa per intuitività, non per motivo tecnico: sotto la nulla beta è uno, quindi il coefficiente deve essere zero, e il test diventa di significatività.
- Chiamato delta quel coefficiente: sotto la nulla delta uguale a zero, cioè beta uguale a uno, contro l'alternativa delta minore di zero; da un lato la stazionarietà, dall'altro il random walk.
- Anche qui si entra nel caso di prima, con diverse distribuzioni di probabilità.

*(slide 94)*

> [!question] Da verificare: la trascrizione usa "x" al posto di Y; la slide 94 riporta ΔYt = β0 + $\delta$Yt−1 + $\epsilon$t con $\delta$ = β1 − 1. "la distribuzione è gaussiana" è forse "non è gaussiana": la slide 94 riporta che la distribuzione asintotica non è una Normale standard.

- Ogni regressione dà una distribuzione diversa della statistica t e i valori critici vanno selezionati: si vorrebbe il modello più sensato per i dati, per usare la distribuzione che meglio li approssima.
- Domani si comincia a fare un po' di esercizi anche pratici.

> [!question] Da verificare: la trascrizione riporta "un fucile di raccordo" e "sulla spazialità, non spazialità" (si legge "stazionarietà, non stazionarietà"); la ripetizione del passaggio sulla regressione spuria non si riporta due volte.

### Quando gli errori sono autocorrelati

- ==una delle ipotesi che fanno Dickey-Fuller, che poi calcolano la curva blu e la curva rossa, è che gli errori sono incorrelati==; ma non è detto.
- Il test suppone un AR(1), un modello piccolo; se i dati sono non stazionari ma generati da un AR(2), il modello è alfa più gamma zero più gamma uno y t meno uno più gamma due y t meno due.

> [!question] Da verificare: la trascrizione riporta "la prova" (si legge "la cosa"); la slide 99 riporta per l'AR(2) Yt = $\phi_1$ Yt−1 + $\phi_2$ Yt−2 + $\epsilon$t, senza costante.

- Il test parte da $Y_t = \alpha + \beta Y_{t-1} + u_t$: con un AR(2), y t meno due finisce nell'errore, quindi u t è epsilon t più gamma due y t meno due.
- Quella parte è una serie legata a y, quindi u non è incorrelata: si introduce autocorrelazione nell'errore, la teoria di Dickey-Fuller non funziona più e le curve blu e rossa non valgono.
- Con una dipendenza più lunga di quella dell'AR(1), l'errore contiene l'epsilon persistente: se il processo è autocorrelato, lo è anche l'errore.

> [!question] Da verificare: la trascrizione riporta "che poi le mode legata a y" (nel testo "è legata a y") e "la U1 e la U2 e la U3"; poco leggibili.

### Il test di Dickey-Fuller aumentato

- I software usano il test di Dickey-Fuller aumentato: se il modello di partenza è troppo piccolo, si aggiungono regressori per estrarre da u le informazioni che dipendono da y.
- Alla regressione del test standard, che stima delta, si aggiungono come regressori la variabile dipendente in differenze a un certo ritardo; si dimostra analiticamente con l'AR(2): è solo un problema di aggiungere e togliere roba dall'equazione.

*(slide 99)*

- Si mantiene la parte standard, che dipende da y t meno uno, più i lag della variabile dipendente: variabili di controllo che tolgono dall'errore le informazioni che dipendono da y e lo rendono sostanzialmente incorrelato, dentro la media condizionale.
- Il test aumentato si basa su un test di significatività del coefficiente delta.

*(slide 98)*

> [!question] Da verificare: la trascrizione riporta "dipendere da x" (nel testo "da y") e "quel modello R2"; la slide 99 riporta l'esempio AR(2) e si adotta "AR(2)".

- I ritardi li sceglie il computer: si indica il massimo, 10 o 15 tipicamente, e con la model selection si elimina ciò che non serve, fino a che il residuo è più o meno una sequenza correlata e l'autocorrelogramma è non significativo nel suo complesso.
- I dati non sono un AR(1) ma un AR(2), un AR(3), un AR(50), un ARMA: si tolgono informazioni dall'errore, si definisce meglio la media condizionale, si mantiene la parte random walk e si ripulisce l'errore da effetti non desiderati.

> [!question] Da verificare: la trascrizione riporta "più o meno correlata" (probabilmente "incorrelata"), "un R1... un'arma" (si legge AR(1)... ARMA) e "ho ripetuto l'errore" (si legge "ripulito").

- Domani si conclude questa parte, penso in tre quarti d'ora, con esempi pratici; martedì prossimo, nella prima ora delle due ore, si farà …

> [!question] Da verificare: la trascrizione riporta "nella prima ora della prima due ore faremo ... e faremo ... completo"; il programma di martedì non si ricostruisce.
