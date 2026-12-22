{{testo:e06_01}}

> [!tip] Richiamo
> Un AR(1) $Y_t=c+\phi\,Y_{t-1}+\epsilon_t$ è stazionario se $|\phi|<1$. La media condizionale, dato il passato, è $E[Y_t\mid Y_{t-1}]=c+\phi\,Y_{t-1}$ e cambia con $Y_{t-1}$. La media marginale si ottiene passando al valore atteso e usando la stazionarietà, che rende $E[Y_{t-1}]=E[Y_t]=\mu$: $\mu=c+\phi\mu$, quindi $\mu=c/(1-\phi)$, che richiede $\phi\neq 1$. Sostituendo all'indietro, $Y_t-\mu=\sum_{j\ge 0}\phi^j\epsilon_{t-j}$, da cui $\text{Var}(Y_t)=\sigma^2/(1-\phi^2)$ e $\text{Cov}(Y_t,Y_{t-k})=\phi^k\,\text{Var}(Y_t)$, cioè $\rho_k=\phi^k$. Per un MA(1) $X_t=\epsilon_t+\theta\epsilon_{t-1}$ si ha $\text{Var}(X_t)=(1+\theta^2)\sigma^2$, $\text{Cov}(X_t,X_{t-1})=\theta\sigma^2$ e covarianza nulla oltre il ritardo 1, quindi $\rho_1=\theta/(1+\theta^2)$ e $\rho_k=0$ per $k\ge 2$. Un random walk $Z_t=Z_{t-1}+\epsilon_t$ con $Z_0=0$ è la somma $Z_t=\sum_{j=1}^{t}\epsilon_j$ e ha $\text{Var}(Z_t)=t\sigma^2$, che dipende da $t$: non è stazionario. Nel suo correlogramma l'ACF resta vicina a $1$ per molti ritardi (il lieve calo è un effetto della stima) e la PACF ha una sola barra.

> [!example] Svolgimento
> **Impostazione.** Il processo A è un AR(1) con $|\phi|<1$, il B un MA(1), il C un AR(1) con $\phi=1$.
>
> **(a)** $E[Y_t]=\dfrac{c}{1-\phi}=\dfrac{ {{e06_01.c|m}} }{1-{{e06_01.phi|m}}}={{e06_01.media|m}}$.
>
> **(b)** $\text{Var}(Y_t)=\dfrac{\sigma^2}{1-\phi^2}=\dfrac{ {{e06_01.s2|m}} }{1-{{e06_01.phi|m}}^2}={{e06_01.var|m}}$.
>
> **(c)** $\rho_{ {{e06_01.k|m}} }=\phi^{ {{e06_01.k|m}} }={{e06_01.phi|m}}^{ {{e06_01.k|m}} }={{e06_01.rho_k|m}}$.
>
> **(d)** $\text{Var}(X_t)=(1+\theta^2)\,\sigma^2=\bigl(1+({{e06_01.theta|m}})^2\bigr)\times{{e06_01.s2|m}}={{e06_01.var_ma|m}}$.
>
> **(e)** $\rho_1=\dfrac{\theta}{1+\theta^2}=\dfrac{ {{e06_01.theta|m}} }{1+({{e06_01.theta|m}})^2}={{e06_01.rho1_ma|m}}$.
>
> **(f)** Il processo C è un AR(1) con $\phi=1$: $\text{Var}(Z_t)=t\,\sigma^2$ cresce con $t$.

> [!warning] Errore tipico
> Scrivere la varianza del MA(1) come $(1+\theta)\sigma^2$, o prendere $\text{Var}(Y_t)=\sigma^2$ per l'AR(1): la varianza dell'AR(1) è $\sigma^2$ divisa per $1-\phi^2$, perché lo shock di oggi si somma ai residui persistenti di quelli passati. Un altro errore è leggere la costante $c$ come media del processo: la media è $c/(1-\phi)$.

> [!success] Risposta
> **(a)** La media del processo A è ${{e06_01.media|m}}$. **(b)** La sua varianza è ${{e06_01.var|m}}$, maggiore di $\sigma^2$ per la persistenza. **(c)** L'autocorrelazione al ritardo ${{e06_01.k|m}}$ è ${{e06_01.rho_k|m}}$: decade geometricamente senza annullarsi. **(d)** La varianza del processo B è ${{e06_01.var_ma|m}}$. **(e)** La sua autocorrelazione al ritardo 1 è ${{e06_01.rho1_ma|m}}$ e dal ritardo 2 in poi è nulla. **(f)** No: il processo C è un random walk, con varianza che cresce linearmente nel tempo.

