---
corso: Econometria
data: 2026-12-15
fonte: Audio/econometria/econometria_2026-12-15.txt
tipo: appunti-sintetici
tags: [appunti-sintetici, econometria]
revisione: sintesi a punti degli appunti della stessa lezione
---

# Cointegrazione, test di Engle-Granger e correzione dell'errore

## Ripresa della lezione precedente: la non stazionarietà e le differenze prime

- Con una serie non stazionaria nel modello di regressione non posso più fare test di ipotesi, o devo farli in maniera diversa: conviene capire prima se i dati sono stazionari, cioè relativamente stabili nel tempo.
- ==ci deve essere un unico parametro che descrive il legame tra due variabili o più variabili per ogni istante temporale==.
- Se la serie è stabile è difficile pensare che il parametro $\beta$, in un modello di regressione semplice covarianza fratto varianza, sia descritto da un unico numero, cambia nel tempo in maniera molto regolare.

> [!question] Da verificare: la trascrizione dice "se la serie è stabile" e "molto regolare", ma il senso richiederebbe "non è stabile" e "irregolare", e le slide non decidono.

- I dati non vanno bene se sono non stazionari, del tipo random walk; una correzione principale è guardare ai tassi di crescita anziché ai livelli: la differenza prima mi aspetto sia un processo stazionario, perché rimangono i termini d'errore.
- Con un processo integrato di ordine uno una differenza rende la serie stazionaria; con ordine due, tre o quattro servono più differenze.
- La variazione delle $x$ in scala logaritmica sono tassi di crescita, variabili stazionarie: vale la teoria asintotica più o meno standard, quindi stime e test come nel modello di regressione.

> [!question] Da verificare: "Se noi variabili a grandezze" e "non numerando molto" non sono comprensibili e la slide 106 non li scioglie.

*(slide 106)*

- Valgono le ipotesi standard: il regressore è esogeno, mi basta che il regressore di oggi sia incorrelato con l'errore di oggi; i momenti esistono, non c'è perfetta collinearità, valgono le ipotesi geometriche e le variabili sono stazionarie con dipendenza nel tempo abbastanza debole.
- Ogni regressore in qualsiasi momento è correlato con tutti i possibili regressori, in modo che posso stimare tranquillamente un modello autoregressivo.

> [!question] Da verificare: "il regressore mission exogenous in senso di teorema di esogeneità": la slide 107 riporta "In regressori sono esogeni" e conferma il termine, il resto resta non chiaro.

> [!question] Da verificare: "ogni regressore in qualsiasi momento è correlato con tutti i possibili regressori" e "ipotesi geometriche" sono probabilmente altro (errori, non correlato), ma non c'è certezza, e alla slide 107 manca solo l'omoschedasticità.

*(slide 107)*

- Lo stimatore è consistente, asintoticamente normale e la statistica $t$ è gaussiana standard, quindi si fa l'inferenza.
- Con dati non stazionari tutta l'inferenza non è più valida, a meno di un caso particolare che si tratta oggi.

*(slide 108)*

## La cointegrazione: l'esempio dei tassi di interesse

- La cointegrazione è l'eccezione al fatto che le variabili non stazionarie vanno trasformate, per esempio con differenze prime, prima di entrare in un modello di regressione.
- L'esempio sono i tassi di interesse a 90 giorni oppure a un anno osservati negli Stati Uniti dal 1955 al 2000.

> [!question] Da verificare: "è difficile inserire le loro ... di regressione" ha una parola mancante, e la slide 3 mostra i tassi USA a 90 giorni e a 1 anno dal 1955 al 2000, per cui si adotta "serie che fanno riferimento".

![Slide 3](../assets/econ-07/fig01.png)

- Ogni serie sembra un random walk e il test di radice unitaria classico non rifiuta l'ipotesi nulla: sono due random walk che si muovono in maniera molto simile perché legati da una struttura term, se cambia il tasso a breve cambia il tasso a lungo.
- Sembra che il trend stocastico sia comune tra le due serie e che la differenza sia sulla componente stazionaria.

> [!question] Da verificare: "struttura term" non è citata nelle slide e resta come nella trascrizione.

- Lo spread, la differenza tra tassi a breve e a lungo, ha questa traiettoria.

![Slide 4](../assets/econ-07/fig02.png)

- Lo spread probabilmente non è un random walk, quindi è stazionario: gli shock sui tassi a breve e a lungo sono sempre gli stessi e nella differenza spariscono insieme al trend stocastico.

> [!question] Da verificare: "train stocastico" e "di sera breve e lungo": la slide 3 riporta "trend stocastici", mentre "a breve e a lungo" è una lettura dal contesto.

