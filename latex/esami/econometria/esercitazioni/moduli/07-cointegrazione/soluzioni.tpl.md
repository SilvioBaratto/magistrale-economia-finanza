{{testo:e07_01}}

> [!tip] Richiamo
> Il test di Dickey-Fuller guarda il rapporto $t$ di $\delta$ nella regressione $\Delta s_t=c+\delta\,s_{t-1}+\phi\,\Delta s_{t-1}+\epsilon_t$: sotto $H_0:\delta=0$ (radice unitaria) lo si confronta, a una coda, con il valore critico (qui ${{e07_01.cv|m}}$) e si rifiuta se $t$ è minore. Poiché $\delta=\rho-1$, con $\rho$ il coefficiente di $s_{t-1}$ nella regressione in livelli, $H_0:\delta=0$ equivale a $\rho=1$ contro $\rho<1$. I valori sono negativi: una statistica a destra del valore critico (più vicina a zero) cade dalla parte di $H_0$. Rifiuto: evidenza di stazionarietà. Non rifiuto: i dati sono compatibili con una radice unitaria e la serie si tratta come non stazionaria, ma il mancato rifiuto non la dimostra; per classificarla come $I(1)$ servono anche le differenze prime. Il test di Engle-Granger è un test di radice unitaria sui residui $\hat u_t=\text{rot}_t-\hat\alpha-\hat\beta\,\text{chi}_t$ della relazione di lungo periodo: $H_0$ è l'assenza di cointegrazione e si rifiuta se la statistica è minore del valore critico di Engle-Granger, ${{e07_01.cv_eg|m}}$, che non è quello del test ADF univariato perché i residui sono stimati. Due serie sono cointegrate quando sono entrambe non stazionarie (integrate) e una loro combinazione lineare è stazionaria: servono quindi due non rifiuti sulle serie e un rifiuto sui residui.

> [!example] Svolgimento
> **Impostazione.** Le domande (a) e (b) sono due test di Dickey-Fuller a una coda; la (c) confronta la statistica di Engle-Granger con il suo valore critico; la (d) combina i tre risultati.
>
> **(a)** Per `rot` il rapporto $t$ di `rot_1` è ${{e07_01.t_y|m}}$, maggiore di ${{e07_01.cv|m}}$: non si rifiuta $H_0$. I dati sono compatibili con una radice unitaria e la serie va trattata come non stazionaria; il mancato rifiuto non dimostra la radice unitaria.
>
> **(b)** Per `chi` il rapporto $t$ di `chi_1` è ${{e07_01.t_x|m}}$, maggiore di ${{e07_01.cv|m}}$: non si rifiuta $H_0$. Anche `chi` va trattata come non stazionaria, senza che il mancato rifiuto lo dimostri.
>
> **(c)** La statistica di Engle-Granger sui residui $\hat u_t$, ${{e07_01.t_eg|m}}$, è minore del valore critico ${{e07_01.cv_eg|m}}$: si rifiuta $H_0$ (assenza di cointegrazione) al 5\%. Il test fornisce evidenza a favore della cointegrazione: i residui $\hat u_t$ risultano stazionari. *Precisazione:* il valore critico corretto è quello di Engle-Granger, ${{e07_01.cv_eg|m}}$, non quello del test ADF univariato, ${{e07_01.cv|m}}$.
>
> **(d)** Le due serie vanno trattate come non stazionarie e Engle-Granger rifiuta l'assenza di cointegrazione: `rot` e `chi` risultano cointegrate.

> [!warning] Errore tipico
> Confrontare il rapporto $t$ di Dickey-Fuller con $\pm 1{,}96$ come in un test bilaterale: qui la regione di rifiuto è la sola coda sinistra, $t<{{e07_01.cv|m}}$, e il valore critico non è quello della normale, perché sotto $H_0$ la $t$ non è gaussiana. Un altro errore è confrontare la statistica di Engle-Granger con il valore critico dell'ADF univariato, ${{e07_01.cv|m}}$, invece di ${{e07_01.cv_eg|m}}$: i residui sono stimati e la distribuzione sotto $H_0$ è un'altra; qui la decisione non cambierebbe, ma il confronto giusto è quello con il valore di Engle-Granger. Infine, il solo rifiuto di Engle-Granger non basta: per la cointegrazione servono due ingredienti, serie individualmente non stazionarie (i due non rifiuti ADF) e una loro combinazione stazionaria (il rifiuto sui residui), perché anche una combinazione di serie stazionarie è stazionaria.

> [!success] Risposta
> **(a)** Non si rifiuta $H_0:\delta=0$: $t={{e07_01.t_y|m}}$ sta a destra di ${{e07_01.cv|m}}$, `rot` è compatibile con una radice unitaria e va trattata come non stazionaria (il mancato rifiuto non la dimostra). **(b)** Non si rifiuta $H_0$: $t={{e07_01.t_x|m}}$ sta a destra di ${{e07_01.cv|m}}$, stessa conclusione per `chi`. **(c)** Si rifiuta l'ipotesi nulla di Engle-Granger al 5\%: ${{e07_01.t_eg|m}}<{{e07_01.cv_eg|m}}$, evidenza a favore della cointegrazione ($\hat u_t$ stazionario); il valore critico è quello di Engle-Granger, non quello ADF. **(d)** Sì: due serie non stazionarie con una combinazione lineare stazionaria sono cointegrate, cioè il prezzo a Rotterdam e quello a Chicago condividono lo stesso trend stocastico.

![Sinistra: le statistiche di Dickey-Fuller di `rot` e `chi` restano a destra del valore critico ${{e07_01.cv|m}}$, fuori dalla regione di rifiuto. Destra: la statistica di Engle-Granger, ${{e07_01.t_eg|m}}$, cade a sinistra del suo valore critico ${{e07_01.cv_eg|m}}$, nella regione di rifiuto.]({{e07_01.fig.test}}){width=85%}

{{testo:e07_02}}

> [!tip] Richiamo
> Una regressione fra livelli è una relazione di lungo periodo ben definita soltanto se le variabili hanno lo stesso comportamento: sono tutte stazionarie, oppure sono tutte integrate e cointegrate (residui stazionari). Se $y$ è stazionaria e $x$ ha una radice unitaria, $y-\alpha-\beta x$ eredita la radice unitaria di $x$ per ogni $\beta\neq 0$, e la statistica $t$ della regressione non ha la distribuzione usuale. La cointegrazione richiede serie non stazionarie. Il test di Dickey-Fuller si legge a una coda: si rifiuta $H_0:\delta=0$ se $t$ è minore del valore critico ${{e07_02.cv|m}}$; il mancato rifiuto non dimostra la radice unitaria.

> [!example] Svolgimento
> **Impostazione.** Si classificano le due serie con il test di Dickey-Fuller e si confrontano i loro ordini di integrazione.
>
> **(a)** Per `spread` il rapporto $t$ di `spread_1` è ${{e07_02.t_y|m}}$, minore di ${{e07_02.cv|m}}$: si rifiuta $H_0$, evidenza a favore della stazionarietà.
>
> **(b)** Per `bund` il rapporto $t$ di `bund_1` è ${{e07_02.t_x|m}}$, maggiore di ${{e07_02.cv|m}}$: non si rifiuta $H_0$. I dati sono compatibili con una radice unitaria e la serie va trattata come non stazionaria, ma il mancato rifiuto non la dimostra.
>
> **(c)** La regressione mette in relazione una serie stazionaria con una integrata: non è bilanciata (a sinistra una serie stazionaria, a destra una con radice unitaria) e non è ben definita come relazione di lungo periodo. Una regressione fra livelli ha senso solo se le variabili sono entrambe stazionarie, oppure entrambe non stazionarie e cointegrate: qui né l'una né l'altra.
>
> **(d)** La cointegrazione richiede che entrambe le serie siano non stazionarie; `spread` è stazionaria, quindi non possono essere cointegrate.
>
> **(e)** No: la regressione non è ben definita, quindi su $\beta$ non si fa nessun test. Il rapporto $t$ di `bund`, ${{e07_02.t_beta|m}}$, non ha la distribuzione usuale e non si confronta con $\pm1{,}96$.

> [!warning] Errore tipico
> Fidarsi della tabella della regressione statica: il rapporto $t$ di `bund` è ${{e07_02.t_beta|m}}$, in valore assoluto maggiore di $1{,}96$, e porterebbe a dire che il Bund spiega lo spread. Ma la regressione non è ben definita e quel $t$ non ha il significato di un test: prima di leggere i coefficienti si controllano gli ordini di integrazione.

