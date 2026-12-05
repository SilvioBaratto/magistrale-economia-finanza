---
corso: Econometria
data: 2026-12-04
fonte: Audio/econometria/econometria_2026-12-04.txt
tipo: appunti-sintetici
tags: [appunti-sintetici, econometria]
revisione: sintesi a punti degli appunti della stessa lezione
---

# Stazionarietà dell'AR(1), ARMA, Wold e break strutturali

## Aggiustamento graduale verso un target

- La relazione del presente con il passato (l'ultima osservazione disponibile) è definita in maniera esplicita; si può generalizzare, ma si fa il caso più semplice.
- Esempio: la banca centrale che modifica il tasso di interesse per evitare variazioni troppo pesanti; con un sistema ricorsivo, con un po' di iterazioni il tasso a un certo orizzonte converge al tasso target.
- Il parametro $\lambda$ dice quanto velocemente si arriva al target, e $\beta$ non è altro che $1-\lambda$.
- Se $\lambda$ è molto piccolo ci vorrà poco per arrivare al target; se $\lambda$ è grande l'aggiustamento sarà molto molto lento.

> [!question] Da verificare: la registrazione comincia a metà frase e la trascrizione riporta "indicato nel … del passato" e "per evitare … in maniera troppo pesante".

> [!question] Da verificare: con beta uguale a uno meno lambda il senso di "se lambda è molto piccolo, vorrà poco per arrivare al target" sembrerebbe opposto; si riporta ciò che dice il docente.

## Stazionarietà e modello autoregressivo

- Si vuole vedere se le ipotesi standard delle serie storiche sono soddisfatte dal modello autoregressivo.
- La stazionarietà richiede osservazioni stabili in media e in varianza (media marginale, varianza marginale), e una struttura di dipendenza che dipende solo dalla distanza tra le osservazioni e non da quando si osservano.

## Stazionarietà del modello a media mobile di ordine uno

- Nel modello a media mobile di ordine uno la media marginale è costante ($\alpha$ costante, medie di $\epsilon$ e $\epsilon_{t-1}$ zero): la prima ipotesi è soddisfatta.
- La varianza è un prodotto di parametri, un numero costante che non dipende da $t$: la seconda ipotesi è soddisfatta.
- La covarianza all'ordine uno non dipende da $t$, quindi vale per l'autocorrelazione al primo ordine, che dipende solo dalla distanza; le correlazioni di ordine superiore sono sempre zero, quindi il processo è stazionario.
- Si può dimostrare che tutti i processi ergodibili sono sempre stazionari, perché media, varianza e struttura di covarianza non dipendono mai da $t$.
- Se i dati hanno caratteristiche MA e l'autocorrelogramma e l'autocorrelogramma parziale soddisfano le condizioni mostrate ieri, sono automaticamente anche processi stazionari.

> [!question] Da verificare: "tutti i processi ergodibili sono sempre stazionari" (il contesto fa pensare ai processi MA, ma le slide non lo confermano) e "non dipende solo dalla distanza", adottato come "dipende solo" della slide 60.

## Il modello autoregressivo risolto all'indietro

- Si analizza il modello in maniera ricorsiva, con sostituzioni all'indietro: $y_t$ in funzione di $y_{t-1}$, che è $\alpha$ più $\beta$ per $y_{t-2}$ più $\epsilon_{t-1}$, e così via; per semplicità $\alpha$ uguale a zero, ma si può dimostrare anche con $\alpha$ diverso da zero.
- All'infinito l'osservazione di oggi è una combinazione lineare di $\beta$ elevato a $j$, il ritardo, per l'errore allo stesso ritardo $j$: una somma di errori pesati per il parametro elevato a una certa potenza.

*(slide 62)*

- La rappresentazione permette di interpretare il modello anche dal punto di vista economico ed è comoda per applicare la definizione di stazionarietà.
- Media: tutti gli epsilon hanno media zero, quindi la media marginale è zero e non dipende dal tempo: il primo ingrediente della stazionarietà è soddisfatto.

*(slide 63)*

> [!question] Da verificare: "la metrica marginale", "il delta infinito" e "più y t meno uno" si leggono "media marginale", "all'infinito" e "più epsilon t meno uno" (slide 62 e 63).

- Anche la varianza si calcola da qui: gli epsilon hanno tutti la stessa varianza costante e la varianza è la somma delle varianze.
- $y_t$ è uguale alla somma di $\beta^j \epsilon_{t-j}$, cioè $\epsilon_t$ più $\beta\epsilon_{t-1}$, più $\beta^2\epsilon_{t-2}$, più $\beta^3\epsilon_{t-3}$, e avanti così fino all'infinito.

## Rappresentazione a shock passati e impulse response function

- La rappresentazione serve per i calcoli di stazionarietà, ed è ciò che fanno gli economisti.
- Il coefficiente dice quanto uno shock imprevisto oggi avrà impatto su ciò che si osserva fra due o tre periodi: $y_{t+2}$ dipende da $\epsilon_{t+2}$, $\epsilon_{t+1}$, $\epsilon_t$, $\epsilon_{t-1}$.

> [!question] Da verificare: "Supponiamo che avete epsilon_t più due" si legge $y_{t+2}$, perché l'elenco che segue descrive l'osservazione fra due periodi.

- Si chiama impulse response function, in macroeconomia lo strumento principale per l'analisi di politiche economiche; un imprevisto non ha impatto sul passato ma sul futuro sì, e in un modello autoregressivo dipende da $\beta$ elevato a qualcosa.
- Se $\beta$ è minore di uno l'impatto di una cosa molto vecchia è piccolo: con $\beta$ uguale a 0,5, elevato alla 10 è praticamente zero, quindi uno shock oggi in dieci periodi ha esaurito tutto il suo effetto.
- Esempio: la banca centrale aumenta i tassi di 0,1 punto, uno shock imprevisto; quanto serve al sistema per assorbirlo?
- Questa rappresentazione, in letteratura MA infinito, vede $y$ come un modello a media mobile con infiniti shock passati.

> [!question] Da verificare: "un modello a variabile mobile" si legge "a media mobile" (slide 47).

- I pesi tendono a zero, quindi ciò che succede troppo tempo fa non è così rilevante, almeno per modelli sufficientemente stabili.

## Media e varianza del modello autoregressivo

- La media è la somma di medie tutte zero, quindi zero.
- Gli epsilon sono indipendenti (white noise), quindi la varianza di $y$ è la somma delle varianze: la sommatoria per $j$ da 0 a infinito di $\beta^{2j}$ per la varianza di $\epsilon_{t-j}$.

> [!question] Da verificare: "alla infinita va tra 0, quindi sigma 0" si legge "all'infinito, tutte zero, quindi somma zero", e "beta elevata alla j" richiede il quadrato ($\beta^{2j}$).

- Epsilon è un white noise: media 0, varianze tutte uguali a $\sigma^2$; la varianza è $\sigma^2$ per la sommatoria di $\beta^{2j}$, per $j$ da 0 a infinito.
- La somma converge a una costante se $\beta$ è minore di 1 in valore assoluto, se è maggiore di 1 esplode: la somma per $j$ da 0 a infinito di $\beta^{2j}$ converge a $1/(1-\beta^2)$, la convergenza di una serie geometrica.

*(slide 63)*

- La varianza di $y_t$ è uguale a $\sigma^2/(1-\beta^2)$, una costante che non dipende da $t$; con $\beta$ uguale a 0,5 e sigma quadro uguale a 1 è uguale a 2.
- Il secondo ingrediente è soddisfatto non sempre, solo se $\beta$ è minore di uno in valore assoluto; se $\beta$ fosse uguale a uno la varianza sarebbe esplosiva e la stazionarietà salterebbe.
- Il caso $\beta$ uguale a uno è il benchmark classico per verificare se una serie storica è stazionaria oppure no; si vedrà la prossima lezione.

> [!question] Da verificare: con la formula della slide 63 la varianza per $\beta$ uguale a 0,5 e $\sigma^2$ uguale a 1 sarebbe $1/(1-0{,}25)\approx 1{,}33$, non 2; il testo riporta ciò che ha detto il docente.

## Covarianza del modello autoregressivo

- Resta da dimostrare se la covarianza tra $y_t$ e $y_{t-s}$ dipende da $t$ o solo da $s$, la distanza tra le due osservazioni.
- Per sostituzioni all'indietro: $y_t=\beta y_{t-1}+\epsilon_t$, poi $\beta^2 y_{t-2}+\beta\epsilon_{t-1}+\epsilon_t$, poi $\beta^3 y_{t-3}+\beta^2\epsilon_{t-2}+\beta\epsilon_{t-1}+\epsilon_t$.

> [!question] Da verificare: "x al primo meno uno", "y al primo meno due", "più Yt" e "parametro r" si leggono $\epsilon_{t-1}$, $y_{t-2}$, $\epsilon_t$ e $s$ (slide 62 e 64).

- Fino a $s$: $y_t$ è $\beta^s y_{t-s}$, più una somma di shock che parte da $\beta^s\epsilon_{t-s+1}$, più $\beta^{s-1}\epsilon_{t-s+2}$, più... e non arriva a $y_t$.
- Uno studente indica che il termine sopra è $\beta$ elevato alla $s$ meno uno; il docente risponde che sì, è $s$ meno uno.

> [!question] Da verificare: non è chiaro se la correzione valga anche per $\beta^{s-1}\epsilon_{t-s+2}$, e "e non arriva a y t" nella slide 64 si chiude con $\epsilon_t$.

*(slide 64)*

- La covarianza tra $y_t$, riscritto come $\beta^s y_{t-s}$ più $\beta^{s-1}\epsilon_{t-s+1}$, più... più $\epsilon_t$, e $y_{t-s}$ è la somma delle covarianze: $\beta^s$ per la varianza di $y_{t-s}$, più le covarianze con gli shock.
- Rispetto a $t-s$ gli shock sono tutti futuri e, per ipotesi, indipendenti e imprevedibili: uno shock oggi non può avere un impatto sull'ieri, quindi quelle correlazioni sono zero.
- La correlazione è la covarianza diviso la radice del prodotto delle varianze; con varianza marginale costante $\sigma^2/(1-\beta^2)$ risulta uguale a $\beta$ elevato alla $s$.
- Non dipende da $t$ ma solo dalla distanza di $s$ unità: il processo è stazionario, ma non sempre, perché dipende da $\beta$: se $\beta$ è uguale a 1 non vale la condizione precedente; se è minore di 1 valgono.
- ==un modello autoregressivo definisce delle traiettorie che sono stazionarie solo se il parametro $\beta$ è minore di 1, in valore assoluto.==
- Se fosse uguale a 1 non vale più la stazionarietà, e il $\beta$ che lega $y_t$ e $y_t$ meno qualcosa può cambiare nel tempo.

## Intercetta nel modello autoregressivo

- Con l'intercetta, ipotizzando la stazionarietà, tutte le medie sono uguali, e la media a sinistra è la media dell'oggetto a destra: la media marginale è $\alpha/(1-\beta)$.
- Nel caso precedente $\alpha$ era uguale a zero, quindi la media era zero; usare o no la costante non cambia niente se $\beta$ è minore di uno, se è uguale a uno cambia qualcosa.

## Traiettoria simulata di un AR(1) e autocorrelogramma

![Slide 52](../assets/econ-06/fig15.png)

- Traiettoria simulata di un AR del primo ordine, stazionario perché $\beta$ è minore di uno: oscilla intorno alla linea rossa, la media marginale, con più inerzia di un processo a media mobile.
- Sotto o sopra media ci sta per qualche periodo, poi ci torna: oscillazioni regolari, varianza costante, mean reversion.
- ==Quello che cambia rispetto ai grafici delle medie mobili è che c'è più inerzia nella dinamica.==

> [!question] Da verificare: "è media minore di uno" si legge "beta"; nella figura della slide 52 la linea rossa è la serie e la media è la linea punteggiata a zero.

![Slide 53](../assets/econ-06/fig16.png)

- L'autocorrelazione ai vari ritardi è $\beta$ elevata alla $q$: $\beta$, $\beta^2$, $\beta^3$, $\beta^4$, $\beta^5$, e tende a zero in maniera liscia e regolare.
- ==L'autocorrelazione parziale invece è significativa solo al primo ritardo.==
- Questo aiuta a identificare quanti ritardi inserire nel modello.

## Perché l'autocorrelazione parziale si ferma al primo ritardo

- L'autocorrelazione parziale si calcola come regressione multipla; il vero modello è un AR del primo ordine e si ha solo la serie storica.
- Prima regressione: $y_t = a_1 + b_1 y_{t-1} + \epsilon_t$, con l'errore poi chiamato $u_t$ e parametri non necessariamente $\alpha$ e $\beta$; $b_1$ è la covarianza tra $y_t$ e $y_{t-1}$ diviso la varianza di $y_{t-1}$, l'autocorrelazione a ritardo uno, la prima barretta dell'autocorrelogramma parziale.
- Siccome $\beta$ è diverso da zero, $b_1$ è diverso da zero, anzi esattamente $\beta$, perché il modello statistico corrisponde a quello teorico.
- Ordine due: $y_t = a_2 + b_{2,1}y_{t-1} + b_{2,2}y_{t-2} + u_t$, con un errore diverso dal precedente; il coefficiente di $y_{t-2}$ è 0, perché non c'è nel data generating process, e uno stimatore consistente converge a 0: l'autocorrelazione parziale di ordine 2 è 0.

> [!question] Da verificare: i nomi dei coefficienti e dell'errore nelle formule parlate non sono certi, "è il metodo di y t meno uno" non si capisce, e "autocorrelazione a ritardo 2" intende quella parziale.

- Ordine 3: tre regressori, l'ultimo coefficiente è zero perché non c'è il terzo coefficiente; l'autocorrelazione parziale è zero a parte il primo ritardo, perché è un AR del primo ordine.
- Operativamente l'unica barra significativa è la prima, uno scalino poi tutto zero: nei dati c'è una componente autoregressiva, e con una sola barra si può pensare a un AR del primo ordine, un modello statistico sufficientemente semplice da cui partire; poi si vedrà in un altro esempio.

## Modelli autoregressivi di ordine superiore

- Si includono più informazioni passate, non solo l'ultima: modelli autoregressivi di ordine $p$, con $t-1$, $t-2$, $t-3$, $t-p$.
- Esempio: prezzi o vendite di gelati, con andamento stagionale; per prevedere agosto interessa agosto dell'anno prima, non gennaio, febbraio, marzo; con dati mensili conta il ritardo 12, non tre mesi prima.
- Si possono quindi usare informazioni più vecchie, generalizzando l'AR del primo ordine con tanti ritardi.

## Traiettoria e autocorrelogramma di un AR(3)

![Slide 55](../assets/econ-06/fig17.png)

- AR di ordine 3 simulato: oscilla ancora intorno alla media, fissata a zero, ma con inerzia molto più forte; sotto la media una quindicina di giorni, sopra una ventina, con andamento sinusoidale.
- La traiettoria non diverge mai perché è sufficientemente stabile; la persistenza è dovuta ai molti più ritardi.

![Slide 56](../assets/econ-06/fig18.png)

- Con tanti parametri l'autocorrelogramma è più complicato, e le condizioni di stazionarietà non sono più il parametro minore di uno.
- Ci si aspetta una struttura più persistente rispetto all'AR1, con più barre significative, ma che converge a zero: un'indicazione di stazionarietà; barre significative anche a ritardo 30 riflettono che si sta sotto la media magari 20-30 giorni.
- Nell'autocorrelogramma parziale le barre significative sono tre, perché si è simulato un AR di ordine 3.

> [!question] Da verificare: nella figura della slide 56 le prime due barre superano chiaramente la banda e la terza resta vicina al limite.

## Perché l'autocorrelazione parziale ha tre barre significative

- Se il processo è autoregressivo di ordine maggiore di 1, primo step: la regressione semplice, il cui coefficiente è l'autocorrelazione parziale all'ordine 1.
- Ordine 2: il parametro è significativo perché nel data generating process c'è e la stima converge al suo valore; non ci sono variabili mancanti.
- Ritardo 3: il parametro non c'è, quindi la stima converge a zero, e così tutte le regressioni successive.
- Con due ritardi ci si aspettano due autocorrelazioni parziali significative e zero le altre; con tre ritardi, tre barre significative e tutto il resto zero.
- È la teoria: con dati reali è difficile sapere quanti coefficienti interpretare, ma è un punto di partenza.

## Come usare i due autocorrelogrammi per scegliere il modello

- Servono a farsi un'idea se il modello è a media mobile oppure autoregressivo: per l'autoregressivo si guarda l'autocorrelogramma parziale, per la media mobile i ritardi significativi dell'autocorrelogramma; MA e AR sono uno speculare dell'altro.
- ==La cosa importante è capire che tutta sta roba, cioè regressioni multiple, niente di diverso di quello che è stato proprio fatto prima.==
- Cambia solo l'uso: regressione semplice e multipla per identificare il modello migliore, senza doverla stimare prima e poi validare ex post.
- Non garantisce il modello perfetto: qui i dati sono simulati, nella vita reale i segnali sono più sporchi e misti; è un punto di partenza, per esempio con almeno tre, quattro, cinque ritardi quando la persistenza è forte; poi si stima, magari con cinque ritardi, e se gli ultimi due coefficienti sono non significativi si comincia a togliere...

## Troppi o troppo pochi ritardi

- Se il modello è sottoparametrizzato (il processo è un AR3 ma si pensa a un AR2), $y_{t-3}$ finisce nel termine d'errore per costruzione e quindi nei residui: i residui sono autocorrelati e si aggiungono regressori.
- Si calcola l'autocorrelogramma dei residui: se c'è dipendenza, da un AR2 si aggiunge $y_{t-3}$ e si va avanti finché i residui sono un white noise, quindi indipendenti.
- Con troppi parametri qualcuno non è significativo e si butta via un po' alla volta, finché non si trova un kernel di parametri sufficientemente stabile.
- Autocorrelogramma e autocorrelogramma parziale dicono cosa aspettarsi dai dati in termini di proprietà dinamiche.

> [!question] Da verificare: "stanzatta" si legge "barretta", e la frase "Nel compito... questo autocorrelogramma, quello che viene in mente" resta incompleta e non permette di stabilire che cosa il docente dica sull'esame.

- La tabellina di riepilogo, con ciò che ci si aspetta da un MA e da un autoregressivo, si dimentica presto e se si è capito il ragionamento non serve; c'è una terza riga non ancora discussa.

## La decomposizione di Wold

- Risultato non dimostrato (l'ultima dimostrazione letta era circa venti pagine di algebra finita): Wold ha dimostrato che qualsiasi serie storica di dati stazionari, non solo ARMA, si può approssimare con un modello a media mobile di ordine finito, un MA infinito.
- Se $y$ non è stazionaria, allora si possono costruire degli errori, shock strutturali, errori di previsione, rappresentati in questo modo.
- Come per la sostituzione all'indietro dell'AR del primo ordine con $\beta$ minore di uno, $y$ è una funzione di errori passati; Wold non dice come sono fatti i parametri, ma se il processo è autoregressivo sono $\beta^j$.
- Il coefficiente associato dice come un white noise impatta $y$, per esempio quanto uno shock di oggi impatta su ciò che si osserva fra due giorni.
- ==Tutto quello che è stazionario può essere scritto come una combinazione lineare di shock passati.==
- Non è ovvio farlo, ma il risultato è teoricamente importante; si chiama decomposizione di Wold, circa anni Quaranta.

> [!question] Da verificare: la trascrizione dice "MA di ordine finito" e "se y non è stazionaria" in contrasto con ciò che segue (il risultato vale per i processi stazionari), e "ami inventa le vari" non si capisce.

> [!tip] Esame: il docente dice "poi se ve lo chiederanno in compito, però è importante"; la frase è incerta e non dice se il risultato sia richiesto all'esame.

- I modelli MA sono rappresentabili così, con pochi shock (uno, due, tre, quattro) e tutti gli altri coefficienti uguali a zero; i modelli autoregressivi sono quelli stazionari perché il risultato vale solo per i processi stazionari.

> [!question] Da verificare: "tutti i coefficienti di 18 più k sono uguali a zero": "18" non si capisce e nel testo è "…".

## I modelli ARMA

- I modelli autoregressive moving average, o ARMA, hanno sia una parte autoregressiva sia una parte a media mobile.
- Servono perché per descrivere i dati potrebbero servire tantissimi ritardi, magari 15-20, e più parametri si hanno meno precisione ha la stima.
- Gli ARMA con pochi parametri descrivono una dipendenza molto più persistente di un autoregressivo puro, ma sono più difficili da interpretare: sono solo un giocattolo statistico che funziona.
- Esempio: $y$ è l'inflazione, ancorata a un target (la stellina) intorno al 2%; dipende dall'inflazione di ieri, dallo shock contemporaneo $\epsilon_t$ e da una componente a media mobile, perché uno shock oggi può avere impatto sulla misurazione di oggi.
- Un ritardo autoregressivo e uno a media mobile danno un ARMA uno uno: il primo numero conta i ritardi autoregressivi, il secondo quelli a media mobile; con tre e cinque ci sarebbero tre componenti autoregressive e cinque a media mobile.
- Gli effetti autoregressivi e a media mobile si mischiano in maniera indistinta: autocorrelazione e autocorrelazione parziale scendono entrambe a zero; senza un chiaro scalino, si può pensare che ARMA sono sufficienti di per sé e quindi è più utile utilizzare una combinazione di ARMA, non l'unica strategia.

> [!question] Da verificare: "ARMA sono sufficienti di per sé" fa pensare a "AR e MA non sono sufficienti di per sé", ma la trascrizione non permette di stabilirlo e resta com'è.

- Un AR di ordine 12 (12 ritardi significativi nell'autocorrelazione parziale) richiede 12 parametri, magari 10, contro due dell'ARMA; per il principio di parsimonia, molto spesso un criterio di scelta, conviene una parametrizzazione che metta insieme la componente AR e la componente MA.
- Con l'ARMA con $p$ componenti autoregressive e $q$ a media mobile, se l'autocorrelogramma decresce gradualmente, anche in maniera sinusoidale, o l'autocorrelogramma parziale cresce in maniera monotonica da sotto oppure sinusoidale, una struttura ragionevole è questa.

## I modelli autoregressivi misti

- Si vedranno nell'ultima lezione, in teoria; dal punto di vista economico forse sono i più interessanti.
- AR e MA hanno esempi con più senso economico (il target della banca centrale, l'errore di misura, il market maker con i prezzi bid e ask), ma sono modelli strettamente statistici e non descrivono relazioni causa-effetto.
- Il modello a ritardi distribuiti, o autoregressivo misto, ADL (autoredistributed lags): $Y$ dipende dal suo passato (l'inerzia) e da variabili esogene $X$, anche con ritardi, per vedere quanto una variabile modificata tre, quattro, cinque periodi fa abbia impatto ora; è un ibrido tra il modello autoregressivo e i modelli di regressione visti fino adesso.
- ==Questi modelli sono molto importanti perché non sono solo dei giocattoli statistici== ma combinano tutti i variabili e permettono di calcolare effetti marginali non solo contemporanei ma anche a un certo ritardo.

*(slide 57)*

> [!question] Da verificare: "ARIT distribuiti" e "autoredistributed lags"; la slide 57 riporta "autoregressivi misti o ADL(p, q)" e "a ritardi distribuiti", adottato per il primo.

## Che cosa ricordare di questa sezione

- Finita questa sezione del corso, da ricordare c'è ==L'ipotesi di stazionarietà==, che tornerà continuamente nelle prossime due lezioni perché quando non vale è un problema per la stima dei modelli.
- Poi ==quali sono i modelli principali che la gente usa per descrivere i dati==.
- Poi ==come interpretare le statistiche descrittive o i grafici connessi ad una certa osservazione==.
- E ==dovete sapere che un modello MA si comporta in un certo modo, un modello autoregressivo in termini di grafici si comporta in un altro modo==, che ==la stazionarietà per i modelli MA è garantita, mentre per i modelli autoregressivi dipende da alcune condizioni che devo mettere sullo spazio parametrico==.
- Alcuni modelli hanno un'interpretazione economica, altri sono puramente un esercizio statistico.

## Previsione con un modello autoregressivo

- Questi modelli funzionano bene per fare previsioni: legando direttamente presente e passato si proietta la previsione sul futuro, con un intervallo di confidenza il cui standard error è il sigma quadro, la radice quadrata della varianza del termine d'errore.
- Con un AR di ordine $p$, $y_{t+1}$ dipende da $y_t$; se $y_t$ dipende da $t-1$, $t-p$, vuol dire che $t+1$ dipende da $t$, $t-p$.

*(slide 54)*

- A un passo con un AR del primo ordine: la previsione per $t+1$ è il valore atteso di $\alpha$ più $\beta y_{t-1}$ più la media di $\epsilon_t$ dato $y_{t-1}$; con una forma di esogeneità la media dell'errore è zero e la previsione sapendo informazioni fino a $t$ è $\alpha$ più $\beta y_t$.

> [!question] Da verificare: gli indici della formula parlata non sono univoci (il docente si corregge a metà con "Ah, scusate") e restano come parlati.

- A due periodi: $y_{t+2}$ dovrebbe essere $\alpha$ più $\beta y_{t+1}$ più $\epsilon_{t+2}$, ma $y_{t+1}$ al tempo $t$ non c'è, perché il campione ha $t$ osservazioni; si sostituisce con la previsione di $y_{t+1}$ trovata al passo precedente, e per più passi si continua con queste sostituzioni in avanti.

> [!question] Da verificare: "alfa più beta y_t più uno, y_t più due"; l'ultimo termine si legge $\epsilon_{t+2}$.

- Il software fa tutto con un bottone, ma l'importante è capire la ricorsione, con la migliore previsione a due passi sostituita per andare a tre passi.

## Stima dei modelli e minimi quadrati

- Il prossimo blocco di lezioni riguarda come stimare questi modelli.
- I modelli a media mobile con il metodo standard non si possono stimare, ma interessa abbastanza poco: servono metodi diversi dai minimi quadrati e non si affronta la loro stima, ma quella dei modelli autoregressivi e autoregressivi misti.

> [!question] Da verificare: "modelli a variabili come metodo standard" e "modelli con variabile mobile" si leggono "modelli a media mobile" (slide 47).

- Con i minimi quadrati di solito le osservazioni sono indipendenti e identicamente distribuite; qui l'indipendenza non c'è perché i dati sono temporali e l'identica distribuzione non è garantita, quindi servono ipotesi aggiuntive come la stazionarietà, per dire che media, varianza e covarianza sono stabili nel tempo.

## Esogeneità nel modello autoregressivo

- L'ipotesi di indipendenza ed esogeneità del modello di regressione dice che l'errore di ogni individuo è incorrelato con l'$X$ di tutti gli individui del campione; nelle serie storiche forse non funziona.
- Nel modello autoregressivo tutti i regressori devono essere incorrelati con tutti gli epsilon, quindi almeno $y_{t-1}$ con $\epsilon_t$; ma anche $y_t$ con $\epsilon_t$, perché domani $y_t$ sarà il regressore e $y_{t+1}$ la variabile dipendente.
- Come dire che $y_t$ è incorrelato con $\epsilon_t$ quando sulla sinistra dell'uguale questo sta a destra dell'uguale?

*(slide 58)*

> [!question] Da verificare: "indipendenza e omogeneità" si legge "esogeneità" (slide 58 e 59); "tutti gli Y ... con tutti gli X" intende probabilmente gli errori epsilon, e "la semplicità è data dalla costante" contrasta con la slide 58 (modello senza intercetta).

- È impossibile: il regressore di domani sarà comunque correlato con l'errore di ieri, quindi la stazionarietà non vale.
- La stazionarietà serviva per la non distorsione dello stimatore e per la varianza di campioni infiniti; con la gaussianità dell'errore si poteva dire che la statistica $t$ era...; per la consistenza non si usa quell'ipotesi.

> [!question] Da verificare: "la stazionarietà non vale" e "ci serve" riguardano l'esogeneità stretta (slide 59), e "campioni infiniti" sembra intendere campioni finiti.

## Consistenza e debole esogeneità

- La stazionarietà non vale, ma la non distorsione non è un limitatore così utile; interessa la consistenza, cioè che lo stimatore converga a ciò che si vuole stimare.
- La teoria asintotica dei minimi quadrati non richiede la stazionarietà, che serve solo per la non distorsione: richiede solo che ci sia correlazione tra il regressore corrente e l'errore corrente.
- Non serve che epsilon sia gaussiano, purché la covarianza tra regressore ed errore sia uguale a zero.
- L'esogeneità si sostituisce con la debole esogeneità: il regressore di ciascun istante è correlato con l'errore di quell'istante, e basta che i momenti siano finiti; le distribuzioni di Cauchy non vanno bene, le $t$ di Student con 5-6 gradi di libertà sì.
- Rispetto a due settimane fa qualche ipotesi va fatta, ma si limita molto.

*(slide 59)*

> [!question] Da verificare: "correlazione tra il regressore corrente e l'errore corrente" si intende incorrelazione, dato che il docente conclude "la covarianza ... sia uguale a zero".

## La stazionarietà al posto di indipendenza e identica distribuzione

- Con la debole esogeneità si possono avere stimatori consistenti.
- La regressione classica richiedeva dati indipendenti e identicamente distribuiti; qui la stazionarietà sostituisce in maniera più blanda sia l'indipendenza sia l'identica distribuzione.
- In realtà non basta la stazionarietà, ma basta la stazionarietà, perché i teoremi del limite centrale e le leggi dei grandi numeri valgono per i dati stazionari, con condizioni aggiuntive più tecniche.
- ==è cruciale sapere che la serie è stazionaria==

*(slide 60)*

> [!question] Da verificare: "in più non devo fare un po' di integrazione …, ma ho fatto semplicemente che non posso più … una distorsione", con due vuoti; il passaggio non si può ricostruire.

## Da dove viene la non stazionarietà

- Può dipendere da cambi nella media, nella varianza, nella struttura di correlazione.
- Con un AR del primo ordine $Y_t=\beta Y_{t-1}+\epsilon_t$, la stazionarietà dice che esiste un unico $\beta$ che lega $Y_t$ a $Y_{t-1}$ in tutto il campione.
- Se per un motivo imprevisto (una guerra, shock, il '70) la serie cambia inerzia, ci sono due medie, una prima e una dopo, mentre in un processo autoregressivo la media marginale $\alpha/(1-\beta)$ dovrebbe essere la stessa per tutte le osservazioni.
- Può essere che $\alpha$ o $\beta$ abbiano avuto uno shift (per esempio $\alpha$ da 1 passa a 2): la media non può più essere la stessa e non vale la stazionarietà.
- Un cambio brutale di parametri, per un evento o una sequenza di shock imprevisti, si dice break strutturale; nel modello autoregressivo è cambiato $\alpha$ o $\beta$, o tutte e due.

*(slide 65)*

> [!question] Da verificare: "alfa fratto un numero beta" si legge $\alpha/(1-\beta)$, come dimostrato poco prima.

## Il caso Exelon

- Dati reali: il beta del portafoglio di una società quotata su Standard & Poor's, Multi Utilities, osservata tra il 1991 e il 2000, quei dieci anni, con la regressione CAPM; la società è Exelon.
- Il beta non è statisticamente significativo, e neanche l'alfa di Jensen: un beta uguale a zero direbbe che il titolo è sconclusionato rispetto al mercato, cosa che non ci si aspetta.

*(slide 70)*

- Ad aprile del '98, mi sembra, una turbolenza di mercato ha coinvolto la società più di altre; si stima il CAPM prima e dopo il '98 per vedere se c'è stato un break strutturale tra Standard & Poor's ed Exelon.

> [!question] Da verificare: "1991 e il 2010" e "Exxon" si leggono "dal 1991 al 2000" (slide 69) ed "Exelon"; il mercato è l'indice S&P 500.

- Qui la regressione è statica anziché dinamica; i parametri sono cambiati? Dal '91 al '98 il beta è significativo, molto diverso da zero, 0,60, una cosa abbastanza normale.

*(slide 72)*

- Dopo il coefficiente cambia di segno ed è più o meno speculare: prima più 0,58, adesso meno 0,48; non è significativo, forse serve un modello più dinamico.
- Il beta dell'intero periodo è la combinazione di 0,58 e meno 0,48, che fa più o meno zero.
- Il parametro è cambiato drasticamente: l'evento del '98 ha cambiato il rapporto tra Standard & Poor's e la società, quindi c'è stato un break strutturale.

*(slide 73)*

> [!question] Da verificare: il docente dice "0,60" e poco dopo "più 0,58", mentre la slide 72 riporta 0.582303.

## Test di break strutturale con una variabile dummy

- Modello $y_t=\alpha+\beta x_t+\epsilon_t$ con una data $\tau$, nell'esempio il 1998, aprile, quarto mese; si bipartisce la regressione in un'unica operazione con una variabile dummy $D_t(\tau)$.
- La dummy è uguale a 1 se le osservazioni sono precedenti a $\tau$, sennò è zero, e poi 1 se $t$ è maggiore o uguale di $\tau$, quindi 1 da aprile '98 in poi e 0 prima.
- Regressione ausiliaria: $y_t=\alpha+\beta x_t+\gamma_0 D_t+\gamma_1 D_t x_t+\epsilon_t$, con $\gamma_0$ parametro per la dummy e $\gamma_1$ per la dummy per $x_t$.

*(slide 66)*

> [!warning] Correzione: il docente dice prima che la dummy vale 1 per le osservazioni precedenti a tau e poi 1 da aprile '98 in poi; vale la seconda formulazione, come nella slide 66 (0 fino a $\tau$ e 1 dopo).

- Con la dummy uguale a 0 il modello è $\alpha+\beta x_t$; con la dummy uguale a 1 è $\alpha+\beta x_t+\gamma_0+\gamma_1 x_t$, cioè $\alpha+\gamma_0$ più $(\beta+\gamma_1)x_t$.
- I due modelli sono equivalenti quando $\gamma_0$ e $\gamma_1$ sono entrambi uguali a zero: non c'è break strutturale.
- Se almeno uno dei due è diverso da zero, o l'intercetta o il coefficiente angolare sono cambiati tra pre e post: c'è stato un break strutturale, che fa pensare in maniera più critica all'ipotesi di stazionarietà.
- Lo stesso vale per il modello autoregressivo di primo ordine; si possono separare i due campioni e fare analisi separate, per avere stime ragionevoli.

*(slide 67)*

> [!question] Da verificare: "Quindi ciò che è un econometrico che stavo presto, cosa ho pensato" non si capisce e nel testo è "…".

## Break a data sconosciuta

- La procedura implica di conoscere $\tau$, aprile '98, ma potrebbe non essere palese o il cambiamento potrebbe essere graduale, senza un giorno sul giornale.
- Allora si calcola il test per qualsiasi $\tau$, dal primo all'ultimo giorno: $T$ test, e si guarda il massimo, il caso più sfavorevole rispetto al fatto che i parametri siano costanti.
- Se il massimo non corrisponde a un break, neanche nel caso peggiore c'è un break; se corrisponde, c'è stato almeno un break strutturale in quel giorno.
- Il test si chiama test di Wald; non si fa dal giorno 1 al giorno $T$, ma di solito si escludono circa il 30% delle osservazioni all'inizio e alla fine, per avere osservazioni sufficienti per i due modelli separati.

*(slide 68)*

> [!question] Da verificare: la slide 68 chiama QLR la statistica del massimo ($\max\{F(1),\dots,F(T)\}$) e la slide 71 "test del rapporto di verosimiglianza di Quandt" con il 15 percento escluso, contro "test di Wald" e "30%" del docente, che restano.

- ==primo esempio di non stazionarietà: quando i parametri cambiano con un qualche shock improvviso.==
- Se i parametri prima e dopo non sono cambiati non c'è break; se il break c'è stato, la soluzione è separare i due sottoperiodi per stimare e analizzare i modelli separatamente.