- Questa è più un'intuizione che una teoria: se la serie è regolare faccio fatica a pensare a un unico $\beta$ per ogni istante $t$; se è molto erratica mi è difficile pensare a un unico $\beta$ che la leghi a un'altra variabile: ogni periodo dovrebbe avere il suo $\beta$, cosa che non posso fare.

> [!question] Da verificare: la trascrizione dice "se la serie è regolare", ma dal contesto il senso è "irregolare".

- Qui le serie sono irregolari ma si muovono insieme, quindi la relazione potrebbe avere un unico parametro: se fosse meno uno, lo spread, $y$ meno $x$, è stazionario; questa è l'idea della cointegrazione.
- Con i random walk, irregolari nel tempo, non ha senso un unico parametro e non posso più pensare alla legge dei grandi numeri.

> [!question] Da verificare: "i ripari sono sempre costanti, i momenti del momento sono sempre costanti" è incomprensibile e non si ricostruisce con le slide.

- Qua lo fissavo a meno uno senza stimarlo, perché lo spread si usa nell'analisi macroeconomica: lo spread è una combinazione lineare in cui fissate $\beta$ a uno.
- Se ha senso un parametro costante, forse si può calcolare la statistica $t$ e usare il teorema del limite centrale, perché le variabili non sono stabili ma il parametro lo è, e mi interessa il parametro, l'effetto marginale; le variabili sono irregolari, il parametro in generale è regolare.

> [!question] Da verificare: la trascrizione dice prima "lo fissavo a meno uno" e poi "fissate beta a uno", quindi il segno non è coerente.

## Combinazione lineare, relazione di lungo periodo e definizione di cointegrazione

- Nello spread sottraggo la $X$ alla $Y$ (tasso lungo meno tasso breve); posso abbinare dei pesi, i parametri del modello di regressione, e ottengo una combinazione lineare: il meno è arbitrario perché lo porto dall'altra parte dell'uguale, e $\omega_1$ e $\omega_2$ possono essere positivi e negativi.
- Chiamo $\epsilon$ la combinazione lineare; dividendo per $\beta_1$ ottengo che $Y_t$ è un rapporto di parametri, chiamiamoli $\beta$, per $X_t$, e la combinazione, che ricorda il modello di regressione, è proporzionale a una componente di errore.

> [!question] Da verificare: "X potrebbe fattoreare a me Y" non è comprensibile, e per i parametri la trascrizione dice "omega uno e omega due" mentre la slide 5 usa $\beta_1$ e $\beta_2$.

*(slide 5)*

- Il legame è un equilibrio di lungo periodo tra $Y$ e $X$: esiste un unico parametro $\theta$, rapporto tra i due, che lega sempre la $Y$ alla $X$ per ogni indice $t$ (uno, un miliardo, cento).
- Se $y$ e $x$ sono random walk e il termine d'errore $\epsilon$ della combinazione è stazionario, si definisce la cointegrazione: variabili non stazionarie, con trend stocastico, la cui combinazione lineare è stazionaria.
- Condividono lo stesso trend stocastico, che si semplifica (trend stocastico della $y$ meno trend stocastico della $x$, beta zero) e rimane la componente stazionaria: date due random walk, la loro combinazione non è random walk ma stazionaria.

> [!question] Da verificare: "si parla di serie integrate" è reso "cointegrate" come nella slide 8, e "il trend stocastico della x, beta zero" non è chiaro.

- ==la definizione importante qua, a parte la cointegrazione, è che questa quantità è una realizzazione di un lungo periodo perché vale sempre==, nonostante le variabili siano stazionarie.
- Con variabili stazionarie, ogni volta che ho un modello sto stimando una relazione di lungo periodo; con variabili non stazionarie il problema è un po' più complesso perché le variabili sono stazionarie.

> [!question] Da verificare: "stazionarie" sembra voler dire "non stazionarie" nel primo e nell'ultimo caso, e "perché so che le variabili stazionarie ho però la relazione" non è comprensibile.

## Combinazioni lineari di variabili stazionarie

- La combinazione lineare di variabili stazionarie è stazionaria: in una regressione semplice con $y$ e $x$ stazionarie i residui, combinazione lineare ottimale, sono per forza stazionari.

> [!question] Da verificare: "l'inflizione" è forse "l'intuizione", ma non si può stabilire.

- Sketch con $u_t$ e $v_t$ stazionarie, senza intercetta: la media della combinazione è la media delle due originali; la varianza è la varianza della prima più $\beta$ quadro volte la varianza della seconda meno due volte $\beta$ la covarianza del primo e del secondo, e non dipende dal tempo perché le variabili sono stazionarie.

> [!question] Da verificare: "due serie storiche utili, vt" si legge $u_t$ e $v_t$ dal seguito, la combinazione $z$ non è scritta a voce e lo sketch non è nelle slide.

