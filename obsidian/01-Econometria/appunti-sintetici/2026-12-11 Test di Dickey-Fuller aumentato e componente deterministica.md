---
corso: Econometria
data: 2026-12-11
fonte: Audio/econometria/econometria_2026-12-11.txt
tipo: appunti-sintetici
tags: [appunti-sintetici, econometria]
revisione: sintesi a punti degli appunti della stessa lezione
---

# Test di Dickey-Fuller aumentato e componente deterministica

## Regressione spuria e distribuzione della statistica t

- Se in una regressione inserisco due variabili indipendenti che sono anche dei random walk, mi aspetto che il beta sia zero, perché è la covarianza tra le due variabili; il test di significatività dà invece un p-value zero.
- Il risultato non dipende da un campione sfortunato (il test può sbagliare il 5% delle volte): se le serie non sono stazionarie, la distribuzione della statistica t non è la curva verde della teoria standard.
- I valori critici del test corretto sono intorno a meno 20 e più 20, non intorno a meno 2 e più 2; col test basato sulla curva verde si rifiuta sempre l'ipotesi nulla, perché i valori critici usati sono troppo piccoli.

![Slide 85](../assets/econ-06/fig24.png)

> [!question] Da verificare: la trascrizione riporta "ho preso dei dati particolarmente sfortunati"; il "non è che" è aggiunto per il senso.

- Senza stazionarietà non valgono il teorema del limite centrale e la legge dei grandi numeri, quindi non si possono provare le proprietà standard; vale qualche forma di convergenza, che si vedrà la settimana prossima, ma è strana e la velocità non è più quella dei casi stazionari.
- Per ora il problema è non fare regressioni con dati non stazionari; lunedì o martedì ne riparliamo, con un caso particolare di interesse.

## Un test per decidere se le variabili sono stazionarie

- Si vuole costruire un test che permetta di decidere a priori se le variabili in input della regressione sono almeno stazionarie.

> [!question] Da verificare: la trascrizione riporta "quindi non essere almeno stazionarie"; il senso della negazione non è certo.

- Il modello dinamico standard è l'autoregressivo del primo ordine, che definisce traiettorie stazionarie a meno che il parametro autoregressivo (persistenza, autocorrelazione nel tempo) sia uguale a 1; con parametro uguale a 1 si entra nel random walk.
- Il random walk non è stazionario perché la varianza ha dinamica esplosiva: la varianza di $Y_t$ è $t$ volte $\sigma^2$, dove sigma quadro è la varianza del termine d'errore.
- Il modello copre stazionarietà e non stazionarietà al variare di $\beta_1$, quindi si testa se il parametro è uguale a 1 o minore di 1.
- Se è uguale a 1, i dati sono più coerenti con la non stazionarietà: c'è un trend stocastico, somma degli shock passati; se è minore di 1, la serie è più coerente con un processo stazionario autoregressivo.

## Il test di Dickey-Fuller

- Serve un nome specifico perché la distribuzione del test si calcola sotto l'ipotesi nulla e nella statistica classica è la normale $N(0,1)$; qui, se il parametro vale 1, i dati sono un random walk e la normalità della statistica t non vale più.

> [!question] Da verificare: la trascrizione riporta "chi-square" in tre punti; la slide 93 riporta "test di Dickey-Fuller" e si adotta questa forma.

- È un test unilaterale a sinistra e la distribuzione della statistica t non è più gaussiana.
- Dickey-Fuller, nell'ipotesi che gli errori $\epsilon$ siano incorrelati, hanno calcolato i valori critici per le soglie standard 1%, 5%, 10%; i software restituiscono anche p-value basati sulle approssimazioni della statistica di Dickey-Fuller e non sulla normalità.
- ==dovete sapere che il software anche in un contesto non standard riesce a calcolare i p-value di questo test==.
- P-value grande: non si rifiuta la nulla, quindi è più probabile il random walk e la non stazionarietà.
- P-value piccolo: si rifiuta la nulla e la serie è stazionaria; l'alternativa vuol dire che i dati sono assimilabili a un processo stazionario.

> [!question] Da verificare: dopo "causata da random walk" la trascrizione riporta "quindi da un random castico"; probabilmente "trend stocastico", frase omessa.

## Errori autocorrelati e limiti del test