> [!success] Risposta
> **(a)** Si rifiuta $H_0:\delta=0$: $t={{e07_02.t_y|m}}$ sta a sinistra di ${{e07_02.cv|m}}$, `spread` è stazionaria. **(b)** Non si rifiuta $H_0$: $t={{e07_02.t_x|m}}$ sta a destra di ${{e07_02.cv|m}}$, `bund` va trattata come non stazionaria (il mancato rifiuto non dimostra la radice unitaria). **(c)** No: la regressione statica lega una serie stazionaria a una non stazionaria e non è ben definita. **(d)** No: la cointegrazione richiede serie non stazionarie e `spread` è stazionaria. **(e)** No: la regressione non è bilanciata (serie stazionaria su serie con radice unitaria), quindi il test su $\beta$ non si fa; il $t$ di `bund` non ha la distribuzione usuale.

![Lo spread oscilla attorno alla sua media (stazionaria), il rendimento del Bund vaga senza un livello medio (radice unitaria): nessuna combinazione lineare con un coefficiente non nullo può essere stazionaria.]({{e07_02.fig.serie}}){width=85%}

{{testo:e07_03}}

> [!tip] Richiamo
> Nel modello $\Delta y_t=\gamma_0+\gamma_1\Delta x_t+\lambda\,\text{ecm}_{t-1}+\epsilon_t$, con $\text{ecm}_{t-1}=y_{t-1}-\hat\alpha-\hat\beta x_{t-1}$ il residuo ritardato della relazione di lungo periodo, $\lambda$ è il coefficiente di aggiustamento. Il modello è bilanciato se $y$ e $x$ sono $I(1)$ e cointegrate: allora $\Delta y_t$, $\Delta x_t$ ed $\text{ecm}_{t-1}$ sono tutti $I(0)$. Si dice ben definito se, oltre a essere bilanciato, ha $\lambda$ negativo, maggiore di $-1$ e significativo, cioè un meccanismo di correzione. A lezione il docente chiama questo coefficiente di aggiustamento $\alpha_y$; i testi d'esame, e questi esercizi, lo chiamano $\lambda$, e qui $\alpha$ è la costante della relazione di lungo periodo. Con $\lambda<0$ un disequilibrio positivo ($y$ sopra la relazione di lungo periodo) riduce la crescita attesa di $y$, uno negativo la aumenta. Se $\Delta x_{t+1}=0$, lo shock e la costante sono nulli, $\Delta y_{t+1}=\lambda\,\text{ecm}_t$. Per decidere su $H_0:\lambda=0$ si confronta il rapporto $t$ con $1{,}96$.

