{{testo:e02_01}}

> [!tip] Richiamo
> Nel modello $E[Y|X]=\alpha+\beta X$ lo stimatore OLS della pendenza è $\hat\beta=\widehat{\text{Cov}}(X,Y)\big/\widehat{\text{Var}}(X)$ e quello dell'intercetta è $\hat\alpha=\bar y-\hat\beta\,\bar x$: la retta passa per il punto delle medie $(\bar x,\bar y)$. Da $\Delta Y=\beta\,\Delta X$ la variazione attesa di $Y$ per $\Delta X$ unità in più di $X$ è $\hat\beta\,\Delta X$, e il valore atteso in $x_0$ è $\hat\alpha+\hat\beta\,x_0$. Il divisore ($n$ oppure $n-1$) è lo stesso in covarianza e varianza e si semplifica nel rapporto.

> [!example] Svolgimento
> **Impostazione.** Le statistiche campionarie bastano per le due stime; la (c) e la (d) usano la retta stimata.
>
> **(a)** $\hat\beta=\dfrac{\widehat{\text{Cov}}(X,Y)}{\widehat{\text{Var}}(X)}=\dfrac{ {{e02_01.cov|m}} }{ {{e02_01.vx|m}} }={{e02_01.b_esteso|m}}\approx{{e02_01.b|m}}$.
>
> **(b)** $\hat\alpha=\bar y-\hat\beta\,\bar x={{e02_01.my|m}}-{{e02_01.b_esteso|m}}\times{{e02_01.mx|m}}={{e02_01.a|m}}$.
>
> **(c)** $\Delta Y=\hat\beta\,\Delta X={{e02_01.b_esteso|m}}\times{{e02_01.dx|m}}={{e02_01.dy|m}}$ punti.
>
> **(d)** $\hat\alpha+\hat\beta\,x_0={{e02_01.a|m}}+{{e02_01.b_esteso|m}}\times{{e02_01.x0|m}}={{e02_01.yhat|m}}$.

> [!warning] Errore tipico
> Dividere la covarianza per la varianza di `punteggio` (${{e02_01.vy|m}}$) invece che per quella di `ore`: nella pendenza di $Y$ su $X$ il denominatore è la varianza del regressore. Un altro errore è dimenticare l'intercetta nella previsione di (d): $\hat\beta\,x_0$ da solo non è il punteggio atteso.

> [!success] Risposta
> **(a)** $\hat\beta={{e02_01.b|m}}$: un'ora di studio in più si associa in media a circa ${{e02_01.b|m}}$ punti in più. **(b)** $\hat\alpha={{e02_01.a|m}}$, il punteggio atteso con zero ore di studio: zero ore è probabilmente fuori dall'intervallo dei dati (estrapolazione), quindi l'intercetta va letta con cautela. **(c)** Per ${{e02_01.dx|m}}$ ore in più il punteggio atteso cresce di circa ${{e02_01.dy|m}}$ punti. **(d)** Con ${{e02_01.x0|m}}$ ore a settimana il punteggio atteso è circa ${{e02_01.yhat|m}}$.

![Nuvola dei dati e retta OLS, che passa per il punto delle medie $(\bar x,\bar y)$: ${{e02_01.dx|m}}$ ore in più spostano la retta di ${{e02_01.dy|m}}$ punti.]({{e02_01.fig.retta}}){width=85%}

{{testo:e02_02}}

> [!tip] Richiamo
> Con errori omoschedastici $\hat\sigma^2=\dfrac{1}{n-2}\sum_i\hat\epsilon_i^2=\dfrac{\text{SSR}}{n-2}$ è uno stimatore non distorto di $\sigma^2$: si dividono i residui per $n-2$, e non per $n$, perché due gradi di libertà sono spesi per stimare $\alpha$ e $\beta$. L'errore standard della pendenza è $\widehat{\text{se}}(\hat\beta)=\sqrt{\hat\sigma^2\big/\sum_i(x_i-\bar x)^2}$: cresce con la dispersione dell'errore e diminuisce con la variabilità del regressore, che aumenta con la numerosità.

> [!example] Svolgimento
> **Impostazione.** Si passa da SSR a $\hat\sigma^2$, poi a $\hat\sigma$ e all'errore standard di $\hat\beta$; la (d) scala la formula.
>
> **(a)** I gradi di libertà sono $n-2={{e02_02.gdl|m}}$ e $\hat\sigma^2=\text{SSR}/(n-2)={{e02_02.ssr|m}}/{{e02_02.gdl|m}}={{e02_02.s2|m}}$.
>
> **(b)** $\hat\sigma=\sqrt{\hat\sigma^2}=\sqrt{ {{e02_02.s2_esteso|m}} }={{e02_02.s|m}}$.
>
> **(c)** $\widehat{\text{se}}(\hat\beta)=\sqrt{\hat\sigma^2\big/\sum_i(x_i-\bar x)^2}=\sqrt{ {{e02_02.s2_esteso|m}}/{{e02_02.ssx|m}} }={{e02_02.se|m}}$.
>
> **(d)** Con numerosità ${{e02_02.m|m}}$ volte più grande, a parità di $\hat\sigma$ e di varianza di `sup`, $\sum_i(x_i-\bar x)^2$ diventa ${{e02_02.m|m}}$ volte più grande, quindi $\widehat{\text{se}}(\hat\beta)$ si moltiplica per $1\big/\sqrt{ {{e02_02.m|m}} }={{e02_02.fattore|m}}$.

> [!warning] Errore tipico
> Dividere SSR per $n$ invece che per $n-2$: si otterrebbe ${{e02_02.s2_n|m}}$ invece di ${{e02_02.s2|m}}$, una stima sistematicamente troppo bassa di $\sigma^2$ (in una simulazione SSR$/n$ resta in media sotto $\sigma^2$, SSR$/(n-2)$ no). Un altro errore è rispondere in (d) che l'errore standard si divide per ${{e02_02.m|m}}$ (cioè diventa $1/{{e02_02.m|m}}$ del valore) perché $n$ è moltiplicato per ${{e02_02.m|m}}$: è la radice di $n$ che entra, non $n$.

> [!success] Risposta
> **(a)** $\hat\sigma^2={{e02_02.s2|m}}$. **(b)** $\hat\sigma={{e02_02.s|m}}$. **(c)** $\widehat{\text{se}}(\hat\beta)={{e02_02.se|m}}$. **(d)** L'errore standard si moltiplica per ${{e02_02.fattore|m}}$, cioè si dimezza quando i dati diventano ${{e02_02.m|m}}$ volte tanti.

![Errore standard della pendenza al variare della numerosità, a parità di $\hat\sigma$ e di varianza di `sup`: con ${{e02_02.m|m}}$ volte i dati scende alla metà.]({{e02_02.fig.curva}}){width=85%}

{{testo:e02_03}}

> [!tip] Richiamo
> La devianza totale si scompone in spiegata e residua: $\text{SST}=\text{SSE}+\text{SSR}$, con $\text{SST}=\sum_i(y_i-\bar y)^2$, $\text{SSE}=\sum_i(\hat y_i-\bar y)^2$ e $\text{SSR}=\sum_i(y_i-\hat y_i)^2$. L'indice di adattamento è $R^2=\text{SSE}/\text{SST}=1-\text{SSR}/\text{SST}$, la quota della variabilità di $y$ spiegata da $x$. La varianza dell'errore si stima con $\hat\sigma^2=\text{SSR}/(n-2)$. Nella regressione semplice $R^2=\text{Corr}(x,y)^2$ e il coefficiente di correlazione ha il segno di $\hat\beta$.