- Le ipotesi di Dickey-Fuller sono ==abbastanza restrittive perché ipotizzano che la sequenza degli errori sia incorrelata, cosa che tipicamente non succede==.
- Si ipotizza che ogni $Y$ sia un autoregressivo del primo ordine, ma se i dati sono approssimabili da un autoregressivo di ordine 3, i ritardi aggiuntivi finiscono nel termine d'errore e lo rendono autocorrelato.
- ==il termine d'errore potete sempre pensarlo come quell'oggetto che include tutte le cose che non sono descritte nella media condizionale==.
- Con $\epsilon$ autocorrelato la teoria asintotica che garantisce il calcolo dei valori critici non vale più; è un primo problema e si risolve in maniera abbastanza standard.

## Costante e trend nella regressione del test

- La regressione può avere una costante, nessuna costante o anche un trend, per descrivere in modo più ricco la componente deterministica, quella che dipende solo da parametri o dal tempo.
- Anche con errori incorrelati, la distribuzione della statistica t cambia a seconda che la regressione abbia il trend, solo la costante o nessuna costante.
- Senza costante, con $Y_t = \beta Y_{t-1} + \epsilon_t$, la distribuzione è la riga rossa, spostata a sinistra rispetto alla normale (riga verde): il valore critico al 5% non è più meno 1,64 ma circa meno 2.

![Slide 96](../assets/econ-06/fig26.png)

> [!question] Da verificare: la trascrizione riporta "chi-quadrato" e "chi-square" in quattro punti; la slide 96 riporta "Dickey-Fuller"; il passaggio "dato che questo è il passo in quello che abbiamo visto ieri" non è trascritto.

- Senza intercetta la media marginale del processo è zero; se nei dati la media non è zero, il modello non è un buon strumento per decidere sulla stazionarietà.
- Aggiungendo il parametro $\alpha$ la distribuzione è la curva blu, ancora più a sinistra, e il valore critico è circa meno 3; con anche un trend si sposta ancora più a sinistra.
- ==mi interessano solo i valori critici sulla coda sinistra, perché il test è unilaterale a sinistra==: se beta è maggiore di 1 il processo è esplosivo.
- Il modello scelto cambia le tavole da usare per decidere su $H_0$; il software lo gestisce in modo semi-automatico, ma ==è importante che sappiate questa distinzione==.
- ==voi dovete sapere che tavole utilizzare per prendere una decisione==.

> [!tip] Esame: se il docente desse due tavole per decidere se una serie è stazionaria o no, bisogna sapere quali usare.

> [!question] Da verificare: la trascrizione riporta "riguardo a K0" (slide 94: "H0") e "sul tavolo", scritto "tavola" senza conferma nelle slide.

## Ripasso: i residui autocorrelati e i ritardi mancanti

- ==secondo me è importante e almeno una o due domande su tutta questa roba capiteranno==: bisogna averla abbastanza chiara.

> [!question] Da verificare: la trascrizione riporta "ne ho almeno una o due domande su tutta roba capiteranno"; probabilmente un avviso sull'esame, senso non certo.

- Primo problema: l'autocorrelazione dei residui, segno che nella media condizionale manca qualcosa; nelle serie storiche l'analisi dei residui è più informativa, perché la variabile mancante è una serie storica, entra nell'errore e induce autocorrelazione.

> [!question] Da verificare: la trascrizione riporta "le variabili che marca"; si è scritto "la variabile che manca".

- Esempio: i dati sono un AR(2), si stima un AR(1), il ritardo 2 finisce nel termine d'errore e induce autocorrelazione.

> [!question] Da verificare: la trascrizione riporta "un R2" e "un R1"; la slide 99 usa AR(2) e AR(1).

- Per eliminare l'autocorrelazione si tira fuori dal termine d'errore ciò che dà fastidio e lo si mette nella media condizionale, aggiungendo regressori al test di Dickey-Fuller; conta l'intuizione, non l'algebra.
- Se i dati sono un AR(2), si aggiunge e si toglie una costante (gioco a somma zero) e si raccolgono i fattori comuni: i due pezzi con lo stesso regressore $Y_{t-1}$ si raccolgono rispetto al parametro.

*(slide 99)*

- Rietichettando la somma dei due parametri come $\phi$, resta la differenza tra l'osservazione al tempo $t-1$ e quella al tempo $t-2$: l'AR(2) è un AR(1) più un regressore aggiuntivo.

> [!question] Da verificare: la trascrizione riporta ancora "R2" e "R1"; si adottano AR(2) e AR(1), con la slide 99.