![ACF teorica (barre) e ACF di un campione simulato molto lungo (punti): l'AR(1) decade geometricamente, il MA(1) si annulla dopo il ritardo 1, con $\rho_1={{e06_01.rho1_ma|m}}$.]({{e06_01.fig.acf}}){width=85%}

{{testo:e06_02}}

> [!tip] Richiamo
> La banda di significatività al 5\% di un'autocorrelazione campionaria è $\pm 1{,}96/\sqrt{T}$. In una serie stazionaria l'ACF si spegne al crescere del ritardo, cioè rientra nella banda; in una serie con radice unitaria (random walk) l'ACF resta elevata, vicina a $1$, anche a ritardi alti, e la PACF ha un solo picco, vicino a $1$, al ritardo 1. Il lieve calo dell'ACF al crescere del ritardo non indica stazionarietà: dipende dalla stima, che a ritardi alti usa meno coppie di osservazioni. In un AR($p$) stazionario la PACF si annulla oltre il ritardo $p$. Il correlogramma dice solo se la serie è compatibile con la stazionarietà: non è una prova formale, che richiede un test di radice unitaria.

> [!example] Svolgimento
> **Impostazione.** La banda è $\pm 1{,}96/\sqrt{ {{e06_02.n|m}} }=\pm{{e06_02.banda|m}}$; si guarda se l'ACF rientra nella banda e quanti ritardi della PACF ne escono.
>
> **(a)** L'ACF di A vale ${{e06_02.acf1_a|m}}$ al ritardo 1 e rientra nella banda dal ritardo ${{e06_02.rientro|m}}$: la dipendenza si spegne, il correlogramma è compatibile con la stazionarietà.
>
> **(b)** L'ACF di B resta fuori banda a tutti i ${{e06_02.k|m}}$ ritardi, con valore minimo ${{e06_02.acf_b_min|m}}$, e la PACF vale ${{e06_02.pacf1_b|m}}$ al ritardo 1: è la forma di un random walk: il lieve calo dell'ACF è un effetto della stima, non un segno di stazionarietà, e il correlogramma non è compatibile con la stazionarietà (la conferma richiede il test ADF).
>
> **(c)** La PACF di A esce dalla banda solo al ritardo 1, dove vale ${{e06_02.pacf1_a|m}}$: i ritardi fuori banda sono ${{e06_02.n_pacf|m}}$.

> [!warning] Errore tipico
> Concludere che B è stazionaria perché la PACF ha un solo picco, come per un AR(1): conta l'ACF, che per B non si spegne e per un AR(1) stazionario sì. Un picco della PACF vicino a $1$ non è la firma di un AR(1) stazionario, ma di un random walk.

> [!success] Risposta
> **(a)** Sì: l'ACF di A rientra nella banda dal ritardo ${{e06_02.rientro|m}}$, il correlogramma è compatibile con la stazionarietà. **(b)** No: l'ACF di B resta vicina a $1$ anche a ritardi alti, come per un random walk. **(c)** ${{e06_02.n_pacf|m}}$: solo il ritardo 1 della PACF di A esce dalla banda, come in un AR(1).

![ACF delle due serie con la banda al 5\%: A rientra nella banda dopo i primi ritardi, B resta fuori banda a tutti i ritardi.]({{e06_02.fig.acf}}){width=85%}

{{testo:e06_03}}

> [!tip] Richiamo
> La regressione di Dickey-Fuller aumentata è $\Delta y_t=\beta_0+\delta\,y_{t-1}+\sum_{j}\psi_j\,\Delta y_{t-j}+\epsilon_t$, con i ritardi delle differenze scelti in modo da eliminare l'autocorrelazione residua; se $y_t$ è un AR($p$), $\delta=\beta_1+\dots+\beta_p-1$, per cui nell'AR(1) $H_0:\delta=0$ equivale a $\beta=1$. Il sistema di ipotesi è $H_0:\delta=0$ (radice unitaria, serie non stazionaria) contro $H_1:\delta<0$ (serie stazionaria). In modo equivalente si può scrivere la regressione in livelli, $y_t=\beta_0+\beta\,y_{t-1}+\sum_{j}\psi_j\,\Delta y_{t-j}+\epsilon_t$ con $\beta=1+\delta$, e il sistema $H_0:\beta=1$ contro $H_1:\beta<1$: scelta una parametrizzazione, le ipotesi devono essere quelle conseguenti. La statistica è il rapporto $t=\hat\delta/\widehat{\text{se}}(\hat\delta)$ del coefficiente di $y_{t-1}$ e di nessun altro regressore. Sotto $H_0$ la serie non è stazionaria e non vale il teorema del limite centrale: la statistica non segue la $t$ di Student e non è Normale, quindi si confronta con il valore critico di Dickey-Fuller dato dal testo e si rifiuta $H_0$ solo se $t$ è minore di quel valore (test unilaterale sinistro). I numeri sono negativi: una statistica maggiore del valore critico, cioè più vicina a zero, cade a destra, dalla parte di $H_0$. Se non si rifiuta, i dati non sono in grado di rifiutare il random walk: la serie si tratta come non stazionaria e non si usa in livelli in una regressione. Il mancato rifiuto non dimostra che la serie abbia una radice unitaria: per classificarla come I(1) occorre verificare anche la stazionarietà delle differenze prime.

> [!example] Svolgimento
> **Impostazione.** Per ciascuna serie $y_t$ la regressione è $\Delta y_t=\beta_0+\delta\,y_{t-1}+\psi_1\,\Delta y_{t-1}+\psi_2\,\Delta y_{t-2}+\epsilon_t$, con costante e due ritardi della differenza, e il sistema di ipotesi è $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$ (stazionarietà): test unilaterale sinistro, con valore critico ${{e06_03.crit|m}}$. La statistica è il rapporto $t$ della riga del livello ritardato, `cambio_1` o `spread_1`.
>
> **(a)** $t=\hat\delta/\widehat{\text{se}}(\hat\delta)={{e06_03.ca|m}}/{{e06_03.sa|m}}={{e06_03.ta|m}}$.
>
> **(b)** Siccome ${{e06_03.ta|m}}>{{e06_03.crit|m}}$, al 5\% non si rifiuta $H_0$: per `cambio` i dati non sono in grado di rifiutare il random walk: la serie si tratta come non stazionaria e non si usa in livelli in una regressione. Il mancato rifiuto non dimostra che `cambio` abbia una radice unitaria: per classificarla come I(1) occorrerebbe verificare anche la stazionarietà delle differenze prime.
>
> **(c)** $t={{e06_03.cb|m}}/{{e06_03.sb|m}}={{e06_03.tb|m}}$.
>
> **(d)** Siccome ${{e06_03.tb|m}}<{{e06_03.crit|m}}$, al 5\% si rifiuta $H_0$: per `spread` c'è evidenza a favore della stazionarietà.
>
> **(e)** L'ipotesi di radice unitaria si rifiuta per una sola serie, `spread`: il numero richiesto è ${{e06_03.conta|m}}$.

> [!warning] Errore tipico
> Leggere il rapporto $t$ di `d_cambio_1` o `d_cambio_2`, che sono regressori di controllo e non c'entrano con la radice unitaria, oppure confrontare la statistica con $-1{,}96$ o $-1{,}645$, o in valore assoluto: la distribuzione di Dickey-Fuller è spostata a sinistra rispetto alla Normale e alla $t$ di Student, per cui con la soglia normale si rifiuterebbe troppo spesso la non stazionarietà. Un altro errore è mescolare le due parametrizzazioni: nella regressione in differenze l'ipotesi è $\delta=0$ (non $\delta=1$), in quella in livelli è $\beta=1$ (non $\beta=0$).

> [!success] Risposta
> **Regressione e ipotesi.** $\Delta y_t=\beta_0+\delta\,y_{t-1}+\psi_1\,\Delta y_{t-1}+\psi_2\,\Delta y_{t-2}+\epsilon_t$ (i ritardi eliminano l'autocorrelazione residua); $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$; la statistica $t=\hat\delta/\widehat{\text{se}}(\hat\delta)$ non segue la $t$ di Student e si rifiuta $H_0$ per valori minori del valore critico ${{e06_03.crit|m}}$. **(a)** La statistica ADF di `cambio` è ${{e06_03.ta|m}}$. **(b)** È maggiore di ${{e06_03.crit|m}}$: al 5\% non si rifiuta $H_0$, i dati sono compatibili con una radice unitaria; il mancato rifiuto non la dimostra, per classificare `cambio` come I(1) servono anche le differenze prime. **(c)** La statistica di `spread` è ${{e06_03.tb|m}}$. **(d)** È minore di ${{e06_03.crit|m}}$: al 5\% si rifiuta $H_0$ e `spread` risulta stazionaria. **(e)** ${{e06_03.conta|m}}$ serie su due: `spread`.

![Statistiche ADF delle due serie rispetto al valore critico ${{e06_03.crit|m}}$: la regione di rifiuto è a sinistra (zona rosa). La linea grigia tratteggiata è la soglia normale unilaterale, non appropriata per questo test.]({{e06_03.fig.stat}}){width=85%}

{{testo:e06_04}}

> [!tip] Richiamo
> Nel test di Dickey-Fuller la componente deterministica si sceglie dal grafico. Il trend si mette solo se una retta descrive tutto il campione, cioè se la serie ha una componente tendenziale netta e persistente per tutto il periodo: sotto $H_0$ il trend è il drift del random walk e sotto $H_1$ la serie è stazionaria attorno a una retta. Se la serie oscilla attorno a un livello, o sale e poi scende, non c'è un trend unico e si usa la sola costante, anche se il test con il trend rifiutasse. La costante c'è quasi sempre: toglierla vuol dire assumere che la serie abbia media zero. Sbagliare la componente deterministica sposta artificialmente la statistica e il p-value; nel dubbio si eseguono entrambi i test e si decide con il grafico. I ritardi delle differenze sono variabili di controllo che eliminano l'autocorrelazione residua e non si interpretano: se $y_t$ è un AR($p$), la regressione aumentata ne ha $p-1$ (in pratica li sceglie il programma). Il sistema di ipotesi è $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$ (stazionarietà, attorno a un trend se la regressione lo contiene): test unilaterale sinistro, e sotto $H_0$ la statistica non segue la $t$ di Student. Scrivendo l'AR(3) come $y_t=\beta_0+\beta_1y_{t-1}+\beta_2y_{t-2}+\beta_3y_{t-3}+\epsilon_t$ e sottraendo $y_{t-1}$ si ottiene $\Delta y_t=\beta_0+\delta\,y_{t-1}+\psi_1\Delta y_{t-1}+\psi_2\Delta y_{t-2}+\epsilon_t$ con $\delta=\beta_1+\beta_2+\beta_3-1$, $\psi_1=-(\beta_2+\beta_3)$ e $\psi_2=-\beta_3$.

> [!example] Svolgimento
> **Impostazione.** Per `produzione` la regressione è $\Delta y_t=\beta_0^*+\alpha\,t+\delta\,y_{t-1}+\psi_1\Delta y_{t-1}+\psi_2\Delta y_{t-2}+\epsilon_t$; per `tasso` è la stessa senza il termine $\alpha\,t$. In entrambe $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$. Le prime due domande si decidono dal grafico e dalla tabella; la (c) e la (d) contano i termini; la (e) riscrive l'AR(3).
>
> **(a)** La media di `produzione` passa da ${{e06_04.m1_a|m}}$ nel primo terzo a ${{e06_04.m3_a|m}}$ nell'ultimo, molto più della deviazione standard (${{e06_04.sd_a|m}}$), e nel grafico la serie cresce lungo una retta per tutto il campione: c'è un trend lineare netto e persistente, quindi la regressione contiene costante e trend.
>
> **(b)** La media di `tasso` passa da ${{e06_04.m1_b|m}}$ a ${{e06_04.m3_b|m}}$, una differenza piccola rispetto alla deviazione standard (${{e06_04.sd_b|m}}$): la serie oscilla attorno a un livello costante, e nessuna retta ne descrive l'andamento: si sceglie la sola costante, che resta perché la serie non ha media zero.
>
> **(c)** Per un AR($p$) con $p={{e06_04.p|m}}$ servono $p-1={{e06_04.ritardi|m}}$ ritardi della differenza.
>
> **(d)** Per `produzione` i regressori sono la costante, il trend `time`, il livello ritardato e i ${{e06_04.ritardi|m}}$ ritardi della differenza: $3+({{e06_04.p|m}}-1)={{e06_04.n_coef|m}}$ coefficienti.
>
> **(e)** $\delta=\beta_1+\beta_2+\beta_3-1={{e06_04.b1|m}}+({{e06_04.b2|m}})+{{e06_04.b3|m}}-1={{e06_04.delta|m}}$. Gli altri coefficienti sono $\psi_1=-(\beta_2+\beta_3)={{e06_04.psi1|m}}$ e $\psi_2=-\beta_3={{e06_04.psi2|m}}$.
>
> **(f)** No. Il trend si mette solo se una retta descrive tutto il campione: una serie che sale e poi scende non ha un trend unico e persistente, quindi si usa la sola costante, anche se il test con il trend rifiutasse la radice unitaria. Una componente deterministica sbagliata sposta la statistica e il p-value in modo artificiale.

> [!warning] Errore tipico
> Omettere il trend per `produzione`: se la serie è stazionaria attorno a una retta, un test con la sola costante tende a non rifiutare la radice unitaria. Per il coefficiente di $y_{t-1}$ non si può usare $\delta=\beta_1-1$ come nell'AR(1): con $p={{e06_04.p|m}}$ vale $\delta=\beta_1+\beta_2+\beta_3-1$. Un altro errore è contare i ritardi come $p$ invece che $p-1$.

> [!success] Risposta
> **Regressioni e ipotesi.** Per `produzione` $\Delta y_t=\beta_0^*+\alpha\,t+\delta\,y_{t-1}+\psi_1\Delta y_{t-1}+\psi_2\Delta y_{t-2}+\epsilon_t$, per `tasso` la stessa senza $\alpha\,t$; $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$, test unilaterale sinistro. **(a)** Sì: `produzione` cresce lungo una retta per tutto il campione (trend netto e persistente), la regressione ha costante e trend. **(b)** No: `tasso` oscilla attorno a un livello costante, si sceglie la sola costante. **(c)** ${{e06_04.ritardi|m}}$ ritardi della differenza, cioè $p-1$. **(d)** ${{e06_04.n_coef|m}}$ coefficienti: costante, trend, livello ritardato e due differenze ritardate. **(e)** $\delta=\beta_1+\beta_2+\beta_3-1={{e06_04.delta|m}}$. **(f)** No: senza un trend unico, persistente per tutto il campione, si usa la sola costante.

![Le due serie con la componente deterministica da inserire nella regressione di Dickey-Fuller: una retta per `produzione`, una costante per `tasso`.]({{e06_04.fig.componenti}}){width=85%}

{{testo:e06_05}}

> [!tip] Richiamo
> Il test ADF ha $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$ (stazionarietà); la statistica è il rapporto $t$ del coefficiente di $y_{t-1}$ e si confronta con un valore critico che dipende dalla specificazione: più negativo se la regressione contiene anche il trend. Il test è unilaterale a sinistra e sotto $H_0$ la $t$ non segue la $t$ di Student: i numeri sono negativi e si rifiuta solo se la statistica è minore, cioè più a sinistra, del valore critico. Se non si rifiuta $H_0$ i dati sono compatibili con un trend stocastico, ma il mancato rifiuto non dimostra la radice unitaria. Si ripete il test sulla serie delle differenze: se questa risulta stazionaria, la serie originale è compatibile con I(1) e va differenziata.

> [!example] Svolgimento
> **Impostazione.** Per `prezzo` la regressione è $\Delta y_t=\beta_0+\alpha\,t+\delta\,y_{t-1}+\psi_1\,\Delta y_{t-1}+\epsilon_t$ (costante, trend e un ritardo della differenza); per `dprezzo` è la stessa senza trend. In entrambe $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$: test unilaterale sinistro. La statistica è il rapporto $t$ della riga `prezzo_1` (con trend) e della riga `dprezzo_1` (con sola costante).
>
> **(a)** $t=\hat\delta/\widehat{\text{se}}(\hat\delta)={{e06_05.c1|m}}/{{e06_05.s1|m}}={{e06_05.t1|m}}$.
>
> **(b)** Siccome ${{e06_05.t1|m}}>{{e06_05.crit_ct|m}}$, al 5\% non si rifiuta $H_0$: per `prezzo` i dati sono compatibili con una radice unitaria. Il mancato rifiuto non la dimostra: per classificare `prezzo` come I(1) occorre verificare anche le differenze prime.
>
> **(c)** $t={{e06_05.c2|m}}/{{e06_05.s2|m}}={{e06_05.t2|m}}$.
>
> **(d)** Siccome ${{e06_05.t2|m}}<{{e06_05.crit_c|m}}$, al 5\% si rifiuta $H_0$: `dprezzo` è stazionaria.
>
> **(e)** Sì: la radice unitaria non si rifiuta in livelli e si rifiuta nelle differenze, quindi `prezzo` è compatibile con una serie integrata di ordine 1 e conviene differenziarla prima di usarla in una regressione, salvo che sia cointegrata con le altre variabili (modulo 07).
>
> **(f)** L'ordine di integrazione è il numero di differenze necessarie per rendere la serie stazionaria: `prezzo` non risulta stazionaria in livelli e lo è dopo una differenza, quindi l'ordine è ${{e06_05.ordine|m}}$.

> [!warning] Errore tipico
> Confrontare la statistica della regressione con il trend con il valore critico ${{e06_05.crit_c|m}}$, che vale per la sola costante: con il trend la soglia è ${{e06_05.crit_ct|m}}$. Un altro errore è dedurre la stazionarietà dal fatto che la serie cresce in modo regolare: sotto $H_0$ un random walk con drift cresce proprio così.

> [!success] Risposta
> **Regressioni e ipotesi.** Per `prezzo` $\Delta y_t=\beta_0+\alpha\,t+\delta\,y_{t-1}+\psi_1\,\Delta y_{t-1}+\epsilon_t$, per `dprezzo` la stessa senza trend; $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$, test unilaterale sinistro. **(a)** La statistica ADF di `prezzo` è ${{e06_05.t1|m}}$. **(b)** È maggiore di ${{e06_05.crit_ct|m}}$: al 5\% non si rifiuta $H_0$, i dati sono compatibili con una radice unitaria; il mancato rifiuto non la dimostra. **(c)** La statistica di `dprezzo` è ${{e06_05.t2|m}}$. **(d)** È minore di ${{e06_05.crit_c|m}}$: al 5\% si rifiuta $H_0$, le differenze sono stazionarie. **(e)** Sì: `prezzo` è compatibile con I(1) e conviene differenziarla prima di una regressione, salvo che sia cointegrata con le altre variabili (modulo 07). **(f)** ${{e06_05.ordine|m}}$: una differenza basta a rendere `prezzo` stazionaria.

![Statistiche ADF di `prezzo` (costante e trend) e di `dprezzo` (costante) rispetto ai rispettivi valori critici al 5\%: la prima sta a destra, la seconda molto a sinistra della soglia.]({{e06_05.fig.stat}}){width=85%}

{{testo:e06_06}}

> [!tip] Richiamo
> Un random walk $y_t=y_{t-1}+v_t$ ha un trend stocastico e non è stazionario. Se $x_t$ e $y_t$ sono due random walk indipendenti, il vero valore di $\beta_1$ è $0$, ma la regressione in livelli dà spesso un rapporto $t$ grande e un $R^2$ elevato: la relazione appare significativa e ben adattata senza che esista (regressione spuria). Il problema è l'inferenza: con dati non stazionari non vale il teorema del limite centrale, la statistica $t$ non ha distribuzione Normale (è molto più dispersa) e il confronto con $\pm 1{,}96$ porta a decisioni sistematicamente sbagliate, cioè a rifiutare troppo spesso $H_0:\beta_1=0$ anche quando è vera. Il rimedio è differenziare le serie, che diventano stazionarie, e regredire le differenze; l'unica eccezione è la cointegrazione (modulo 07).

> [!example] Svolgimento
> **Impostazione.** Si leggono i due test di significatività e i due $R^2$, tenendo presente che le serie sono indipendenti per costruzione.
>
> **(a)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$. In livelli $\hat\beta_1={{e06_06.b_liv|m}}$ e $t={{e06_06.t_liv|m}}$, in valore assoluto maggiore di $1{,}96$: con la regola usuale si rifiuterebbe $H_0$. Ma con due random walk la $t$ non ha distribuzione Normale, per cui questa decisione non è attendibile (si veda la (c)).
>
> **(b)** L'$R^2$ in livelli è ${{e06_06.r2|m}}$.
>
> **(c)** No: $x_t$ e $y_t$ sono indipendenti per costruzione, quindi il risultato della (a) è un artefatto. Con trend stocastici la $t$ non è confrontabile con $1{,}96$, e un $R^2$ elevato non indica un buon modello.
>
> **(d)** In differenze $\hat\beta_1={{e06_06.b_dif|m}}$ e $t={{e06_06.t_dif|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$, non c'è evidenza di relazione fra le differenze, e l'$R^2$ è ${{e06_06.r2_dif|m}}$. Il mancato rifiuto non prova da solo l'assenza di relazione, ma qui $\beta_1=0$ per costruzione.

> [!warning] Errore tipico
> Fidarsi di un rapporto $t$ molto grande e di un $R^2$ alto quando le serie hanno trend stocastico: in una regressione spuria la regola $|t|>1{,}96$ rifiuta molto più spesso del $5\%$ delle volte. Un altro errore è concludere che le due serie siano davvero legate, o che il coefficiente stimato misuri un effetto.

> [!success] Risposta
> **(a)** Con la regola usuale $|t|>1{,}96$ si rifiuterebbe $H_0:\beta_1=0$ ($t={{e06_06.t_liv|m}}$ in livelli), ma con due random walk la $t$ non è Normale e la decisione non è attendibile. **(b)** $R^2={{e06_06.r2|m}}$. **(c)** No: le serie sono indipendenti per costruzione, la significatività è spuria perché entrambe sono random walk. **(d)** Al 5\% non si rifiuta $H_0:\beta_1=0$: in differenze $t={{e06_06.t_dif|m}}$ e $R^2={{e06_06.r2_dif|m}}$, cioè nessuna evidenza di relazione.

![A sinistra le due serie indipendenti, che sembrano muoversi insieme. A destra la distribuzione simulata del rapporto $t$ nella regressione in livelli fra due random walk indipendenti: molto più dispersa della Normale standard, con le linee tratteggiate a $\pm 1{,}96$.]({{e06_06.fig.spuria}}){width=85%}

{{testo:e06_07}}

> [!tip] Richiamo
> Un AR($p$), $Y_t=\beta_0+\beta_1Y_{t-1}+\dots+\beta_pY_{t-p}+\epsilon_t$, ha ACF che decresce gradualmente e PACF significativa solo ai primi $p$ ritardi, poi nulla. Un MA($q$), $Y_t=\alpha+\epsilon_t+\theta_1\epsilon_{t-1}+\dots+\theta_q\epsilon_{t-q}$, ha ACF significativa solo ai primi $q$ ritardi, poi nulla, e PACF che decresce gradualmente. L'ordine è il ritardo a cui si ferma la funzione che si annulla. Un'ACF che rientra nella banda $\pm 1{,}96/\sqrt{T}$ al crescere del ritardo è compatibile con la stazionarietà, senza provarla; una che resta vicina a $1$ indica radice unitaria. Per questo tipo di analisi spesso non esiste una risposta univoca: si propone il modello più parsimonioso coerente con il correlogramma.

> [!example] Svolgimento
> **Impostazione.** La banda è $\pm 1{,}96/\sqrt{ {{e06_07.T|m}} }=\pm{{e06_07.banda|m}}$. Per ogni serie si cerca quale delle due funzioni si annulla dopo un certo ritardo.
>
> **(a)** La PACF di C esce dalla banda ai ritardi 1 (${{e06_07.pacf1_c|m}}$) e 2 (${{e06_07.pacf2_c|m}}$) e poi resta dentro; l'ACF decresce gradualmente, fuori banda fino al ritardo ${{e06_07.acf_c_ult|m}}$. È la forma di un AR.
>
> **(b)** La PACF si ferma al ritardo 2: AR(2), $Y_t=\beta_0+\beta_1Y_{t-1}+\beta_2Y_{t-2}+\epsilon_t$.
>
> **(c)** L'ACF di D esce dalla banda ai ritardi 1 (${{e06_07.acf1_d|m}}$) e 2 (${{e06_07.acf2_d|m}}$) e poi resta dentro; la PACF esce dalla banda in ${{e06_07.n_pacf_d|m}}$ ritardi, l'ultimo dei quali è il ${{e06_07.pacf_d_ult|m}}$, e decresce gradualmente invece di annullarsi. Non è un AR: è la forma di un MA.
>
> **(d)** L'ACF si ferma al ritardo 2: MA(2), $Y_t=\alpha+\epsilon_t+\theta_1\epsilon_{t-1}+\theta_2\epsilon_{t-2}$.
>
> **(e)** L'ACF di C decresce e rientra nella banda, quella di D si annulla dopo il ritardo 2: il correlogramma di entrambe le serie è compatibile con la stazionarietà. Non è una prova formale, che richiede un test di radice unitaria.

> [!warning] Errore tipico
> Scambiare i ruoli delle due funzioni: l'ordine di un AR si legge sulla PACF, quello di un MA sull'ACF. Un altro errore è contare come ordine l'ultimo ritardo fuori banda della funzione che decresce gradualmente: è quella che non si annulla e non indica l'ordine.

> [!success] Risposta
> **(a)** Sì: la PACF di C si annulla dopo il ritardo 2 mentre l'ACF decresce gradualmente. **(b)** Ordine ${{e06_07.ord_c|m}}$: AR(2). **(c)** No: l'ACF di D si annulla dopo il ritardo 2 e la PACF decresce gradualmente, quindi MA. **(d)** Ordine ${{e06_07.ord_d|m}}$: MA(2). **(e)** Sì: il correlogramma di entrambe le serie è compatibile con la stazionarietà, perché la dipendenza si spegne.

![Correlogrammi campionari (punti) e pattern teorico di un AR(2) (a sinistra) e di un MA(2) (a destra): nell'AR si annulla la PACF, nel MA l'ACF.]({{e06_07.fig.teoria}}){width=92%}

{{testo:e06_08}}

> [!tip] Richiamo
> Il test ADF ha $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$ (stazionarietà). Sotto $H_0$ la statistica $t$ non ha distribuzione Normale, ma una distribuzione di Dickey-Fuller spostata a sinistra e che dipende dai termini deterministici: per questo si usano i valori critici o i p-value calcolati dal programma, non quelli della Normale. Si rifiuta $H_0$, e la serie risulta stazionaria, se il p-value è minore di $0{,}05$; altrimenti non si rifiuta la radice unitaria. Il mancato rifiuto non dimostra che la serie abbia una radice unitaria: per classificarla come I(1) occorre verificare anche la stazionarietà delle differenze prime.

> [!example] Svolgimento
> **Impostazione.** Per ogni serie si confronta il p-value del test con $0{,}05$.
>
> **(a)** Per `oro` il p-value è {{e06_08.p_oro}}, maggiore di $0{,}05$: non si rifiuta $H_0$.
>
> **(b)** Per `argento` la statistica è ${{e06_08.stat_arg|m}}$ e il p-value è {{e06_08.p_arg}}, maggiore di $0{,}05$: non si rifiuta $H_0$.
>
> **(c)** Per `tasso` il p-value è {{e06_08.p_tasso}}, minore di $0{,}05$: si rifiuta $H_0$.
>
> **(d)** Non si rifiuta $H_0$ per `oro` e `argento`: per queste due serie i dati sono compatibili con una radice unitaria, che però il mancato rifiuto non dimostra (per classificarle come I(1) occorre verificare anche le differenze prime). Le serie per cui non si rifiuta sono ${{e06_08.conta|m}}$.
>
> **(e)** No: sotto $H_0$ la serie non è stazionaria e non vale il teorema del limite centrale, quindi la statistica ADF non ha distribuzione Normale. Il confronto con $-1{,}645$ farebbe rifiutare per `argento`, ma il p-value di Dickey-Fuller {{e06_08.p_arg}} dice che il risultato è del tutto compatibile con una radice unitaria.

> [!warning] Errore tipico
> Usare la soglia della Normale ($-1{,}645$ o $-1{,}96$) per un test di radice unitaria: la distribuzione di Dickey-Fuller è spostata a sinistra, per cui la soglia vera è più negativa e il test con la soglia normale rifiuta la non stazionarietà troppo spesso. Un altro errore è leggere un p-value alto come prova che la serie ha una radice unitaria: è solo un mancato rifiuto, che non lo dimostra.

> [!success] Risposta
> **(a)** `oro`: il p-value {{e06_08.p_oro}} è maggiore di $0{,}05$, non si rifiuta $H_0$. **(b)** `argento`: il p-value {{e06_08.p_arg}} è maggiore di $0{,}05$, non si rifiuta $H_0$. **(c)** `tasso`: il p-value {{e06_08.p_tasso}} è minore di $0{,}05$, si rifiuta $H_0$: la serie è compatibile con la stazionarietà. **(d)** ${{e06_08.conta|m}}$ serie, `oro` e `argento`: i dati sono compatibili con una radice unitaria, che il mancato rifiuto non dimostra. **(e)** No: sotto $H_0$ non vale il teorema del limite centrale e la statistica ADF non ha distribuzione Normale; si usano i valori critici o i p-value di Dickey-Fuller.

![Distribuzione simulata della statistica ADF sotto $H_0$ (istogramma) contro la Normale standard (tratteggio): la soglia di Dickey-Fuller al 5\% (rosso) è molto più a sinistra di $-1{,}645$, e la statistica di `argento` (verde) sta a destra di essa.]({{e06_08.fig.nulla}}){width=85%}

{{testo:e06_09}}

> [!tip] Richiamo
> Con un break in una data nota $\tau$ si scrive il modello con la dummy $D_t=1$ per $t>\tau$ e le sue interazioni; il test di Chow verifica $H_0:\gamma_0=\gamma_1=0$ (parametri uguali nei due sottocampioni). È il test $F$ di $k$ restrizioni, dove il modello vincolato è quello sull'intero campione (Modello 1) e il non vincolato è la coppia dei modelli sui due sottocampioni (Modelli 2 e 3):
> $$F=\frac{(\text{SSR}_1-\text{SSR}_2-\text{SSR}_3)/k}{(\text{SSR}_2+\text{SSR}_3)/(T-2k)},$$
> con $k$ il numero di parametri del modello (qui costante e pendenza, $k=2$). Si rifiuta $H_0$ se $F$ supera il valore critico della $F(k,T-2k)$, o se il suo p-value è minore di $0{,}05$. Nei testi d'esame il test non si calcola: si legge l'output del programma, che stima il modello con la dummy e le interazioni e riporta il test $F$ congiunto su $\gamma_0$ e $\gamma_1$. I due test $t$ separati non bastano, perché l'ipotesi è congiunta. Se si rifiuta, almeno un parametro (intercetta o pendenza) è cambiato e il modello si stima separatamente nei due sottocampioni.

> [!example] Svolgimento
> **Impostazione.** Servono solo le tre somme dei quadrati dei residui, il numero di osservazioni e $k=2$.
>
> **(a)** $F=\dfrac{({{e06_09.ssr_p|m}}-{{e06_09.ssr_1|m}}-{{e06_09.ssr_2|m}})/2}{({{e06_09.ssr_1|m}}+{{e06_09.ssr_2|m}})/({{e06_09.T|m}}-4)}={{e06_09.F|m}}$.
>
> **(b)** $H_0:\gamma_0=\gamma_1=0$ contro $H_1$: almeno uno dei due coefficienti è diverso da zero. Siccome ${{e06_09.F|m}}>{{e06_09.fcrit|m}}$ si rifiuta $H_0$: c'è evidenza che almeno un parametro, l'intercetta o la pendenza, cambi dopo la riforma: il modello va stimato separatamente nei due sottocampioni, come nei Modelli 2 e 3.
>
> **(c)** $\hat\beta_1^{(3)}-\hat\beta_1^{(2)}={{e06_09.b2|m}}-{{e06_09.b1|m}}={{e06_09.salto|m}}$.
>
> **(d)** È $\hat\gamma_1$, il coefficiente di `sd_reddito`: $\hat\gamma_1={{e06_09.g1|m}}$. Coincide con la differenza delle pendenze della (c), perché il modello con la dummy e l'interazione riproduce le due regressioni dei sottocampioni; allo stesso modo $\hat\gamma_0$, il coefficiente di `splitdum`, è la variazione dell'intercetta.
>
> **(e)** $H_0:\gamma_0=\gamma_1=0$ contro $H_1$: almeno uno dei due è diverso da zero. Il p-value del test di Chow, {{e06_09.p_chow}}, è minore di $0{,}05$: si rifiuta $H_0$. La statistica $F$ riportata da gretl è quella calcolata nella (a) dalle tre SSR.
>
> **(f)** No. Presi uno alla volta, i rapporti $t$ di `splitdum` e `sd_reddito` (p-value {{e06_09.p_split}} e {{e06_09.p_sdx}}) non danno una risposta netta, perché le due variabili sono quasi collineari; l'ipotesi è congiunta e il test $F$ la rifiuta nettamente.

> [!warning] Errore tipico
> Dimenticare di dividere il numeratore per $k$ e il denominatore per $T-2k$, cioè prendere il rapporto fra le somme dei quadrati senza i loro gradi di libertà. Un altro errore è confrontare le SSR in modo sbagliato: il modello vincolato è quello sull'intero campione, che ha la SSR più grande. Nel modello con la dummy, infine, è sbagliato decidere con i due test $t$ separati di `splitdum` e `sd_reddito`: l'ipotesi $\gamma_0=\gamma_1=0$ è congiunta e si verifica con il test $F$.

> [!success] Risposta
> **(a)** $F={{e06_09.F|m}}$. **(b)** È maggiore del valore critico ${{e06_09.fcrit|m}}$: si rifiuta $H_0$, c'è evidenza di un break strutturale alla data della riforma; almeno un parametro cambia e il modello va stimato nei due sottocampioni. **(c)** La pendenza di `reddito` cambia di ${{e06_09.salto|m}}$: dopo la riforma è più bassa, quindi un'unità di reddito in più ha sul consumo un effetto minore. **(d)** È il coefficiente di `sd_reddito`, $\hat\gamma_1={{e06_09.g1|m}}$, uguale alla differenza delle pendenze della (c). **(e)** Il p-value del test di Chow, {{e06_09.p_chow}}, è minore di $0{,}05$: si rifiuta $H_0$, come nella (b). **(f)** No: l'ipotesi $\gamma_0=\gamma_1=0$ è congiunta e si verifica con il test $F$, non con due test $t$ separati.

![Le osservazioni dei due sottocampioni con le loro rette di regressione (continue) e quella dell'intero campione (tratteggiata): una sola retta non descrive i due regimi.]({{e06_09.fig.rette}}){width=85%}

{{testo:e06_10}}

> [!tip] Richiamo
> Il test di Chow in una data fissata $\tau$ usa $F(\tau)=\dfrac{(\text{SSR}_1-\text{SSR}_2-\text{SSR}_3)/2}{(\text{SSR}_2+\text{SSR}_3)/(T-4)}$ per il modello con costante e un regressore, con $\text{SSR}_1$ la somma dei quadrati dei residui del Modello 1 (intero campione) e $\text{SSR}_2$, $\text{SSR}_3$ quelle dei due sottocampioni. Se la data è ignota si calcola $F(\tau)$ per ogni data, escludendo il 15\% iniziale e finale, e la statistica QLR è il massimo, $\text{QLR}=\max_\tau F(\tau)$. Il massimo di molte statistiche $F$ è più grande di una singola $F$: la sua distribuzione sotto $H_0$ non è la $F$ e va confrontato con il valore critico del QLR, più alto del valore critico della $F$ usuale.

> [!example] Svolgimento
> **Impostazione.** La statistica QLR è la $F$ di Chow nella data $\hat\tau$, in cui la sequenza $F(\tau)$ è massima; la si confronta con il valore critico del QLR.
>
> **(a)** $\text{QLR}=F(\hat\tau)=\dfrac{({{e06_10.ssr_p|m}}-{{e06_10.ssr_1|m}}-{{e06_10.ssr_2|m}})/2}{({{e06_10.ssr_1|m}}+{{e06_10.ssr_2|m}})/({{e06_10.T|m}}-4)}={{e06_10.F|m}}$.
>
> **(b)** $H_0$: nessun break contro $H_1$: break in almeno una data. Siccome ${{e06_10.F|m}}<{{e06_10.qcrit|m}}$ non si rifiuta $H_0$.
>
> **(c)** Con il valore critico della $F$ usuale, ${{e06_10.fcrit|m}}$, si avrebbe ${{e06_10.F|m}}>{{e06_10.fcrit|m}}$ e si rifiuterebbe $H_0$: un confronto sbagliato, perché la data $\hat\tau$ è stata scelta proprio come quella in cui $F$ è più grande.
>
> **(d)** Non si rifiuta $H_0$ nemmeno nella data in cui la statistica è massima: non emerge evidenza di break. Il mancato rifiuto non prova che la relazione sia stabile.
>
> **(e)** Il p-value {{e06_10.p_qlr}} è maggiore di $0{,}05$: al 5\% non si rifiuta $H_0$, come nella (b). Il p-value del programma tiene già conto del fatto che la statistica è un massimo; nei testi d'esame il test QLR compare proprio così, con il p-value e la data del massimo.

> [!warning] Errore tipico
> Confrontare il massimo delle $F(\tau)$ con il valore critico di una $F$ in una data fissata: la ricerca della data più sfavorevole gonfia la statistica e il test rifiuterebbe troppo spesso. Con data ignota si usa il valore critico del QLR.

> [!success] Risposta
> **(a)** La statistica QLR è ${{e06_10.F|m}}$. **(b)** È minore del valore critico ${{e06_10.qcrit|m}}$ del QLR: non si rifiuta $H_0$. **(c)** Sì, la si rifiuterebbe, ma il confronto sarebbe sbagliato perché il massimo di molte $F$ non si distribuisce come una $F$. **(d)** No: non emerge evidenza di break, anche se il mancato rifiuto non prova che la relazione sia stabile. **(e)** Il p-value {{e06_10.p_qlr}} è maggiore di $0{,}05$: non si rifiuta $H_0$, la stessa decisione della (b).

![Sequenza delle statistiche di Chow $F(\tau)$: il massimo (punto verde) supera il valore critico della $F$ usuale (tratteggio) ma non quello del QLR (linea rossa).]({{e06_10.fig.percorso}}){width=85%}

{{testo:e06_11}}

> [!tip] Richiamo
> La componente deterministica del test di Dickey-Fuller si sceglie dal grafico: il trend si mette solo se una retta descrive tutto il campione (componente tendenziale netta, persistente per tutto il periodo), perché sotto $H_0$ la serie è un random walk con drift e sotto $H_1$ è stazionaria attorno a una retta; se invece la serie oscilla attorno a un livello, o sale e poi scende, non c'è un trend unico e si usa la sola costante, anche se il test con il trend rifiutasse. La costante c'è quasi sempre: toglierla vuol dire assumere che la serie abbia media zero. I ritardi delle differenze eliminano l'autocorrelazione residua. Si rifiuta $H_0:\delta=0$ contro $H_1:\delta<0$ se $t=\hat\delta/\widehat{\text{se}}(\hat\delta)$ è minore del valore critico (test unilaterale sinistro: i numeri sono negativi, e sotto $H_0$ la $t$ non segue la $t$ di Student), dato dal testo e coerente con la specificazione. Omettere un trend che c'è sposta la statistica verso lo zero e tende a far non rifiutare la radice unitaria. Se $y_t$ è un AR($p$) con trend, la regressione aumentata ha $\delta=\beta_1+\dots+\beta_p-1$.

> [!example] Svolgimento
> **Impostazione.** Il grafico decide quale modello usare; poi si definiscono la regressione e il sistema di ipotesi, si legge la statistica di quel modello (riga `pil_1`) e la si confronta con il suo valore critico.
>
> **(a)** La media di `pil` passa da ${{e06_11.m1|m}}$ a ${{e06_11.m3|m}}$, più della deviazione standard (${{e06_11.sd|m}}$), e nel grafico la serie cresce lungo una retta per tutto il campione: c'è un trend lineare netto e persistente, quindi il modello appropriato è il Modello 2, con la regressione $\Delta y_t=\beta_0+\alpha\,t+\delta\,y_{t-1}+\psi_1\,\Delta y_{t-1}+\psi_2\,\Delta y_{t-2}+\epsilon_t$.
>
> **(b)** $t=\hat\delta/\widehat{\text{se}}(\hat\delta)={{e06_11.c2|m}}/{{e06_11.s2|m}}={{e06_11.t2|m}}$.
>
> **(c)** $H_0:\delta=0$ contro $H_1:\delta<0$. Siccome ${{e06_11.t2|m}}<{{e06_11.crit_ct|m}}$, al 5\% si rifiuta $H_0$.
>
> **(d)** Si rifiuta la radice unitaria in una regressione che contiene il trend: la serie è compatibile con la stazionarietà attorno a un trend deterministico, non con la stazionarietà in livelli.
>
> **(e)** Nel Modello 1 la statistica è ${{e06_11.t1|m}}$, maggiore di ${{e06_11.crit_c|m}}$: non si rifiuterebbe $H_0$. La decisione è opposta, perché il Modello 1 omette il trend.
>
> **(f)** $\delta=\beta_1+\beta_2+\beta_3-1$, quindi $\hat\beta_1+\hat\beta_2+\hat\beta_3=1+\hat\delta=1+({{e06_11.c2|m}})={{e06_11.somma|m}}$.

> [!warning] Errore tipico
> Fermarsi al Modello 1, che ha la statistica più vicina allo zero, e concludere che `pil` ha una radice unitaria: la serie cresce lungo una retta e senza il trend nella regressione il test tende a non rifiutare. Un altro errore è confrontare la statistica del Modello 2 con ${{e06_11.crit_c|m}}$, valore critico della sola costante, invece che con ${{e06_11.crit_ct|m}}$.

> [!success] Risposta
> **Regressione e ipotesi.** Il grafico mostra una crescita lineare netta e persistente per tutto il campione (la media passa da ${{e06_11.m1|m}}$ a ${{e06_11.m3|m}}$, più della deviazione standard ${{e06_11.sd|m}}$): si sceglie la regressione con costante e trend, $\Delta y_t=\beta_0+\alpha\,t+\delta\,y_{t-1}+\psi_1\,\Delta y_{t-1}+\psi_2\,\Delta y_{t-2}+\epsilon_t$, con i ritardi che eliminano l'autocorrelazione residua. $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$ (stazionarietà attorno a un trend), test unilaterale sinistro; sotto $H_0$ la statistica non segue la $t$ di Student. **Decisione.** Nel Modello 2 $t={{e06_11.c2|m}}/{{e06_11.s2|m}}={{e06_11.t2|m}}<{{e06_11.crit_ct|m}}$: al 5\% si rifiuta $H_0$, quindi `pil` non presenta una radice unitaria ed è compatibile con la stazionarietà attorno a un trend deterministico. Con il solo Modello 1 si avrebbe ${{e06_11.t1|m}}>{{e06_11.crit_c|m}}$ e non si rifiuterebbe $H_0$: la decisione cambia perché il trend è omesso. **Precisazione.** Il rifiuto va letto rispetto alla specificazione adottata: la serie è stazionaria attorno al trend, non in livelli. Se `pil` seguisse l'AR(3) con trend, $\hat\beta_1+\hat\beta_2+\hat\beta_3=1+\hat\delta=1+({{e06_11.c2|m}})={{e06_11.somma|m}}$.

![Sopra, la serie con la sua retta di trend. Sotto, le due statistiche ADF contro i rispettivi valori critici: senza trend (grigio) cade fuori dalla regione di rifiuto, con il trend (verde) ci cade dentro.]({{e06_11.fig.test}}){width=85%}

{{testo:e06_12}}

> [!tip] Richiamo
> Una serie con radice unitaria ha un'ACF che resta vicina a $1$ anche a ritardi alti e una PACF con un solo picco, vicino a $1$, al ritardo 1: non sembra stazionaria e si differenzia. Il correlogramma non è una prova formale: la serie è compatibile o no con la stazionarietà. Sulla serie differenziata si identifica il modello: ACF significativa solo ai primi $q$ ritardi e PACF che decresce gradualmente indicano un MA($q$); il contrario un AR($p$); per questo tipo di analisi spesso non esiste una risposta univoca. Per un MA(1), $\rho_1=\theta/(1+\theta^2)$: uguagliando a $\hat\rho_1$ si ottiene $\hat\rho_1\theta^2-\theta+\hat\rho_1=0$, con soluzioni $\theta=\bigl(1\pm\sqrt{1-4\hat\rho_1^2}\bigr)/(2\hat\rho_1)$ il cui prodotto è $1$: una sola ha $|\theta|<1$.

> [!example] Svolgimento
> **Impostazione.** La banda è $\pm 1{,}96/\sqrt{ {{e06_12.T|m}} }=\pm{{e06_12.banda|m}}$. Prima si valuta la stazionarietà di $y_t$ e di $\Delta y_t$, poi si identifica il modello della differenza e se ne ricava il parametro.
>
> **(a)** L'ACF di $y_t$ resta fuori banda a tutti i ritardi, con valore minimo ${{e06_12.acf_y_min|m}}$, e la PACF vale ${{e06_12.pacf1_y|m}}$ al ritardo 1: è la forma di una serie con radice unitaria, $y_t$ non sembra stazionaria (il lieve calo dell'ACF al crescere del ritardo dipende dalla stima e non indica stazionarietà). Il picco unico della PACF non è un AR(1) stazionario.
>
> **(b)** L'ACF di $\Delta y_t$ ha un solo ritardo fuori banda e poi rientra: $\Delta y_t$ sembra stazionaria.
>
> **(c)** L'ACF di $\Delta y_t$ è fuori banda solo al ritardo 1 (${{e06_12.acf1_d|m}}$), mentre la PACF esce dalla banda in ${{e06_12.n_pacf_d|m}}$ ritardi, l'ultimo dei quali è il ${{e06_12.pacf_d_ult|m}}$, decrescendo gradualmente invece di annullarsi dopo il primo: non è un AR, è un MA.
>
> **(d)** L'ACF si ferma al ritardo ${{e06_12.ord_d|m}}$: MA(1), $\Delta y_t=\alpha+\epsilon_t+\theta\epsilon_{t-1}$.
>
> **(e)** $\theta=\dfrac{1-\sqrt{1-4\hat\rho_1^2}}{2\hat\rho_1}=\dfrac{1-\sqrt{1-4\times({{e06_12.rho1|m}})^2}}{2\times({{e06_12.rho1|m}})}={{e06_12.theta|m}}$. L'altra soluzione è $1/\theta={{e06_12.theta_alt|m}}$, con $|\theta|>1$, e si scarta.

> [!warning] Errore tipico
> Identificare un AR(1) sulla serie in livello perché la PACF ha un solo picco: con un'ACF che non si spegne la serie non sembra stazionaria e il modello va cercato sulla differenza. Un altro errore è tenere entrambe le soluzioni dell'equazione per $\theta$: ne esiste una sola con $|\theta|<1$.

> [!success] Risposta
> **Stazionarietà.** L'ACF di $y_t$ resta vicina a $1$ (minimo ${{e06_12.acf_y_min|m}}$) anche a ritardi alti e la PACF ha un solo picco (${{e06_12.pacf1_y|m}}$): $y_t$ non sembra stazionaria, come una serie con radice unitaria. L'ACF di $\Delta y_t$ ha un solo ritardo fuori banda e poi rientra: $\Delta y_t$ sembra stazionaria (il correlogramma è compatibile con la stazionarietà, ma non la prova). **Modello.** Per $\Delta y_t$ l'ACF si annulla dopo il ritardo 1 mentre la PACF decresce gradualmente: si propone un MA(1), $\Delta y_t=\alpha+\epsilon_t+\theta\epsilon_{t-1}$, e non un AR; nel complesso, per questo tipo di analisi spesso non esiste una risposta univoca. **Parametro.** Da $\hat\rho_1=\theta/(1+\theta^2)$ con $\hat\rho_1={{e06_12.rho1|m}}$ si ottiene $\theta={{e06_12.theta|m}}$, la soluzione con $|\theta|<1$; l'altra, $1/\theta={{e06_12.theta_alt|m}}$, si scarta.

![La relazione $\rho_1=\theta/(1+\theta^2)$: per $\hat\rho_1={{e06_12.rho1|m}}$ (tratteggio) ci sono due soluzioni, $\theta={{e06_12.theta|m}}$ e $1/\theta={{e06_12.theta_alt|m}}$; si tiene quella con $|\theta|<1$.]({{e06_12.fig.radici}}){width=85%}

{{testo:e06_13}}

> [!tip] Richiamo
> Se la relazione cambia a una data ignota, la statistica QLR è il massimo delle statistiche di Chow $F(\tau)$ sulle date candidate (escluso il 15\% iniziale e finale), e la sua distribuzione sotto $H_0$ (parametri stabili in ogni data) non è la $F$ né la $\chi^2$: si decide con il p-value che calcola il programma, come nei testi d'esame (se il testo desse il valore critico del QLR, andrebbe usato quello, più alto del valore critico della $F$ usuale). Se il QLR supera il valore critico si rifiuta $H_0$: c'è evidenza di un break strutturale, e la data in cui $F(\tau)$ è massima è la stima della data del break, non una data certa. Un break può mascherare una relazione sull'intero campione: se la pendenza ha segni opposti nei due regimi, la stima sull'intero campione può risultare vicina a zero e non descrive nessuno dei due regimi.

> [!example] Svolgimento
> **Impostazione.** Si legge il test di significatività del Modello 1, si confronta il QLR dato con il suo valore critico e si confrontano le pendenze dei due regimi.
>
> **(a)** $H_0:\beta=0$ contro $H_1:\beta\neq 0$. Nel Modello 1 $\hat\beta={{e06_13.b_pieno|m}}$ e $t={{e06_13.t_pieno|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$. Sull'intero campione non c'è evidenza sufficiente per concludere che il mercato spieghi il rendimento del titolo; il mancato rifiuto non prova che $\beta=0$.
>
> **(b)** $H_0$: parametri stabili contro $H_1$: break in almeno una data. Il p-value {{e06_13.p_qlr}} è minore di $0{,}05$: al 5\% si rifiuta $H_0$: c'è evidenza di un break strutturale, con data stimata nell'osservazione ${{e06_13.tau|m}}$ (quella in cui $F(\tau)$ è massima).
>
> **(c)** No, non possiamo affermare che i break non siano un problema: il Modello 1 mescola due regimi con parametri diversi e la sua conclusione, sul ruolo del mercato, non è affidabile.
>
> **(d)** $\hat\beta^{(3)}-\hat\beta^{(2)}={{e06_13.b2|m}}-{{e06_13.b1|m}}={{e06_13.salto|m}}$: la pendenza passa da positiva a negativa.

> [!warning] Errore tipico
> Fermarsi al Modello 1 e concludere che non c'è relazione fra mercato e titolo: i due regimi hanno pendenze di segno opposto (${{e06_13.b1|m}}$ e ${{e06_13.b2|m}}$) che nell'intero campione si compensano, per cui la stima ${{e06_13.b_pieno|m}}$ è vicina a zero. Un altro errore è confrontare il QLR con il valore critico di una $F$ usuale: la data è scelta come quella di massimo e il valore critico del QLR è più alto.

> [!success] Risposta
> **Modello 1.** $H_0:\beta=0$ contro $H_1:\beta\neq 0$: $t={{e06_13.t_pieno|m}}$, in valore assoluto minore di $1{,}96$, quindi al 5\% non si rifiuta $H_0$; non abbiamo evidenza sufficiente per concludere che il mercato spieghi il rendimento del titolo, ma il mancato rifiuto non prova che $\beta=0$. **Break.** $H_0$: parametri stabili in ogni data contro $H_1$: break in almeno una data. Il QLR vale ${{e06_13.fmax|m}}$, con p-value {{e06_13.p_qlr}}, minore di $0{,}05$: al 5\% si rifiuta $H_0$, c'è evidenza di un break strutturale, con data stimata nell'osservazione ${{e06_13.tau|m}}$. Quindi no, non possiamo affermare che i break non siano un problema: i due regimi hanno pendenze di segno opposto (${{e06_13.b1|m}}$ e ${{e06_13.b2|m}}$, con differenza ${{e06_13.salto|m}}$) che nell'intero campione si compensano, e la conclusione sul Modello 1 non è affidabile.

![A sinistra, le osservazioni dei due regimi con le loro rette e la retta dell'intero campione (tratteggiata), quasi piatta. A destra, la sequenza delle statistiche di Chow: il massimo (punto verde) supera di molto il valore critico del QLR (linea rossa).]({{e06_13.fig.rotture}}){width=85%}

{{testo:e06_14}}

> [!tip] Richiamo
> Un AR($p$) ha ACF che decresce gradualmente e PACF che si annulla dopo il ritardo $p$; un MA($q$) il contrario. La banda di significatività al 5\% è $\pm 1{,}96/\sqrt{T}$. Per un AR(1) $x_t=c+\phi\,x_{t-1}+\epsilon_t$ la media marginale è $c/(1-\phi)$: se la serie è centrata la media è zero, quindi $c=0$ e resta $x_t=\phi\,x_{t-1}+\epsilon_t$. L'ACF teorica è $\rho_k=\phi^k$: il coefficiente si stima con l'ACF al ritardo 1, $\hat\phi=\hat\rho_1$, e l'ACF al ritardo 2 deve essere vicina a $\hat\phi^2$. La PACF al ritardo 1 coincide con $\rho_1$ (le due celle possono differire di poco, perché sono stime). Il processo è stazionario se $|\phi|<1$. La previsione a un passo è $\hat x_{T+1}=\hat\phi\,x_T$, perché il valore atteso dell'errore futuro è zero. Per questo tipo di analisi spesso non esiste una risposta univoca: conta la motivazione, e si propone il modello più parsimonioso coerente con la tabella.

> [!example] Svolgimento
> **Impostazione.** La banda è $\pm 1{,}96/\sqrt{ {{e06_14.T|m}} }=\pm{{e06_14.banda|m}}$; si guarda quale delle due funzioni si annulla.
>
> **(a)** La PACF esce dalla banda solo al ritardo 1 e poi resta dentro, mentre l'ACF decresce gradualmente ed è fuori banda fino al ritardo ${{e06_14.acf_ult|m}}$: è la forma di un AR e non di un MA.
>
> **(b)** La PACF si ferma al ritardo ${{e06_14.ord|m}}$: AR(1), $x_t=\phi\,x_{t-1}+\epsilon_t$, senza costante, perché la serie è centrata e una media $c/(1-\phi)$ nulla richiede $c=0$. La tabella lo conferma: con $\hat\phi={{e06_14.phi|m}}$ l'AR(1) prevede al ritardo 2 un'autocorrelazione $\hat\phi^2={{e06_14.phi2|m}}$, vicina al valore stampato ${{e06_14.acf2|m}}$.
>
> **(c)** Il coefficiente si ricava dall'ACF al ritardo 1, $\hat\phi=\hat\rho_1={{e06_14.phi|m}}$; la PACF al ritardo 1, ${{e06_14.pacf1|m}}$, dà lo stesso valore a meno dell'errore di stima. Siccome $|\hat\phi|<1$, il modello è stazionario.
>
> **(d)** $\hat x_{T+1}=\hat\phi\,x_T={{e06_14.phi|m}}\times{{e06_14.xT|m}}={{e06_14.prev|m}}$.

> [!warning] Errore tipico
> Leggere come ordine dell'AR l'ultimo ritardo fuori banda dell'ACF, che decresce gradualmente e non indica l'ordine: l'ordine si legge sulla PACF. Un altro errore è aggiungere una costante o la media alla previsione: la serie è già centrata, quindi la previsione è $\hat\phi\,x_T$.

> [!success] Risposta
> **(a)** AR e non MA: la PACF si annulla dopo il ritardo 1 e l'ACF decresce gradualmente. **(b)** AR(1), $x_t=\phi\,x_{t-1}+\epsilon_t$, con $\hat\phi\approx\hat\rho_1={{e06_14.phi|m}}$ (ACF al ritardo 1; la PACF al ritardo 1 dà lo stesso valore). Per questo tipo di analisi spesso non esiste una risposta univoca: un MA di ordine più alto riprodurrebbe l'ACF, ma richiederebbe più parametri e una PACF decrescente. **(c)** Sì: $|\hat\phi|<1$. **(d)** $\hat x_{T+1}=\hat\phi\,x_T={{e06_14.phi|m}}\times{{e06_14.xT|m}}={{e06_14.prev|m}}$.

![Valori della tabella (punti) e ACF e PACF teoriche dell'AR(1) con il coefficiente letto (barre): la PACF ha un solo picco, l'ACF decresce geometricamente.]({{e06_14.fig.ar1}}){width=85%}