> [!example] Svolgimento
> **Impostazione.** La (a) è un test su $\lambda$; la (b) richiede il bilanciamento e un $\lambda$ di segno giusto e significativo; la (c) e la (d) usano $\Delta y_{t+1}=\lambda\,\text{ecm}_t$.
>
> **(a)** $\hat\lambda={{e07_03.lam|m}}$ e $t={{e07_03.t_lam|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$.
>
> **(b)** Le serie sono $I(1)$ e il test di Engle-Granger sui residui $\hat u_t=\text{cons}_t-\hat\alpha-\hat\beta\,\text{red}_t$ ha p-value ${{e07_03.p_eg|m}}$, minore di $0{,}05$: si rifiuta l'assenza di cointegrazione, evidenza a favore della cointegrazione. Le serie sono dunque $I(1)$ e cointegrate: $\Delta\text{cons}_t$ e $\Delta\text{red}_t$ sono $I(0)$ e anche $\text{ecm}_{t-1}$ è $I(0)$, quindi il modello è bilanciato. Poi si guarda il segno di $\lambda$: $\hat\lambda={{e07_03.lam|m}}$ è negativo, maggiore di $-1$ e significativo, c'è un meccanismo di correzione e il modello è ben definito.
>
> **(c)** Con $\text{ecm}_t={{e07_03.d|m}}<0$ e $\hat\lambda<0$ il termine di correzione $\hat\lambda\,\text{ecm}_t$ è positivo: la variazione attesa è superiore a quella con $\text{ecm}_t=0$. Lo si vede anche senza conti: i consumi sono sotto la relazione di lungo periodo e il meccanismo di correzione li fa risalire.
>
> **(d)** $\Delta\widehat{\text{cons}}_{t+1}=\hat\lambda\times\text{ecm}_t=({{e07_03.lam|m}})\times({{e07_03.d|m}})={{e07_03.delta|m}}$ punti.

> [!warning] Errore tipico
> Dedurre dal segno negativo di $\hat\lambda$ che la crescita dei consumi rallenti comunque: $\hat\lambda<0$ riduce la crescita solo se il disequilibrio è positivo; con $\text{ecm}_t<0$ il prodotto $\hat\lambda\,\text{ecm}_t$ è positivo e la crescita attesa aumenta. Un altro errore è dimenticare il segno del disequilibrio.

> [!success] Risposta
> **(a)** Si rifiuta $H_0:\lambda=0$: il coefficiente di correzione è significativo. **(b)** Sì: serie $I(1)$ e cointegrate (evidenza a favore della cointegrazione), quindi $\Delta$ e $\text{ecm}_{t-1}$ sono $I(0)$ e il modello è bilanciato; $\hat\lambda$ è negativo e significativo. **(c)** Sì: con i consumi sotto la relazione di lungo periodo la crescita attesa è più alta che in equilibrio. **(d)** La variazione attesa è di circa ${{e07_03.delta|m}}$ punti: i consumi risalgono verso la relazione di lungo periodo.

![Effetto del disequilibrio sulla variazione attesa di `cons`: la retta $\hat\lambda\,\text{ecm}_t$ ha pendenza negativa $\hat\lambda={{e07_03.lam|m}}$; per $\text{ecm}_t={{e07_03.d|m}}$ vale ${{e07_03.delta|m}}$.]({{e07_03.fig.effetto}}){width=85%}

{{testo:e07_04}}

> [!tip] Richiamo
> Sia $z_t=y_t-\alpha-\beta x_t$ il disequilibrio. Con $x$ costante ($\Delta x=0$), shock e costante nulli, $\Delta y_t=\lambda\,z_{t-1}$ e, poiché $x_t=x_{t-1}$, $z_t=z_{t-1}+\Delta y_t=(1+\lambda)\,z_{t-1}$: a ogni periodo si assorbe la quota $|\lambda|$ del disequilibrio *rimasto*, non di quello iniziale, purché $\lambda$ sia negativo e maggiore di $-1$. Il numero di periodi si trova con la tabella dei passi: al passo 1 si assorbe $|\lambda|$ del disequilibrio iniziale e ne resta $1+\lambda$; al passo 2 si assorbe $|\lambda|$ di quello che resta; e così via, sommando le quote assorbite finché il totale raggiunge la soglia $q$. A lezione il coefficiente si chiama $\alpha_y$, nei testi d'esame $\lambda$.
>
> *Precisazione (non serve ricordarla).* La tabella equivale alla formula: dopo $k$ periodi resta $(1+\lambda)^k z_{t-1}$, la quota assorbita è $1-(1+\lambda)^k$ e il minimo intero $k$ con $(1+\lambda)^k\le 1-q$ è $k=\left\lceil \ln(1-q)/\ln(1+\lambda)\right\rceil$.

> [!example] Svolgimento
> **Impostazione.** La (a) è un test su $\lambda$; la (b) è la quota assorbita nel primo periodo; la (c), la (d) e la (e) si leggono sulla tabella dei passi.
>
> **(a)** $\hat\lambda={{e07_04.lam|m}}$ e $t={{e07_04.t_lam|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$. $\hat\lambda$ è negativo e maggiore di $-1$: c'è un meccanismo di correzione.
>
> **(b)** Nel primo periodo $\Delta y_t=\hat\lambda\,z_{t-1}$: è assorbita la quota $-100\,\hat\lambda=-100\times({{e07_04.lam|m}})={{e07_04.primo|m}}\%$ del disequilibrio.
>
> **Tabella dei passi.** A ogni periodo si assorbe il ${{e07_04.primo|m}}\%$ del disequilibrio rimasto, e il residuo si moltiplica per $1+\hat\lambda={{e07_04.phi|m}}$. Valori in percentuale del disequilibrio iniziale:
>
> {{e07_04.passi}}
>
> **(c)** La quota assorbita in tutto raggiunge il ${{e07_04.q1|m}}\%$ per la prima volta al passo $k={{e07_04.k1|m}}$ (${{e07_04.assorbito1|m}}\%$; al passo ${{e07_04.k1m|m}}$ era ${{e07_04.assorbito1_prima|m}}\%$).
>
> **(d)** Raggiunge il ${{e07_04.q2|m}}\%$ per la prima volta al passo $k={{e07_04.k2|m}}$ (${{e07_04.assorbito|m}}\%$; al passo ${{e07_04.k2m|m}}$ era ${{e07_04.assorbito2_prima|m}}\%$).
>
> **(e)** Dopo ${{e07_04.k2|m}}$ periodi resta una quota pari a ${{e07_04.resto2_perc|m}}\%$ del disequilibrio iniziale, quindi è assorbito il $100-{{e07_04.resto2_perc|m}}={{e07_04.assorbito|m}}\%$.
>
> *Precisazione.* Con la formula si arriva agli stessi numeri: $\ln({{e07_04.obiettivo1|m}})/\ln({{e07_04.phi|m}})={{e07_04.log1|m}}$, arrotondato per eccesso a ${{e07_04.k1|m}}$, e $\ln({{e07_04.obiettivo2|m}})/\ln({{e07_04.phi|m}})={{e07_04.log2|m}}$, arrotondato per eccesso a ${{e07_04.k2|m}}$.

> [!warning] Errore tipico
> Dividere la quota per il coefficiente, cioè $q/|\hat\lambda|$, come se ogni periodo assorbisse la stessa frazione del disequilibrio *iniziale*: ogni periodo assorbe la frazione $|\hat\lambda|$ del disequilibrio *rimasto*, che diminuisce, e il risultato è un numero di periodi troppo piccolo. Un altro errore è non arrotondare $k$ per eccesso: con ${{e07_04.k1m|m}}$ periodi la soglia non è ancora raggiunta. Infine, i testi d'esame non contano tutti allo stesso modo: qui $k$ conta anche il periodo $t$ di impatto, ma un testo può chiedere «quanti periodi dopo l'impatto», e allora la risposta è $k-1$. Si legge sempre come il testo definisce il periodo di partenza.

> [!success] Risposta
> **(a)** Si rifiuta $H_0:\lambda=0$. **(b)** Nel primo periodo si assorbe il ${{e07_04.primo|m}}\%$ del disequilibrio. **(c)** Dalla tabella dei passi servono ${{e07_04.k1|m}}$ periodi per assorbirne almeno il ${{e07_04.q1|m}}\%$ (${{e07_04.assorbito1|m}}\%$). **(d)** Ne servono ${{e07_04.k2|m}}$ per assorbirne almeno il ${{e07_04.q2|m}}\%$. **(e)** Dopo ${{e07_04.k2|m}}$ periodi risulta assorbito il ${{e07_04.assorbito|m}}\%$ del disequilibrio iniziale; il disequilibrio non si azzera mai in un numero finito di periodi, si avvicina a zero.

![Quota di disequilibrio ancora presente dopo $k$ periodi, $(1+\hat\lambda)^k$, con le due soglie: le stelle segnano il primo $k$ che scende sotto ${{e07_04.obiettivo1|m}}$ e sotto ${{e07_04.obiettivo2|m}}$.]({{e07_04.fig.assorbimento}}){width=85%}

{{testo:e07_05}}

> [!tip] Richiamo
> Se $y$ e $x$ sono integrate, i residui $\hat u_t=y_t-\hat\alpha-\hat\beta x_t$ sono stazionari se e solo se le serie sono cointegrate: è l'idea del test di Engle-Granger. Un residuo con una radice unitaria ha un'ACF che scende molto lentamente, con valori vicini a $1$ e quasi tutti i ritardi fuori dalle bande $\pm 1{,}96/\sqrt{n}$; un residuo stazionario ha un'ACF che rientra presto nelle bande. Un $R^2$ elevato e un rapporto $t$ molto grande non provano la cointegrazione: con due serie integrate e non cointegrate sono la norma (regressione spuria).

> [!example] Svolgimento
> **Impostazione.** Si legge la velocità con cui l'ACF dei residui rientra nelle bande e se ne deduce se i residui hanno una radice unitaria.
>
> **(a)** La banda è $\pm1{,}96/\sqrt{n}=\pm1{,}96/\sqrt{ {{e07_05.n|m}} }=\pm{{e07_05.banda|m}}$. Per la coppia A i ritardi dell'ACF fuori dalle bande sono ${{e07_05.fuori_a|m}}$ su $12$: l'ACF rientra subito.
>
> **(b)** Sì: i residui di A sembrano stazionari, tornano rapidamente alla loro media (si veda la figura sotto): è un indizio di cointegrazione, da confermare con il test di Engle-Granger (i residui OLS appaiono più stazionari dell'errore vero).
>
> **(c)** No: per la coppia B tutti i ${{e07_05.fuori_b|m}}$ ritardi mostrati escono dalle bande e l'ACF scende lentissimamente, come in un residuo con radice unitaria.
>
> **(d)** No: in B l'$R^2$ e il $t$ elevati sono l'effetto di due trend stocastici distinti (non cointegrati). I residui non sembrano stazionari: non c'è evidenza di cointegrazione e la regressione va trattata come spuria.

> [!warning] Errore tipico
> Giudicare la relazione di lungo periodo dalla tabella: nella coppia B l'$R^2$ è alto e il $t$ di `ind` è enorme, ma proprio questo è il segnale tipico della regressione spuria. La cointegrazione si decide sui residui, non sul $t$ della regressione.

> [!success] Risposta
> **(a)** Per la coppia A i ritardi dell'ACF fuori dalle bande sono ${{e07_05.fuori_a|m}}$ su $12$. **(b)** Sì: l'ACF dei residui rientra subito nelle bande, i residui sembrano stazionari: è un indizio di cointegrazione per A, da confermare con il test di Engle-Granger. **(c)** No: l'ACF dei residui di B ha tutti i ritardi fuori dalle bande e decade molto lentamente. **(d)** No: $R^2$ e $t$ elevati non bastano; senza residui stazionari la regressione di B è spuria.

![Residui delle due relazioni di lungo periodo: quelli della coppia A oscillano attorno allo zero, quelli della coppia B vagano come un random walk.]({{e07_05.fig.residui}}){width=85%}

{{testo:e07_06}}

> [!tip] Richiamo
> I residui di un modello a correzione dell'errore ben specificato sono incorrelati. Se l'autocorrelazione dei residui è concentrata nei primi ritardi (ACF e PACF con il valore più alto al primo ritardo, fuori dalle bande $\pm 1{,}96/\sqrt{n}$, e poi dentro le bande), segnala una dinamica di breve periodo omessa: si aggiungono ritardi di $\Delta y$ e di $\Delta x$. La relazione di lungo periodo va rivista soltanto se la cointegrazione non regge (Engle-Granger non rifiuta, oppure $\hat\lambda$ non è negativo e significativo) o se l'ACF decade lentamente come in una radice unitaria.

> [!example] Svolgimento
> **Impostazione.** Si guarda il primo ritardo dell'ACF e della PACF e poi si controlla che il lungo periodo regga.
>
> **(a)** $\hat\lambda={{e07_06.lam|m}}$ e $t={{e07_06.t_lam|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0:\lambda=0$, il coefficiente di correzione è significativo al 5\%.
>
> **(b)** La banda è $\pm1{,}96/\sqrt{n}=\pm{{e07_06.banda|m}}$ e il primo ritardo dell'ACF vale circa ${{e07_06.rho1|m}}$: esce dalla banda.
>
> **(c)** Sì: ACF e PACF hanno il valore più alto al primo ritardo e dal quinto ritardo in poi restano dentro le bande, cioè l'autocorrelazione è di basso ordine. Manca dinamica di breve periodo: si aggiungono $\Delta\text{imp}_{t-1}$ e $\Delta\text{pil}_{t-1}$.
>
> **(d)** No: il p-value di Engle-Granger ${{e07_06.p_eg|m}}$ è minore di $0{,}05$, evidenza a favore della cointegrazione dei residui $\hat u_t$, e l'ACF non decade lentamente: la relazione di lungo periodo regge. Con residui autocorrelati l'errore standard usuale di $\hat\lambda$ non è affidabile, quindi $\hat\lambda$ va ristimato e ritestato dopo aver aggiunto i ritardi di $\Delta\text{imp}$ e $\Delta\text{pil}$.

> [!warning] Errore tipico
> Concludere che, se i residui sono autocorrelati, la relazione di lungo periodo o la cointegrazione sono da rivedere. L'autocorrelazione dei residui dell'ECM riguarda la dinamica di breve periodo: il lungo periodo si rimette in discussione soltanto se il test di Engle-Granger o il coefficiente $\hat\lambda$ non supportano la cointegrazione.

> [!success] Risposta
> **(a)** Si rifiuta $H_0:\lambda=0$: il coefficiente di correzione è significativo al 5\%. **(b)** Sì: il primo ritardo dell'ACF, circa ${{e07_06.rho1|m}}$, supera la banda $\pm{{e07_06.banda|m}}$. **(c)** Sì: l'autocorrelazione è di basso ordine, va ri-specificata la dinamica di breve periodo aggiungendo ritardi di $\Delta\text{imp}$ e $\Delta\text{pil}$. **(d)** No: il p-value di Engle-Granger rifiuta l'assenza di cointegrazione e il lungo periodo non va toccato; $\hat\lambda$ va invece ristimato e ritestato dopo aver aggiunto i ritardi di $\Delta\text{imp}$ e $\Delta\text{pil}$.

![Ogni residuo dell'ECM contro il precedente: la pendenza positiva, ${{e07_06.rho1|m}}$, è l'autocorrelazione al primo ritardo che la dinamica di breve periodo omessa lascia nei residui.]({{e07_06.fig.ritardo}}){width=85%}

{{testo:e07_07}}

> [!tip] Richiamo
> Con serie cointegrate la regressione statica OLS stima $\beta$ in modo superconsistente, ma la sua statistica $t$ non è normale: con l'OLS statica non si possono usare i valori critici della normale. Il DOLS aggiunge alla regressione anticipi e ritardi di $\Delta x$, i cui coefficienti non si leggono, e la statistica $t=(\hat\beta-\beta_0)/\widehat{\text{se}}(\hat\beta)$ che il software stampa per $\beta$ è approssimativamente normale standard: si usano i quantili normali. È l'unico vantaggio del DOLS sull'OLS. $\hat\beta$ è l'effetto marginale di lungo periodo, letto nelle unità delle variabili. Una variazione $\Delta x$ del regressore produce $\Delta y=\beta\,\Delta x$, quindi la variazione attesa è $\theta=\Delta x\cdot\beta$, stimata da $\Delta x\cdot\hat\beta$ con errore standard $\Delta x\cdot\widehat{\text{se}}(\hat\beta)$ e intervallo al 95\% $\Delta x\bigl(\hat\beta\pm 1{,}96\,\widehat{\text{se}}(\hat\beta)\bigr)$. Si parla di cointegrazione se le due serie non rifiutano la radice unitaria (p-value ADF maggiori di $0{,}05$) e il test di Engle-Granger sui residui $\hat u_t$ rifiuta l'assenza di cointegrazione (p-value minore di $0{,}05$): in quel caso il test fornisce evidenza a favore della cointegrazione.

> [!example] Svolgimento
> **Impostazione.** La (a) controlla la cointegrazione; le altre portano il coefficiente $\beta$ alla scala dell'affermazione, un aumento di ${{e07_07.delta|m}}$ dollari.
>
> **(a)** I p-value ADF, ${{e07_07.p_y|m}}$ e ${{e07_07.p_x|m}}$, sono maggiori di $0{,}05$: non si rifiuta la radice unitaria e le serie vanno trattate come non stazionarie (il mancato rifiuto non la dimostra). Il p-value di Engle-Granger, ${{e07_07.p_eg|m}}$, è minore di $0{,}05$: si rifiuta $H_0$ (assenza di cointegrazione) e il test fornisce evidenza a favore della cointegrazione, cioè i residui $\hat u_t=\text{benz}_t-\hat\alpha-\hat\beta\,\text{petr}_t$ risultano stazionari. Le serie sono cointegrate.
>
> **(b)** $\hat\beta={{e07_07.b|m}}$ è l'effetto marginale di lungo periodo: un dollaro al barile in più si accompagna, nel lungo periodo, a circa ${{e07_07.b|m}}$ centesimi al litro in più. Per l'aumento del testo, $\hat\theta={{e07_07.delta|m}}\times\hat\beta={{e07_07.delta|m}}\times{{e07_07.b|m}}={{e07_07.stima|m}}$ centesimi al litro.
>
> **(c)** e **(d)** $\theta$ ha errore standard ${{e07_07.delta|m}}\times\widehat{\text{se}}$ e l'intervallo è ${{e07_07.delta|m}}\times\bigl({{e07_07.b|m}}\pm1{,}96\times{{e07_07.se|m}}\bigr)=[{{e07_07.ic_lo|m}};\,{{e07_07.ic_hi|m}}]$.
>
> **(e)** L'affermazione $\theta={{e07_07.riv|m}}$ cade nell'intervallo di confidenza al 95\%: al 5\% non si rifiuta $H_0$. È compatibile con i dati, ma il mancato rifiuto non prova che $\theta$ sia proprio ${{e07_07.riv|m}}$. Equivale a $\beta={{e07_07.riv|m}}/{{e07_07.delta|m}}={{e07_07.beta_riv|m}}$, che sta nell'intervallo per $\beta$.

> [!warning] Errore tipico
> Confrontare ${{e07_07.riv|m}}$ con l'intervallo di $\beta$ invece che con quello di $\theta$: l'affermazione riguarda un aumento di ${{e07_07.delta|m}}$ dollari e non di uno, e con $\hat\beta={{e07_07.b|m}}$ il valore ${{e07_07.riv|m}}$ sarebbe lontanissimo dall'intervallo, portando a rifiutare a torto. Un altro errore è costruire l'intervallo con la regressione statica OLS: la sua $t$ non è normale e non si possono usare i valori critici della normale; con il DOLS sì.

> [!success] Risposta
> **(a)** Sì: radice unitaria non rifiutata per le serie ed Engle-Granger che rifiuta l'assenza di cointegrazione, cioè evidenza a favore della cointegrazione. **(b)** $\hat\beta={{e07_07.b|m}}$ è l'effetto marginale di lungo periodo (centesimi al litro per dollaro al barile); per un aumento di ${{e07_07.delta|m}}$ dollari la stima puntuale è di circa ${{e07_07.stima|m}}$ centesimi al litro. **(c)** L'estremo inferiore dell'intervallo al 95\% è ${{e07_07.ic_lo|m}}$. **(d)** L'estremo superiore è ${{e07_07.ic_hi|m}}$. **(e)** Sì: ${{e07_07.riv|m}}$ cade nell'intervallo, quindi al 5\% non si rifiuta $H_0$ e l'affermazione è compatibile con i dati (il mancato rifiuto non prova che $\theta$ sia esattamente ${{e07_07.riv|m}}$).

![Intervallo di confidenza al 95\% per la variazione attesa della benzina dopo un aumento di ${{e07_07.delta|m}}$ dollari del petrolio: contiene l'affermazione di ${{e07_07.riv|m}}$ centesimi.]({{e07_07.fig.intervallo}}){width=85%}

{{testo:e07_08}}

> [!tip] Richiamo
> In presenza di cointegrazione lo stimatore OLS di $\beta$ è superconsistente: converge al valore vero più velocemente di $\sqrt{T}$, il tasso delle regressioni con variabili stazionarie. Raddoppiando $T$ la deviazione standard si riduce di un fattore vicino a $1/2$ nel caso A e di un fattore vicino a $1/\sqrt{2}$ nel caso B. Però la statistica $t$ dell'OLS statica non è normale, e l'intervallo costruito con $\pm1{,}96$ ha copertura inferiore a quella nominale: la $t$ sarebbe normale solo se le innovazioni del trend stocastico di $x$ fossero incorrelate con l'errore della relazione, e nel caso A non lo sono ($u_t=v_t+w_t$). Il DOLS aggiunge alla regressione anticipi e ritardi di $\Delta x$, che assorbono quella correlazione: la sua $t$ torna normale e l'intervallo con $\pm1{,}96$ ritrova la copertura nominale. I coefficienti aggiunti non si leggono: servono solo a questo.

> [!example] Svolgimento
> **Impostazione.** Le prime tre domande leggono la tabella delle deviazioni standard, le altre la tabella delle coperture.
>
> **(a)** Caso A: $\dfrac{ {{e07_08.a200|m}} }{ {{e07_08.a100|m}} }={{e07_08.rapp_a|m}}$, vicino a $1/2$.
>
> **(b)** Caso B: $\dfrac{ {{e07_08.b200|m}} }{ {{e07_08.b100|m}} }={{e07_08.rapp_b|m}}$, vicino a $1/\sqrt{2}$.
>
> **(c)** Il rapporto del caso A, ${{e07_08.rapp_a|m}}$, è minore di quello del caso B, ${{e07_08.rapp_b|m}}$: nel caso A l'errore di stima si riduce più in fretta.
>
> **(d)** $95-{{e07_08.cop_ols|m}}={{e07_08.manca|m}}$ punti percentuali.
>
> **(e)** Lo scarto dal 95\% è ${{e07_08.manca|m}}$ punti, maggiore di ${{e07_08.tolleranza|m}}$: l'intervallo OLS usuale non è affidabile.
>
> **(f)** Il DOLS, con lo stesso errore standard usuale, ha copertura ${{e07_08.cop_dols|m}}\%$, a ${{e07_08.manca_dols|m}}$ punti dal 95\%, molto più vicina del ${{e07_08.cop_ols|m}}\%$ dell'OLS: anticipi e ritardi di $\Delta x$ hanno reso normale la $t$.

> [!warning] Errore tipico
> Concludere dalla superconsistenza che l'inferenza OLS usuale sia affidabile: la superconsistenza riguarda la velocità della stima puntuale, non la distribuzione della statistica $t$, che con l'OLS statica non è normale; con l'OLS non si possono usare i valori critici della normale, con il DOLS sì. Un altro errore è leggere i coefficienti degli anticipi e dei ritardi di $\Delta x$ nel DOLS: non hanno interpretazione economica e servono solo a rendere normale la $t$ di $\beta$.

> [!success] Risposta
> **(a)** Il rapporto nel caso A è ${{e07_08.rapp_a|m}}$. **(b)** Nel caso B è ${{e07_08.rapp_b|m}}$. **(c)** Sì: la stima converge più rapidamente nel caso A, come previsto dalla superconsistenza. **(d)** L'intervallo OLS copre il vero $\beta$ in ${{e07_08.cop_ols|m}}\%$ dei casi, ${{e07_08.manca|m}}$ punti sotto il 95\%. **(e)** No: lo scarto supera la tolleranza. **(f)** Sì: il DOLS copre in ${{e07_08.cop_dols|m}}\%$ dei casi, vicino al 95\%: con anticipi e ritardi di $\Delta x$ la sua $t$ è normale.

![Sinistra: deviazione standard di $\hat\beta$ contro $T$ su scala logaritmica, più ripida per le serie cointegrate (superconsistenza) che per quelle stazionarie (come $1/\sqrt{T}$). Destra: copertura simulata dell'intervallo al 95\% (linea tratteggiata), per l'OLS statica e per il DOLS, entrambi con l'errore standard usuale.]({{e07_08.fig.simulazione}}){width=85%}

{{testo:e07_09}}

> [!tip] Richiamo
> Con serie cointegrate la regressione statica fornisce una stima superconsistente di $\beta$, ma la sua statistica $t$ non è normale: con l'OLS statica non posso utilizzare i valori critici della normale. Per testare $H_0:\beta=\beta_0$ si usa il DOLS, cioè l'OLS statica più anticipi e ritardi di $\Delta x$ (i loro coefficienti non si leggono): la statistica $t=(\hat\beta-\beta_0)/\widehat{\text{se}}$ che il software stampa è approssimativamente normale standard e si confronta con $\pm1{,}96$. È l'unico vantaggio del DOLS sull'OLS. «Un analista sostiene che $\beta=\beta_0$» è una verifica bilaterale con il valore in $H_0$. Si parla di cointegrazione se i p-value ADF delle due serie sono maggiori di $0{,}05$ (radice unitaria non rifiutata) e quello di Engle-Granger è minore di $0{,}05$ (evidenza a favore della stazionarietà di $\hat u_t$).

> [!example] Svolgimento
> **Impostazione.** Si stabilisce la cointegrazione, poi si definisce il sistema di ipotesi e si calcola la stessa statistica con i due errori standard.
>
> **(a)** I p-value ADF, ${{e07_09.p_y|m}}$ e ${{e07_09.p_x|m}}$, sono maggiori di $0{,}05$: non si rifiuta $H_0$ (radice unitaria) e le serie vanno trattate come non stazionarie (il mancato rifiuto non la dimostra). Il p-value di Engle-Granger, ${{e07_09.p_eg|m}}$, è minore di $0{,}05$: si rifiuta $H_0$ (assenza di cointegrazione) e il test fornisce evidenza a favore della cointegrazione, cioè $\hat u_t=\text{mib}_t-\hat\alpha-\hat\beta\,\text{dax}_t$ risulta stazionario. Le serie sono cointegrate.
>
> **(b)** Sistema di ipotesi: $H_0:\beta={{e07_09.b0|m}}$ contro $H_1:\beta\neq{{e07_09.b0|m}}$. Con l'OLS statica $t=(\hat\beta-\beta_0)/\widehat{\text{se}}=({{e07_09.b_ols|m}}-{{e07_09.b0|m}})/{{e07_09.se_ols|m}}={{e07_09.t_ols|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuterebbe $H_0$. Ma con l'OLS statica la $t$ non è normale: non posso utilizzare i valori critici della normale, e il confronto con $1{,}96$ non è valido.
>
> **(c)** Con il DOLS $t=({{e07_09.b_dols|m}}-{{e07_09.b0|m}})/{{e07_09.se_dols|m}}={{e07_09.t_dols|m}}$.
>
> **(d)** La stima appropriata per variabili cointegrate è il DOLS, perché la sua $t$ è normale. Il rapporto $t={{e07_09.t_dols|m}}$ è in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$, l'affermazione è compatibile con i dati, ma il mancato rifiuto non prova che $\beta$ sia esattamente ${{e07_09.b0|m}}$.

> [!warning] Errore tipico
> Usare la tabella della regressione statica, confrontare la sua $t$ con $\pm1{,}96$ e rifiutare $H_0$: con serie cointegrate la $t$ dell'OLS statica non è normale, quindi non posso utilizzare i valori critici della normale. La stima puntuale è praticamente la stessa nelle due tabelle (${{e07_09.b_ols|m}}$ e ${{e07_09.b_dols|m}}$); l'errore standard del DOLS, ${{e07_09.se_dols|m}}$, è circa ${{e07_09.rapporto|m}}$ volte quello dell'OLS, ${{e07_09.se_ols|m}}$, e solo la $t$ del DOLS si confronta con $\pm1{,}96$: cambia la conclusione del test.

> [!success] Risposta
> Le serie sono cointegrate: gli ADF non rifiutano la radice unitaria (p-value ${{e07_09.p_y|m}}$ e ${{e07_09.p_x|m}}$) ed Engle-Granger rifiuta l'assenza di cointegrazione (p-value ${{e07_09.p_eg|m}}$), evidenza a favore della cointegrazione. Sistema di ipotesi: $H_0:\beta={{e07_09.b0|m}}$ contro $H_1:\beta\neq{{e07_09.b0|m}}$. Con l'OLS statica $t=({{e07_09.b_ols|m}}-{{e07_09.b0|m}})/{{e07_09.se_ols|m}}={{e07_09.t_ols|m}}$ porterebbe a rifiutare $H_0$, ma con serie cointegrate la $t$ dell'OLS statica non è normale e non posso utilizzare i valori critici della normale. La stima appropriata è il DOLS, la cui $t$ è normale: $t=({{e07_09.b_dols|m}}-{{e07_09.b0|m}})/{{e07_09.se_dols|m}}={{e07_09.t_dols|m}}$, $|t|<1{,}96$. Al 5\% non si rifiuta $H_0$: l'affermazione è compatibile con i dati, ma il mancato rifiuto non prova che $\beta$ sia esattamente ${{e07_09.b0|m}}$.

![Intervalli di confidenza al 95\% per $\beta$: quello dell'OLS statica, con l'errore usuale, esclude il valore ${{e07_09.b0|m}}$ dell'analista; quello del DOLS lo contiene; solo il secondo è un intervallo valido.]({{e07_09.fig.confronto}}){width=85%}

{{testo:e07_10}}

> [!tip] Richiamo
> Il test di Engle-Granger rifiuta l'assenza di cointegrazione quando i residui $\hat u_t$ di $y$ su $x$ sono stazionari, ma ciò può succedere anche perché $y$ è già stazionaria: la cointegrazione richiede che *tutte* le serie siano non stazionarie ($I(1)$) e che una loro combinazione lineare sia stazionaria. Prima di leggere il test si classificano le serie con Dickey-Fuller (rifiuto di $H_0:\delta=0$ se $t$ è minore del valore critico ${{e07_10.cv|m}}$; il mancato rifiuto non dimostra la radice unitaria). Una regressione statica fra livelli è ben definita se le variabili sono tutte stazionarie, oppure tutte $I(1)$ e cointegrate.

> [!example] Svolgimento
> **Impostazione.** Si classificano le tre serie, poi si abbinano i risultati di Engle-Granger alle due relazioni.
>
> **(a)** Per `margine` $t={{e07_10.t_m|m}}$, minore di ${{e07_10.cv|m}}$: si rifiuta $H_0$, evidenza a favore della stazionarietà. Per `petr` ($t={{e07_10.t_p|m}}$) e `benz` ($t={{e07_10.t_b|m}}$), maggiori di ${{e07_10.cv|m}}$, non si rifiuta $H_0$: sono compatibili con una radice unitaria e vanno trattate come $I(1)$, senza che il mancato rifiuto la dimostri.
>
> **(b)** Il p-value di Engle-Granger per `margine` su `petr`, ${{e07_10.p1|m}}$, è minore di $0{,}05$, ma `margine` è stazionaria: il rifiuto dipende dal fatto che il residuo eredita la stazionarietà di `margine`, non da un trend comune. Non c'è cointegrazione.
>
> **(c)** `benz` e `petr` sono entrambe $I(1)$ e il p-value ${{e07_10.p2|m}}$ è minore di $0{,}05$: si rifiuta l'assenza di cointegrazione ed è evidenza a favore della cointegrazione.
>
> **(d)** `margine` su `petr` lega una serie stazionaria a una $I(1)$: non è bilanciata e non è ben definita. Una regressione fra livelli ha senso solo se le variabili sono entrambe stazionarie, oppure entrambe non stazionarie e cointegrate: qui né l'una né l'altra.
>
> **(e)** `benz` su `petr` lega due serie $I(1)$ cointegrate: è ben definita.

> [!warning] Errore tipico
> Concludere che c'è cointegrazione in entrambi i casi perché i due p-value di Engle-Granger sono minori di $0{,}05$. Il test non verifica che le serie siano $I(1)$: con una serie stazionaria e una $I(1)$ il rifiuto è quasi automatico quando la serie stazionaria è la dipendente, ma una serie stazionaria non può avere un trend stocastico in comune con un'altra.

> [!success] Risposta
> Per `margine` $t={{e07_10.t_m|m}}<{{e07_10.cv|m}}$: si rifiuta $H_0$ (radice unitaria), la serie è stazionaria; per `petr` ($t={{e07_10.t_p|m}}$) e `benz` ($t={{e07_10.t_b|m}}$) $t>{{e07_10.cv|m}}$: non si rifiuta $H_0$, compatibili con una radice unitaria (il mancato rifiuto non la dimostra), si trattano come $I(1)$. `margine` e `petr`: il p-value di Engle-Granger è ${{e07_10.p1|m}}<0{,}05$, ma `margine` è stazionaria e la cointegrazione richiede serie non stazionarie, quindi no; la regressione statica di `margine` su `petr` non è ben definita. `benz` e `petr`: entrambe $I(1)$ e p-value ${{e07_10.p2|m}}<0{,}05$, evidenza a favore della cointegrazione, quindi sì; la regressione statica di `benz` su `petr` è ben definita.

![Sinistra: le statistiche di Dickey-Fuller; solo `margine` cade nella regione di rifiuto. Destra: i due p-value di Engle-Granger sono entrambi sotto $0{,}05$, ma uno solo dei due risultati ha senso.]({{e07_10.fig.test}}){width=85%}

{{testo:e07_11}}

> [!tip] Richiamo
> Nel modello $\Delta y_t=\gamma_0+\gamma_1\Delta x_t+\lambda\,\text{ecm}_{t-1}+\epsilon_t$ la previsione della variazione di $y$ in $t+1$ è il valore atteso condizionale dato il passato, $\gamma_0+\gamma_1\Delta x_{t+1}+\lambda\,\text{ecm}_t$: lo shock ha media nulla, e trattare $\Delta x_{t+1}$ come noto è un'ipotesi aggiuntiva. Con la costante trascurata, la crescita attesa è la somma di una componente di breve periodo, $\gamma_1\Delta x_{t+1}$, e di una di correzione, $\lambda\,\text{ecm}_t$. Con $\lambda<0$ un disequilibrio positivo riduce la crescita attesa rispetto a quella in equilibrio, $\gamma_1\Delta x_{t+1}$, ma la variazione resta positiva se la componente di breve periodo è più grande in valore assoluto. Il modello è bilanciato se le serie sono $I(1)$ e cointegrate ($\Delta y$, $\Delta x$ ed $\text{ecm}_{t-1}$ sono allora $I(0)$); è ben definito se in più $\lambda$ è negativo, maggiore di $-1$ e significativo.

> [!example] Svolgimento
> **Impostazione.** Si controlla la specificazione, poi si calcolano le due componenti della variazione attesa.
>
> **(a)** I p-value ADF, ${{e07_11.p_y|m}}$ e ${{e07_11.p_x|m}}$, sono maggiori di $0{,}05$: non si rifiuta la radice unitaria e le serie vanno trattate come non stazionarie (il mancato rifiuto non la dimostra). Il p-value di Engle-Granger ${{e07_11.p_eg|m}}$ è minore di $0{,}05$: evidenza a favore della cointegrazione, cioè $\hat u_t$ stazionario. Le serie sono $I(1)$ e cointegrate: $\Delta\text{inv}_t$ e $\Delta\text{pil}_t$ sono $I(0)$ e anche $\text{ecm}_{t-1}$ è $I(0)$, il modello è bilanciato. Poi il segno di $\lambda$: $\hat\lambda={{e07_11.lam|m}}$ è negativo e maggiore di $-1$, con $t={{e07_11.t_lam|m}}$, in valore assoluto maggiore di $1{,}96$: c'è il meccanismo di correzione e il modello è ben definito.
>
> **(b)** $\Delta\widehat{\text{inv}}_{t+1}=\hat\gamma_1\,\Delta\text{pil}_{t+1}+\hat\lambda\,\text{ecm}_t={{e07_11.gam|m}}\times{{e07_11.g|m}}+({{e07_11.lam|m}})\times{{e07_11.d|m}}={{e07_11.crescita|m}}$ punti.
>
> **(c)** La differenza rispetto a $\text{ecm}_t=0$, dove la variazione attesa sarebbe $\hat\gamma_1\,\Delta\text{pil}_{t+1}={{e07_11.equilibrio|m}}$, è $\hat\lambda\,\text{ecm}_t=({{e07_11.lam|m}})\times{{e07_11.d|m}}={{e07_11.effetto|m}}$ punti.
>
> **(d)** Siccome $\hat\lambda\,\text{ecm}_t={{e07_11.effetto|m}}<0$, la variazione attesa è inferiore a quella in equilibrio.
>
> **(e)** ${{e07_11.crescita|m}}>0$: gli investimenti crescono ancora.

> [!warning] Errore tipico
> Dedurre dal fatto che il disequilibrio è positivo e $\hat\lambda<0$ che gli investimenti diminuiranno. La correzione riduce la crescita ma non la rende negativa, perché la componente di breve periodo $\hat\gamma_1\,\Delta\text{pil}_{t+1}={{e07_11.equilibrio|m}}$ è maggiore in valore assoluto di quella di correzione.

> [!success] Risposta
> Le serie sono $I(1)$ (ADF non rifiutano, p-value ${{e07_11.p_y|m}}$ e ${{e07_11.p_x|m}}$) e cointegrate (Engle-Granger rifiuta, p-value ${{e07_11.p_eg|m}}$, evidenza a favore della cointegrazione): $\Delta$ ed $\text{ecm}_{t-1}$ sono $I(0)$, il modello è bilanciato; $\hat\lambda={{e07_11.lam|m}}<0$ con $|t|>1{,}96$: il modello è ben definito. Nello scenario $\Delta\widehat{\text{inv}}_{t+1}={{e07_11.gam|m}}\times{{e07_11.g|m}}+({{e07_11.lam|m}})\times{{e07_11.d|m}}={{e07_11.crescita|m}}$ punti. Con $\text{ecm}_t=0$ sarebbe ${{e07_11.equilibrio|m}}$: la correzione contribuisce per ${{e07_11.effetto|m}}$ punti, quindi la crescita è inferiore a quella in equilibrio ma resta positiva. Non possiamo affermare che gli investimenti diminuiranno: la spinta del PIL prevale sulla correzione.

![Variazione attesa degli investimenti in $t+1$ in funzione del disequilibrio: in $\text{ecm}_t={{e07_11.d|m}}$ vale ${{e07_11.crescita|m}}$, sotto la crescita in equilibrio (linea tratteggiata, ${{e07_11.equilibrio|m}}$) ma ancora sopra lo zero.]({{e07_11.fig.scenario}}){width=85%}

{{testo:e07_12}}

> [!tip] Richiamo
> Per parlare di cointegrazione servono due ingredienti: serie non stazionarie (test ADF che non rifiuta $H_0:\delta=0$ se $t$ è maggiore del valore critico, qui ${{e07_12.cv|m}}$ con costante e trend; il mancato rifiuto non dimostra la radice unitaria) e residui di lungo periodo stazionari (Engle-Granger rifiuta se il p-value è minore di $0{,}05$: evidenza a favore della cointegrazione). L'ECM è bilanciato se le serie sono $I(1)$ e cointegrate ed è ben definito se in più $\hat\lambda$ è negativo, maggiore di $-1$ e significativo. I residui dell'ECM devono essere incorrelati: se ACF e PACF restano nelle bande $\pm1{,}96/\sqrt{n}$ non serve ri-specificare. Con $\Delta x=0$, shock e costante nulli, $z_t=(1+\lambda)\,z_{t-1}$: a ogni periodo si assorbe la quota $|\lambda|$ del disequilibrio rimasto, e il numero di periodi si trova con la tabella dei passi, sommando le quote assorbite finché il totale raggiunge la soglia $q$ (la formula $k=\left\lceil \ln(1-q)/\ln(1+\lambda)\right\rceil$ dà lo stesso risultato, ma non serve ricordarla).

> [!example] Svolgimento
> **Impostazione.** Si decide la cointegrazione, poi la specificazione, i residui e infine la velocità.
>
> **(a)** Le statistiche ADF con trend, ${{e07_12.t_y|m}}$ per `vend` e ${{e07_12.t_x|m}}$ per `red`, sono maggiori di ${{e07_12.cv|m}}$: non si rifiuta la radice unitaria e le serie vanno trattate come non stazionarie (il mancato rifiuto non la dimostra). Il p-value di Engle-Granger ${{e07_12.p_eg|m}}$ è minore di $0{,}05$: si rifiuta l'assenza di cointegrazione, evidenza a favore della cointegrazione, cioè $\hat u_t=\text{vend}_t-\hat\alpha-\hat\beta\,\text{red}_t$ risulta stazionario. Le serie sono cointegrate.
>
> **(b)** Le serie sono $I(1)$ e cointegrate: $\Delta\text{vend}_t$ e $\Delta\text{red}_t$ sono $I(0)$ e anche $\text{ecm}_{t-1}$ è $I(0)$, il modello è bilanciato. Poi il segno di $\lambda$: $\hat\lambda={{e07_12.lam|m}}$ è negativo e maggiore di $-1$, e $t={{e07_12.t_lam|m}}$, in valore assoluto maggiore di $1{,}96$: c'è il meccanismo di correzione e il modello è ben definito.
>
> **(c)** Nella figura nessun ritardo dell'ACF né della PACF esce dalle bande: non c'è evidenza di autocorrelazione dei residui e non serve ri-specificare la dinamica di breve periodo.
>
> **(d)** Tabella dei passi: a ogni periodo si assorbe il ${{e07_12.primo|m}}\%$ del disequilibrio rimasto ($1+\hat\lambda={{e07_12.phi|m}}$). Valori in percentuale del disequilibrio iniziale:
>
> {{e07_12.passi}}
>
> La quota assorbita raggiunge il ${{e07_12.q|m}}\%$ per la prima volta al passo $k={{e07_12.k|m}}$ (${{e07_12.assorbito|m}}\%$; al passo ${{e07_12.km|m}}$ era ${{e07_12.assorbito_prima|m}}\%$). *Precisazione:* con la formula, $\ln({{e07_12.obiettivo|m}})/\ln({{e07_12.phi|m}})={{e07_12.log|m}}$, arrotondato per eccesso a ${{e07_12.k|m}}$.

> [!warning] Errore tipico
> Confrontare le statistiche ADF con $\pm1{,}96$, oppure con il valore critico senza trend, quando il test include costante e trend: la regione di rifiuto è la coda sinistra oltre ${{e07_12.cv|m}}$. Un altro errore è contare ogni periodo come una quota $|\hat\lambda|$ del disequilibrio *iniziale*, cioè rispondere $k=\lceil q/|\hat\lambda|\rceil$: ogni periodo assorbe $|\hat\lambda|$ di quello *rimasto*, e la tabella dei passi lo mostra. Con la formula, l'errore è arrotondare $\ln(1-q)/\ln(1+\hat\lambda)$ per difetto: la soglia si raggiunge solo al primo intero che la supera.

> [!success] Risposta
> Le statistiche ADF con trend, ${{e07_12.t_y|m}}$ e ${{e07_12.t_x|m}}$, superano ${{e07_12.cv|m}}$: non si rifiuta la radice unitaria (serie non stazionarie, ma il mancato rifiuto non la dimostra); Engle-Granger rifiuta l'assenza di cointegrazione (p-value ${{e07_12.p_eg|m}}$), evidenza a favore della cointegrazione. Le serie sono $I(1)$ e cointegrate, quindi $\Delta$ ed $\text{ecm}_{t-1}$ sono $I(0)$ e il modello è bilanciato; $\hat\lambda={{e07_12.lam|m}}<0$ con $|t|={{e07_12.t_lam|m}}>1{,}96$: il modello è ben definito. ACF e PACF dei residui restano dentro le bande: non serve ri-specificare la dinamica di breve periodo. Con la tabella dei passi ($t$ è il primo periodo di aggiustamento; a ogni periodo si assorbe il ${{e07_12.primo|m}}\%$ del disequilibrio rimasto) la quota assorbita raggiunge il ${{e07_12.q|m}}\%$ al passo $k={{e07_12.k|m}}$: ${{e07_12.assorbito|m}}\%$, contro ${{e07_12.assorbito_prima|m}}\%$ al passo ${{e07_12.km|m}}$.

![Quota di disequilibrio ancora presente dopo $k$ periodi, $(1+\hat\lambda)^k$: scende sotto ${{e07_12.obiettivo|m}}$ per $k={{e07_12.k|m}}$.]({{e07_12.fig.assorbimento}}){width=85%}

{{testo:e07_13}}

> [!tip] Richiamo
> Un modello a correzione dell'errore è bilanciato solo se $\text{ecm}_{t-1}=y_{t-1}-\hat\alpha-\hat\beta x_{t-1}$ è stazionario, cioè se $y$ e $x$ sono $I(1)$ e cointegrate: allora tutti i termini sono $I(0)$. È ben definito se in più $\lambda$ è negativo e significativo. Senza cointegrazione $\text{ecm}_{t-1}$ ha una radice unitaria, il modello non è bilanciato e il rapporto $t$ di $\lambda$ non ha la distribuzione usuale: la sua significatività non è evidenza di correzione dell'errore. La cointegrazione si decide con le serie non stazionarie (ADF) e il test di Engle-Granger sui residui $\hat u_t$.

> [!example] Svolgimento
> **Impostazione.** Prima si controlla la cointegrazione, poi si legge $\hat\lambda$ alla luce di quel risultato.
>
> **(a)** Le statistiche ADF, ${{e07_13.t_y|m}}$ per `fatt` e ${{e07_13.t_x|m}}$ per `pub`, sono maggiori di ${{e07_13.cv|m}}$: non si rifiuta la radice unitaria e le serie vanno trattate come non stazionarie (il mancato rifiuto non la dimostra). Il p-value di Engle-Granger ${{e07_13.p_eg|m}}$ è maggiore di $0{,}05$: non si rifiuta $H_0$ (assenza di cointegrazione), quindi non abbiamo evidenza di cointegrazione; il mancato rifiuto non prova però che la cointegrazione manchi.
>
> **(b)** $\hat\lambda={{e07_13.lam|m}}$ e $t={{e07_13.t_lam|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0:\lambda=0$.
>
> **(c)** Senza evidenza di cointegrazione non si può assumere che $\text{ecm}_{t-1}$ sia stazionario e il modello non risulta bilanciato: non è ben definito, benché $\hat\lambda$ sia negativo e significativo.

> [!warning] Errore tipico
> Concludere che il modello sia valido perché $\hat\lambda$ è negativo e significativo ($t={{e07_13.t_lam|m}}$). Il segno e la significatività di $\hat\lambda$ hanno senso solo se $\text{ecm}_{t-1}$ è stazionario; qui il test di Engle-Granger non rifiuta l'assenza di cointegrazione, quindi non c'è evidenza che lo sia. Per questo non ha senso nemmeno calcolare in quanti periodi si riassorbe un disequilibrio.

> [!success] Risposta
> Gli ADF non rifiutano la radice unitaria (${{e07_13.t_y|m}}$ e ${{e07_13.t_x|m}}$ sopra ${{e07_13.cv|m}}$), per cui le serie vanno trattate come non stazionarie. Engle-Granger: $H_0$ è l'assenza di cointegrazione e il p-value ${{e07_13.p_eg|m}}$ supera $0{,}05$, quindi al 5\% non si rifiuta $H_0$ e non abbiamo evidenza di cointegrazione (il mancato rifiuto non prova che manchi). Il coefficiente di $\text{ecm}_{t-1}$ è $\hat\lambda={{e07_13.lam|m}}$ con $t={{e07_13.t_lam|m}}$, $|t|>1{,}96$: significativo. Ma senza cointegrazione $\text{ecm}_{t-1}$ non si può assumere stazionario, il modello non risulta bilanciato e il $t$ di $\hat\lambda$ non ha la distribuzione usuale: il modello non è ben definito e $\hat\lambda$ non misura una velocità di aggiustamento.

![Sinistra: il rapporto $t$ di $\hat\lambda$ cade oltre $-1{,}96$. Destra: il p-value di Engle-Granger, ${{e07_13.p_eg|m}}$, resta a destra di $0{,}05$. Il primo segnale non basta senza il secondo.]({{e07_13.fig.contrasto}}){width=85%}

{{testo:e07_14}}

> [!tip] Richiamo
> Il modello $\Delta c_t=a+b\,\Delta y_t+\lambda\,e_{t-1}+v_t$ è bilanciato se $c$ e $y$ sono $I(1)$ e cointegrate: $\Delta c_t$ e $\Delta y_t$ sono allora $I(0)$ e anche $e_{t-1}=c_{t-1}-\hat\alpha-\hat\beta\,y_{t-1}$ è $I(0)$. La previsione di $c_t$ è il valore atteso condizionale dato il passato, $\hat c_t=c_{t-1}+\Delta\hat c_t$: il livello, non la sola differenza; trattare $\Delta y_t$ come noto è un'ipotesi aggiuntiva. Il coefficiente di aggiustamento deve essere negativo e maggiore di $-1$: con $\Delta y=0$, costante e shock nulli, $z_t=(1+\lambda)\,z_{t-1}$ e il disequilibrio dopo $k$ periodi è $(1+\lambda)^k z_{t-1}$, che si riduce solo se $-1<\lambda<0$. Con $\lambda>0$ il fattore $1+\lambda$ supera $1$ e il disequilibrio esplode: il termine non riporta più verso la relazione di lungo periodo e il modello non ha senso dal punto di vista economico, anche se resta bilanciato. A «in quanti periodi si assorbe?» si risponde che non si può: il tempo sarebbe infinito. I segni vanno sempre controllati: un testo può dare apposta un $\lambda$ positivo.

> [!example] Svolgimento
> **Impostazione.** Si controlla il bilanciamento, si calcolano il disequilibrio e la previsione dai livelli, si confrontano le due componenti della previsione, poi si guarda il segno di $\lambda$ per decidere se l'assorbimento ha senso.
>
> **(a)** Le serie sono $I(1)$ e cointegrate, come dice il testo: $\Delta c_t$ e $\Delta y_t$ sono $I(0)$ e anche $e_{t-1}$ è $I(0)$, quindi il modello è bilanciato.
>
> **(b)** $e_{t-1}=c_{t-1}-\hat\alpha-\hat\beta\,y_{t-1}={{e07_14.c1|m}}-{{e07_14.alfa|m}}-{{e07_14.beta|m}}\times{{e07_14.y1|m}}={{e07_14.diseq|m}}$: in $t-1$ i consumi sono sopra la relazione di lungo periodo.
>
> **(c)** La previsione è il valore atteso condizionale di $\Delta c_t$ dato il passato, con $E[v_t]=0$; trattare $\Delta y_t$ come noto è un'ipotesi aggiuntiva. $\Delta\hat c_t=a+b\,\Delta y_t+\lambda\,e_{t-1}={{e07_14.a|m}}+{{e07_14.b|m}}\times({{e07_14.dy|m}})+{{e07_14.lam|m}}\times{{e07_14.diseq|m}}={{e07_14.previsione|m}}$: la componente di breve periodo vale ${{e07_14.breve|m}}$ e quella di correzione ${{e07_14.correzione|m}}$.
>
> **(d)** Il testo chiede il livello: $\hat c_t=c_{t-1}+\Delta\hat c_t={{e07_14.c1|m}}+{{e07_14.previsione|m}}={{e07_14.livello|m}}$. In esame basta anche l'espressione con i numeri sostituiti.
>
> **(e)** Sì: $\Delta\hat c_t={{e07_14.previsione|m}}>0$ nonostante $\Delta y_t={{e07_14.dy|m}}<0$, perché la componente di correzione (${{e07_14.correzione|m}}$) domina quella di breve periodo (${{e07_14.breve|m}}$). Non contraddice il legame positivo fra consumi e reddito ($b$ e $\hat\beta$ restano positivi): nell'ECM conta anche il disequilibrio passato. Qui però la spinta viene da un $\hat\lambda$ positivo, cioè dal segno sbagliato (punto seguente).
>
> **(f)** $\hat\lambda={{e07_14.lam|m}}$ è positivo: un disequilibrio positivo ($e_{t-1}={{e07_14.diseq|m}}$) spinge la crescita di $c$ verso l'alto, cioè lontano dalla relazione di lungo periodo. Il coefficiente di aggiustamento deve essere negativo e maggiore di $-1$: questo non è il segno di un meccanismo di correzione.
>
> **(g)** Con $1+\hat\lambda={{e07_14.fattore|m}}$, dopo un periodo il disequilibrio è ${{e07_14.fattore|m}}\,z_{t-1}$, dopo due ${{e07_14.fattore2|m}}\,z_{t-1}$, dopo tre ${{e07_14.fattore3|m}}\,z_{t-1}$: cresce del ${{e07_14.aumento|m}}\%$ per periodo e non se ne assorbe nessuna quota (al primo passo la quota «assorbita» è ${{e07_14.quota1|m}}$). Alla domanda non si può rispondere: il tempo sarebbe infinito.

> [!warning] Errore tipico
> Applicare $k=\lceil\ln(1-q)/\ln(1+\lambda)\rceil$ senza guardare il segno di $\lambda$: con $1+\hat\lambda={{e07_14.fattore|m}}$ il logaritmo al denominatore è positivo e si ottiene $k={{e07_14.log_assurdo|m}}$, un numero di periodi negativo e privo di senso. Un altro errore è dichiarare il modello «ben definito» perché le serie sono cointegrate: il modello è bilanciato, ma il segno positivo di $\hat\lambda$ nega il meccanismo di correzione.

> [!success] Risposta
> Le serie sono $I(1)$ e cointegrate: $\Delta c_t$, $\Delta y_t$ ed $e_{t-1}$ sono $I(0)$ e il modello è bilanciato. Il disequilibrio è $e_{t-1}={{e07_14.c1|m}}-{{e07_14.alfa|m}}-{{e07_14.beta|m}}\times{{e07_14.y1|m}}={{e07_14.diseq|m}}$ (consumi sopra la relazione di lungo periodo). La previsione, valore atteso condizionale con $\Delta y_t$ noto, è $\Delta\hat c_t={{e07_14.a|m}}+{{e07_14.b|m}}\times({{e07_14.dy|m}})+{{e07_14.lam|m}}\times{{e07_14.diseq|m}}={{e07_14.previsione|m}}$, quindi $\hat c_t=c_{t-1}+\Delta\hat c_t={{e07_14.c1|m}}+{{e07_14.previsione|m}}={{e07_14.livello|m}}$. Sì, i consumi possono aumentare nonostante il calo del reddito: la componente di correzione (${{e07_14.correzione|m}}$) supera quella di breve periodo (${{e07_14.breve|m}}$), senza contraddire il legame positivo fra consumi e reddito. Però $\hat\lambda={{e07_14.lam|m}}$ è positivo, mentre deve essere negativo e maggiore di $-1$: con $\Delta y=0$, costante e shock nulli $z_t=(1+\hat\lambda)\,z_{t-1}={{e07_14.fattore|m}}\,z_{t-1}$, il disequilibrio cresce del ${{e07_14.aumento|m}}\%$ per periodo e nessuna quota viene assorbita. Non si può rispondere: il tempo per riassorbirne il ${{e07_14.q|m}}\%$ sarebbe infinito. Il modello resta bilanciato, il problema è economico: con $\lambda>0$ il termine non riporta verso la relazione di lungo periodo e il modello non ha senso dal punto di vista logico.

![Quota del disequilibrio iniziale ancora presente dopo $k$ periodi, $(1+\hat\lambda)^k$: sale sopra $1$ invece di scendere verso la linea del ${{e07_14.q|m}}\%$, che non viene mai raggiunta.]({{e07_14.fig.assorbimento}}){width=85%}