- Se i dati sono AR(2), con questa scrittura $\epsilon$ è white noise: la regressione di Dickey-Fuller è un AR(1) più una componente che dipende dal passato, che serve solo a rendere il termine d'errore white noise.
- Con la regressione classica quel pezzo finisce nell'errore, che diventa autocorrelato e non white noise: la distribuzione della statistica t è allora ancora diversa dalla curva blu o dalla curva rossa.

## Il test di Dickey-Fuller aumentato

- Si chiama Dickey-Fuller aumentato, ADF (augmented Dickey-Fuller): è il Dickey-Fuller classico con regressori aggiunti, tanti quanti servono finché l'errore è incorrelato.
- Con un autoregressivo di ordine p si aggiungono termini a più ritardi, $\alpha_2 \Delta X_{t-2}$, $\alpha_3 \Delta X_{t-3}$ e così via; il test è sempre basato sul parametro o, con la riparametrizzazione, sul parametro meno uno.

> [!question] Da verificare: la trascrizione riporta "delta x t meno 2" e "delta x t meno 3"; le slide 98 e 99 scrivono $\Delta Y$.

- I ritardi servono solo per ricondursi alla teoria asintotica standard di Dickey-Fuller e per ripulire l'errore: ==mi serve solo per ottenere un termine d'errore incorrelato==; non servono a interpretare i dati.
- Il computer lo fa in maniera semi-automatica: si decide al massimo quanti ritardi inserire (per esempio un massimo di 15), il software sceglie il numero ottimale da 1 al massimo con criteri statistici e poi si calcola il test sul parametro.

> [!question] Da verificare: la trascrizione riporta "quando fa il calcolatore test"; si è scritto "quando si calcola il test".

- ==il problema dell'autocorrelazione degli errori tipicamente si risolve aggiungendo regressori ausiliari alla regressione==, e il test resta un test t con distribuzione identica a quella del Dickey-Fuller standard.

## Quale componente deterministica mettere nel test

- Resta da specificare la parte deterministica, perché scelte diverse portano a tavole diverse e quindi a decisioni diverse; il docente tratta due casi, i software ne gestiscono di più.
- Una serie molto irregolare, con scostamenti ampi dalla media e troppo persistenti per un autoregressivo stazionario è probabilmente un random walk; quello mostrato è simulato senza costante e partito da zero, quindi con media zero.
- Per dati così il test migliore è il Dickey-Fuller, potenzialmente aumentato, senza costante o al massimo con costante, non con un trend, che nei dati non c'è.

> [!question] Da verificare: la trascrizione riporta "il test di Kiefer, potenzialmente aumentato"; si è scritto "Dickey-Fuller" (slide 93), senza conferma della parola pronunciata.

- Per dati con un trend la sola costante non ha senso: sotto l'alternativa un autoregressivo con media diversa da zero e $\beta$ minore di uno non può descrivere un andamento crescente sistematico.
- Due casistiche: il processo è stabile e senza trend, e allora la scelta è tra random walk senza drift e processo stazionario classico con $\beta$ minore di uno; oppure ha un trend, e i modelli coerenti sono un trend deterministico con il processo che oscilla intorno ad esso, o un random walk con drift.
- Un test basato su un modello non coerente con i dati non dà risposte soddisfacenti.
- Il docente spiega i passaggi in modo informale e li scrive, anche se sono sulle slide.

> [!question] Da verificare: la trascrizione riporta "c'è anche sulle luci, dico"; probabilmente "sulle slide", non confermato.

- Una serie storica $Y_t$ si decompone in una componente deterministica, il trend deterministico $TD_t$, e una componente stocastica $Y_t^*$, stazionaria o non stazionaria; per semplicità $Y_t^*$ è un autoregressivo del primo ordine con media zero (generalizzabile) e il trend deterministico può essere qualsiasi.

### Primo caso: il trend deterministico è una costante

- Il trend deterministico è una costante $\kappa$: $Y_t = \kappa + \beta Y^*_{t-1} + \epsilon_t$, con $Y^* = Y_t - TD_t$ per ogni $t$; sostituendo si ottiene $\kappa - \beta\kappa + \beta Y_{t-1} + \epsilon_t$.

> [!question] Da verificare: la trascrizione riporta "k" per la costante e formule poco chiare; si è scritto $\kappa$ e $\epsilon_t$ come nella slide 103, e il passo "un qualcosa del tipo k uguale beta volte yt meno uno meno k" non è scritto.

- Con $\beta$ uguale a uno c'è una componente random walk e la parte costante è $\kappa$ meno $\kappa$ per $\beta$, cioè zero: la serie osservabile è un random walk di ordine uno.