- Le covarianze di $z$ combinano le autocovarianze di $u$ e $v$, che dipendono da $h$ ma non da $t$, e i prodotti incrociati tra $u$ e $v$, cioè la cross-correlazione, che se non dipende dal tempo non rende dipendenti dal tempo nemmeno queste quantità: l'autocorrelazione dipende solo dalla distanza delle osservazioni.

## Combinazioni lineari di random walk

- Una combinazione di random walk è comunque un random walk.
- Per definizione il random walk è il trend stocastico, una somma di shock: $\epsilon$ con indice $y$ per la $y$ e con pedice $x$ per la $x$, due termini d'errore diversi; una combinazione lineare generica raccoglie le due sommatorie in una somma di shock che chiamo $\xi$ (potete chiamarla $\epsilon$, $\delta$).
- La sequenza $\xi$ è la differenza di due serie con variabili indipendenti, quindi indipendente e identicamente distribuita, gaussiana con media zero e varianza qualcosa.

> [!question] Da verificare: "Lo chiamate x" si legge xi dal seguito, e "non siano gaussiani, questa roba è gaussiana" è contraddittorio.

- Quindi $z$ è una somma di shock passati, la definizione di random walk: due random walk hanno una combinazione lineare che in generale è un random walk, due stazionari una combinazione stazionaria.
- Questo va a discapito dell'intuizione dei primi due lucidi, dove la combinazione non sembra un random walk perché il trend stocastico si semplifica; questo è il caso generale.

*(slide 7)*

## Shock proporzionali e trend stocastico comune

- Se gli shock di $y$ e $x$ sono proporzionali, con coefficiente di proporzionalità un parametro $\beta$, la $y$ si riscrive come $\theta$ volte il trend stocastico della $x$, che rimane se stesso.

> [!question] Da verificare: la trascrizione dice "parametro beta" e subito dopo "theta volte", mentre la slide 7 usa theta, e "treno stocastico" è reso "trend stocastico" come nella slide 7.

- La differenza tra $Y_t$ e $\theta$ volte $X_t$ è esattamente zero: una costante, la cosa più stazionaria, senza casualità, un'identità vera per qualsiasi istante temporale.
- Se due serie condividono lo stesso trend stocastico, nella combinazione il trend si semplifica e la quantità diventa superstabile.

> [!question] Da verificare: "Però istante temporale" è letto "per qualsiasi", e "della fonte" non è comprensibile ed è omesso.

*(slide 8)*

- È un caso estremo: sotto ipotesi molto particolari le combinazioni lineari di random walk non sono un random walk, cioè se condividono lo stesso trend stocastico; graficamente la linea blu e la linea arancione si muovono insieme, quindi il trend si elimina e la relazione rimane stabile.

## Trend stocastico comune più una componente stazionaria

- I due trend stocastici esattamente gli stessi non succede nella vita reale: lo spread non è zero, è stabile nel tempo.
- Il caso classico: $y$ ha un trend stocastico $s$ più una componente stazionaria che oscilla in maniera stabile intorno al trend (componente idiosincratica); lo stesso vale per la $x$.
- La combinazione lineare $Y_t$ meno $\theta$ volte $X_t$ è la differenza dei termini d'errore stazionari, quindi stazionaria: la componente residuale è stabile, coerente con lo spread.

> [!question] Da verificare: "y b uguale theta volte x t, ottengo meno theta volte x t" è letto $Y_t$ meno theta volte $X_t$ dal contesto, e "spreading" è reso "spread".

- Due random walk con esattamente lo stesso trend darebbero una riga piatta pari a zero, ipotesi troppo forte: c'è una discrepanza stazionaria che non si semplifica, e la parte problematica sparisce per differenza.
- Se fissassi $\theta$ la combinazione darebbe una traiettoria stazionaria, e la stazionarietà non dispiace perché vale il teorema dell'indipendenza centrale, o almeno qualche forma, e la legge dei grandi numeri.

> [!question] Da verificare: "teorema dell'indipendenza centrale" è probabilmente "teorema del limite centrale", ma le slide non lo citano.

- Salto il preambolo teorico: ora la regressione tra variabili cointegrate, che condividono lo stesso trend stocastico almeno di una componente stazionaria e differiscono di una componente stazionaria.

## La stima della regressione tra variabili cointegrate