> [!example] Svolgimento
> **Impostazione.** La tavola dà SST e SSR: da qui si ricava SSE, poi $R^2$; $\hat\sigma$ viene da SSR e la correlazione da $R^2$ e dal segno di $\hat\beta$.
>
> **(a)** $\text{SSE}=\text{SST}-\text{SSR}={{e02_03.sst|m}}-{{e02_03.ssr|m}}={{e02_03.sse|m}}$.
>
> **(b)** $R^2=\text{SSE}/\text{SST}={{e02_03.sse|m}}/{{e02_03.sst|m}}={{e02_03.r2|m}}$: `dist` spiega il ${{e02_03.spiegata|m}}\%$ della devianza di `affitto`.
>
> **(c)** $\hat\sigma=\sqrt{\text{SSR}/(n-2)}=\sqrt{ {{e02_03.ssr|m}}/{{e02_03.gdl|m}} }={{e02_03.s|m}}$, la radice della media delle devianze dei residui in tabella.
>
> **(d)** $\hat\beta={{e02_03.b|m}}$ è negativo, quindi $r=-\sqrt{R^2}=-\sqrt{ {{e02_03.r2_esteso|m}} }={{e02_03.corr|m}}$.

> [!warning] Errore tipico
> Rispondere ${{e02_03.radice|m}}$ in (d): la radice di $R^2$ è sempre positiva e dà solo il valore assoluto della correlazione. Il segno è quello di $\hat\beta$, e qui più distanza dal centro significa affitto più basso. Un altro errore è calcolare $R^2=\text{SSR}/\text{SST}$, che è la quota di variabilità **non** spiegata.

> [!success] Risposta
> **(a)** $\text{SSE}={{e02_03.sse|m}}$. **(b)** $R^2={{e02_03.r2|m}}$: la distanza spiega il ${{e02_03.spiegata|m}}\%$ della variabilità dell'affitto; il resto, ${{e02_03.inspiegata|m}}\%$, è lasciato ai residui. **(c)** $\hat\sigma={{e02_03.s|m}}$. **(d)** La correlazione fra distanza e affitto è ${{e02_03.corr|m}}$, negativa come $\hat\beta$.

![A sinistra la scomposizione di uno scarto, $y-\bar y=(\hat y-\bar y)+(y-\hat y)$; a destra SST ripartita fra SSE e SSR, con $R^2={{e02_03.r2|m}}$.]({{e02_03.fig.scomposizione}}){width=85%}

{{testo:e02_04}}

> [!tip] Richiamo
> La pendenza si scrive $\hat\beta=\beta+\sum_i\omega_i\epsilon_i$, con $\omega_i=(x_i-\bar x)\big/\sum_j(x_j-\bar x)^2$. Se $E[\epsilon|X]=0$ (esogeneità) allora $E[\hat\beta]=\beta$ e OLS è non distorto. Se $\text{Cov}(X,\epsilon)\neq 0$ la media di $\hat\beta$ non è $\beta$ e lo stimatore non è consistente: converge a $\beta+\text{Cov}(X,\epsilon)/\text{Var}(X)$, quindi aumentare $n$ restringe la distribuzione attorno al valore sbagliato. Il teorema di Gauss-Markov dà OLS come miglior stimatore lineare non distorto (BLUE) solo se valgono linearità, campione i.i.d., esogeneità e omoschedasticità.

> [!example] Svolgimento
> **Impostazione.** Si confronta la media delle stime con il vero $\beta$ in unità di errore standard della media, $\text{dev. std.}/\sqrt{R}$ con $\sqrt{R}={{e02_04.rad_r|m}}$.
>
> **(a)** Con $n={{e02_04.n1|m}}$: $\dfrac{|{{e02_04.m1|m}}-{{e02_04.beta|m}}|}{ {{e02_04.d1|m}}/{{e02_04.rad_r|m}} }={{e02_04.z_piccolo|m}}$, ben oltre 3: la media delle stime è lontana da $\beta$ e lo stimatore è distorto.
>
> **(b)** $\beta+\text{Cov}(X,\epsilon)/\text{Var}(X)={{e02_04.beta|m}}+{{e02_04.cov|m}}/{{e02_04.sx2|m}}={{e02_04.limite|m}}$: è il valore attorno a cui si concentrano le stime (la media a $n={{e02_04.n2|m}}$ è ${{e02_04.m2|m}}$).
>
> **(c)** Con $n={{e02_04.n2|m}}$: $\dfrac{|{{e02_04.m2|m}}-{{e02_04.beta|m}}|}{ {{e02_04.d2|m}}/{{e02_04.rad_r|m}} }={{e02_04.z_grande|m}}$, ancora oltre 3: la distorsione non è scomparsa, la dispersione è solo diminuita.
>
> **(d)** No: serve l'esogeneità, che qui non vale.
>
> **(e)** È violata l'esogeneità: $\text{Cov}(X,\epsilon)={{e02_04.cov|m}}\neq 0$, perché la motivazione non osservata sta in $\epsilon$ e muove anche $X$. Di conseguenza $E[\epsilon|X]\neq 0$.

> [!warning] Errore tipico
> Pensare che un campione più grande risolva il problema: con $\text{Cov}(X,\epsilon)\neq 0$ la numerosità riduce la varianza di $\hat\beta$ ma non la distorsione, quindi lo stimatore non è consistente. Un altro errore è leggere la piccola deviazione standard a $n={{e02_04.n2|m}}$ (${{e02_04.d2|m}}$) come prova di affidabilità: stima con precisione il valore sbagliato.

> [!success] Risposta
> **(a)** No: con $n={{e02_04.n1|m}}$ la media delle stime dista circa ${{e02_04.z_piccolo|m}}$ errori standard della media da $\beta$. **(b)** $\hat\beta$ converge a ${{e02_04.limite|m}}$, non al vero valore ${{e02_04.beta|m}}$. **(c)** No: anche con $n={{e02_04.n2|m}}$ la media dista circa ${{e02_04.z_grande|m}}$ errori standard della media da $\beta$. **(d)** No: Gauss-Markov richiede l'esogeneità. **(e)** L'ipotesi violata è l'esogeneità, $\text{Cov}(X,\epsilon)\neq 0$: la motivazione non osservata è nell'errore e correlata con la formazione.

![Distribuzione simulata delle stime OLS per le due numerosità: con $n$ grande si stringe, ma attorno a ${{e02_04.limite|m}}$ e non attorno al vero $\beta={{e02_04.beta|m}}$.]({{e02_04.fig.distribuzioni}}){width=85%}

{{testo:e02_05}}

> [!tip] Richiamo
> Da $\Delta Y=\beta\,\Delta X$, $\Delta X$ anni in più valgono $\beta\,\Delta X$: l'affermazione «$\Delta X$ anni valgono $c$ euro» equivale a $\beta=c/\Delta X$. Per un valore puntuale non nullo, $H_0:\beta=k$ contro $H_1:\beta\neq k$, la statistica è $t=(\hat\beta-k)/\widehat{\text{se}}(\hat\beta)$ e al 5\% si rifiuta se $|t|>1{,}96$. Equivalentemente si rifiuta se $k$ cade fuori dall'intervallo di confidenza $\hat\beta\pm 1{,}96\,\widehat{\text{se}}(\hat\beta)$; l'intervallo dell'effetto di $\Delta X$ anni è $\Delta X$ volte quello di $\beta$. Al posto di $1{,}96$ il docente usa spesso $2$, che semplifica i conti («basta che me lo scrivete»): si dichiara quale dei due si usa; qui la decisione non cambia.