> [!question] Da verificare: la trascrizione riporta "ottengo che epsilon t è uguale a k meno k"; "epsilon t è uguale" non è chiaro.

- Con il modulo di $\beta$ minore di uno, $Y_t = \kappa(1-\beta) + \beta Y_{t-1} + \epsilon_t$: un autoregressivo stazionario con costante diversa da zero.
- Se la componente deterministica è stabile le possibilità sono due, random walk standard o processo stazionario con media diversa da zero; non ha senso concludere che ci sia un trend.
- Il test è quindi con la sola costante, senza trend: sotto la nulla un modello, sotto l'alternativa l'altro, "o è questo o è questo, nient'altro".

> [!question] Da verificare: la trascrizione riporta "che test di chi più fare"; si è scritto "Dickey-Fuller" (slide 93), senza conferma.

*(slide 103)*

### Secondo caso: il trend deterministico è una retta

- Il trend deterministico è $A + Bt$, con $A$ intercetta e $B$ pendenza; $Y_t$ è il trend deterministico più $\beta Y^*_{t-1}$ più $\epsilon_t$, con $Y^*_{t-1}$ uguale a $Y_{t-1}$ meno il trend deterministico al tempo $t-1$.
- Sostituendo si ha $A + Bt + \beta Y_{t-1} - \beta\,(A + B\,(t-1))$, con il trend calcolato a $t-1$.

*(slide 104)*

> [!question] Da verificare: la trascrizione riporta "Yt meno uno star non è altro che Yt meno uno"; si è scritto "meno il trend deterministico", come nella slide 91 ($Y^*_{t-1} = Y_{t-1} - TD_{t-1}$).

- Raggruppando, l'intercetta è $A(1-\beta) + \beta B$, il trend è $B(1-\beta)\,t$, più $\beta Y_{t-1}$ più $\epsilon_t$; i passaggi sono noiosi, conta il concetto.
- Con $\beta$ uguale a uno il pezzo $A(1-\beta)$ sparisce, resta $B$, e il termine in $t$ ha coefficiente uno meno uno per $B$, cioè zero: $Y_t = B + Y_{t-1} + \epsilon_t$, un random walk con drift.

> [!question] Da verificare: la trascrizione riporta "tutto quello che lo moltiplica t" e "qua ho uno meno uno fratto zero"; si è scritto "non moltiplica" e "uno meno uno, quindi zero", coerenti con la slide 104.

- Con il modulo di $\beta$ minore di uno, chiamando $B^*$ la combinazione di quei parametri che è una costante, $Y_t$ è $B^*$ più $\beta$ minore di uno per $Y_{t-1}$ più $\epsilon_t$.

> [!question] Da verificare: non è chiaro quale dei due parametri riceva la stella (intercetta o coefficiente di t) e la formula non è scritta per intero.

- Con un trend a retta la serie è o random walk with drift o stazionaria attorno al trend: ==se guardo i grafici di queste due serie storiche, sono indistinguibili==.
- Nel random walk with drift il trend è indotto dal termine stocastico con pendenza $B$; nell'altro caso è dato da una combinazione di parametri.
- Sono diverse dalle serie con la sola costante: per dati con un trend il modello che meglio si adatta è costante più trend.
- Sotto la nulla il trend è indotto dall'intercetta tramite sostituzione all'indietro; se il processo è stazionario il trend deve essere indotto da qualcosa di completamente artificiale e non stocastico; i valori dei parametri non interessano, è solo una rappresentazione teorica.

## Come scegliere la componente deterministica

- Si chiude la parte sul test di radice unitaria, un test sul modello autoregressivo del primo ordine; se questo è troppo restrittivo si aggiungono ritardi con l'augmented Dickey-Fuller, che risolve l'autocorrelazione degli $\epsilon$.
- A seconda di come si descrive la componente deterministica, i valori critici del test cambiano e si spostano verso sinistra.
- Due casi: trend deterministico costante (random walk classico contro processo stazionario con media diversa da zero) oppure componente tendenziale (random walk con drift contro processo trend stazionario, con la serie che oscilla intorno al trend deterministico).
- Con una tendenza costante nel tempo, anche al ribasso, si usa costante più trend; se i dati sono stabili, magari irregolari ma senza una retta sottostante, è meglio la sola costante.
- Esistono trend parabolici, ma il docente non ha mai visto variabili con trend a parabola, quindi con polinomi di ordine due o superiore, o sono rarissime: si considerano solo i due casi.
- ==nel compito vi potrebbe essere chiesto di dire: secondo voi, come scegliereste la componente deterministica del test==, dato il grafico della serie.

