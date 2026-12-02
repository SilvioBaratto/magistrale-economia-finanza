---
corso: Econometria
data: 2026-12-01
fonte: Audio/econometria/econometria_2026-12-01.txt
tipo: appunti-lezione
tags: [appunti, econometria]
revisione: trascrizione gpt-transcribe ripulita, fedele al parlato
integrato: 2026-12-01
---

# Serie storiche, stazionarietà e autocorrelogramma

## Le ipotesi del modello di regressione classico

Adesso quello che abbiamo fatto è stato rivedere in qualche modo il modello di regressione classico. I dati tipicamente sono pescati da una popolazione omogenea, quindi tutte le unità statistiche che io osservo vengono da una popolazione omogenea, vuol dire che è sufficientemente regolare. Se devo misurare l'altezza di una popolazione: 1,5 metri, 1 metro, 1,5 metri, le porzioni di popolazione sono 50 e 50, sono due popolazioni diverse che per qualche caso della vita sono finite nello stesso paese, voglio dire. Però in generale quelli sono un tipico esempio di popolazioni eterogenee, per cui non ha senso fare statistica in maniera congiunta. Cosa vuol dire? Vuol dire che se io calcolassi una media aritmetica di una popolazione di questo tipo, troverei 1,5 metri. 1,5 metri non va bene per descrivere né quelli piccoli né quelli grandi, di conseguenza la statistica è inutile.

> [!question] Da verificare: la trascrizione riporta "1,5 metri, 1 metro, 1,5 metri, le porzioni di popolazione sono 50 e 50"; dal seguito (media di 1,5 metri) i due gruppi sono uno basso e uno alto, ma le altezze non si stabiliscono.

Quindi il fatto che tutte le persone vengano descritte dalla stessa famiglia probabilistica, dalla stessa distribuzione di probabilità, vuol dire che tutte le caratteristiche che io osservo nel campione fanno riferimento sempre agli stessi parametri, in termini per esempio di media e varianza. Cioè tutte le persone in Italia devono essere coerenti con degli individui che guadagnano più o meno 50.000 euro l'anno e si disperdono intorno a quei 50.000 euro di tre volte 5.000 euro. Quindi becchiamo dentro persone che guadagnano 5.000 euro e persone che guadagnano 100.000 euro, poi se tutti sono più o meno così. Quindi deve essere regolare in quel senso. Se ho distribuzioni tutte a curve potrebbe essere un problema, tipo le persone basse e le persone alte: vuol dire che ci sono più medie nella popolazione, quindi se stimo un'unica media ho un problema, stimo una media delle medie e quindi quello è il problema.

> [!question] Da verificare: dopo l'esempio dei redditi la trascrizione riporta "Adesso dico a spam." (forse "a spanne"), che non compare nel testo. Poi riporta "distribuzioni tutte a curve"; il termine non si stabilisce.

I dati sono indipendenti per il fatto che io pesco le persone che entrano nel mio campione a caso, cioè il fatto che io sono nel campione non influenza la vostra probabilità che voi possiate entrare nel campione. È l'idea del campionamento casuale semplice, non esiste nella vita reale, però diciamo che è una buona approssimazione, o comunque è comodo per capire almeno i meccanismi base.