> [!example] Svolgimento
> **Impostazione.** L'affermazione riguarda ${{e02_05.dx|m}}\beta$: la si riporta su $\beta$, poi si testa un valore diverso da zero.
>
> **(a)** ${{e02_05.dx|m}}\beta={{e02_05.claim|m}}$ equivale a $\beta=k={{e02_05.claim|m}}/{{e02_05.dx|m}}={{e02_05.k|m}}$.
>
> **(b)** $t=\dfrac{\hat\beta-k}{\widehat{\text{se}}(\hat\beta)}=\dfrac{ {{e02_05.b|m}}-{{e02_05.k|m}} }{ {{e02_05.se|m}} }={{e02_05.t|m}}$.
>
> **(c)** Il rapporto $t={{e02_05.t|m}}$ supera $1{,}96$ in valore assoluto: si rifiuta $H_0$.
>
> **(d)** L'intervallo per l'effetto di ${{e02_05.dx|m}}$ anni è ${{e02_05.dx|m}}\times\bigl({{e02_05.b|m}}\pm 1{,}96\times{{e02_05.se|m}}\bigr)=[{{e02_05.ic_lo|m}};\,{{e02_05.ic_hi|m}}]$ e ${{e02_05.claim|m}}$ ne è fuori. È la stessa conclusione del test.

> [!warning] Errore tipico
> Usare il rapporto $t$ della tabella (${{e02_05.t0|m}}$), che verifica $H_0:\beta=0$, e non quello con $k$ al numeratore: porterebbe a rifiutare per il motivo sbagliato. Un altro errore è confrontare ${{e02_05.claim|m}}$ euro con $\hat\beta$, che è l'effetto di un solo anno, senza dividere per ${{e02_05.dx|m}}$ (o, all'inverso, senza moltiplicare $\hat\beta$ e il suo errore standard per ${{e02_05.dx|m}}$).

> [!success] Risposta
> **(a)** $k={{e02_05.k|m}}$ euro per anno. **(b)** $t={{e02_05.t|m}}$. **(c)** Si rifiuta $H_0$: l'affermazione non è compatibile con i dati al 5\%. **(d)** No: ${{e02_05.claim|m}}$ euro cade fuori dall'intervallo di confidenza al 95\% $[{{e02_05.ic_lo|m}};\,{{e02_05.ic_hi|m}}]$ dell'effetto di ${{e02_05.dx|m}}$ anni; l'effetto stimato è in media di ${{e02_05.eff|m}}$ euro, più basso di quello dichiarato.