- Con $y$ e $x$ random walk cointegrati lo stimatore è superconsistente: converge al vero valore in maniera super veloce (se servono 100 osservazioni, qui magari 10), con risultati molto più potenti della regressione classica nonostante i dati molto irregolari.
- La distribuzione non è gaussiana e la statistica $t$ non si distribuisce come una normale standard, quindi non posso usare i valori critici della normale; ma esiste un unico parametro $\beta_1$ che lega la $y$ alla $x$ per ogni $t$, stimabile in maniera super precisa.
- La statistica $t$ è normale quando gli elementi che definiscono il trend stocastico sono incorrelati con $\epsilon$; se vale, l'inferenza è standard.
- ==in generale la statistica $t$ non è gaussiana e quindi non posso fare i test==; stessi problemi con la statistica $F$.

> [!question] Da verificare: "treno stocastico" è reso "trend stocastico" come nella slide 7.

*(slide 10)*

## Lo stimatore DOLS di Stock e Watson

- Stock e Watson hanno trovato un modo per ricondursi al caso classico, con le tavole della normale e i test $t$: con due random walk $y$ e $x$, si stima, anziché la regressione, la regressione con tutta quella roba in più, e gli errori che definiscono il trend stocastico della $x$ diventano incorrelati con gli errori della $y$.
- Lo stimatore dei minimi quadrati di $\beta_0$ e $\beta_1$ è superconsistente e la statistica $t$ è gaussiana.

> [!question] Da verificare: "beta 3 e beta 1" è reso "beta 0 e beta 1", come nella slide 12 e come dice poi il docente.

*(slide 11)*

- Si aggiungono come regressori i tassi di variazione della $x$ a vari ritardi, $t$ meno 1, $t$ meno 2, $t$ meno $\ell$, ma anche nel futuro; si stima con i minimi quadrati, da cui DOLS, minimi quadrati ordinari dinamici.
- Degli output dei regressori ausiliari non frega nulla, non si interpretano: servono solo a ritrovare la gaussianità della statistica $t$ per i due parametri, quindi inferenze standard, test $t$ e test $F$.
- Al passato i ritardi si chiamano lags, al futuro leads; il software dà una stima di $\ell$ in base alla dimensione del campione (più lunga la serie, più lunghi i ritardi), e per esperimenti se ne aggiungono tre o quattro.
- Stimata la regressione si butta via la tabella e ci si concentra sui parametri di interesse: la statistica $t$ del software, con valori critici della normale, è corretta; l'intercetta è chiamata $\beta_0$, si può chiamare $\alpha$.

> [!question] Da verificare: "Siro chiamata beta zero" è probabilmente "l'ho chiamata beta zero", riferito all'intercetta, ma non è certo.

*(slide 12)*

- Con variabili cointegrate i minimi quadrati funzionano bene, anzi i minimi quadrati modificati meglio; le proprietà degli stimatori sono quasi sempre migliori, a meno di aggiungere sta roba.

## Come sapere se le variabili sono cointegrate

- Posso verificare se le variabili sono random walk con i test di radici unitarie, Dickey-Fuller e augmented Dickey-Fuller, ma a parte l'analisi grafica non so dire se sono cointegrate: serve un test che dia certezze o probabilità, e l'idea è piuttosto semplice.

## L'idea di Engle e Granger: un test di radice unitaria sui residui

- Engle e Granger ci hanno vinto il premio Nobel nel 2000: con variabili cointegrate la stima di $\beta$ via minimi quadrati è superconsistente, quindi si può trattare come vero parametro, e la combinazione, $\epsilon$, dovrebbe essere stazionaria.
- L'idea è fare un test di radice unitaria su $\epsilon$: se i random walk combinati con un $\theta$ arbitrario o stimato danno una combinazione stazionaria, le serie sono cointegrate.
- Problema pratico: in Gretl non posso inserire $\epsilon$, che è uno shock non osservabile; l'idea è buona ma non operativa.

> [!question] Da verificare: "integrate", "su y" e "relazione di integrazione" sono resi "cointegrate", "su $\epsilon$" e "relazione di cointegrazione" come nelle slide 10, 13, 14 e 15; "nel 2000" non è nelle slide (la slide 14 riporta Engle e Granger, 1987), e "pensata prima" e "Se durano due, combinati tra di loro..." sono omessi perché non comprensibili.

- Come con l'eteroschedasticità, un termine d'errore si approssima con il residuo, buona approssimazione se il parametro è consistente: con un $\theta$ sufficientemente preciso si fa il test di radice unitaria sulla serie dei residui.

*(slide 13)*

- Il residuo è calcolabile perché è la relazione di cointegrazione stimata, con $\theta$ superconsistente; Engle e Granger propongono un test di Dickey-Fuller per la cointegrazione, il nome è, anziché ADF, CDF.
- I valori critici non sono uguali a quelli di Dickey-Fuller perché $\theta$ è approssimato e non il vero; Engle e Granger hanno risolto il problema con tavole di valori critici per una serie che è l'output di una procedura.