> [!tip] Esame: nel compito può essere chiesto come scegliere la componente deterministica del test dato il grafico di una serie; si guarda se c'è un trend o no.

> [!question] Da verificare: la trascrizione riporta "con i nomi di ordine due o superiore"; si è scritto "polinomi" (slide 89).

## Esempio pratico: il test di radice unitaria sullo S&P 500

- La serie è lo Standard & Poor's 500 (prezzi giornalieri), intravista ieri: si vuole decidere con un test di radice unitaria se è un random walk.
- Il grafico sale, scende e risale: non è coerente con un trend costante dall'inizio alla fine, quindi la componente deterministica è al massimo una costante.
- In Gretl: menu Variabile, test di radice unitaria, Dickey-Fuller aumentato (lo standard è il caso particolare); è il più classico, ce ne sono altri con pro e contro.
- Il software offre il test senza costante, con costante, con costante e trend, e trend più complicati (quadratico, dummy stagionali); dato il grafico si fa il test con costante, e i due modelli rimasti sono stazionario con media diversa da zero oppure random walk senza drift.
- Per la parte augmented si usa l'opzione test del massimo ordine di ritardi all'indietro: il software parte da un numero preassegnato (qui 28, dipende dalle osservazioni), comincia a stimare il theta con 28 ritardi della parte ARMA e scala all'indietro fino al numero minimo di ritardi con una bontà d'adattamento soddisfacente.
- Il criterio è l'AIC, "una specie di R quadrato", un coefficiente di bontà d'adattamento: A sta per Akaike, Information Criterion; il docente non ne ha parlato nel corso, ce ne sono altri e serve solo a decidere il modello migliore, tra virgolette.

> [!question] Da verificare: la trascrizione riporta "Asta Akaike" e "voltata d'adattamento"; "il theta" e "ARMA" sono come nella trascrizione (forse "il test" e "AR"), senza conferma nelle slide.

- Il test senza costante ipotizzerebbe media zero: $\kappa$ uguale a zero vuol dire un processo stazionario a media nulla sotto l'alternativa e un random walk che parte da zero, con valore zero al primo giorno, cosa che non capita; corrisponde alla curva rossa.
- Il software seleziona 13 ritardi; interessa il test di Dickey-Fuller, cioè la significatività del parametro: il p-value, calcolato sulla tavola di Dickey-Fuller e non sulla normale, è 35%.
- I software non stimano $Y_t$ contro $Y_{t-1}$ ma la regressione in cui la variabile indipendente è la variazione della y, e ==il coefficiente del regressore $Y_{t-1}$ è il $\beta$ meno uno==.
- Un coefficiente non significativo vuol dire $\beta$ meno uno uguale a zero, cioè $\beta$ uguale a uno, quindi non stazionarietà: ==se non rifiuto la nulla in questo caso vuol dire che il processo è non stazionario==.

> [!question] Da verificare: la trascrizione riporta "il variabile indipendente è la variazione della y"; la slide 94 mette $\Delta Y_t$ come variabile dipendente; si riporta quanto detto dal docente.

- Il p-value approssimato è 35%: non si rifiuta la nulla, e $H_0$ nel test di Dickey-Fuller è random walk; senza un trend a retta nei dati si decide solo tra random walk e processo stazionario tipo AR.

## Secondo esempio: consumi e reddito aggregati americani

- Dati reali (online) su consumi aggregati e reddito aggregato americani, dal '50 all'85; prima si guarda il grafico per capire se le serie sono stazionarie.
- Il reddito aggregato $Y$ ha una componente tendenziale forte, quindi non basta la costante; resta da decidere se la tendenza è deterministica o un drift del random walk.
- Si sceglie costante e trend, perché l'andamento non è piatto; il software suggerisce troppi ritardi (18) per poche osservazioni, quindi si parte da 6.
- Con 6 ritardi la statistica di Dickey-Fuller è -2,94 e il p-value è 14%: non si rifiuta l'ipotesi nulla.

> [!question] Da verificare: dopo "non rifiuto l'ipotesi nulla" la trascrizione riporta "P-value grande, nulla alternativa. A prescindere dal risultato, questa è la statistica zero."; passaggio non trascritto.

- P-value grande vuol dire coerente con la distribuzione della statistica t sotto la nulla, quindi non si rifiuta; p-value piccolo vuol dire già lontano dalla nulla.
- Il processo è un random walk con trend, ma quel trend è probabilmente causato da $\alpha$; il regressore in più è il tempo, il trend deterministico aggiunto: la serie ha un trend stocastico più un'intercetta che spiega in parte la componente tendenziale.