![Intervallo di confidenza al 95\% per l'effetto atteso di ${{e02_05.dx|m}}$ anni di istruzione, $[{{e02_05.ic_lo|m}};\,{{e02_05.ic_hi|m}}]$: il valore dichiarato è fuori.]({{e02_05.fig.ic}}){width=85%}

{{testo:e02_06}}

> [!tip] Richiamo
> Un'affermazione «almeno $k$» o «più di $k$» si verifica con $H_0:\beta\le k$ contro $H_1:\beta>k$; un'affermazione «meno di $k$» con $H_0:\beta\ge k$ contro $H_1:\beta<k$: si afferma solo ciò che sta in $H_1$, e solo se $H_0$ è rifiutata. L'uguaglianza sta sempre in $H_0$: metterla in $H_1$ è un errore che il docente segna nel compito. Il verso del sistema è libero, purché si legga la decisione di conseguenza. Con una soglia $k\neq 0$ la statistica è $t=(\hat\beta-k)/\widehat{\text{se}}(\hat\beta)$ e, con alternativa a sinistra, al 5\% si rifiuta $H_0$ se $t<-1{,}645$, dove $1{,}645$ è il quantile unilaterale della normale standard. Se $H_0$ non è rifiutata non si può affermare nulla: il mancato rifiuto non prova che l'affermazione sia falsa.

> [!example] Svolgimento
> **Impostazione.** Si riporta la soglia su $\beta$ ($k=\Delta Y/\Delta X$) e si mette l'affermazione «meno di» nell'alternativa: test a una coda a sinistra.
>
> **(a)** $k=\Delta Y/\Delta X={{e02_06.dy|m}}/{{e02_06.dx|m}}={{e02_06.k|m}}$ pezzi all'ora per ogni ora di formazione.
>
> **(b)** $t=\dfrac{\hat\beta-k}{\widehat{\text{se}}(\hat\beta)}=\dfrac{ {{e02_06.b|m}}-{{e02_06.k|m}} }{ {{e02_06.se|m}} }={{e02_06.t|m}}$.
>
> **(c)** $H_0:\beta\ge k$ contro $H_1:\beta<k$ (l'affermazione va in $H_1$). $t={{e02_06.t|m}}<-1{,}645$: si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\%, ${{e02_06.b|m}}\pm1{,}96\times{{e02_06.se|m}}=[{{e02_06.ic_lo|m}};\,{{e02_06.ic_hi|m}}]$, tutto sotto $k={{e02_06.k|m}}$. Con un sistema unilaterale l'intervallo al 95\% corrisponde a un test con valore critico $1{,}96$ invece di $1{,}645$, più severo: qui esclude comunque la soglia.
>
> **(d)** Al 5\% i dati indicano che ${{e02_06.dx|m}}$ ore di formazione in più valgono meno di ${{e02_06.dy|m}}$ pezzi all'ora: l'effetto stimato è ${{e02_06.dx|m}}\times{{e02_06.b|m}}={{e02_06.eff|m}}$ pezzi.

> [!warning] Errore tipico
> Guardare il rapporto $t$ della tabella (${{e02_06.t0|m}}$), che verifica $H_0:\beta=0$: è grande e positivo, ma risponde a un'altra domanda. Un altro errore è cercare la regione di rifiuto dalla parte sbagliata, $t>1{,}645$: con l'alternativa $\beta<k$ si rifiuta per valori molto negativi di $t$. Un terzo errore, che il docente segna nel compito, è scrivere l'uguaglianza nell'alternativa (per esempio $H_1:\beta\le k$): l'uguaglianza sta sempre in $H_0$, perché solo fissando $\beta=k$ si conosce la distribuzione della statistica. Il verso del sistema è invece libero: con $H_0:\beta\le k$ contro $H_1:\beta>k$ il docente accetta l'impostazione («va bene lo stesso») purché si legga la decisione di conseguenza; quel test qui non rifiuta, e il mancato rifiuto non prova nulla, perché un'ipotesi non si accetta mai. Per affermare «meno di» serve rifiutare $H_0:\beta\ge k$.

> [!success] Risposta
> **(a)** $k={{e02_06.k|m}}$. **(b)** $t={{e02_06.t|m}}$. **(c)** $H_0:\beta\ge{{e02_06.k|m}}$ contro $H_1:\beta<{{e02_06.k|m}}$, con $t=({{e02_06.b|m}}-{{e02_06.k|m}})/{{e02_06.se|m}}={{e02_06.t|m}}<-1{,}645$: al 5\% si rifiuta $H_0$. **(d)** Sì: al 5\% i dati indicano che ${{e02_06.dx|m}}$ ore di formazione in più fanno salire la produttività di meno di ${{e02_06.dy|m}}$ pezzi all'ora, in media circa ${{e02_06.eff|m}}$ pezzi.

![Regione di rifiuto a sinistra al 5\% (sotto $-1{,}645$) e rapporto $t={{e02_06.t|m}}$ osservato: cade nella regione di rifiuto.]({{e02_06.fig.test}}){width=85%}

{{testo:e02_07}}

> [!tip] Richiamo
> Con la dipendente in logaritmo $\Delta\log(y)=\beta\,\Delta x$ e $\Delta\%\,y\approx 100\,\beta\,\Delta x$. L'intervallo di confidenza al 95\% per $\beta$ è $\hat\beta\pm 1{,}96\,\widehat{\text{se}}(\hat\beta)$; quello per la variazione percentuale dovuta a $\Delta x$ si ottiene moltiplicando entrambi gli estremi per $100\,\Delta x$. Un valore è compatibile con i dati al 5\% se cade nell'intervallo; «perdere il $c$\%» con $\Delta x$ anni equivale a $\beta=-c/(100\,\Delta x)$. La variazione esatta è $100\,[\exp(\Delta x\,\beta)-1]$ (logaritmo naturale) e la soglia esatta corrispondente è $\beta=\ln(1-c/100)/\Delta x$: la via approssimata va bene all'esame, ma quando la domanda chiede la variazione esatta si usa questa, che conta soprattutto con $x$ discreta e $|\Delta x\,\beta|$ non piccolo. Poiché la trasformazione è crescente, l'intervallo esatto si ottiene trasformando i due estremi dell'intervallo di $\beta$.

> [!example] Svolgimento
> **Impostazione.** Si costruisce l'intervallo di $\beta$, lo si trasforma in percentuale e si verifica se il valore del rivenditore vi cade.
>
> **(a)** e **(b)** $\hat\beta\pm 1{,}96\,\widehat{\text{se}}(\hat\beta)={{e02_07.b|m}}\pm 1{,}96\times{{e02_07.se|m}}$, cioè $[{{e02_07.lo|m}};\,{{e02_07.hi|m}}]$.
>
> **(c)** e **(d)** Moltiplicando per $100\,\Delta x=100\times{{e02_07.dx|m}}$ si ottiene $[{{e02_07.plo|m}};\,{{e02_07.phi|m}}]\%$.
>
> **(e)** Perdere il ${{e02_07.claim|m}}\%$ in ${{e02_07.dx|m}}$ anni equivale a $\beta_0=-{{e02_07.claim|m}}/(100\times{{e02_07.dx|m}})={{e02_07.k|m}}$, che sta in $[{{e02_07.lo|m}};\,{{e02_07.hi|m}}]$. Lo stesso dice $t=(\hat\beta-\beta_0)/\widehat{\text{se}}=\dfrac{ {{e02_07.b|m}}-({{e02_07.k|m}}) }{ {{e02_07.se|m}} }={{e02_07.t|m}}$, in valore assoluto minore di $1{,}96$.
>
> **(f)** e **(g)** La variazione esatta è $100\,[\exp(\Delta x\,\beta)-1]$ e non $100\,\Delta x\,\beta$. La trasformazione è crescente, quindi si applica ai due estremi dell'intervallo di $\beta$: $100\,\bigl\{\exp\bigl[{{e02_07.dx|m}}\times\bigl({{e02_07.b|m}}\mp1{,}96\times{{e02_07.se|m}}\bigr)\bigr]-1\bigr\}$ dà $[{{e02_07.plo_esatto|m}};\,{{e02_07.phi_esatto|m}}]\%$. Con la stima puntuale la variazione esatta è $100\,\bigl[\exp\bigl({{e02_07.dx|m}}\times({{e02_07.b|m}})\bigr)-1\bigr]={{e02_07.pct_esatto|m}}\%$ invece di ${{e02_07.pct|m}}\%$: con $x$ discreta e $|\Delta x\,\hat\beta|$ non piccolo la differenza si vede.
>
> **(h)** Sì: $-{{e02_07.claim|m}}\%$ cade anche in $[{{e02_07.plo_esatto|m}};\,{{e02_07.phi_esatto|m}}]\%$. Lo stesso dice la soglia esatta $\beta_0=\ln(1-{{e02_07.claim|m}}/100)/{{e02_07.dx|m}}={{e02_07.k_esatto|m}}$, con $t=\dfrac{ {{e02_07.b|m}}-({{e02_07.k_esatto|m}}) }{ {{e02_07.se|m}} }={{e02_07.t_esatto|m}}$, in valore assoluto minore di $1{,}96$: la conclusione non cambia.

> [!warning] Errore tipico
> Dimenticare il fattore $100\,\Delta x$ e leggere gli estremi di $\beta$ come percentuali, oppure moltiplicare per $100\,\Delta x$ soltanto la stima e non l'errore standard (o un solo estremo). Un altro errore è dedurre dalla compatibilità del ${{e02_07.claim|m}}\%$ che l'affermazione sia vera: l'intervallo contiene molti altri valori.

> [!success] Risposta
> **(a)** ${{e02_07.lo|m}}$. **(b)** ${{e02_07.hi|m}}$. **(c)** ${{e02_07.plo|m}}\%$. **(d)** ${{e02_07.phi|m}}\%$. **(e)** Sì: il valore $-{{e02_07.claim|m}}\%$ cade nell'intervallo $[{{e02_07.plo|m}};\,{{e02_07.phi|m}}]\%$, quindi al 5\% l'affermazione è compatibile con i dati; il mancato rifiuto non prova che la perdita sia proprio del ${{e02_07.claim|m}}\%$, perché l'intervallo contiene molti altri valori. La stima puntuale è in media ${{e02_07.pct|m}}\%$ per ${{e02_07.dx|m}}$ anni di età in più. **(f)** ${{e02_07.plo_esatto|m}}\%$. **(g)** ${{e02_07.phi_esatto|m}}\%$. **(h)** Sì: anche con la variazione esatta, che per la stima puntuale vale ${{e02_07.pct_esatto|m}}\%$, il valore $-{{e02_07.claim|m}}\%$ cade nell'intervallo e il verdetto non cambia.

![Intervallo di confidenza al 95\% per $\beta$ (sopra) e per la variazione percentuale del prezzo dopo ${{e02_07.dx|m}}$ anni (sotto): il valore del rivenditore cade dentro entrambi.]({{e02_07.fig.ic}}){width=85%}

{{testo:e02_08}}

> [!tip] Richiamo
> L'esogeneità, $E[\epsilon|X]=0$, rende OLS non distorto: $E[\hat\beta]=\beta$. L'omoschedasticità, $\text{Var}(\epsilon|X)=\sigma^2$, serve alla formula $\widehat{\text{se}}(\hat\beta)=\sqrt{\hat\sigma^2/\sum_i(x_i-\bar x)^2}$ e al teorema di Gauss-Markov, per cui OLS è il miglior stimatore lineare non distorto solo se valgono linearità, campione i.i.d., esogeneità e omoschedasticità. Con $\text{Var}(\epsilon|X)=\sigma^2(X)$ le stime restano non distorte, ma la formula usuale non misura più la vera dispersione di $\hat\beta$. In una simulazione la si controlla confrontando la deviazione standard delle stime con la media degli errori standard.

> [!example] Svolgimento
> **Impostazione.** Per ogni scenario si legge la tabella: la media dice se c'è distorsione, il rapporto fra dev. std. e media degli errori standard dice se la formula usuale è affidabile.
>
> **(a)** $\dfrac{|{{e02_08.me|m}}-{{e02_08.beta|m}}|}{ {{e02_08.de|m}}/{{e02_08.rad_r|m}} }={{e02_08.z|m}}$, con $\sqrt{R}={{e02_08.rad_r|m}}$: sotto 3, la media coincide con $\beta$ entro l'errore di simulazione. Sì, è non distorto.
>
> **(b)** No: manca l'omoschedasticità, una delle quattro ipotesi del teorema.
>
> **(c)** ${{e02_08.de|m}}/{{e02_08.se_e|m}}={{e02_08.rapporto|m}}$.
>
> **(d)** $|{{e02_08.rapporto|m}}-1|$ supera $0{,}10$ (cioè il 10\%): le stime variano molto più di quanto dicano gli errori standard. Non sono affidabili.
>
> **(e)** Nello scenario omoschedastico ${{e02_08.do|m}}/{{e02_08.se_o|m}}={{e02_08.rapporto_omo|m}}$, entro il 10\% da 1: affidabili.
>
> **(f)** Nel secondo scenario è violata l'omoschedasticità. La formula usuale sottostima la dispersione di $\hat\beta$ (rapporto maggiore di 1), quindi i rapporti $t$ risultano troppo grandi e il test rifiuta $H_0$ più spesso del 5\% anche quando è vera. Servono errori standard robusti all'eteroschedasticità, che il docente consiglia comunque di usare sempre («se fate una regressione usate sempre gli standard error robusti»): cambiano gli errori standard, e quindi $t$ e p-value, non le stime dei coefficienti.

> [!warning] Errore tipico
> Concludere dall'eteroschedasticità che le stime siano distorte: non lo sono, la media è ${{e02_08.me|m}}$ contro $\beta={{e02_08.beta|m}}$. Il difetto sta negli errori standard. L'errore opposto è fidarsi del test $t$ perché le stime sono centrate: un errore standard troppo piccolo gonfia il rapporto $t$.

> [!success] Risposta
> **(a)** Sì. **(b)** No: l'omoschedasticità è violata. **(c)** ${{e02_08.rapporto|m}}$. **(d)** No: il rapporto è lontano da 1. **(e)** Sì: il rapporto è ${{e02_08.rapporto_omo|m}}$. **(f)** È violata l'omoschedasticità: le stime restano non distorte ma gli errori standard usuali sono troppo piccoli, i rapporti $t$ troppo grandi e il test rifiuta troppo spesso; vanno usati errori standard robusti.

![Distribuzione simulata delle stime con errori eteroschedastici: la dispersione vera (verde) è molto più ampia di quella che gli errori standard usuali dichiarano (rosso tratteggiato).]({{e02_08.fig.stime}}){width=85%}

{{testo:e02_09}}

> [!tip] Richiamo
> $R^2=\text{SSE}/\text{SST}$ è la quota di devianza spiegata. La varianza dell'errore si stima con $\hat\sigma^2=\text{SSR}/(n-2)$, l'errore standard della pendenza con $\widehat{\text{se}}(\hat\beta)=\hat\sigma\big/\sqrt{\sum_i(x_i-\bar x)^2}$ e il test di $H_0:\beta=0$ usa $t=\hat\beta/\widehat{\text{se}}(\hat\beta)$, che si rifiuta al 5\% se $|t|>1{,}96$. La statistica $F=\dfrac{\text{SSE}/1}{\text{SSR}/(n-2)}$ con un solo regressore coincide con $t^2$. Un $R^2$ basso dice che $x$ spiega poco della variabilità di $y$, non che la pendenza sia nulla.

> [!example] Svolgimento
> **Impostazione.** Dalla tavola ANOVA si ottiene $R^2$ e $\hat\sigma$; con la dispersione di `qi` si passa all'errore standard, al rapporto $t$ e alla decisione.
>
> **(a)** $R^2=\text{SSE}/\text{SST}={{e02_09.sse|m}}/{{e02_09.sst|m}}={{e02_09.r2|m}}$.
>
> **(b)** $\hat\sigma=\sqrt{\text{SSR}/(n-2)}=\sqrt{ {{e02_09.ssr|m}}/{{e02_09.gdl|m}} }={{e02_09.s_esteso|m}}$ e $\widehat{\text{se}}(\hat\beta)=\hat\sigma/\sqrt{\sum_i(x_i-\bar x)^2}={{e02_09.s_esteso|m}}/\sqrt{ {{e02_09.ssx|m}} }={{e02_09.se_esteso|m}}\approx{{e02_09.se|m}}$.
>
> **(c)** $t=\hat\beta/\widehat{\text{se}}(\hat\beta)={{e02_09.b|m}}/{{e02_09.se_esteso|m}}={{e02_09.t|m}}$.
>
> **(d)** $|t|={{e02_09.t|m}}$ supera $1{,}96$: si rifiuta $H_0$.
>
> **(e)** $F=\dfrac{ {{e02_09.sse|m}}/1 }{ {{e02_09.ssr|m}}/{{e02_09.gdl|m}} }={{e02_09.F|m}}$, che coincide con $t^2={{e02_09.t2|m}}$ a meno dell'arrotondamento.
>
> **(f)** No: la pendenza è significativa nonostante l'$R^2$ basso.

> [!warning] Errore tipico
> Concludere da un $R^2$ basso (${{e02_09.r2|m}}$) che $x$ non abbia effetto: l'$R^2$ misura quanta variabilità di $y$ è spiegata, il test su $\beta$ misura se la pendenza si distingue da zero. Con tanti dati si stima bene una pendenza anche se attorno alla retta c'è molta dispersione. Un altro errore è dividere SSR per $n$ invece che per $n-2$ nel calcolo di $\hat\sigma$.

> [!success] Risposta
> **(a)** $R^2={{e02_09.r2|m}}$. **(b)** $\widehat{\text{se}}(\hat\beta)={{e02_09.se|m}}$. **(c)** $t={{e02_09.t|m}}$. **(d)** Si rifiuta $H_0$: il QI è significativo al 5\%. **(e)** $F={{e02_09.F|m}}=t^2$. **(f)** No: il QI spiega poco della variabilità del salario ma la sua pendenza è significativamente diversa da zero.

![A sinistra la nuvola con la retta stimata ($R^2$ basso: molta dispersione); a destra il rapporto $t={{e02_09.t|m}}$ ben dentro la regione di rifiuto.]({{e02_09.fig.quadro}}){width=85%}

{{testo:e02_10}}

> [!tip] Richiamo
> Con la dipendente in logaritmo $\Delta\%\,y\approx 100\,\beta\,\Delta x$: «$\Delta x$ visite valgono il $s$\%» (con $s$ la percentuale dichiarata) equivale a $\beta=\kappa=s/(100\,\Delta x)$. Un'affermazione «almeno» o «più di» si verifica con $H_0:\beta\le\kappa$ contro $H_1:\beta>\kappa$; un'affermazione «meno di» con $H_0:\beta\ge\kappa$ contro $H_1:\beta<\kappa$: si afferma solo ciò che sta in $H_1$. Con $t=(\hat\beta-\kappa)/\widehat{\text{se}}(\hat\beta)$ al 5\% si rifiuta $H_0$ se $t>1{,}645$ (alternativa a destra) o se $t<-1{,}645$ (alternativa a sinistra): una stima puntuale oltre la soglia non basta. Il valore esatto della variazione percentuale è $100\,[\exp(\Delta x\,\beta)-1]$ e va in una Precisazione.

> [!example] Svolgimento
> **Impostazione.** Si porta la soglia su $\beta$, si calcola un'unica statistica $t$ e la si confronta con la coda che l'affermazione richiede.
>
> **(a)** $100\times{{e02_10.dx|m}}\times\hat\beta=100\times{{e02_10.dx|m}}\times{{e02_10.b|m}}={{e02_10.pct|m}}\%$, sopra la soglia del ${{e02_10.soglia|m}}\%$.
>
> **(b)** $\kappa={{e02_10.soglia|m}}/(100\times{{e02_10.dx|m}})={{e02_10.k|m}}$ e $t=\dfrac{\hat\beta-\kappa}{\widehat{\text{se}}(\hat\beta)}=\dfrac{ {{e02_10.b|m}}-{{e02_10.k|m}} }{ {{e02_10.se|m}} }={{e02_10.t|m}}$.
>
> **(c)** «Meno del ${{e02_10.soglia|m}}\%$»: $H_0:\beta\ge\kappa$ contro $H_1:\beta<\kappa$. $t={{e02_10.t|m}}>-1{,}645$: non si rifiuta $H_0$.
>
> **(d)** «Almeno il ${{e02_10.soglia|m}}\%$»: $H_0:\beta\le\kappa$ contro $H_1:\beta>\kappa$. $t={{e02_10.t|m}}<1{,}645$: non si rifiuta $H_0$.
>
> In alternativa all'unilaterale si può guardare l'intervallo di confidenza al 95\% per $\beta$: ${{e02_10.b|m}}\pm1{,}96\times{{e02_10.se|m}}=[{{e02_10.ic_lo|m}};\,{{e02_10.ic_hi|m}}]$ contiene $\kappa={{e02_10.k|m}}$. La soglia sta «in mezzo»: l'uguaglianza non è escludibile e i dati non permettono di affermare né «almeno» né «meno di». L'intervallo al 95\% corrisponde a un test unilaterale con valore critico $1{,}96$ invece di $1{,}645$: quando esclude la soglia decide, quando la contiene, come qui, il test unilaterale resta il riferimento.
>
> **(e)** Per affermare «almeno il ${{e02_10.soglia|m}}\%$» si dovrebbe rifiutare $H_0:\beta\le\kappa$, e non succede: no.
>
> **Precisazione.** Con la stima la variazione esatta è $100\,[\exp({{e02_10.dx|m}}\times{{e02_10.b|m}})-1]={{e02_10.pct_esatto|m}}\%$ e la soglia esatta è $\kappa=\ln(1+{{e02_10.soglia|m}}/100)/{{e02_10.dx|m}}={{e02_10.k_esatto|m}}$: con questa $t={{e02_10.t_esatto|m}}<1{,}645$, la conclusione non cambia.

> [!warning] Errore tipico
> Concludere dalla stima puntuale (${{e02_10.pct|m}}\%$ contro ${{e02_10.soglia|m}}\%$) che l'effetto superi la soglia. Lo scarto è di soli ${{e02_10.t|m}}$ errori standard: i dati sono compatibili sia con $\beta\le\kappa$ sia con $\beta\ge\kappa$, nessuna delle due ipotesi si rifiuta. Un altro errore, che il docente segna nel compito, è scrivere l'uguaglianza nell'alternativa (per esempio $H_1:\beta\ge\kappa$): l'uguaglianza sta sempre in $H_0$, perché solo fissando $\beta=\kappa$ si conosce la distribuzione della statistica. Il verso del sistema è invece libero: con $H_0:\beta\ge\kappa$ contro $H_1:\beta<\kappa$, cioè il test di (c), il docente accetta l'impostazione purché si legga la decisione di conseguenza; quel test qui non rifiuta, e il mancato rifiuto non prova l'«almeno», perché un'ipotesi non si accetta mai. Un altro ancora è usare il rapporto $t$ della tabella (${{e02_10.t0|m}}$), che verifica $\beta=0$, o confrontare con la coda sbagliata.

> [!success] Risposta
> Con la dipendente in logaritmo ${{e02_10.dx|m}}$ visite valgono il ${{e02_10.soglia|m}}\%$ se $\beta=\kappa={{e02_10.soglia|m}}/(100\times{{e02_10.dx|m}})={{e02_10.k|m}}$. L'affermazione «almeno il ${{e02_10.soglia|m}}\%$» va in $H_1$: $H_0:\beta\le{{e02_10.k|m}}$ contro $H_1:\beta>{{e02_10.k|m}}$. Statistica: $t=({{e02_10.b|m}}-{{e02_10.k|m}})/{{e02_10.se|m}}={{e02_10.t|m}}<1{,}645$, quindi al 5\% non si rifiuta $H_0$. Non possiamo affermare che ${{e02_10.dx|m}}$ visite in più facciano aumentare le vendite di almeno il ${{e02_10.soglia|m}}\%$: la stima, in media circa ${{e02_10.pct|m}}\%$, supera la soglia ma non in modo significativo, e il mancato rifiuto non prova che l'effetto sia inferiore al ${{e02_10.soglia|m}}\%$. *Precisazione:* il valore esatto è ${{e02_10.pct_esatto|m}}\%$ e con la soglia esatta $t={{e02_10.t_esatto|m}}$, conclusione invariata.
>
> Le altre richieste: **(a)** circa ${{e02_10.pct|m}}\%$. **(b)** $t={{e02_10.t|m}}$. **(c)** «meno del ${{e02_10.soglia|m}}\%$» ($H_0:\beta\ge\kappa$, $H_1:\beta<\kappa$): non si rifiuta $H_0$. **(d)** «almeno il ${{e02_10.soglia|m}}\%$» ($H_0:\beta\le\kappa$, $H_1:\beta>\kappa$): non si rifiuta $H_0$. **(e)** No.

![Lo stesso rapporto $t={{e02_10.t|m}}$ nelle due regioni di rifiuto unilaterali al 5\%: in nessuno dei due test cade nella regione.]({{e02_10.fig.test}}){width=85%}

{{testo:e02_11}}

> [!tip] Richiamo
> Per un valore dichiarato non nullo, «è di $X$», «sono pari a $X$», il sistema è $H_0:\theta=\theta_0$ contro $H_1:\theta\neq\theta_0$, con $\theta_0$ espresso nelle unità del modello. La statistica è $t=(\hat\theta-\theta_0)/\widehat{\text{se}}(\hat\theta)$, con la stima e l'errore standard della tabella, e al 5\% si rifiuta se $|t|>1{,}96$; equivalentemente, se $\theta_0$ cade fuori dall'intervallo $\hat\theta\pm 1{,}96\,\widehat{\text{se}}(\hat\theta)$. Il test riguarda il parametro, non la stima: la stima è quasi sempre diversa dal valore dichiarato. Se $H_0$ non è rifiutata la dichiarazione è compatibile con i dati, ma il mancato rifiuto non prova che sia vera.

> [!example] Svolgimento
> **Impostazione.** Le stime e gli errori standard sono nella tabella; i valori dichiarati sono in euro e il modello è in migliaia di euro, quindi si dividono per mille.
>
> **(a)** Il costo variabile dichiarato è ${{e02_11.riv_b|m}}/{{e02_11.scala|m}}={{e02_11.kb|m}}$ migliaia di euro per migliaio di pezzi: $\beta_0={{e02_11.kb|m}}$. Il sistema è $H_0:\beta={{e02_11.kb|m}}$ contro $H_1:\beta\neq{{e02_11.kb|m}}$ e $t=\dfrac{\hat\beta-\beta_0}{\widehat{\text{se}}(\hat\beta)}=\dfrac{ {{e02_11.b|m}}-{{e02_11.kb|m}} }{ {{e02_11.se_b|m}} }={{e02_11.tb|m}}$.
>
> **(b)** $|t|={{e02_11.tb|m}}$ è minore di $1{,}96$: non si rifiuta $H_0$. L'intervallo al 95\% per $\beta$ è $[{{e02_11.ic_b_lo|m}};\,{{e02_11.ic_b_hi|m}}]$ e contiene ${{e02_11.kb|m}}$.
>
> **(c)** I costi fissi dichiarati sono ${{e02_11.riv_a|m}}/{{e02_11.scala|m}}={{e02_11.ka|m}}$ migliaia di euro: $\alpha_0={{e02_11.ka|m}}$. Il sistema è $H_0:\alpha={{e02_11.ka|m}}$ contro $H_1:\alpha\neq{{e02_11.ka|m}}$ e $t=\dfrac{\hat\alpha-\alpha_0}{\widehat{\text{se}}(\hat\alpha)}=\dfrac{ {{e02_11.a|m}}-{{e02_11.ka|m}} }{ {{e02_11.se_a|m}} }={{e02_11.ta|m}}$.
>
> **(d)** $|t|={{e02_11.ta|m}}$ è maggiore di $1{,}96$: si rifiuta $H_0$. L'intervallo al 95\% per $\alpha$ è $[{{e02_11.ic_a_lo|m}};\,{{e02_11.ic_a_hi|m}}]$ e non contiene ${{e02_11.ka|m}}$.

> [!warning] Errore tipico
> Confrontare ${{e02_11.riv_b|m}}$ con $\hat\beta={{e02_11.b|m}}$ senza convertire in migliaia di euro: il rapporto $t$ verrebbe enorme e si rifiuterebbe sempre. Un altro errore è usare i rapporti $t$ della tabella, che verificano $H_0:\theta=0$ e non il valore dichiarato. Per $\beta$, poi, non si deve concludere dal mancato rifiuto che il costo variabile «sia» proprio di ${{e02_11.riv_b|m}}$ euro: lo stesso intervallo contiene molti altri valori. L'intercetta è stimata molto meno precisamente (errore standard ${{e02_11.se_a|m}}$ contro ${{e02_11.se_b|m}}$) perché la retta è estrapolata fino a produzione zero.

> [!success] Risposta
> Costo variabile: ${{e02_11.riv_b|m}}$ euro sono $\beta_0={{e02_11.kb|m}}$ nelle unità del modello. $H_0:\beta={{e02_11.kb|m}}$ contro $H_1:\beta\neq{{e02_11.kb|m}}$; $t=({{e02_11.b|m}}-{{e02_11.kb|m}})/{{e02_11.se_b|m}}={{e02_11.tb|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$. La dichiarazione è compatibile con i dati, ma il mancato rifiuto non prova che il costo variabile valga esattamente ${{e02_11.riv_b|m}}$ euro. Costi fissi: ${{e02_11.riv_a|m}}$ euro sono $\alpha_0={{e02_11.ka|m}}$. $H_0:\alpha={{e02_11.ka|m}}$ contro $H_1:\alpha\neq{{e02_11.ka|m}}$; $t=({{e02_11.a|m}}-{{e02_11.ka|m}})/{{e02_11.se_a|m}}={{e02_11.ta|m}}>1{,}96$: al 5\% si rifiuta $H_0$. La dichiarazione sui costi fissi non è compatibile con i dati: il parametro $\alpha$ risulta diverso da ${{e02_11.ka|m}}$ migliaia di euro (stima ${{e02_11.a|m}}$).

![Intervalli di confidenza al 95\% di $\beta$ (sopra) e $\alpha$ (sotto) con i valori dichiarati: il costo variabile è dentro l'intervallo, i costi fissi sono fuori.]({{e02_11.fig.intervalli}}){width=85%}

{{testo:e02_12}}

> [!tip] Richiamo
> L'intervallo di confidenza al 95\% per una pendenza è $\hat\beta_j\pm 1{,}96\,\widehat{\text{se}}(\hat\beta_j)$. Come strategia approssimata, se i due intervalli non si sovrappongono si conclude che le pendenze sono diverse; se si sovrappongono la strategia non basta a decidere, e serve il test sulla differenza. Per la differenza di due stime da campioni indipendenti la covarianza è nulla, quindi $\text{Var}(\hat\beta_N-\hat\beta_S)=\text{Var}(\hat\beta_N)+\text{Var}(\hat\beta_S)$ e $\widehat{\text{se}}(\hat\beta_N-\hat\beta_S)=\sqrt{\widehat{\text{se}}_N^2+\widehat{\text{se}}_S^2}$, che è minore di $\widehat{\text{se}}_N+\widehat{\text{se}}_S$. Il sistema è $H_0:\beta_N=\beta_S$ contro $H_1:\beta_N\neq\beta_S$ e si rifiuta al 5\% se $|t|>1{,}96$, cioè se lo zero cade fuori dall'intervallo $(\hat\beta_N-\hat\beta_S)\pm 1{,}96\,\widehat{\text{se}}(\hat\beta_N-\hat\beta_S)$.

> [!example] Svolgimento
> **Impostazione.** Si confrontano prima i due intervalli, poi si costruisce l'intervallo della differenza con l'errore standard giusto.
>
> **(a)** Nord: ${{e02_12.bn|m}}\pm 1{,}96\times{{e02_12.sn|m}}=[{{e02_12.lo_n|m}};\,{{e02_12.hi_n|m}}]$. Sud: ${{e02_12.bs|m}}\pm 1{,}96\times{{e02_12.ss|m}}=[{{e02_12.lo_s|m}};\,{{e02_12.hi_s|m}}]$. Il limite inferiore del Nord, ${{e02_12.lo_n|m}}$, è sotto il limite superiore del Sud, ${{e02_12.hi_s|m}}$: gli intervalli si sovrappongono.
>
> **(b)** $\widehat{\text{se}}(\hat\beta_N-\hat\beta_S)=\sqrt{ {{e02_12.sn|m}}^2+{{e02_12.ss|m}}^2 }={{e02_12.sd|m}}$.
>
> **(c)** e **(d)** $\hat\beta_N-\hat\beta_S={{e02_12.bn|m}}-{{e02_12.bs|m}}={{e02_12.d|m}}$ e l'intervallo è ${{e02_12.d|m}}\pm 1{,}96\times{{e02_12.sd|m}}=[{{e02_12.lo|m}};\,{{e02_12.hi|m}}]$.
>
> **(e)** Lo zero è fuori dall'intervallo: si rifiuta $H_0:\beta_N=\beta_S$. Lo stesso dice $t={{e02_12.d|m}}/{{e02_12.sd|m}}={{e02_12.t|m}}$, maggiore di $1{,}96$.
>
> **(f)** No: la sovrapposizione dei due intervalli singoli non implica che la differenza non sia significativa.

> [!warning] Errore tipico
> Concludere dalla sovrapposizione degli intervalli che la differenza non sia significativa. Sommando gli errori standard, ${{e02_12.sn|m}}+{{e02_12.ss|m}}={{e02_12.somma_se|m}}$ invece di sommare le varianze, si ottiene un intervallo troppo largo, con limite inferiore ${{e02_12.lo_somma|m}}$, che include lo zero: ma per due stime indipendenti si sommano le varianze, non gli errori standard, e l'errore standard della differenza è ${{e02_12.sd|m}}$.

> [!success] Risposta
> Strategia approssimata: gli intervalli al 95\% sono $[{{e02_12.lo_n|m}};\,{{e02_12.hi_n|m}}]$ per $\beta_N$ e $[{{e02_12.lo_s|m}};\,{{e02_12.hi_s|m}}]$ per $\beta_S$. Si sovrappongono, quindi questa strategia non permette di concludere (la sovrapposizione non implica che la differenza non sia significativa). Test: $H_0:\beta_N=\beta_S$ contro $H_1:\beta_N\neq\beta_S$. I campioni sono indipendenti, quindi $\widehat{\text{se}}(\hat\beta_N-\hat\beta_S)=\sqrt{ {{e02_12.sn|m}}^2+{{e02_12.ss|m}}^2 }={{e02_12.sd|m}}$ e $t=({{e02_12.bn|m}}-{{e02_12.bs|m}})/{{e02_12.sd|m}}={{e02_12.t|m}}>1{,}96$: al 5\% si rifiuta $H_0$. L'intervallo della differenza, $[{{e02_12.lo|m}};\,{{e02_12.hi|m}}]$, non contiene lo zero. Possiamo affermare che il prezzo marginale del metro quadrato è diverso fra Nord e Sud: stimato più alto al Nord di ${{e02_12.d|m}}$ migliaia di euro per metro quadrato, in media.

![In alto i due intervalli singoli, che si sovrappongono; in basso l'intervallo della differenza $\beta_N-\beta_S$, che non contiene lo zero.]({{e02_12.fig.differenza}}){width=85%}

{{testo:e02_13}}

> [!tip] Richiamo
> Con la dipendente in logaritmo $\Delta x$ unità in più moltiplicano il valore atteso per $\exp(\beta\,\Delta x)$: la variazione esatta è $100\,[\exp(\beta\,\Delta x)-1]$, l'approssimazione è $100\,\beta\,\Delta x$. «Almeno il $s$\%» per una unità in più è $\beta\ge\ln(1+s/100)$ con il logaritmo naturale (con l'approssimazione, $\beta\ge s/100$); l'affermazione va in $H_1$ e l'uguaglianza in $H_0$, quindi $H_0:\beta\le\kappa$ contro $H_1:\beta>\kappa$, e con $t=(\hat\beta-\kappa)/\widehat{\text{se}}(\hat\beta)$ al 5\% si rifiuta $H_0$ se $t>1{,}645$. Il docente accetta l'approssimazione se il testo non chiede la variazione esatta; qui la chiede, e con una variabile a salti di un'unità (le stelle) le due vie possono dare decisioni diverse.

> [!example] Svolgimento
> **Impostazione.** Si calcola la variazione esatta, si porta la soglia su $\beta$ con il logaritmo naturale, si fa un'unica statistica $t$ e la si confronta con la coda destra; poi si ripete con l'approssimazione per vedere se la conclusione cambia.
>
> **(a)** $100\,[\exp(\hat\beta)-1]=100\,[\exp({{e02_13.b|m}})-1]={{e02_13.pct_e1|m}}\%$.
>
> **(b)** $100\,[\exp(2\hat\beta)-1]=100\,[\exp(2\times{{e02_13.b|m}})-1]={{e02_13.pct_e2|m}}\%$: non è il doppio della variazione di una stella, perché l'effetto si compone.
>
> **(c)** $\kappa=\ln(1+{{e02_13.s|m}}/100)=\ln({{e02_13.fatt|m}})={{e02_13.k_e|m}}$.
>
> **(d)** $t=\dfrac{\hat\beta-\kappa}{\widehat{\text{se}}(\hat\beta)}=\dfrac{ {{e02_13.b|m}}-{{e02_13.k_e|m}} }{ {{e02_13.se|m}} }={{e02_13.t_e|m}}$.
>
> **(e)** $H_0:\beta\le{{e02_13.k_e|m}}$ contro $H_1:\beta>{{e02_13.k_e|m}}$: $t={{e02_13.t_e|m}}>1{,}645$, quindi al 5\% si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\%, ${{e02_13.b|m}}\pm1{,}96\times{{e02_13.se|m}}=[{{e02_13.ic_lo|m}};\,{{e02_13.ic_hi|m}}]$, che sta tutto sopra $\kappa$.
>
> **(f)** Con l'approssimazione la soglia è $\kappa={{e02_13.s|m}}/100={{e02_13.k_a|m}}$ e $t=({{e02_13.b|m}}-{{e02_13.k_a|m}})/{{e02_13.se|m}}={{e02_13.t_a|m}}$.
>
> **(g)** $t={{e02_13.t_a|m}}<1{,}645$: con l'approssimazione non si rifiuta $H_0$.

> [!warning] Errore tipico
> Usare $100\,\beta$ e concludere «no» perché la stima, circa ${{e02_13.pct_a1|m}}\%$, sta sotto la soglia del ${{e02_13.s|m}}\%$: il testo chiede la variazione esatta, che per una stella in più vale ${{e02_13.pct_e1|m}}\%$. Altri errori: calcolare la soglia con il logaritmo in base $10$ invece che con il logaritmo naturale, scrivere l'uguaglianza in $H_1$ (un errore nel compito: l'uguaglianza sta sempre in $H_0$), decidere dalla sola stima puntuale senza la statistica, e raddoppiare la variazione di una stella per ottenere quella di due ($2\times{{e02_13.pct_e1|m}}\%$ invece di ${{e02_13.pct_e2|m}}\%$).

> [!success] Risposta
> Con la dipendente in logaritmo una stella in più moltiplica il prezzo atteso per $\exp(\beta)$: la variazione esatta è $100\,[\exp({{e02_13.b|m}})-1]={{e02_13.pct_e1|m}}\%$ per una stella e $100\,[\exp(2\times{{e02_13.b|m}})-1]={{e02_13.pct_e2|m}}\%$ per due. Con la via esatta «almeno il ${{e02_13.s|m}}\%$» significa $\beta\ge\ln({{e02_13.fatt|m}})={{e02_13.k_e|m}}$, e l'uguaglianza va in $H_0$: $H_0:\beta\le{{e02_13.k_e|m}}$ contro $H_1:\beta>{{e02_13.k_e|m}}$. Statistica: $t=({{e02_13.b|m}}-{{e02_13.k_e|m}})/{{e02_13.se|m}}={{e02_13.t_e|m}}>1{,}645$: al 5\% si rifiuta $H_0$, e anche l'intervallo al 95\%, $[{{e02_13.ic_lo|m}};\,{{e02_13.ic_hi|m}}]$, sta tutto sopra ${{e02_13.k_e|m}}$. I dati sostengono l'affermazione: a parità di condizioni, una stella in più fa salire il prezzo atteso di almeno il ${{e02_13.s|m}}\%$. Con l'approssimazione la soglia sarebbe $\beta={{e02_13.k_a|m}}$: $t={{e02_13.t_a|m}}<1{,}645$, non si rifiuta, e la stima stessa, circa ${{e02_13.pct_a1|m}}\%$, sta sotto il ${{e02_13.s|m}}\%$. Le due vie differiscono perché $\hat\beta$ non è piccolo e `stelle` varia a salti di un'unità: $100\,\beta$ sottostima $100\,[\exp(\beta)-1]$. Il testo chiede la via esatta, quindi la risposta è sì.

![In alto la variazione percentuale esatta (linea continua) e quella approssimata (tratteggiata) del prezzo per $\Delta x$ stelle in più: per una stella la prima supera la soglia del ${{e02_13.s|m}}\%$, la seconda no. In basso il rapporto $t={{e02_13.t_e|m}}$ della via esatta, nella regione di rifiuto.]({{e02_13.fig.vie}}){width=85%}