> [!question] Da verificare: dopo "non una serie originale" la trascrizione riporta "una serie del retro", non comprensibile.

*(slide 14)*

- In pratica si vede prima se le serie sono random walk individualmente, poi si calcola la combinazione lineare e si capisce se è stazionaria.

> [!question] Da verificare: "più integrate" è reso "cointegrate" come nella slide 15.

*(slide 15)*

## Esempio in Gretl: i tassi a tre mesi e a cinque anni

- I dati sono nel file Tassi USA GDP: R1 un mese, R2 due mesi, R3 tre mesi, R60 cinque anni, legati dalla struttura a termine dei tassi di interesse; sapere se ci sarà un prologo di tassi a breve e lungo implica cosa fare sul mercato degli asset rischiosi.

> [!question] Da verificare: "interessa di importanza smodata" e "un prologo di tassi" non sono ricostruibili.

- Studio la relazione tra tassi a cinque anni e a tre mesi, prima con l'analisi grafica.

![Slide 16](../assets/econ-07/fig03.png)

- I tassi a breve e a lungo non sono stabili ma si muovono contemporaneamente, uno più volatile, l'altro meno, con la stessa tendenza: la loro combinazione dovrebbe essere stazionaria, con un parametro comune, una relazione di lungo periodo; i dati arrivano fino... 45, 90, insomma.

> [!question] Da verificare: "qua i dati arrivano fino... 45, 90, insomma": la slide 16 riporta "da Dicembre 1946 a Febbraio 1992" e si lascia la formulazione del docente.

- Due variabili sono cointegrate se individualmente sono random walk: test di Dickey-Fuller aumentato su R3 (menu variabile, test di radice unitaria), con costante e con costante e trend.
- Con costante il p-value è del 20%, non rifiuto la nulla, la serie è un random walk; con il trend il p-value asintotico cala e al 5% potrei rifiutare.

> [!question] Da verificare: il docente dice "il p-value è del 20%" per R3 con costante, mentre la slide 17 riporta 0.3643 (8 ritardi) per r3 e 0.5203 (7 ritardi) per r60, e si riporta ciò che ha detto il docente.

- La serie sale e poi scende, non c'è un trend unico ma due: il test con costante e trend probabilmente non va bene, quindi mi fido del test con costante e il tasso breve è random walk.
- Per R60 il p-value è 50% circa sia con costante sia con costante e trend: rifiuto l'ipotesi di stazionarietà, la serie ha un trend stocastico; i due ingredienti base per la cointegrazione sono soddisfatti.

> [!question] Da verificare: "rifiuto l'ipotesi di stazionarietà" con un p-value di circa 50% non torna, perché la nulla (radice unitaria) non si rifiuta; la slide 17 riporta 0.5203 e la frase resta come detta.

*(slide 17)*

## Prima strada: la regressione statica e i suoi residui

- Prima strada: stimo la regressione statica con i minimi quadrati, dipendente R60, regressore R3, anche con errori standard robusti; è una relazione di lungo periodo che si comporta bene solo se le due serie sono cointegrate.
- Per verificarlo guardo se gli esiti sono stazionari: calcolo i residui e il test di Dickey-Fuller, procedura statisticamente non corretta perché i valori critici non lo sono, ma utile come intuizione.
- Salvo i residui, gli $\epsilon$ col cappellino, abbastanza stabili in media; test di Dickey-Fuller aumentato sulla variabile residuo, solo con costante perché il trend non c'è: il p-value è circa zero, rifiuto la nulla, la non stazionarietà.
- I residui sono stazionari e la relazione tra tassi a breve e a lungo è una relazione di cointegrazione, perché la combinazione di due random walk dà un residuo stazionario.

> [!question] Da verificare: "relazione di integrazione" è reso "relazione di cointegrazione" come nella slide 15.

- Il p-value non è corretto, perché ==per il problema di Engle-Granger non si può applicare direttamente il test di Dickey-Fuller, perché le tavole da utilizzare sono leggermente diverse==.

## Seconda strada: il test di cointegrazione di Engle-Granger in Gretl

- Nel menu serie storiche multivariate c'è il test di cointegrazione di Engle-Granger; quello di Johansen era un bel casino con tante serie, quindi si fa Engle-Granger.
- La finestra chiede le variabili della combinazione lineare, la $y$ e la $x$ (tassi a lungo e a breve), e il test di Dickey-Fuller iniziale per tutte le variabili, al massimo ordine dei ritardi; il software fa i calcoli di prima: test univariati, regressione, residui e test corretto di CDF e di Engle-Granger.

> [!question] Da verificare: "Poi, istantaneamente, personalmente, vi lascio" e "unicà o opzione" non sono chiari.