> [!question] Da verificare: la trascrizione riporta "Questo term fa riferimento al trend deterministico"; si è scritto "termine", parola non certa.

- Per i consumi aggregati il software fa i due test, con costante e con costante e trend; se si è incerti sul trend si fanno tutti i test e si decide con più informazioni.
- Con costante e trend il p-value è 50%, non si rifiuta la nulla; con la sola costante il p-value è dell'1.
- Non mettere il trend fa aumentare molto il p-value in modo artificiale: il modello manca di informazione e questa si scarica sul parametro stimato, che deve scontare anche un trend non specificato.

> [!question] Da verificare: la trascrizione riporta "ha un p-value dell'1"; non è chiaro se 1% o vicino a 1; il numero resta aperto.

## Terzo esempio: dati simulati con trend deterministico

- La domanda è se, con una serie stazionaria a cui si aggiunge un trend deterministico, il test riconosce che è stazionaria nonostante il trend, o se rifiuta sempre l'alternativa.
- Si definisce una $y$ stazionaria e le si aggiunge un trend deterministico; nel grafico la parte stazionaria è la riga blu (scala a destra), il trend è la riga verde (scala a sinistra) e la serie oscilla rispetto alla riga verde.
- Nei casi reali questa scomposizione non c'è: si guardano i dati per quello che sono.

> [!question] Da verificare: dopo "nonostante abbia un trend?" la trascrizione riporta "E qua ho comprato e l'ho simulato dei dati per ritrovarli..."; passaggio non trascritto.

- Si fa il test con trend e costante, perché i dati hanno una tendenza: il p-value asintotico è $10^{-6}$ per 8,137, circa zero.
- Il test capisce che la componente tendenziale è un trend e la componente stocastica è stazionaria, quindi non c'è la componente random walk; per un modello di regressione la serie non è problematica, perché controllando per il trend il segnale stocastico è stabile.
- Quello che conta è il trend, non il drift del random walk; nell'output il coefficiente del drift è esattamente quello imposto nella simulazione, o molto simile.
- Sulla componente stazionaria $y$ si fa il test con sola costante, perché il trend non spiegherebbe nulla: il p-value è $10^{-6}$ per 2,68, circa zero, si rifiuta la nulla e la serie è stazionaria; si può fare anche in R.
- Una volta chiari il grafico, la componente deterministica (costante o costante e trend) e i ritardi, scelti in maniera semi-automatica dal computer, non c'è problema a interpretare il risultato.

> [!question] Da verificare: la trascrizione riporta una parola in caratteri non latini al posto di "semi-automatica"; si è scritto "semi-automatica", come detto prima nella lezione.

## Un esercizio dei compiti di settembre

- Il docente mostra un paio di compiti di settembre in cui ha chiesto cose del genere: il secondo esercizio dell'esame del 17 settembre 2026, che se non è già online metterà la settimana.

> [!tip] Esame: il docente mostra esercizi dei compiti di settembre in cui ha chiesto cose del genere; questo è il secondo esercizio dell'esame del 17 settembre 2026.

> [!question] Da verificare: la trascrizione riporta "un paio di JMP, tipo compito" e "ve lo metto la settimana"; si è scritto "un paio di compiti" e la seconda frase è lasciata com'è.

- Si studia la relazione tra consumi e reddito: $c$ è il logaritmo dei consumi e $y$ il logaritmo del reddito; non si fanno tutti i punti, alcuni si vedono martedì mattina.
- Si fanno i test di radice unitaria di $c$ e di $y$ e il valore critico al 5% è -2,89; molto spesso il docente dà il valore critico, ==non vi do il p-value, comunque dovreste sapere gestirvelo in maniera standard==.
- Si hanno la statistica test ADF delle due variabili e quella calcolata sulla differenza prima: se un processo è un random walk, la differenza prima dovrebbe essere stazionaria, perché resta solo la componente stazionaria.
- La domanda è se queste serie sono random walk oppure no, decidendo con il test di Dickey-Fuller.

> [!question] Da verificare: la trascrizione riporta "c è l'logaritmo del reddito" e "il caso per differenza"; si è scritto "$y$" e il secondo passaggio non è trascritto.

> [!tip] Esame: negli esercizi di questo tipo il docente di solito fornisce il valore critico e non il p-value; bisogna saperlo gestire in modo standard.