> [!question] Da verificare: la trascrizione riporta "io peso le persone che entrano nel mio campione a caso"; "pesco" è ricostruito dal contesto ("pescati" all'inizio della lezione).

## Le serie storiche: i tassi di interesse degli Stati Uniti

Adesso entriamo in un mondo di serie storiche. Vorrei utilizzare i metodi statistici che abbiamo utilizzato fino ad adesso, quindi il modello di regressione principalmente, e vorrei fare test, costruire dei modelli per fare le previsioni, calcolare intervalli di confidenza. Questo è un grafico tipico di una serie storica macroeconomica, sono i tassi di interesse a breve degli Stati Uniti su base mensile partendo dal '54 fino al 2022.

![Slide 4](../assets/econ-06/fig01.png)

### Le osservazioni non sono indipendenti

Ora, prima cosa, secondo voi i tassi di interesse nel tempo, che sono le mie osservazioni, sono indipendenti oppure no? Il fatto che oggi i tassi sono al 4%, influenzerà la probabilità di osservare dei tassi al 4% domani oppure no? Oppure al 2% o al 7%? Dato che oggi è al 4%, domani può essere 20% o 0% oppure no? No, sono variazioni troppo grandi. Se succedesse una roba del genere penso che staremmo qua a raccontarcela per i prossimi vent'anni, peggio del 1986. Il punto è che le osservazioni sono legate, vuol dire che se oggi i tassi sono al 4%, probabilmente domani sono al 3,9, 4,1, non tanto di più. Vuol dire che c'è un legame temporale tra le osservazioni e non posso dire che sono indipendenti. Quello che succede oggi è legato a quello che è successo ieri ed è legato a quello che succederà domani. Cominciamo subito: le ipotesi del modello di regressione fino a un minuto fa non valgono già più. Non c'è indipendenza nelle osservazioni. Quindi se oggi il prezzo di Eni è 25, domani non sarà 5, non sarà 40, probabilmente sarà 24,9 o 25,3.

> [!question] Da verificare: dopo l'esempio di Eni la trascrizione riporta "Adesso vedo se c'è un po' di volatilità."; la frase non si ricostruisce con certezza e non compare nel testo.

### Le osservazioni non sono identicamente distribuite

Secondo problema: possiamo dire che i dati sono identicamente distribuiti? Cioè cosa vuol dire identicamente distribuiti? Vuol dire che tutte le osservazioni provengono dalla stessa distribuzione di probabilità, tipo una normale con media 3 e varianza 0,5, dico numeri a caso. Quindi tutte le osservazioni dovrebbero essere coerenti con un'unica distribuzione di probabilità, con un'unica media, un'unica varianza. Questo vuol dire identica distribuzione. Che sia normale, t di Student o quello che volete, ma è un'unica distribuzione con un unico set di parametri.

Ora, questi dati fanno pensare a una distribuzione, a osservazioni che vengono da un'unica distribuzione di probabilità oppure no? Risposta: no. Perché? Perché se guardo i dati per un periodo abbastanza lungo, dal 2005 al 2022, vedete che più o meno, a parte qualche picco, avete una distribuzione di probabilità con media molto bassa e una certa variabilità. Se andiamo negli anni '80, se ho fatto un istogramma, vedete che avete una distribuzione di probabilità centrata più o meno sul 15% con una certa variabilità. Se prendiamo gli anni '60 avete una distribuzione di probabilità da cui mi aspetto che vengano i dati, che avrà una media del 2,5% e varianza di qualcosa. Il grafico per farvi vedere questa intuizione è questo.

![Slide 5](../assets/econ-06/fig02.png)

Lasciate stare che le distribuzioni sono un po' così perché non sono andato a trovarmi gli intervalli di tempo con le funzioni belle.

> [!question] Da verificare: la trascrizione riporta "con le funzioni belle, i modali, tutto qua"; "i modali" non si stabilisce.

Però ogni dieci anni sono andato a calcolarmi la distribuzione delle osservazioni sui tassi di interesse. Se guardi la distribuzione dal '54 al '59, ogni dieci anni, a parte il primo periodo che è lungo cinque anni, vedete che avete una distribuzione di probabilità che è ragionevolmente così. Se andiamo dall'80 all'89 la distribuzione di probabilità è completamente diversa da quella. Questo mi fa pensare che probabilmente non esiste un'unica distribuzione di probabilità che mi descrive tutta la serie storica di dati, tutto il percorso evolutivo dei tassi di interesse. È più ragionevole pensare che la distribuzione di probabilità dei dati sia cambiata nel tempo.

Ma questo cosa vuol dire? Ora, lasciamo stare che il grafico è così com'è, però vuol dire che se io dovessi calcolare la media aritmetica dei tassi di interesse per capire qual è il tasso medio negli ultimi 50 anni o 60 anni, cosa ottengo? Otterrò un numero che è più o meno qua. Ma questo numero non mi serve per descrivere cosa succede in questo decennio, non mi serve per descrivere quello che succede in questo decennio, questo decennio e questo decennio. In generale, il numero che ottengo qua è un qualcosa che non mi descrive praticamente niente, a meno che non prendo una ventina d'anni in mezzo al campione. Ma la media aritmetica dovrebbe descrivere tutte le osservazioni. Cosa faccio se io ottengo una stima che è più o meno qua? La mia stima in realtà sarà una media tra la stima che ottengo qua, la stima che ottengo qua, la stima che ottengo qua, la stima che ottengo qua e avanti così. Cioè ==quello che osservo è una media di medie, alla fine, che non rappresenta niente==. È come avere persone molto alte e molto basse, la media un metro e mezzo, ma quel metro e mezzo non soddisfa nessuno, non descrive nessuno veramente. Questa media qua non descrive praticamente niente dal punto di vista operativo. E questo perché i dati vengono da famiglie diverse, tutte normali con medie diverse.

Quindi se metto insieme tutti i dati in un unico calderone, ottengo una media, non una media per ogni singolo periodo, che è abbastanza inutile come indicatore. Quindi il problema molto spesso nelle serie storiche è che i dati, per via degli shock che vanno nel tempo, vengono da famiglie probabilistiche diverse. Vuol dire che se io metto insieme i dati che compongono la serie storica e ci faccio della statistica descrittiva, ottengo dei numeri che certamente posso calcolare, ma che non possono essere interpretati perché non vogliono dire niente. Sono un miscuglio di effetti di periodi storici troppo eterogenei tra di loro.

> [!question] Da verificare: la trascrizione riporta "Non dire che se io metto insieme i dati"; "Vuol dire che" è ricostruito dal contesto.

Quindi rispetto al modello di regressione originale abbiamo la non indipendenza e la non identica distribuzione. La non indipendenza, e queste cose qua tra l'altro, mi creeranno problemi non solo per calcolare le medie e le varianze marginali, ma anche per applicare i teoremi del limite centrale e la legge dei grandi numeri, che in questi contesti non funzionano. Non sempre funzionano, a meno che non faccio delle ipotesi aggiuntive. Però mi interessa che vi sia chiaro questo problema. ==Con le serie storiche non posso pensare né all'identica distribuzione né all'indipendenza delle osservazioni.== Il motivo perché mi crea un problema è che, se pensate a fare la media dei tassi della serie storica così, io ottengo un numero che non è soddisfacente per nessun periodo storico di rilievo. Questo è il problema sottile. La statistica non serve più a niente in questo contesto, sempre che serva a qualcosa.

Quindi abbiamo definito il problema, la complicazione rispetto al modello di regressione. Adesso un po' di definizioni. Prima di queste definizioni ce n'è una un po' più importante.

## Il processo stocastico

Quando penso ai dati osservati nel tempo devo pensare a un concetto astratto che si chiama processo stocastico, che in pratica è una sequenza di variabili casuali. Mentre nei dati indipendenti ogni osservazione è a sé stante, è un'estrazione casuale, quindi è aspettata da una variabile casuale a sé stante, nell'ambito delle serie storiche, siccome sono dipendenti tra di loro, devo considerare tutte le variabili casuali che generano le osservazioni in maniera congiunta. Dal punto di vista matematico-probabilistico questo si chiama processo stocastico, non è altro che una sequenza di variabili casuali che descrivono un fenomeno. Questa sequenza è infinita, quindi parte da meno infinito, prima che esistesse il mondo, e finirà dopo che sarà finito il mondo. Quindi questo è un processo stocastico con una sequenza. Questa è una definizione molto all'acqua di rose, poi fatta bene richiederebbe della matematica avanzata. Comunque in generale è una sequenza di variabili casuali, chiamiamole indicizzate da un parametro fissato che è il tempo, nel nostro contesto sarà il tempo. Quindi avrò $X_0$, $X_1$, $X_2$, $X_3$, $X_4$, $X_{-50}$, $X_{1000}$.

*(slide 3)*

> [!question] Da verificare: la trascrizione riporta "è aspettata da una variabile casuale a sé stante"; il verbo non si stabilisce.

Queste variabili casuali come sono fatte? Quello che mi interessa però, ogni variabile casuale avrà una sua propria caratteristica. Ogni tasso di interesse sarà osservato come realizzazione di una distribuzione di probabilità con una certa media. Negli anni '80 mi sarei aspettato che i tassi di interesse fossero distribuiti come una normale con media del 18% e varianza 0,1. Vuol dire che la variabile casuale che descrive i tassi negli anni '80 avrà media 18%. Quella che mi descrive i tassi adesso avrà la media 3%. Quella che mi descrive i tassi 5 anni fa, 0.

> [!question] Da verificare: la trascrizione riporta "0, ok? Zero over 1."; il valore dopo "0" non si stabilisce.

Quindi ogni osservazione ha una sua media. E questa è la formalizzazione del fatto che i dati non sono identicamente distribuiti. Dopodiché ogni osservazione avrà una sua varianza. E se guardo coppie di osservazioni dello stesso processo stocastico potrei guardare la covarianza. Qui si parla di autocovarianza, che se la riscalo è autocorrelazione, quindi è il livello di dipendenza lineare che ogni osservazione ha con se stessa nel passato o nel futuro. Quindi posso misurare il livello di dipendenza tra due osservazioni, tra due variabili casuali nel tempo, tramite la correlazione, dove avete sempre lo stesso processo stocastico $Y$ ma indicizzato.

Se volessi misurare la dipendenza tra il tasso di interesse di oggi rispetto a quello del mese precedente, ricordatevi i dati sono mensili, dovrei prendere tutte le coppie oggi, un periodo prima, calcolare la correlazione, quella è la stima. Quindi ho $Y$ oggi con $Y$ ieri, poi $Y$ ieri con $Y$ l'altro ieri. Costruisco tutte queste coppie, con le coppie mi calcolo i prodotti incrociati, ci faccio la media e scalo per la varianza. E questa è un po' l'idea. Quindi ogni osservazione ha delle caratteristiche non solo individuali ma anche legate, c'è anche un legame tra le osservazioni che lo misuro con la correlazione tra osservazioni nel tempo che chiamo autocorrelazione perché fa riferimento allo stesso processo.

## La serie storica

Una serie storica è semplicemente un pezzettino di un processo stocastico, è semplicemente qualcosa che osservo dal tempo zero al tempo $T$ maiuscolo. Nel nostro esempio era da gennaio 1954 a dicembre 2022. Quindi $t$ uguale a 1, la prima osservazione fa riferimento alla prima data di calendario, $T$ maiuscolo è l'ultima data di calendario del mio foglio Excel, dei dati del mio foglio Excel. Serie storica quindi è un sottoinsieme di un processo stocastico, una frazione. Questo è quello che mi interessa a questo livello, non di più. Poi la matematica è veramente tosta, questa.

> [!question] Da verificare: il docente dice "da gennaio 1954 a dicembre 2022"; la slide 4 riporta "Fed funds mensili osservati da luglio 1954 ad ottobre 2022". Si riporta ciò che ha detto il docente.

Però, a questo punto, se pensassi fino alla settimana scorsa, se calcolassi l'autocorrelazione tra le osservazioni, che sono calcolate in maniera indipendente, avrei che tutti sono indipendenti, quindi l'autocorrelazione tra qualsiasi coppia di unità statistiche sarà comunque sempre zero, essendo tutti indipendenti in un campione, quindi qua invece no.

## Notazione

Adesso cominciamo con un po' di notazione, linguaggio. La serie storica, chiamiamola $Y$ maiuscola, utilizzerò lo stesso simbolo per indicare la serie storica come sequenza di variabili casuali da 1 a $T$ e quella che osservo, che è il foglio Excel effettivamente che ho a disposizione su cui voglio fare i calcoli. L'osservazione la chiamo $Y_t$, vuol dire $t$ è tipicamente $t$ minuscolo, è l'indice del periodo attuale. $t$ indica anche la frequenza delle osservazioni. $t$, $t+1$, $t+2$ fa riferimento a una sequenza temporale. Se ho dati giornalieri vuol dire che $t$ è oggi, $t+1$ è domani, $t+2$ dopodomani. Se i dati sono trimestrali vuol dire che $t$ è questo trimestre, $t+1$ è il prossimo trimestre e avanti così. Se ho dati annuali, $t$ è 2026, $t-1$ 2025. Quindi l'interpretazione della frequenza dipende davvero dal problema. Usiamo un $t$ generico per dire $t$ minuscolo è oggi. Quindi $Y_t$ è l'osservazione di oggi. Potete pensarla sia come variabile casuale sia come osservazione che viene da quella variabile casuale.

Si parla di ritardo per indicare le osservazioni passate rispetto a oggi. Se $t$ è oggi, $t-j$ mi racconta cosa è successo $j$ periodi fa. Quindi ieri è, periodo precedente, $t-1$; due periodi fa è $t-2$. Si chiamano ritardi di ordine $j$, che mi dicono quanto lontano vado nel tempo. Ora, utilizzo questa notazione perché quello che voglio fare è cercare di capire qual è la relazione temporale tra le variabili, perché se io sapessi che la relazione tra ieri e oggi è una correlazione al 50%, mi posso aspettare che quella correlazione ci sia anche fra oggi e domani, e questa correlazione la potrei sfruttare per prevedere la variabile domani, che non ho ancora osservato.

*(slide 6)*

Sarà più chiaro fra un secondo. Poi quella correlazione è un parametro di un modello di regressione, alla fine, non lo spiego fra un attimo.

> [!question] Da verificare: la trascrizione riporta "non lo spiego fra un attimo"; il contesto fa pensare a "lo spiego fra un attimo".

## La differenza prima e la variazione percentuale

==Un'altra cosa importante è la differenza prima.== Certe volte non è così interessante guardare alla serie storica originale, tipo i prezzi di un asset finanziario, Standard & Poor's oggi, ma se ho un portafoglio mi interessa capire se ci guadagno o ci perdo. Quindi quello che mi interessa è studiare le variazioni di prezzo, perché mi dice se sto guadagnando oppure no. La differenza prima non è altro che la variazione tra quello che ho osservato oggi e quello che ho osservato ieri, il periodo precedente. Potrei calcolare variazioni di ordine superiore, cioè la differenza tra oggi e due periodi fa, oggi e tre periodi fa, e avanti così. Se volessi sapere, con dati giornalieri, qual è la variazione del mio portafoglio in termini di euro tra oggi e un anno fa, faccio: valore del portafoglio oggi meno il valore del portafoglio 252 giorni fa, che sono i giorni di trading. Se calcolo questa variazione, potrebbe essere una differenza di ordine 252. Quindi mi interessa non tanto quanto vale Standard & Poor's, mi interessa quanto varia Standard & Poor's, perché è là che ci si fanno i soldi. A chi se ne frega se vale 100 o vale 1000, io voglio guadagnare il 5% o il 10%. Quindi mi interessa la variazione.

> [!question] Da verificare: la trascrizione riporta "è là che ci fa sui soldi"; "ci si fanno i soldi" è ricostruito dal contesto.

Ora, altro problema: un asset lo valuto in euro, dollari, la valuta che volete. La variazione di prezzo non mi dice troppo in termini di quanto ci guadagno se ho un portafoglio. E mi dicono: "Hai guadagnato 1000 euro." Bene, ma se il mio portafoglio è di 2 milioni di euro, 1000 euro è pochissimo. Non compro neanche il titolo di Stato, mi danno così poco. Quindi vorrei sapere non tanto quanto varia il mio portafoglio in termini unitari, ma quanto varia in percentuale. Ma sappiamo benissimo che il logaritmo mi serve proprio a questo: anziché guardare la differenza, calcolo la differenza logaritmica, ottengo il rendimento, moltiplicato per 100.

Quindi un'idea potrebbe essere: se la mia serie storica assume solo valori positivi, e i prezzi lo assumono, e ci applico il logaritmo, ==se calcolo la differenza prima sulla serie logaritmica, posso interpretare quella variazione come variazione percentuale o rendimento==. Ma questo viene proprio dal modello di regressione: se ho una differenza logaritmica, più o meno è una variazione percentuale. Quindi questa roba, 100 volte la variazione della variabile in scala logaritmica, la posso approssimare con una variazione percentuale. Posso anche qua usare le variazioni esatte, ma in generale in finanza si fa questa. E questa è la sua definizione, quindi: osservazione con qualche ritardo, $Y_{t-j}$, differenza prima, differenza prima in logaritmo, che la interpreto come una variazione percentuale. Questi sono i concetti base. Saltiamo la stabilizzazione della varianza.

*(slide 6)*

## Distribuzione marginale e distribuzione condizionale

Volevo solo richiamarvi a un paio di concetti, cioè la distribuzione marginale e la distribuzione condizionale. Prima avevo detto: vorrei calcolare la media dei tassi di interesse in un periodo molto lungo, quindi mi interessa la media marginale e volevo utilizzare la media campionaria, però abbiamo visto che i dati sono troppo irregolari, quindi non serve troppo calcolare la media campionaria su quella serie storica. Ma in realtà, se voglio costruire un modello statistico, come abbiamo visto nel modello di regressione, quello che mi interessa è la media condizionale, cioè come varia la $y$ condizionatamente a alcuni regressori. Quindi volevo farvi un esempio giusto per stilizzare questo concetto nell'ambito delle serie storiche, perché fra un attimo lo vedremo.

### L'albero binomiale

Questo è un albero binomiale, è un algoritmo che si usa moltissimo per fare un pricing di opzioni sia europee che americane. Quindi se voi volete valutare il prezzo di un'opzione, molto spesso usate algoritmi di questo tipo, che sono banali ma funzionano abbastanza bene perché approssimano relativamente bene l'evoluzione dei possibili scenari futuri che un asset può avere in termini di prezzi.

![Slide 15](../assets/econ-06/fig03.png)

Quindi supponiamo che oggi sia il tempo zero. Io so che il mio asset al giorno zero valga 4 euro, quindi $S_0 = 4$. Con certezza, la probabilità che $S_0$ valga 4 è uguale a 1. Facciamo finta che è il prezzo di ieri, quindi l'ho visto sulla quotazione di chiusura e avanti. E ipotizzo che domani i prezzi possano salire con una certa probabilità o scendere con una certa probabilità. Ho ipotizzato la probabilità di salire al 40% e di scendere al 60%. Se sale il valore aumenta e va a 8, se scende si dimezza e va a 2. È uno schema arbitrario. Dopodiché lo stesso schema si ripete il giorno dopo. Se sono in questa condizione e sale con probabilità 40%, avrò che il mio asset dopo due giorni varrà 4. Dopo due giorni in questo caso avrò 1. Se invece sono in questo ramo del grafo, avrò che se sale due volte di fila avrò 16 e siamo a 4.

### La distribuzione marginale nell'albero

Ora, la distinzione tra distribuzione condizionale e distribuzione marginale è questa. Se a me interessa oggi sapere quali sono i possibili scenari che dovrei poter affrontare fra due giorni, quello che devo guardare è questa sequenza di alfa. Avrò che 16 lo osserverò con probabilità 0,4 alla seconda, 40% alla seconda; 1 lo osserverò con 60% alla seconda; 1 meno quei due numeri ottengo la probabilità di avere una successione intermedia in cui non ho variazione. Quindi, se devo decidere oggi cosa succede fra due periodi, non ho informazioni intermedie che posso utilizzare, questi sono tutti gli scenari, vuol dire che la distribuzione marginale dei miei prezzi al giorno 2 è questa, questa o questa con certe probabilità. Questa con probabilità 0,6 alla seconda, questa 0,4 alla seconda, questo 1 meno 0,6 alla seconda, meno 0,4 alla seconda. Questo è quello che può succedere. Non ho informazioni per poter prevedere meglio quello che potrà succedere. L'unica informazione è che oggi ho un evento certo. Questa sequenza di eventi è la distribuzione marginale.

> [!question] Da verificare: la trascrizione riporta "questa sequenza di alfa"; il termine non si stabilisce. Inoltre riporta "0,4 la seconda", "0,6 la seconda" e, nell'ultimo termine, "meno 0,4" senza esponente; la slide 16 riporta $0.4^2$, $0.6^2$ e per il valore intermedio $0.4 \times 0.6 + 0.6 \times 0.4$, e si adotta la forma "alla seconda".

Lo stesso, se volessi sapere, prevedere oggi cosa succederà domani, devo guardare a questo pezzo dell'albero. Questo pezzo dell'albero mi dice che al giorno 1 la mia variabile casuale asset avrà valore 8 con probabilità 40% e 2 con probabilità 60%. Quella è la distribuzione marginale al giorno 1. Quindi $S_0$ ha una distribuzione di probabilità che assume valore 4 con probabilità 1 e 0 altrimenti. Al giorno 1 $S_1$ avrà questi due valori con le rispettive probabilità, al giorno 2 avrò questi tre valori con le loro rispettive probabilità. Queste sono le distribuzioni marginali giorno per giorno.

### La distribuzione condizionale nell'albero

Però, se avessi informazioni aggiuntive, se volessi prevedere cosa succede a due giorni, sapendo cosa è successo il giorno prima, potrei usare questa informazione per migliorare la mia capacità previsiva. Se sapessi, per esempio, che il primo giorno il prezzo è andato giù e sfrutto questa informazione, automaticamente questi due risultati li posso escludere perché da qua questi eventi hanno probabilità zero, in pratica, mentre gli unici eventi possibili sono questi due qua. Posso stare che questi due sono a 4, però in realtà cambia la probabilità.

> [!question] Da verificare: la trascrizione riporta "Posso stare che questi due sono a 4"; la frase non si ricostruisce con certezza.

Cosa vuol dire? Vuol dire che se giorno 1 il prezzo è uguale a 2, vuol dire che domani può essere 4 o 1, non può essere 16. Escludere informazioni vuol dire che sto condizionando la mia distribuzione marginale rispetto a informazioni aggiuntive che sono date da questo. Vuol dire che la distribuzione condizionale di $S_2$, sapendo che $S_1$ vale 2, è data da questi due eventi. Se $S_1$ fosse uguale a 8, posso escludere questi due eventi perché hanno probabilità nulla e posso in qualche modo prevedere quello che succederà dopodomani riducendo il livello di incertezza. Quindi la distribuzione marginale mi prende in considerazione tutti i possibili eventi e non posso utilizzare nessuna informazione aggiuntiva che non sia la probabilità associata agli scenari. Se invece volessi prevedere cosa succede a 2, sapendo cosa è successo a giorno 1, allora posso escludere eventi perché diventano impossibili e di conseguenza quello che vado a vedere è la distribuzione condizionale, cioè la distribuzione di $S_2$ sapendo che $S_1$ ha assunto un certo valore.

> [!question] Da verificare: prima di "Se invece volessi prevedere" la trascrizione riporta "Se utilizzo l'informazione intermedia, allora quello che vado a vedere è quindi ho la distribuzione marginale, che è questa distribuzione con questi"; la frase non si ricostruisce e non compare nel testo.

==Questo è importante perché i modelli econometrici guardano alla distribuzione condizionale==, sapendo che oggi i prezzi, i rendimenti sono al 3%, domani cosa saranno. Diverso dal dire come saranno i rendimenti fra dieci anni: devo semplicemente sperare di avere una distribuzione di probabilità, e qualsiasi valore che viene da quella distribuzione di probabilità diventerebbe plausibile. Quindi ho momenti condizionali, legati alle distribuzioni condizionali, e momenti marginali. Questa solo per richiamarvi un attimo. Adesso sarà più chiaro, va bene? In realtà adesso mi interessa distinguere tra momenti marginali e momenti condizionali, cioè vengono da distribuzioni condizionali e marginali.

> [!question] Da verificare: la trascrizione riporta "Avete, come dire, evoluzioni temporali, quindi il condizionamento marginale dipende da... uso l'informazione intermedia" e "Ma sono solo tabelline da attenzione"; troppo confusi, non compaiono nel testo.

## La stazionarietà debole

Per poter usare metodi statistici con dei dati in serie storica, vi avevo detto prima che la serie non può essere troppo irregolare nel tempo, perché se poi faccio le medie aritmetiche vado a mischiare effetti che non sono coerenti tra di loro. E quindi quello che osserverò dai miei numeri non sarà il problema, il problema è che non servirà a niente. Quindi ho bisogno di fare delle ipotesi che mi permettano di poter interpretare la media aritmetica come un indicatore di centralità unico, non come una media di indicatori di centralità che fanno riferimento a periodi diversi.

L'ipotesi più classica che si fa nell'ambito delle serie storiche, che non è sufficiente ma è più o meno per dare un'idea, è che il mio processo stocastico, la mia serie storica che viene dal processo stocastico, sia debolmente stazionaria, che vuol dire sostanzialmente che è stabile nel tempo. Cosa vuol dire questo? Vuol dire che tutte le osservazioni che io prendo dal primo periodo all'ultimo periodo hanno tutte un'unica media marginale, hanno tutte una costante varianza marginale. Quindi non sto guardando alla dipendenza temporale tra osservazioni, ma tutte le osservazioni sono in pratica coerenti con un'unica media e un'unica varianza. In più, ==la struttura di autocorrelazione, cioè la dipendenza tra le osservazioni, non dipende da quando osservo le variabili, ma dipende da quanto sono distanti==. E questo sarà importantissimo per l'applicazione statistica.

*(slide 60)*

Cosa vuol dire? Vuol dire che se calcolo la dipendenza tra la prima e la quinta osservazione, otterrò un numero, 0,3, e se calcolo la dipendenza tra la centesima e la centocinquesima osservazione, che è la stessa distanza, la correlazione deve essere la stessa. Quindi non dipende da quando osservo le cose, ma da quanto distanti sono le cose. Quindi anche il livello di dipendenza deve essere sufficientemente stabile.

> [!question] Da verificare: il docente dice "la prima e la quinta osservazione" e "la centesima e la centocinquesima" e afferma che hanno la stessa distanza; come dette, le due distanze sono 4 e 5. Si riporta ciò che ha detto il docente.

### Il modello autoregressivo e la stima di beta

Ipotizzare che tutte le osservazioni abbiano più o meno la stessa media e stessa varianza lo posso capire, ma perché ho bisogno di questa condizione? Beh, questa condizione mi serve se penso a un modello esempio classico nell'ambito delle serie storiche che si chiama modello autoregressivo. Il modello autoregressivo non è altro che un modello di regressione in cui quello che succede oggi dipende da quello che è successo ieri. Quindi $Y_t = \alpha + \beta Y_{t-1}$, dove $Y_{t-1}$ è l'informazione precedente che non è altro che un regressore. Prima lo chiamavo $X$, adesso lo chiamo $Y_{t-1}$ perché è un po' più preciso, più un termine d'errore.

Ora, se dovessi stimare un modello di regressione semplice, cosa devo fare? Devo calcolare la covarianza tra $Y_t$ e $Y_{t-1}$ fratto la varianza di $Y_{t-1}$, giusto? Quello è da dove nasce lo stimatore dei minimi quadrati.

> [!question] Da verificare: la trascrizione riporta "Ma con da che riesco a identificare correttamente il parametro beta?"; non si ricostruisce e non compare nel testo.

Primo, cosa devo fare per calcolare la covarianza? Devo prendere tutte le coppie di osservazioni con la precedente e farci la media. Quindi devo calcolare i prodotti incrociati tra $Y_1$ e $Y_0$, $Y_2$ e $Y_1$, $Y_3$ e $Y_2$, e avanti così. Perché qua la condizione di stazionarietà è importante? Perché quello che faccio è guardare alla struttura di dipendenza tra osservazioni vicine abbastanza. Se la dipendenza cambiasse, se per esempio la correlazione a ritardo uno tra $Y_t$ e $Y_{t-1}$ nel 1950 era 0,6 e poi diventa 0,9 negli anni attuali, vuol dire che quando metto insieme tutte le coppie di osservazioni, la mia stima beta sarà una media tra 0,6 e 0,9. Sto mettendo insieme delle osservazioni che hanno caratteristiche di dipendenza diverse e questo si riflette nella stima di beta che sarà un misto di diversi beta che erano presenti nel passato.

Quindi se il beta cambia, allora pensiamolo così: supponiamo che nel tempo il beta cambi, vuol dire che quando utilizzo i dati in questi modelli beta otterrò un beta piccolo, un beta grande che poi si mischiano insieme. Quindi stimando con una serie storica molto lunga, questo parametro è semplicemente la media di differenti beta che potevano aver senso in periodi storici diversi. Se la correlazione cambia, mi aspetto una correzione di quel tipo. Si riflette nel fatto che magari le osservazioni tra $Y_t$ e $Y_{t-1}$ fino agli anni '70 era 0,3, adesso è 0,9; se metto tutto insieme il mio beta sarà una media tra 0,3 e 0,9. Per avere un unico beta che abbia un senso, ==ho bisogno che tutte le osservazioni abbiano lo stesso livello di dipendenza da inizio alla fine==, perché è proprio come calcolo la varianza, che non è altro che questo.

> [!question] Da verificare: la trascrizione riporta "è proprio come calcolo la varianza, che non è altro che questo"; dal contesto (media dei prodotti incrociati) potrebbe essere la covarianza, ma non si stabilisce.

Quindi ho bisogno di fare un'ipotesi di comodo che mi garantisca che, una volta che ho una covarianza stabile che non dipende da quando osservo le osservazioni ma solo da quanto vicine o lontane sono, mi garantisco un unico beta che vada bene dall'inizio alla fine. Sennò cosa devo fare? Devo prendere i dati vecchi, stimare il mio beta, prendere i dati nuovi, stimare un altro beta e poi fare analisi separate, sottocampioni separati. Ma se volessi usare un unico beta per tutta la popolazione, ho bisogno che tutte le coppie di osservazioni siano coerenti con un unico parametro, non con tanti parametri. È lo stesso problema di avere osservazioni che vengano tutte da distribuzioni di probabilità con la stessa media, solo che qua lo fate con le covarianze, ma il concetto è lo stesso.

> [!question] Da verificare: la trascrizione riporta "non dipende da quando servono le osservazioni"; "osservo" è ricostruito dal contesto.

Quindi questo è il problema. Quello è un modello che si chiama autoregressivo del primo ordine, è un modello standard nell'ambito delle serie storiche ed è un benchmark anche perché è da qua che parto per costruire qualsiasi problema più complicato. Ora, quindi la stazionarietà, cioè quella condizione buffa sulle covarianze, mi serve per dire che esiste un unico beta dal primo giorno all'ultimo giorno. Se avessi beta differenti, se andassi a usare tutti i dati per stimare caratteristiche di una serie storica in termini di dipendenza che sono differenti, allora quello che vado a stimare non è il $\beta_1$, né il $\beta_2$, ma un $(\beta_1 + \beta_2)/2$, che non è necessariamente l'effetto marginale. Questa è un po' l'intuizione. Quindi ==la stabilità della mia traiettoria è importante per poter fare statistica==. I dati devono essere sufficientemente stabili non solo in media e varianza, ma anche nel loro livello di dipendenza. Lo vedete se pensate a cosa fare con la dipendenza. Cosa è la dipendenza? È un parametro di un modello di regressione.

## Media marginale e media condizionale nel modello autoregressivo

Visto che ci siamo, ragioniamo su media marginale e media condizionale. Ipotizziamo che tutte le osservazioni $Y_t$, cioè $Y_1$, $Y_2$, $Y_3$, $Y_{500}$, abbiano tutte la stessa media. Ipotizziamo che la media di $Y_t$ sia uguale a una costante, qualsiasi, chiamiamola $m$. Come posso calcolare la media marginale? Anzi, non definiamo niente qua. Diciamo che è costante, $m$. Supponiamo anche che i miei dati siano descritti correttamente da una dinamica di questo tipo. Come faccio a capire quali sono le caratteristiche, com'è fatta la media marginale dei dati ottenuti da questo processo, dove $\alpha$ e $\beta$ sono parametri supponiamo noti? Voglio calcolare la media marginale. La media marginale non è altro che la media di $Y_t$, che è uguale alla media di $\alpha + \beta Y_t$ più il termine d'errore, che tipicamente però ha media zero.

Ora, se sviluppo questa media pezzo per pezzo, ho la media di una costante che è una costante, più $\beta$ volte la media di $Y_t$ più la media di $\varepsilon_t$. Ora, questa roba è uguale a zero perché la media di un errore mi piace pensare che sia uguale a zero.

> [!question] Da verificare: la trascrizione riporta "se sviluppo questa media, il lineo da pezzo per pezzo"; "il lineo da" non si stabilisce e non compare nel testo.

Cosa so dal mio modello di regressione? Che la media di $Y_t$ è uguale alla media di $Y$... qua c'è un $t-1$, scusate, $t-1$, qua c'è un $t-1$, qua c'è un $t-1$. Per ipotesi di stazionarietà so che questa roba qua è uguale a questa roba qua. Tutte le distribuzioni di probabilità sono le stesse nel tempo, quindi vuol dire che la posso ribattezzare come la media di $Y_t$, tanto sono tutte uguali, quindi non ci tolgo il meno uno da qua. Quindi ottengo che questa roba è uguale a $\alpha$ più $\beta$ la media di $Y_t$.

> [!question] Da verificare: nel calcolo il docente dice "beta yt" dove il modello ha $Y_{t-1}$, e se ne accorge ("qua c'è un t meno uno, scusate"). Inoltre la trascrizione riporta "non ci tolgo il meno uno da qua"; dal passaggio (la media di $Y_{t-1}$ diventa la media di $Y_t$) il senso è che il pedice $t-1$ si sostituisce con $t$, ma la negazione non si stabilisce. Si riporta ciò che ha detto il docente.

Se dovessi calcolare la media marginale di $Y$, quindi cosa devo fare? Beh, porto questa roba di qua e risolvo in maniera banale, quindi ho che la media di $Y_t$ meno $\beta$ volte la media di $Y_t$ è uguale ad $\alpha$, che vuol dire, raccogliendo, che la media di $Y_t$ è uguale ad $\alpha$ fratto uno meno $\beta$. Ovviamente deve essere diversa da 1, perché sennò ho zero al denominatore. Quindi, se i miei dati sono descritti da un processo autoregressivo del primo ordine con $\beta$ diverso da 1, faremo poi, sottolineiamo il fatto che ==$\beta$ deve essere minore di 1 per motivi pratici, anzi più che pratici, necessari==, vuol dire che la mia traiettoria, la mia serie storica deve avere una media comune che è data da questa quantità qua, il rapporto tra l'intercetta e 1 meno $\beta$. Questa è la media marginale.

Se invece dovessi guardare al modello, mi interessa la media condizionale, quindi avrò che la media di $Y_t$ dato il suo passato, che è il regressore, è uguale ad $\alpha$ più $\beta Y_t$. Questa è la media condizionale e questa è la marginale. Quindi da qua i due concetti. ==La stazionarietà è un'ipotesi che faccio sui momenti marginali, non sui momenti condizionali.== Ovviamente c'è un legame tra i due, perché se la media condizionale è sta roba qua, è descritta da sta roba qua, sulla base di questo posso calcolare la media marginale. Quindi non sono due concetti slegati, ma sono distinti.

> [!question] Da verificare: per la media condizionale il docente dice di nuovo "alfa più beta y_t", senza il ritardo che nel modello è $Y_{t-1}$. Si riporta ciò che ha detto il docente.

Quindi la stazionarietà mi dà delle condizioni di regolarità sulla struttura di dipendenza. Tutti i dati devono essere abbastanza stabili nel tempo in termini di media, varianza e di dipendenza tra osservazioni.

### Un grafico di una serie stazionaria

Vediamo se ce l'ho qua, un grafico di una serie stazionaria.

![Slide 34](../assets/econ-06/fig08.png)

Adesso questa è più che stazionaria, è una sequenza di osservazioni indipendenti. Avete una sequenza di numeri con media costante, oscillazioni intorno alla media e le oscillazioni sono anche abbastanza regolari. Le oscillazioni regolari vuol dire che avete una varianza marginale abbastanza stabile. Anche se poi si vedrà che c'è variazione sul tema. Questa è un po' l'idea.

## L'autocorrelogramma

Una cosa importante, ma poi ve la riprendiamo domani: quando vado a studiare le caratteristiche dei dati, quello che mi interessa, essendo dati nel tempo, ==voglio vedere come cambia la dipendenza tra le osservazioni nella stessa serie storica==. Quindi mi può interessare sapere quanto è forte la dipendenza tra due giornate contigue o quanto è forte la dipendenza tra quello che succede oggi e quello che è successo una settimana fa. Tipicamente questo tipo di analisi viene fatta tramite un grafico, un grafico che ha due sottografici: uno si chiama autocorrelogramma e l'altro è l'autocorrelogramma parziale.

Ora, che cos'è l'autocorrelogramma? L'autocorrelogramma non è altro che questa parte qua, un grafico con barrette verticali. Ogni barretta verticale mi dice qual è la struttura di dipendenza tra un'osservazione e un'osservazione a ritardo specificato qua sotto. Quindi questa barra mi dice qual è la correlazione tra $Y_t$ e $Y_{t-1}$. Questa barretta qua, in corrispondenza dell'indice 7, mi dice qual è la correlazione tra $Y_t$ e $Y_{t-7}$. E avanti così. Questa struttura grafica mi dà un'idea di come le osservazioni sono legate in termini di correlazione nel tempo, cioè dalla loro distanza.

> [!question] Da verificare: la trascrizione riporta "indipendentemente da quando lo sei"; la chiusa non si ricostruisce e non compare nel testo (il senso probabile è "indipendentemente da quando le osservo"). Il grafico commentato non si abbina con certezza a una slide: le slide 22, 25 e 35 hanno ciascuna un grafico ACF e PACF.

Tipicamente quello che mi aspetto è che se due osservazioni sono molto distanti tra di loro, la loro dipendenza sarà bassa. Cioè, se devo guardare la correlazione tra tassi di interesse oggi e tassi di interesse di tempo fa, mi aspetto che quei tassi siano molto incorrelati rispetto a quello che fa la Fed oggi. E quindi mi aspetto che quello che è successo molto tempo fa non abbia impatto nel decidere cosa succederà domani. Mentre mi aspetto che quello che è successo un mese fa sia molto dipendente da quello che succederà oggi e domani. Questo è l'autocorrelogramma. Adesso è finito il tempo, ve lo spiego meglio domani. Vedrete che tutte quelle barrette le potete pensare come le pendenze di regressioni semplici.

> [!question] Da verificare: la trascrizione riporta "tassi di interesse tempi di... il mio aspetto è che quei tassi"; "di tempo fa" e "mi aspetto" sono ricostruiti dal contesto.