- Passo uno test su R60, passo due test su R3, sempre composto, perché vi ho detto composto; poi la regressione, la potenziale relazione di cointegrazione, interpretabile come modello di regressione, quindi un effetto marginale.
- Dai residui viene il test di radice unitaria corretto, con un p-value un po' diverso numericamente da quello di prima ma corretto, la procedura più corretta.

> [!question] Da verificare: "sempre composto" (forse "costante"), "Posso preparare come lo faccio di solito" e "faccio di sotto e faccio la sintesi" non sono comprensibili.

*(slide 19, slide 20)*

- Da due random walk, la combinazione, i residui e il test di stazionarietà: il residuo è stazionario, e questa è la relazione di lungo periodo stimabile; se aumenta di un punto base il tasso a breve, il tasso a lungo aumenterà di 0,95, effetto marginale classico.

*(slide 18)*

- Questa è un'eccezione di particolare interesse in ambito finanziario e macroeconomico: in macroeconomia molte variabili sono cointegrate, e questa modellistica permette di analizzare modelli macrofinanza in maniera abbastanza standard.

> [!question] Da verificare: la frase "uno strumento per dire se effettivamente una serie storica è stazionaria, cioè sono perché..." è interrotta, il senso probabile è "due serie storiche sono cointegrate".

## Dalla cointegrazione ai modelli a correzione dell'errore

- Oggi si è definita la cointegrazione e si è visto che si valida empiricamente stimando regressioni e facendo test di unità; permette un'unica eccezione alla non stazionarietà e di fare inferenza con variabili non stabili; tutti i passaggi fatti sono lì, da replicare.

> [!question] Da verificare: "preintegrazione" è reso "cointegrazione" come nella slide 5, "fare test di unità" resta com'è (probabilmente "test di radice unitaria", slide 13), e dopo "ma non per" e in "sono qua, ... provate" ci sono lacune.

- I modelli a correzione dell'errore valutano come una variabile cambia in funzione di una variazione dell'altra non solo come effetto marginale statico, ma anche come conseguenza di un disequilibrio precedente.
- Se per uno shock l'equilibrio sparisce, per la cointegrazione prima o poi le variabili tornano in equilibrio: se la $x$ aumenta di un'unità, l'altra variabile dovrà aumentare più velocemente, quindi una variazione della $x$ ha un impatto sulla $y$ non immediato ma anche futuro, tramite il riassorbimento dell'equilibrio.

> [!question] Da verificare: "garantito dalla sua integrazione" è reso "cointegrazione" come nelle slide 5 e 8 e il resto della frase non è chiaro, e "Siccome qual è" è letto "Siccome c'è".

## Dal modello ADL alla forma a correzione dell'errore

- Con una relazione di cointegrazione tra $y$ e $x$ per ogni $t$ (relazione statica tra potenziali random walk), definisco un modello a ritardi distribuiti: la $y$ dipende dal suo passato, dalla $x$ contemporanea e dalla $x$ passata, senza preoccuparmi della relazione di lungo periodo.
- Sottraggo a destra e a sinistra $Y_{t-1}$ e aggiungo e tolgo una quantità che somma zero: a sinistra il tasso di crescita della $y$, a destra qualcosa che dipende dalla variazione della $x$ e da un altro oggetto.
- Nel lucido successivo rinomino i parametri: $\kappa$ fratto un numero $\alpha$ è $a$, la somma di $\beta$ fratto un numero $\alpha$ è $b$; è lo stesso modello, più compatto.

> [!question] Da verificare: "sono variando walk" è reso "random walk", "la y al numero 1" è $Y_{t-1}$ come nella slide 21, il docente non dice "uno meno alfa" per a e b, e "mantenendo conto" è omesso perché non comprensibile.

*(slide 21)*

- La variazione di $y$ dipende dalla variazione immediata di $x$ e da un disequilibrio del periodo precedente: la deviazione tra l'osservazione $y$ e la combinazione lineare di $x$ della relazione di cointegrazione.
- Nel perfetto equilibrio è zero, ma tipicamente è stazionario: sono i residui della regressione di Engle e Granger; il disequilibrio non è mai zero, dipende da qualche imprevisto che perturba l'equilibrio.

> [!question] Da verificare: dopo "equilibrio perfetto" la trascrizione riporta "avremo una linea", non comprensibile.

*(slide 22)*

## Come stimare il modello a correzione dell'errore

- Il disequilibrio sono i residui della relazione di cointegrazione: in due passi stimo la relazione di cointegrazione ed estraggo i residui, il disequilibrio osservato, e li metto a ritardo uno nel modello.
- Si chiama meccanismo a correzione dell'errore perché la $y$ dipende anche da quanto le variabili si sono distorte rispetto al loro stato di equilibrio naturale.
- ==uno shock sui tassi non ha impatto solo oggi, ma ha impatto sulla $y$ per un certo numero di tempo==; quanto tempo ci vuole per assorbirlo dipende da quanto è grande questo parametro.