- Ordine di integrazione: se basta una differenza prima per rendere stazionari i dati, l'ordine di integrazione (il numero di radici unitarie) è uno; se servono due differenze è due; se ne servono tre è tre; per questo serve anche un test di radice unitaria sulle differenze prime.
- La domanda completa: si definisca la regressione e il sistema di ipotesi di un test ADF, si determini l'ordine di integrazione delle due serie, perché non si devono utilizzare i valori critici della distribuzione gaussiana standard; il modello è stato stimato solo con la costante, quindi i dati non avevano trend.

> [!question] Da verificare: dopo "non mi ricordo più i numeri" la trascrizione riporta "quindi adesso metto tempo aperti"; passaggio non trascritto.

### La regressione e le ipotesi del test

- Per la variabile $C$, un test ADF con costante usa la regressione $C_t$ uguale alla costante (nessun trend) più $\beta C_{t-1}$, più $\delta_1 \Delta C_{t-1}$, più $\delta_2 \Delta C_{t-2}$ e così via; il test valuta $\beta$ uguale a 1 contro $\beta$ minore di 1.
- Nella rappresentazione equivalente la variazione di $C_t$ è $\alpha$ più $(\beta - 1) C_{t-1}$ più il resto; chiamando $\gamma$ questo parametro, $H_0$ è $\gamma$ uguale a 0 contro l'alternativa che $\gamma$ è minore di 0.
- ==La cosa importante è che vi ho detto nella domanda che c'è solo la componente costante, non c'è il trend==, quindi la regressione di riferimento è questa.
- ==se vi do un output, sulla base di quello che vi dico, dovreste sapere da che regressione viene==.

> [!tip] Esame: il docente può dare un output e chiedere da quale regressione viene, sulla base di ciò che dice la domanda (per esempio solo la costante, senza trend).

### Il test sulla serie dei consumi

- Per $C$ il test ADF vale meno 1,84 e il valore critico è meno 2,89: si rifiuta o no l'ipotesi nulla?
- Meno 1,84 è più grande di meno 2,89; il test è unilaterale a sinistra, quindi quell'area è $H_0$ e la statistica è coerente con $H_0$.
- La nulla è $\beta$ meno uno uguale a zero, cioè $\beta$ uguale a uno: la serie è un random walk.
- ==Ricordatevi che non vi voglio trattare come degli allocchi, è una cosa che capita, l'errore sono i numeri negativi==.

> [!tip] Esame: se viene il dubbio durante l'esame (meno 1,84 è più piccolo o più grande di meno 2,89?), ragionarci bene: l'errore sono i numeri negativi, anche solo stanchezza, distrazione.

> [!question] Da verificare: la trascrizione riporta "bilaterale a sinistra", scritto "unilaterale" come nella slide 98; lo scambio "A casella. A casella." è scritto "$H_0$ o $H_1$? $H_0$. $H_0$.", probabilmente "acca zero", non certo; "la serie storica avrà un walk?" è reso "sarà un random walk?" e "capita nel popolo" non è trascritto.

### Ordine di integrazione

- Per la variazione di $C$ il test ADF è meno 6,42 e il valore critico è sempre meno 2,89: meno 6,42 sta a sinistra della soglia, quindi sotto l'alternativa.
- La serie delle differenze prime è stazionaria e la serie originale è random walk.
- ==Siccome è bastata una differenza per rendere una serie stazionaria, vuol dire che l'ordine di integrazione della serie è esattamente uguale a uno==.

> [!question] Da verificare: la trascrizione riporta "la variazione di CP"; si è scritto "$C$".

- Questo risponde al primo problema: ==dovete imparare un po' il meccanismo==, che da un punto di vista meccanico è molto pratico, da destra o da sinistra; il docente riconosce che fa confusione perché il background non è banale.

## Secondo esercizio: la serie X centrata sulla media

- I punti successivi sono saltati perché non ci sono ancora gli strumenti per rispondere.
- La serie X è definita come la variazione della $Y$ meno la media della variazione; la $Y$ è come la s, quindi avrà un random walk integrato di ordine uno, e la sua differenza prima è stazionaria; il file sarà messo online.
- La $X$ è centrata sulla media: la media aritmetica della variazione è un numero e per costruzione coincide con la media della variazione, quindi ==la media di x deve essere per forza uguale a zero==.

> [!question] Da verificare: la trascrizione riporta "la y è come la s" (forse "come la c", lasciato com'è) e "Gli antichi adesso hanno fatto i passaggi dal punto precedente", non trascritto.

- In un modello per la $X$ non si mette neanche l'intercetta, perché la media di $Y$ è uguale a zero, per costruzione.

### Il modello suggerito dall'autocorrelogramma

- La tabella riassume autocorrelazione e autocorrelazione parziale di $X$; si chiede di proporre un modello autoregressivo oppure a media mobile coerente con i risultati, dire se è stazionario, stimare i parametri sulla base dell'autocorrelogramma e fare la previsione un passo in avanti.
- Dato un autocorrelogramma si identificano i ritardi ipotizzando un modello AR o MA; qui sembra un processo autoregressivo, perché l'autocorrelazione tende a zero in maniera regolare, senza scalini: 0,62, poi 0,38, poi 0,24, poi 0,15, 0,09 e avanti così.
- Il numero di ritardi dell'autoregressivo si decide dai ritardi significativi nel correlogramma parziale.

> [!question] Da verificare: la trascrizione riporta "all'inizio è 60, 0, 62" e "0,9"; si è scritto 0,62 e 0,09, coerenti con i valori citati più avanti.

- La prima correlazione parziale è 0,63, poi 0,02, meno 0,04, 0,01, 0: conta solo la prima (non ci sono gli intervalli di confidenza, ma si vede).
- Un autocorrelogramma che tende a zero lentamente e un solo ritardo significativo indicano un AR(1): il modello autoregressivo del primo ordine può essere la scelta giusta.
- È stazionario perché l'autocorrelogramma scende in maniera regolare: il random walk ha un autocorrelogramma che scende a zero in maniera super lenta, qui in cinque ritardi è praticamente a zero.

### Stima del parametro e previsione

- Il modello coerente con la tabella è $Y_t$ uguale ad $\alpha$ più $\beta Y_{t-1}$ più $x_t$, con $\beta$ minore di uno perché il processo è stazionario.
- Il processo è centrato sulla media aritmetica, quindi la media è zero; in un autoregressivo il valore atteso di $Y_t$ è $\alpha$ fratto uno meno $\beta$, quindi $\alpha$ è uguale a zero: il modello che rimane è $Y_t$ uguale a $\beta Y_{t-1}$ più $x_t$.

> [!question] Da verificare: la serie è chiamata X ma modello e previsione usano $Y_t$ e l'ultimo termine è "xt"; si è seguito l'audio senza uniformare; "se la carico" dopo "la media del processo è zero" non è trascritto.

- La tabella dà l'autocorrelogramma a ritardo uno 0,62, a ritardo due 0,3 qualcosa, 0,34, a ritardo 3 0,15, a ritardo 4 0,09: scende così.
- In un autoregressivo del primo ordine l'autocorrelogramma a ritardo 1 è il parametro $\beta$, a ritardo 2 è $\beta^2$, a ritardo 3 è $\beta^3$, a ritardo 4 è $\beta^4$ e avanti così: una proprietà di questi modelli.
- Quindi $\beta$ è l'autocorrelogramma a ritardo uno, un altro modo di stimarlo senza i dati: la stima è $Y_t$ uguale a 0,62 per $Y_{t-1}$, più una componente residuale.

> [!question] Da verificare: la trascrizione riporta "non sono uno di parametro", "beta starò qua"; si è scritto "non c'è che un parametro", "sarà qua", senso non certo. I valori a ritardo 2, 3 e 4 citati a memoria (0,3 qualcosa e 0,34; 0,15; 0,09) differiscono dall'elenco precedente (0,38; 0,24; 0,15; 0,09): si riporta quanto detto.

- Previsione un passo in avanti: per prevedere $Y_{t+1}$, con ultima osservazione disponibile al tempo $t$, la previsione è 0,62 per $Y_t$, dove $Y_t$ è dato dal problema, con la ricorsione per il giorno dopo.
- È una possibile domanda d'esame: ==ricordatevi un po' le proprietà dei processi autoregressivi, almeno quelle più semplici==, utili anche per identificare i parametri senza avere necessariamente i dati.

> [!tip] Esame: una domanda di questo tipo (scegliere AR o MA dall'autocorrelogramma, stabilire se il modello è stazionario, stimare il parametro dall'autocorrelogramma e fare la previsione un passo in avanti) può capitare; servono le proprietà dei processi autoregressivi più semplici.

- Il tempo è finito: ci si aggiorna martedì, quattro ore, poi in teoria la parte teorica, per una serie di esercizi.

> [!question] Da verificare: la trascrizione riporta "poi in teoria la parte teorica alle... per una serie di esercizi"; la frase è lasciata a metà e non completata.