> [!question] Da verificare: "Grazie al negativo" dopo la frase sulla grandezza del parametro non è comprensibile.

## L'effetto marginale di un disequilibrio

- Per l'effetto marginale di un disequilibrio fisso tutte le variabili e vedo cosa succede se si muove l'ulteriore variabile: fisso la $X$ per sempre, stabile da $t$ meno uno in poi, e ipotizzo per semplicità $a$ uguale a zero, ma non cambia niente se ci mettete $a$ uguale a zero.
- Nel periodo precedente c'è un disequilibrio, più uno: la $Y$ è cresciuta di più della $X$ rispetto all'equilibrio, un disequilibrio positivo.
- Con la $X$ ferma la variazione della $X$ non conta, e la variazione della $Y$ dipende dal disequilibrio osservato, proporzionata al parametro $\alpha$, il coefficiente associato al disequilibrio, che posso stimare.

> [!question] Da verificare: il docente dice "alfa uguale a zero" due volte mentre la slide 23 riporta "a = 0" (l'intercetta), per cui si adotta $a$ nella prima occorrenza, e "per gradi, sato, che avrà meno uno" non è comprensibile.

*(slide 23)*

- Sostituendo all'indietro, come nei modelli autoregressivi e nel modello per gestire il target dei tassi di interesse della Banca Centrale, il disequilibrio di oggi è quello di ieri pesato non da $\alpha$ ma da uno più $\alpha$.
- La variazione della $Y$ tra $t$ più uno e $t$, con $X$ fissata, è il disequilibrio iniziale pesato non più per $\alpha_y$ né per uno più $\alpha_y$, ma per $\alpha_y$, uno più $\alpha_y$; a due periodi in avanti l'impatto del disequilibrio al tempo $t$ meno 1 sarà pesato da questa quantità.

## L'intuizione: quanto disequilibrio viene assorbito in ogni periodo

- Con $\alpha$ uguale a meno 0,5, con l'$\alpha_y$ meno 0,5, il 50% del disequilibrio al $t$ meno uno viene assorbito subito, perché $\Delta Y$, $Y$ cresce di 0,5 per il disequilibrio passato.
- Il secondo periodo resta da assorbire il 50%, con $X$ ferma: se ne assorbe il 50%, cioè il 25%; dopo due periodi si è assorbito il 75% (50 più 25), rimane il 25% e se ne assorbe il 50%, il 12,5%.

> [!question] Da verificare: "re non si muova più" è reso $X$ e "il residuo primo anche" è letto "il residuo ancora", ma non è confermato.

- ==Ovviamente deve essere negativo, perché se fosse positivo il disequilibrio tenderebbe a esplodere==, ma vuol dire che non è più una relazione di cointegrazione e il modello non ha senso dal punto di vista logico.

## Una domanda sul quadrato di uno più alfa

- Uno studente chiede perché compare $1+\alpha_y$ al quadrato; il docente risponde che continua a sostituire indietro e poi, raccogliendo, viene fuori che...: $\Delta Y$ al tempo $t$ più 2 si scrive come $\Delta Y$ al tempo $t$ più 1, che si scrive come $\Delta Y$ al tempo $t$, che è $1+\alpha$ per quel termine; dice di aver saltato un passaggio.

> [!question] Da verificare: la trascrizione non distingue le voci nello scambio con lo studente e non si capisce quale ragionamento il docente stia correggendo.

- Primo passo: $\Delta Y_t$ è uguale a $\alpha_y$ per $Y_{t-1}$ meno $b$ volte $X_{t-1}$; a $t$ più uno è $\alpha_y$ per $Y_t$ meno $b X_t$, perché la ricorsione è la stessa con gli indici aggiornati.
- Voglio scrivere la quantità in funzione di quella del $Y_1$, per vedere come il disequilibrio si propaga: $Y_t$ meno $b X_t$ si scrive come $1+\alpha_y$, $Y_{t-1}$ meno $b Y_{t-1}$, e l'effetto marginale diventa $\alpha_y$ per $1+\alpha_y$, tutto moltiplicato per $Y_{t-1}$ meno $b X_{t-1}$: assorbo subito una percentuale e poi quello che avanza.
- Per $\Delta Y$ al tempo $t$ più 2, $\alpha_y$ per $Y_{t+1}$ meno $b X_{t+1}$ e $\alpha_y$ per $1+\alpha_y$ che moltiplica $Y_t$ meno $\beta_y$ volte $X_t$, in funzione del disequilibrio al tempo $t$ meno 1 ottengo $\alpha_y$, $1+\alpha_y$, che moltiplica $1+\alpha_y$ che moltiplica $Y_{t-1}$, meno $b X_{t-1}$, che è uguale a $\alpha_y$, $1+\alpha_y$ alla seconda per $Y_{t-1}$ meno più volte $X_{t-1}$.

> [!question] Da verificare: nella derivazione "meno v volte x t", "b yt meno 1" (la slide 23 riporta $b X_{t-1}$), "beta y volte x t" e "meno più volte x t" restano come in trascrizione e "della quantità del Y1" sembra $Y_{t-1}-bX_{t-1}$.

*(slide 23)*

- È una ricorsione: il foglio Excel, nella pagina del corso, parla della velocità di adattamento all'equilibrio.

## La stima del modello a correzione dell'errore per i tassi di interesse

- La variabile dipendente è il tasso di crescita della $Y$, il regressore principale il tasso di crescita del tasso a breve, più i residui del modello della relazione di cointegrazione, presi dall'output di Gretl e inseriti a ritardo.
- ==Tenete conto che nel modello a correzione dell'errore tutto diventa stazionario==: dipendente e regressore sono differenze prime di random walk e i residui sono stazionari, quindi il modello è ben bilanciato.

*(slide 25)*

- Calcolo la differenza di R3 e di R60 (menu Aggiungi, Differenza delle variabili selezionate) e stimo con i minimi quadrati la dipendente sul regressore in differenza prima (delta) e sul disequilibrio, il residuo della relazione di cointegrazione, $\hat{u}$, $u$ col cappellino.
- $\hat{u}$ è al tempo $t$ ma serve il tempo $t$ meno uno: nel menu dei ritardi, che permette $Y_{t-1}$, $Y_{t-2}$, $Y_{t-3}$, si mette solo il ritardo uno dei residui, il meccanismo di correzione dell'errore.

*(slide 26)*

- Le stime hanno un parametro $\alpha$, l'intercetta, e il coefficiente $\beta_1$ che pesa la variazione della $y$, il $\beta$ delta; è un modello classico senza problemi di stabilità se va bene la relazione di cointegrazione: a sinistra è stazionario, a destra c'è una combinazione lineare di stazionarie.

> [!question] Da verificare: "il soro principale", "l'alto di Gretl" e "il termine" sono letti "regressore principale", "output" e "software", mentre restano non chiari "il beta delta" e "stazionaria di cointegrazione stazionaria" (la slide 25 riporta "staz. se coint.").

## L'interpretazione del coefficiente: la velocità di assorbimento del disequilibrio

- Con un disequilibrio pari a uno (100%) al tempo $t$ meno uno, al tempo zero si assorbe l'$\alpha$ per cento: meno 0,05, 6,5% dello shock.
- Il secondo giorno, assorbito il 6%, resta il 94%: il 6% del 94% è un 6,1, un po' più piccolo di 6,5% perché calcolato su 94 e non su 100; al terzo step si calcola il 6,5% di uno meno questo più questo, e il cumulato è la somma della colonna.
- Il grafico mostra il tempo di ritorno all'equilibrio: all'inizio assorbo tanto, poi sempre meno, fino a non assorbire più niente; l'effetto cumulato parte da uno e tende a zero.
- Un disequilibrio ha tempo di assorbimento proporzionalmente lungo se $\alpha$ è grande; con meno 0,5 al posto di 0,06 tende a zero molto più velocemente, in quattro periodi più o meno, perché assorbo il 50% passo per passo.

> [!question] Da verificare: il docente dice "meno 0,05, 6,5%" mentre la slide 27 riporta $-0.0658423$ e "0.065 punti percentuali", quindi "0,05" è probabilmente un'imprecisione; "uno meno questo più questo" e "uno più questo più questo" non sono coerenti, "proporzionalmente lungo se alfa è grande" contrasta con l'esempio con meno 0,5, e due incisi non comprensibili sono omessi.

*(slide 27)*

## Che cosa dice questo tipo di modello

- Dopo uno shock imprevisto su una variabile, l'altra si dovrà assorbire in un certo numero di istanti, indipendentemente dall'evoluzione della $X$, condizionatamente all'evoluzione della $X$.
- Un imprevisto non ha costo zero, ha impatto per molti periodi, e questo si può fare solo se ho dimostrato che esiste una relazione di cointegrazione.

> [!question] Da verificare: "relazione di integrazione" è reso "cointegrazione" come nella slide 15, e "indipendentemente dall'evoluzione della X, condizionatamente all'evoluzione della X" non è coerente e resta com'è.

> [!tip] Esame
> Nel pomeriggio il docente vuole fare esercizi su questi meccanismi e raccontare come affrontare l'esame.
