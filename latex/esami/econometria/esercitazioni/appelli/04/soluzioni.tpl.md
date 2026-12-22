{{testo:a04_01}}

## Soluzione della Domanda 1 — Elasticità del prezzo rispetto all'inquinamento e coerenza di una riduzione dichiarata

> [!tip] Richiamo
> Con la dipendente e il regressore in logaritmo $\Delta\log(y)=\beta\,\Delta\log(x)$ e, poiché $\Delta\log(z)\approx\Delta z/z$, si ha $\Delta y/y\approx\beta\,\Delta x/x$: $\beta$ è l'elasticità, e una variazione di $x$ del $m$ per cento fa variare $y$ di circa $\beta\,m$ per cento. Con l'interazione $\text{d\_nox}=\text{lontano}\cdot(\text{l\_nox}-c)$ l'effetto di $\text{l\_nox}$ è $\beta_1+\beta_5\,\text{lontano}$: per $\text{lontano}=0$ il termine d'interazione si annulla e l'elasticità è $\beta_1$. Per giudicare se un valore dichiarato è coerente con i dati lo si confronta con la variazione stimata e con il suo intervallo di confidenza al 95\%, scalato come la variazione (entrambi gli estremi). Il test equivalente è bilaterale con il valore dichiarato in $H_0$: per una variazione di $x$ del $m$ per cento e una variazione dichiarata di $y$ del $v$ per cento, $H_0:m\,\beta=v$, cioè $\beta=v/m$, contro $H_1:\beta\neq v/m$, con $t=(\hat\beta-v/m)/\widehat{\text{se}}(\hat\beta)$ da confrontare con $1{,}96$.

> [!example] Svolgimento
> **Impostazione.** Per le aree vicine $\text{d\_nox}=0$, quindi il modello è log-log nella sola $\text{l\_nox}$ e $\beta_1$ è l'elasticità.
>
> **(a)** $\hat\beta_1={{a04_01.b_nox|m}}$, cioè un'elasticità di ${{a04_01.el|m}}$.
>
> **(b)** $\Delta\%\,\text{prezzo}\approx\hat\beta_1\times\Delta\%\,\text{nox}={{a04_01.b_nox|m}}\times{{a04_01.var|m}}={{a04_01.pct|m}}\%$. L'intervallo di confidenza al 95\% per $\beta_1$, scalato per ${{a04_01.var|m}}$, è $\bigl[{{a04_01.var|m}}\times({{a04_01.b_nox|m}}-1{,}96\times{{a04_01.se_nox|m}});\ {{a04_01.var|m}}\times({{a04_01.b_nox|m}}+1{,}96\times{{a04_01.se_nox|m}})\bigr]=[{{a04_01.pct_lo|m}};\,{{a04_01.pct_hi|m}}]$ e non contiene $-{{a04_01.rid|m}}$. Con il test: $H_0:{{a04_01.var|m}}\,\beta_1=-{{a04_01.rid|m}}$, cioè $\beta_1={{a04_01.soglia1|m}}$, contro $H_1:\beta_1\neq{{a04_01.soglia1|m}}$; $t=\dfrac{ {{a04_01.b_nox|m}}-({{a04_01.soglia1|m}}) }{ {{a04_01.se_nox|m}} }={{a04_01.t1|m}}$, $|t|>1{,}96$: si rifiuta $H_0$.

> [!warning] Errore tipico
> Moltiplicare $\hat\beta_1$ per $100$ come si fa con un regressore in livello: qui $\hat\beta_1$ è già il rapporto fra due variazioni percentuali, e $100\times\hat\beta_1$ darebbe la variazione per $\Delta\log(\text{nox})=1$, non per un aumento dell'{{a04_01.var|m}}\%. Un altro errore è leggere $\hat\beta_1$ come l'elasticità di tutte le aree: vale solo per $\text{lontano}=0$.

> [!success] Risposta
> **(a)** L'elasticità del prezzo rispetto all'inquinamento nelle aree vicine è $\beta_1$, stimata da $\hat\beta_1={{a04_01.b_nox|m}}\approx{{a04_01.el|m}}$: a parità delle altre condizioni, a un aumento dell'1\% di `nox` il prezzo atteso varia di circa ${{a04_01.el|m}}\%$. **(b)** Con $\Delta\%\,\text{prezzo}\approx\hat\beta_1\,\Delta\%\,\text{nox}={{a04_01.b_nox|m}}\times{{a04_01.var|m}}={{a04_01.pct|m}}\%$ il prezzo atteso varia di circa ${{a04_01.pct|m}}\%$ per `nox` $+{{a04_01.var|m}}\%$, con intervallo di confidenza al 95\% $[{{a04_01.pct_lo|m}}\%;\,{{a04_01.pct_hi|m}}\%]$. Con $H_0:{{a04_01.var|m}}\,\beta_1=-{{a04_01.rid|m}}$, cioè $\beta_1={{a04_01.soglia1|m}}$, contro $H_1:\beta_1\neq{{a04_01.soglia1|m}}$ si ha $t=({{a04_01.b_nox|m}}-({{a04_01.soglia1|m}}))/{{a04_01.se_nox|m}}={{a04_01.t1|m}}$, $|t|>1{,}96$: al 5\% si rifiuta $H_0$, e allo stesso modo $-{{a04_01.rid|m}}\%$ cade fuori dall'intervallo. Una riduzione del ${{a04_01.rid|m}}\%$ non è coerente con i dati.
>
> **Precisazione.** Il valore esatto è $100\bigl[(1+{{a04_01.var|m}}/100)^{\hat\beta_1}-1\bigr]={{a04_01.pct_esatto|m}}\%$: la risposta principale segue l'approssimazione logaritmica e la conclusione non cambia.

![Variazione percentuale attesa del prezzo al variare di `nox` nelle aree vicine: retta di pendenza $\hat\beta_1={{a04_01.el|m}}$ con banda al 95\%. Per $+{{a04_01.var|m}}\%$ di `nox` il prezzo varia di ${{a04_01.pct|m}}\%$.]({{a04_01.fig.elasticita}}){width=85%}

## Soluzione della Domanda 2 — L'elasticità dipende dalla distanza?

> [!tip] Richiamo
> Derivando il modello rispetto a $\text{l\_nox}$ si ottiene l'effetto marginale $\partial\log(\text{prezzo})/\partial\text{l\_nox}=\beta_1+\beta_5\,\text{lontano}$, che dipende dalla dummy. Per le aree lontane vale $\beta_1+\beta_5$ e la sua varianza è $\text{Var}(\hat\beta_1)+\text{Var}(\hat\beta_5)+2\,\text{Cov}(\hat\beta_1,\hat\beta_5)$: gli errori standard singoli non bastano, serve la covarianza, che qui è data dal testo (senza, il test si formulerebbe ma non si calcolerebbe). L'elasticità dipende dalla distanza se $\beta_5\neq 0$: sistema $H_0:\beta_5=0$ contro $H_1:\beta_5\neq 0$ e $t=\hat\beta_5/\widehat{\text{se}}(\hat\beta_5)$ da confrontare con $1{,}96$. Un test diverso è quello su $\beta_1+\beta_5=0$, che chiede se per le aree lontane l'inquinamento incide sul prezzo.

> [!example] Svolgimento
> **Impostazione.** La (a) somma i due coefficienti; la (b) è un test su $\beta_5$; la (c) è un test su una combinazione lineare e usa la covarianza.
>
> **(a)** $\hat\beta_1+\hat\beta_5={{a04_01.b_nox|m}}+{{a04_01.b_int|m}}={{a04_01.eff6|m}}$, cioè ${{a04_01.eff|m}}$.
>
> **(b)** $H_0:\beta_5=0$ contro $H_1:\beta_5\neq 0$: $t={{a04_01.b_int|m}}/{{a04_01.se_int|m}}={{a04_01.t_int|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$.
>
> **(c)** $H_0:\beta_1+\beta_5=0$ contro $H_1:\beta_1+\beta_5\neq 0$: $\widehat{\text{se}}(\hat\beta_1+\hat\beta_5)=\sqrt{ ({{a04_01.se_nox|m}})^2+({{a04_01.se_int|m}})^2+2\times({{a04_01.cov|m}}) }={{a04_01.se_comb|m}}$ e $t={{a04_01.eff6|m}}/{{a04_01.se_comb|m}}={{a04_01.t_comb|m}}$, in valore assoluto minore di $1{,}96$: non si rifiuta $H_0$.

> [!warning] Errore tipico
> Sommare i due errori standard senza la covarianza, oppure usare $\widehat{\text{se}}(\hat\beta_5)$ per la combinazione. Un altro errore è dedurre dalla non significatività di $\hat\beta_1+\hat\beta_5$ che l'elasticità non cambi con la distanza: le due domande sono diverse. Qui l'elasticità è molto diversa fra aree vicine e lontane ($\beta_5$ è significativo), ma nelle aree lontane non si distingue da zero.

> [!success] Risposta
> **(a)** $\hat\beta_1+\hat\beta_5={{a04_01.b_nox|m}}+{{a04_01.b_int|m}}={{a04_01.eff6|m}}$: nelle aree lontane l'elasticità stimata è ${{a04_01.eff|m}}$, molto più vicina a zero di quella delle aree vicine. **(b)** $H_0:\beta_5=0$, $H_1:\beta_5\neq0$: $t={{a04_01.b_int|m}}/{{a04_01.se_int|m}}={{a04_01.t_int|m}}$, $|t|>1{,}96$, quindi al 5\% si rifiuta $H_0$: l'elasticità dipende in modo significativo dalla distanza dal centro. **(c)** $H_0:\beta_1+\beta_5=0$, $H_1:\beta_1+\beta_5\neq0$: $\widehat{\text{se}}=\sqrt{ ({{a04_01.se_nox|m}})^2+({{a04_01.se_int|m}})^2+2\times({{a04_01.cov|m}}) }={{a04_01.se_comb|m}}$, $t={{a04_01.eff6|m}}/{{a04_01.se_comb|m}}={{a04_01.t_comb|m}}$, $|t|<1{,}96$: al 5\% non si rifiuta $H_0$. Per le aree lontane i dati sono compatibili con un effetto nullo dell'inquinamento sul prezzo, ma il mancato rifiuto non prova che l'effetto sia esattamente zero, a parità delle altre condizioni.

![Variazione percentuale attesa del prezzo al variare di `nox`: nelle aree vicine la pendenza è ${{a04_01.el|m}}$, nelle aree lontane ${{a04_01.eff|m}}$ e la banda al 95\% contiene la retta orizzontale.]({{a04_01.fig.interazione}}){width=85%}

## Soluzione della Domanda 3 — Test su un valore specifico: l'effetto di un reato in più

> [!tip] Richiamo
> Per verificare che un effetto valga un valore dato $\theta_0$ si costruisce $t=(\hat\theta-\theta_0)/\widehat{\text{se}}(\hat\theta)$ e si rifiuta $H_0:\theta=\theta_0$ al 5\% se $|t|>1{,}96$ (affermazione «del $X\%$»: bilaterale, con $X$ in $H_0$). Con la dipendente in logaritmo la variazione percentuale per un reato in più è circa $100\,\beta_2$, quindi $H_0:100\,\beta_2=-{{a04_01.riv|m}}$ equivale a $\beta_2=-{{a04_01.riv|m}}/100$. Equivalentemente si rifiuta se il valore sotto $H_0$ cade fuori dall'intervallo di confidenza al 95\%.

> [!example] Svolgimento
> **Impostazione.** Il valore sotto $H_0$ non è zero: lo zero della tabella non c'entra.
>
> **(a)** $H_0:\beta_2=-{{a04_01.riv|m}}/100$ contro $H_1:\beta_2\neq-{{a04_01.riv|m}}/100$: $t=\dfrac{\hat\beta_2-(-{{a04_01.riv|m}}/100)}{\widehat{\text{se}}(\hat\beta_2)}=\dfrac{ {{a04_01.b_crime|m}}+{{a04_01.riv|m}}/100 }{ {{a04_01.se_crime|m}} }={{a04_01.t_valore|m}}$.
>
> **(b)** $|t|<1{,}96$: non si rifiuta $H_0$. In percentuale l'intervallo di confidenza al 95\% per $100\,\beta_2$ è $[{{a04_01.ic_lo|m}};\,{{a04_01.ic_hi|m}}]$ e contiene $-{{a04_01.riv|m}}$.

> [!warning] Errore tipico
> Usare il rapporto $t$ della tabella, ${{a04_01.t_crime|m}}$, che verifica $H_0:\beta_2=0$: la tabella dice che l'effetto dei reati è significativo, non che valga $-{{a04_01.riv|m}}\%$. Un altro errore è confrontare $\hat\beta_2$ con $-{{a04_01.riv|m}}$ senza dividere per $100$.

> [!success] Risposta
> **(a)** $H_0:\beta_2=-{{a04_01.riv|m}}/100$, $H_1:\beta_2\neq-{{a04_01.riv|m}}/100$: $t=\dfrac{\hat\beta_2+{{a04_01.riv|m}}/100}{\widehat{\text{se}}(\hat\beta_2)}=\dfrac{ {{a04_01.b_crime|m}}+{{a04_01.riv|m}}/100 }{ {{a04_01.se_crime|m}} }={{a04_01.t_valore|m}}$, in valore assoluto minore di $1{,}96$. **(b)** Al 5\% non si rifiuta $H_0$: l'affermazione del comitato (un reato in più riduce il prezzo del ${{a04_01.riv|m}}\%$) è compatibile con i dati, perché la stima è ${{a04_01.pct_crime|m}}\%$ e l'intervallo di confidenza al 95\% $[{{a04_01.ic_lo|m}}\%;\,{{a04_01.ic_hi|m}}\%]$ contiene $-{{a04_01.riv|m}}\%$. Il mancato rifiuto non prova che l'effetto sia esattamente $-{{a04_01.riv|m}}\%$, a parità delle altre condizioni.
>
> **Precisazione.** Il valore esatto della variazione è $100[\exp(\hat\beta_2)-1]={{a04_01.pct_crime_esatto|m}}\%$: la conclusione non cambia.

![Intervallo di confidenza al 95\% per la variazione percentuale del prezzo dovuta a un reato in più: contiene $-{{a04_01.riv|m}}\%$.]({{a04_01.fig.valore}}){width=85%}

## Soluzione della Domanda 4 — Test unilaterale sulla soglia per le stanze

> [!tip] Richiamo
> Con la dipendente in logaritmo $\Delta\%\,y\approx 100\,\beta\,\Delta x$, quindi per ${{a04_01.delta|m}}$ stanze in più la variazione di $\log(\text{prezzo})$ è ${{a04_01.delta|m}}\,\beta_3$. «Più del ${{a04_01.perc|m}}\%$» è l'affermazione da verificare e va in $H_1$: $H_0:{{a04_01.delta|m}}\,\beta_3\le{{a04_01.lim|m}}$ contro $H_1:{{a04_01.delta|m}}\,\beta_3>{{a04_01.lim|m}}$, cioè $H_0:\beta_3\le s$ con $s={{a04_01.lim|m}}/{{a04_01.delta|m}}$. Si costruisce $t=(\hat\beta_3-s)/\widehat{\text{se}}(\hat\beta_3)$ e, a una coda al 5\%, si rifiuta se $t>1{,}645$.

> [!example] Svolgimento
> **Impostazione.** La soglia entra nel numeratore del rapporto $t$; la regione di rifiuto è la sola coda destra.
>
> **(a)** $s={{a04_01.lim|m}}/{{a04_01.delta|m}}={{a04_01.soglia|m}}$.
>
> **(b)** $t=\dfrac{ {{a04_01.b_rooms|m}}-{{a04_01.soglia6|m}} }{ {{a04_01.se_rooms|m}} }={{a04_01.t_soglia|m}}$.
>
> **(c)** $t>1{,}645$: si rifiuta $H_0$.

> [!warning] Errore tipico
> Mettere l'uguaglianza in $H_1$, per esempio $H_0:{{a04_01.delta|m}}\,\beta_3>{{a04_01.lim|m}}$ contro $H_1:{{a04_01.delta|m}}\,\beta_3\le{{a04_01.lim|m}}$: l'uguaglianza sta sempre in $H_0$. Scrivere invece l'affermazione in $H_0$ con l'uguaglianza, $H_0:{{a04_01.delta|m}}\,\beta_3\ge{{a04_01.lim|m}}$ contro $H_1:{{a04_01.delta|m}}\,\beta_3<{{a04_01.lim|m}}$, non è un errore se la decisione si legge di conseguenza: il non rifiuto direbbe soltanto che i dati non contraddicono l'agenzia, non che la sostengono. Un altro errore è dimenticare di dividere per ${{a04_01.delta|m}}$, cioè confrontare $\hat\beta_3$ con ${{a04_01.lim|m}}$ anziché con la soglia $s$ sul singolo coefficiente; oppure usare il rapporto $t$ della tabella, ${{a04_01.t_rooms|m}}$, che verifica $H_0:\beta_3=0$; oppure fermarsi alla stima puntuale. Con una regione bilaterale la soglia sarebbe $1{,}96$ e non $1{,}645$: qui $t$ supera anche quella, ma per un test a una coda al 5\% la soglia è $1{,}645$.

> [!success] Risposta
> **(a)** «Più del ${{a04_01.perc|m}}\%$» va in $H_1$: $H_0:{{a04_01.delta|m}}\,\beta_3\le{{a04_01.lim|m}}$, $H_1:{{a04_01.delta|m}}\,\beta_3>{{a04_01.lim|m}}$, cioè $H_0:\beta_3\le s$ con $s={{a04_01.lim|m}}/{{a04_01.delta|m}}={{a04_01.soglia|m}}$. **(b)** $t=\dfrac{\hat\beta_3-s}{\widehat{\text{se}}(\hat\beta_3)}=\dfrac{ {{a04_01.b_rooms|m}}-{{a04_01.soglia6|m}} }{ {{a04_01.se_rooms|m}} }={{a04_01.t_soglia|m}}$. **(c)** Test a una coda: $t>1{,}645$, quindi al 5\% si rifiuta $H_0$ e i dati sostengono che ${{a04_01.delta|m}}$ stanze in più fanno aumentare il prezzo atteso di più del ${{a04_01.perc|m}}\%$ (la stima è circa ${{a04_01.pct_stanze|m}}\%$), a parità delle altre condizioni.
>
> **Precisazione.** Con ${{a04_01.delta|m}}$ stanze la variazione non è piccola: il valore esatto, $100[\exp({{a04_01.delta|m}}\,\hat\beta_3)-1]={{a04_01.pct_stanze_esatto|m}}\%$, si stacca dall'approssimazione ${{a04_01.pct_stanze|m}}\%$, quindi conviene fare anche la via esatta. La soglia diventa ${{a04_01.delta|m}}\,\beta_3>\ln(1+{{a04_01.lim|m}})$, logaritmo naturale, cioè $\beta_3>s_e$ con $s_e=\ln(1+{{a04_01.lim|m}})/{{a04_01.delta|m}}={{a04_01.soglia_esatta|m}}$, e $t=({{a04_01.b_rooms|m}}-{{a04_01.soglia_esatta|m}})/{{a04_01.se_rooms|m}}={{a04_01.t_soglia_esatto|m}}>1{,}645$: si rifiuta $H_0$ anche così. Lo stesso dice l'intervallo di confidenza al 95\% per la variazione approssimata, $[{{a04_01.ic_st_lo|m}}\%;\,{{a04_01.ic_st_hi|m}}\%]$, tutto sopra il ${{a04_01.perc|m}}\%$.

![Statistica $t={{a04_01.t_soglia|m}}$ contro la regione di rifiuto a una coda ($t>1{,}645$).]({{a04_01.fig.soglia}}){width=85%}

## Soluzione della Domanda 5 — Dummy e differenza percentuale fra aree

> [!tip] Richiamo
> Con la dipendente in logaritmo, per una dummy $\Delta\%\,y\approx 100\,\beta$ e il valore esatto è $100[\exp(\beta)-1]$. Con l'interazione, la differenza fra un'area lontana e una vicina a parità delle altre variabili è $\beta_4+\beta_5\,(\text{l\_nox}-c)$: a $\text{l\_nox}=c$ il secondo termine si annulla e resta $\beta_4$. La categoria di riferimento della dummy `lontano` è l'area vicina.

> [!example] Svolgimento
> **Impostazione.** Si scrivono i valori attesi dei due casi della dummy a $\text{l\_nox}=c$ e se ne fa la differenza; poi si verifica se è diversa da zero.
>
> **(a)** $100\,\hat\beta_4=100\times({{a04_01.b_lont|m}})={{a04_01.pct_lont|m}}\%$.
>
> **(b)** $H_0:\beta_4=0$ contro $H_1:\beta_4\neq0$: $t={{a04_01.b_lont|m}}/{{a04_01.se_lont|m}}={{a04_01.t_lont|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$. In percentuale l'intervallo di confidenza al 95\% è $[{{a04_01.ic_lont_lo|m}};\,{{a04_01.ic_lont_hi|m}}]$ e non contiene lo zero.

> [!warning] Errore tipico
> Leggere $\hat\beta_4$ come la differenza fra aree lontane e vicine a qualsiasi livello di inquinamento: vale solo per $\text{l\_nox}=c$, altrove si aggiunge $\hat\beta_5\,(\text{l\_nox}-c)$. Un altro errore è scambiare la categoria di riferimento e leggere il segno al contrario.

> [!success] Risposta
> **(a)** A parità delle altre variabili e con $\text{l\_nox}=c$ il termine $\text{d\_nox}$ vale zero in entrambi i casi: $\text{E}[\log(\text{prezzo})\mid\text{lontano}=1]=\beta_0+\beta_1c+\beta_2\,\text{crime}+\beta_3\,\text{rooms}+\beta_4$ e $\text{E}[\log(\text{prezzo})\mid\text{lontano}=0]=\beta_0+\beta_1c+\beta_2\,\text{crime}+\beta_3\,\text{rooms}$, quindi la differenza (lontana meno vicina) è $\beta_4$. $\Delta\%\,\text{prezzo}\approx100\,\hat\beta_4=100\times({{a04_01.b_lont|m}})={{a04_01.pct_lont|m}}\%$: con `nox` al livello di riferimento, il prezzo atteso di un'area lontana dal centro differisce di circa ${{a04_01.pct_lont|m}}\%$ da quello di un'area vicina (la categoria di riferimento). **(b)** Con $H_0:\beta_4=0$ contro $H_1:\beta_4\neq0$ il rapporto $t$ della tabella è ${{a04_01.t_lont|m}}$, $|t|>1{,}96$: al 5\% si rifiuta $H_0$. L'intervallo di confidenza al 95\%, $[{{a04_01.ic_lont_lo|m}}\%;\,{{a04_01.ic_lont_hi|m}}\%]$, contiene solo valori negativi: l'area lontana costa significativamente meno, a parità delle altre condizioni.
>
> **Precisazione.** Il valore esatto è $100[\exp(\hat\beta_4)-1]={{a04_01.pct_lont_esatto|m}}\%$.

![Intervallo di confidenza al 95\% per la differenza percentuale fra il prezzo di un'area lontana e quello di un'area vicina, a $\text{l\_nox}=c$: la stima è ${{a04_01.pct_lont|m}}\%$.]({{a04_01.fig.dummy}}){width=85%}

## Soluzione della Domanda 6 — Che cosa dice il test di White

> [!tip] Richiamo
> Nel test di White e in quello di Breusch-Pagan $H_0$ è che i coefficienti della regressione ausiliaria di $\hat\epsilon^2$, esclusa la costante, siano tutti nulli, cioè che non ci sia eteroschedasticità **della forma considerata**: il software la chiama omoschedasticità, ma non è l'omoschedasticità in generale. I due test differiscono per i regressori ausiliari, quindi per le alternative contro cui hanno potenza, e basta che uno dei due rifiuti per concludere che c'è eteroschedasticità. Qui è riportato il test di White: la statistica è $LM=nR^2$ della regressione ausiliaria (regressori, loro quadrati e prodotti a coppie) e sotto $H_0$ si distribuisce come un $\chi^2$ con tanti gradi di libertà quanti sono i regressori ausiliari; si rifiuta se il p-value, calcolato sulla coda destra, è minore di $0{,}05$, mentre un non rifiuto non dimostrerebbe l'omoschedasticità. L'eteroschedasticità riguarda la varianza dell'errore, non la sua media: se $E[\epsilon\mid X]=0$ gli stimatori OLS restano non distorti e consistenti. Ciò che cade è la formula usuale dell'errore standard; gli errori standard robusti restano validi anche se la varianza fosse costante e si usano sempre. Il test serve piuttosto a capire da quali variabili dipende la varianza condizionata, il che può indicare che cosa manca al modello.

> [!example] Svolgimento
> **Impostazione.** La (a) legge il p-value; la (b) e la (c) separano ciò che l'eteroschedasticità implica da ciò che non implica.
>
> **(a)** $LM={{a04_01.lm|m}}$ con ${{a04_01.gl|m}}$ gradi di libertà e p-value {{a04_01.p_white}}, minore di $0{,}05$: si rifiuta $H_0$.
>
> **(b)** Il test riguarda $E[\epsilon^2\mid X]$, non $E[\epsilon\mid X]$: dal rifiuto non segue alcuna distorsione.
>
> **(c)** Gli errori standard della tabella sono HC1, validi con $\text{Var}(\epsilon\mid X)$ costante o no: si usano sempre, e il rifiuto conferma soltanto che quelli usuali qui sarebbero sbagliati.

> [!warning] Errore tipico
> Leggere il rifiuto di $H_0$ come prova che il modello sia endogeno o che le stime siano distorte. Il test dice soltanto che $\text{Var}(\epsilon\mid X)$ non è costante, e con $E[\epsilon\mid X]=0$ i coefficienti restano non distorti; a cambiare è l'errore standard. Per questo i test $t$ delle domande precedenti usano gli errori standard robusti della tabella.

> [!success] Risposta
> **(a)** $H_0$: i coefficienti della regressione ausiliaria (`l_nox`, `crime`, `rooms`, i loro quadrati e prodotti) sono congiuntamente nulli, cioè nessuna eteroschedasticità di questa forma; l'output la chiama omoschedasticità. $LM={{a04_01.lm|m}}$ con ${{a04_01.gl|m}}$ gradi di libertà e p-value {{a04_01.p_white}}, minore di $0{,}05$: al 5\% si rifiuta $H_0$, c'è evidenza di eteroschedasticità, cioè la varianza dell'errore dipende da almeno uno dei regressori ausiliari. Il test non dice da quale, e non verifica direttamente un'eteroschedasticità legata alla distanza, perché `lontano` e `d_nox` non sono fra i regressori ausiliari. **(b)** No: il test riguarda $\text{Var}(\epsilon\mid X)$ e non $E[\epsilon\mid X]$, quindi il rifiuto non permette di concludere che gli stimatori OLS siano distorti. **(c)** Sì, e si userebbero comunque: gli errori standard robusti, come gli HC1 della tabella, valgono con o senza eteroschedasticità e vanno usati sempre; il rifiuto conferma che quelli usuali qui non sarebbero validi.

![Statistica di White $LM={{a04_01.lm|m}}$ contro la regione di rifiuto del $\chi^2$ con ${{a04_01.gl|m}}$ gradi di libertà.]({{a04_01.fig.white}}){width=85%}

{{testo:a04_02}}

## Soluzione della Domanda 7 — Le due serie hanno una radice unitaria?

> [!tip] Richiamo
> Nel test ADF la regressione è $\Delta w_t=\alpha+\delta\,w_{t-1}+\psi\,\Delta w_{t-1}+\epsilon_t$ con $\delta=\rho-1$, e l'ipotesi nulla è la radice unitaria ($H_0:\delta=0$, non stazionarietà) contro la stazionarietà ($H_1:\delta<0$). Il test è unilaterale a sinistra e, sotto $H_0$, la statistica $t$ non segue la t di Student né la normale: per questo il testo dà il p-value, che si confronta con $0{,}05$. Se si rifiuta $H_0$ la serie è stazionaria; se non si rifiuta, i dati sono compatibili con la radice unitaria, ma il mancato rifiuto non la dimostra. Entrambe le serie devono essere non stazionarie perché abbia senso cercare una relazione di cointegrazione.

> [!example] Svolgimento
> **Impostazione.** Per ciascuna serie si confronta il p-value con $0{,}05$.
>
> **(a)** Per `l_frumento` il p-value ${{a04_02.p_f|m}}$ è maggiore di $0{,}05$: non si rifiuta $H_0$.
>
> **(b)** Per `l_mais` il p-value ${{a04_02.p_m|m}}$ è maggiore di $0{,}05$: non si rifiuta $H_0$.
>
> **(c)** In entrambi i casi non si rifiuta la radice unitaria: le due serie hanno un comportamento non stazionario.

> [!warning] Errore tipico
> Rifiutare $H_0$ perché il p-value è «grande», o leggerlo come la probabilità che la serie sia stazionaria: si rifiuta soltanto sotto $0{,}05$. Un altro errore è scrivere che il mancato rifiuto dimostra che la serie sia un random walk: dimostra soltanto che i dati non escludono la radice unitaria.

> [!success] Risposta
> **(a)** $H_0$: radice unitaria, $H_1$: stazionarietà. Per `l_frumento` il p-value ${{a04_02.p_f|m}}$ è maggiore di $0{,}05$: al 5\% non si rifiuta $H_0$. **(b)** Per `l_mais` il p-value ${{a04_02.p_m|m}}$ è maggiore di $0{,}05$: al 5\% non si rifiuta $H_0$. **(c)** Sì: per entrambe le serie non abbiamo evidenza sufficiente per concludere che siano stazionarie, quindi vanno trattate come non stazionarie, compatibili con un random walk; il mancato rifiuto, però, non dimostra la radice unitaria.

![P-value dei test ADF delle due serie contro la soglia del 5\%: entrambi cadono fuori dalla regione di rifiuto.]({{a04_02.fig.adf}}){width=85%}

## Soluzione della Domanda 8 — Cointegrazione ed elasticità di lungo periodo

> [!tip] Richiamo
> Il test di Engle-Granger ha due passi: si stima la relazione di lungo periodo $y_t=\alpha+\beta\,x_t+u_t$ e si applica un test ADF ai residui $\hat u_t$. Ipotesi: $H_0$: assenza di cointegrazione (residui con radice unitaria) contro $H_1$: cointegrazione (residui stazionari); il test è unilaterale a sinistra e si rifiuta se la statistica è minore del valore critico. I residui sono stimati, quindi servono valori critici propri del test di Engle-Granger, diversi da quelli di un ADF su una serie osservata: qui si usa il valore dato dal testo, ${{a04_02.eg_crit|m}}$. Se $y$ e $x$ sono $I(1)$ e cointegrate, $\hat\beta$ è superconsistente ma il rapporto $t$ della regressione statica non è normale; con il DOLS (la regressione statica più anticipi e ritardi di $\Delta x$, i cui coefficienti non si leggono) il rapporto $t=(\hat\beta-\beta_0)/\widehat{\text{se}}(\hat\beta)$ del software è approssimativamente normale standard, ed è questo l'unico vantaggio del DOLS rispetto all'OLS, e si rifiuta $H_0:\beta=\beta_0$ al 5\% se $|t|>1{,}96$. Per questo l'affermazione sull'elasticità si verifica solo «se possibile», cioè dopo aver stabilito che c'è cointegrazione. L'intervallo di confidenza al 95\% è $\hat\beta\pm1{,}96\,\widehat{\text{se}}(\hat\beta)$.

> [!example] Svolgimento
> **Impostazione.** La (a) confronta la statistica di Engle-Granger con il valore critico del testo; le altre usano la riga `l_mais` della tabella DOLS, con il valore sotto $H_0$ pari a ${{a04_02.b0|m}}$ e non a zero.
>
> **(a)** $H_0$: assenza di cointegrazione. ${{a04_02.eg|m}}<{{a04_02.eg_crit|m}}$: si rifiuta $H_0$.
>
> **(b)** $t=(\hat\beta-{{a04_02.b0|m}})/\widehat{\text{se}}(\hat\beta)=({{a04_02.b|m}}-{{a04_02.b0|m}})/{{a04_02.se|m}}={{a04_02.t_b|m}}$.
>
> **(c)** $|t|>1{,}96$: si rifiuta $H_0$.
>
> **(d)** $\hat\beta+1{,}96\,\widehat{\text{se}}(\hat\beta)={{a04_02.b|m}}+1{,}96\times{{a04_02.se|m}}={{a04_02.ic_hi|m}}$; l'estremo inferiore è ${{a04_02.ic_lo|m}}$ e l'intervallo non contiene ${{a04_02.b0|m}}$.

> [!warning] Errore tipico
> Usare il rapporto $t$ della tabella, ${{a04_02.t_tabella|m}}$, che verifica $H_0:\beta=0$: il valore sotto $H_0$ è ${{a04_02.b0|m}}$, non zero. Un altro errore è fidarsi dell'errore standard usuale di una regressione statica OLS, che con variabili cointegrate non produce una statistica normale, oppure giudicare la cointegrazione dal solo $R^2$ della regressione fra livelli. Infine, concludere per la cointegrazione dal solo test di Engle-Granger: servono entrambi gli ingredienti, le due serie singolarmente non stazionarie (Domanda 7) e i residui stazionari, perché anche una combinazione di serie stazionarie è stazionaria.

> [!success] Risposta
> **(a)** $H_0$: assenza di cointegrazione contro $H_1$: cointegrazione. La statistica di Engle-Granger ${{a04_02.eg|m}}$ è minore del valore critico ${{a04_02.eg_crit|m}}$: al 5\% si rifiuta $H_0$, quindi possiamo parlare di relazione di cointegrazione fra `l_frumento` e `l_mais` (serie non stazionarie, Domanda 7, e residui stazionari). **(b)** Poiché c'è cointegrazione la verifica è possibile, e si fa con il DOLS: il rapporto $t$ della regressione statica OLS non è normale, quello del DOLS sì e si confronta con $\pm1{,}96$: $H_0:\beta={{a04_02.b0|m}}$, $H_1:\beta\neq{{a04_02.b0|m}}$, $t=\dfrac{\hat\beta-{{a04_02.b0|m}}}{\widehat{\text{se}}(\hat\beta)}=\dfrac{ {{a04_02.b|m}}-{{a04_02.b0|m}} }{ {{a04_02.se|m}} }={{a04_02.t_b|m}}$. **(c)** $|t|>1{,}96$: al 5\% si rifiuta $H_0$, l'elasticità di lungo periodo non è unitaria ed è inferiore a uno: nel lungo periodo a un aumento dell'1\% del prezzo del mais è associato un aumento di circa ${{a04_02.b|m}}\%$ del prezzo del frumento; la differenza da uno è statisticamente significativa ma di entità modesta. **(d)** L'estremo superiore dell'intervallo di confidenza al 95\% è ${{a04_02.b|m}}+1{,}96\times{{a04_02.se|m}}={{a04_02.ic_hi|m}}$, minore di ${{a04_02.b0|m}}$, in accordo con il test.
>
> **Precisazione.** Il valore critico del test di Engle-Granger non coincide con quello di un ADF su una serie osservata, perché i residui sono stimati; si usa comunque il valore dato dal testo.

![Sinistra: i logaritmi dei due prezzi si muovono insieme senza un livello medio. Destra: i residui della relazione di lungo periodo oscillano attorno allo zero e vi ritornano.]({{a04_02.fig.residui}}){width=85%}

![Intervallo di confidenza al 95\% per $\beta$ (DOLS, errore HAC): ${{a04_02.b0|m}}$ cade fuori dall'intervallo.]({{a04_02.fig.dols}}){width=85%}

## Soluzione della Domanda 9 — ECM: modello ben definito e velocità di aggiustamento

> [!tip] Richiamo
> Un ECM è ben definito se è bilanciato e ha un meccanismo di correzione. Bilanciato: tutti i suoi termini sono $I(0)$; $\Delta y_t$ e $\Delta x_t$ lo sono se $y$ e $x$ sono $I(1)$, ed $\text{ecm}_{t-1}$ lo è se $y$ e $x$ sono cointegrate. Correzione: $\lambda$ deve essere negativo e maggiore di $-1$, perché un disequilibrio positivo ($y$ sopra la relazione di lungo periodo) deve ridurre $\Delta y$, e significativo; con $\lambda>0$ il disequilibrio non si riassorbirebbe e non sarebbe più una relazione di cointegrazione. Sia $z_t=y_t-\alpha-\beta x_t$ il disequilibrio. Con $x$ costante (quindi $\Delta x_t=\Delta x_{t-1}=0$), shock e costante nulli, $\Delta y_t=\lambda\,z_{t-1}$ e, poiché $x_t=x_{t-1}$, $z_t=z_{t-1}+\Delta y_t=(1+\lambda)\,z_{t-1}$: ogni periodo si assorbe la quota $|\lambda|$ del disequilibrio **rimasto**, non di quello iniziale. Si procede con una tabella dei passi: nel primo periodo si assorbe $|\lambda|$ e resta $1+\lambda$; nel successivo si assorbe $|\lambda|$ di quel resto, e così via, finché la quota cumulata raggiunge l'obiettivo. Dopo $h$ periodi resta $(1+\lambda)^h$ e la quota assorbita è $1-(1+\lambda)^h$.

> [!example] Svolgimento
> **Impostazione.** La (a) mette insieme i risultati delle Domande 7 e 8 con il segno e la significatività di $\lambda$; la (b) è il test su $\lambda$; la (c) e la (d) si leggono dalla tabella dei passi.
>
> **(a)** $\Delta y_t$ e $\Delta x_t$ sono $I(0)$ perché le serie sono $I(1)$ (Domanda 7); $\text{ecm}_{t-1}$ è $I(0)$ perché c'è cointegrazione (Domanda 8); $\hat\lambda={{a04_02.lam|m}}$ è negativo.
>
> **(b)** $H_0:\lambda=0$ contro $H_1:\lambda\neq0$: $t={{a04_02.t_lam|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$.
>
> **(c)** Ogni periodo si assorbe il ${{a04_02.primo|m}}\%$ di ciò che resta del disequilibrio:
>
> | periodo | assorbito nel periodo | assorbito in totale | resta |
> |---|---|---|---|
> | $t$ | ${{a04_02.ass_1|m}}\%$ | ${{a04_02.cum_1|m}}\%$ | ${{a04_02.res_1|m}}$ |
> | $t+1$ | ${{a04_02.ass_2|m}}\%$ | ${{a04_02.cum_2|m}}\%$ | ${{a04_02.res_2|m}}$ |
> | $t+2$ | ${{a04_02.ass_3|m}}\%$ | ${{a04_02.cum_3|m}}\%$ | ${{a04_02.res_3|m}}$ |
> | $t+3$ | ${{a04_02.ass_4|m}}\%$ | ${{a04_02.cum_4|m}}\%$ | ${{a04_02.res_4|m}}$ |
>
> Dopo ${{a04_02.km|m}}$ periodi l'assorbimento cumulato, ${{a04_02.cum_3|m}}\%$, è ancora sotto il ${{a04_02.q|m}}\%$; dopo ${{a04_02.k|m}}$ periodi, ${{a04_02.cum_4|m}}\%$, lo supera: servono $h={{a04_02.k|m}}$ periodi. In forma compatta, ${{a04_02.phi|m}}^{ {{a04_02.km|m}} }={{a04_02.resto_prima|m}}>{{a04_02.obiettivo|m}}$ e ${{a04_02.phi|m}}^{ {{a04_02.k|m}} }={{a04_02.resto|m}}\le{{a04_02.obiettivo|m}}$.
>
> **(d)** Dopo ${{a04_02.k|m}}$ periodi resta la frazione ${{a04_02.resto|m}}$ del disequilibrio, quindi la quota assorbita è $100\times\bigl(1-{{a04_02.resto|m}}\bigr)={{a04_02.assorbito|m}}\%$.

> [!warning] Errore tipico
> Dividere la quota per il coefficiente, $q/|\hat\lambda|$, come se ogni periodo assorbisse la stessa frazione del disequilibrio iniziale: ogni periodo assorbe la frazione $|\hat\lambda|$ di quello rimasto. Un altro errore è fermarsi a un periodo in cui la quota cumulata è ancora sotto l'obiettivo: dopo ${{a04_02.km|m}}$ periodi è ${{a04_02.cum_3|m}}\%$. Il coefficiente di $\Delta x_{t-1}$ non entra: con il prezzo del mais costante il ritardo vale zero. Infine, il modello non è ben definito se si salta il controllo del bilanciamento: un $\lambda$ significativo non basta.

> [!success] Risposta
> **(a)** Sì, il modello è ben definito: $\Delta y_t$ e $\Delta x_t$ sono $I(0)$ perché `l_frumento` e `l_mais` sono $I(1)$ (Domanda 7), $\text{ecm}_{t-1}$ è $I(0)$ perché c'è cointegrazione (Domanda 8), quindi i termini sono bilanciati. **(b)** $\hat\lambda={{a04_02.lam|m}}$ è negativo e maggiore di $-1$, come deve essere perché il disequilibrio si riassorba; con $H_0:\lambda=0$, $H_1:\lambda\neq0$ si ha $t={{a04_02.t_lam|m}}$, $|t|>1{,}96$: al 5\% si rifiuta $H_0$, il disequilibrio viene corretto. **(c)** Con $x$ costante e shock nulli ogni periodo si assorbe il ${{a04_02.primo|m}}\%$ del disequilibrio rimasto: in totale ${{a04_02.cum_1|m}}\%$ nel periodo $t$, poi ${{a04_02.cum_2|m}}\%$, ${{a04_02.cum_3|m}}\%$ e ${{a04_02.cum_4|m}}\%$. Dopo ${{a04_02.km|m}}$ periodi si è ancora sotto il ${{a04_02.q|m}}\%$, dopo ${{a04_02.k|m}}$ lo si supera: servono $h={{a04_02.k|m}}$ periodi (il primo è il periodo $t$). **(d)** Dopo ${{a04_02.k|m}}$ periodi risulta assorbito $100\times\bigl(1-{{a04_02.phi|m}}^{ {{a04_02.k|m}} }\bigr)=100\times(1-{{a04_02.resto|m}})={{a04_02.assorbito|m}}\%$ del disequilibrio iniziale; nel primo periodo se ne assorbe il ${{a04_02.primo|m}}\%$.
>
> **Precisazione.** Lo stesso $h$ si ottiene da $h\ge\ln({{a04_02.obiettivo|m}})/\ln({{a04_02.phi|m}})={{a04_02.log|m}}$, arrotondato per eccesso; con la tabella la formula non serve.

![Quota di disequilibrio ancora presente dopo $h$ periodi, $(1+\hat\lambda)^h$: la stella segna il primo $h$ che scende sotto ${{a04_02.obiettivo|m}}$.]({{a04_02.fig.assorbimento}}){width=85%}

## Soluzione della Domanda 10 — Correlogramma dei residui: stazionari? AR o MA?

> [!tip] Richiamo
> Un'ACF che esce dalle bande $\pm1{,}96/\sqrt{T}$ soltanto nei primi ritardi e poi vi rientra è compatibile con un processo stazionario (non è una prova formale); per un processo con radice unitaria l'ACF scende lentissimamente, con quasi tutti i ritardi fuori dalle bande. Per scegliere fra AR e MA: un $AR(p)$ ha ACF che decade gradualmente e PACF che si annulla dopo il ritardo $p$; un $MA(q)$ ha ACF che si annulla dopo il ritardo $q$ e PACF che decade gradualmente. Conta la motivazione più dell'etichetta: con un solo picco nella PACF e un'ACF che scende la risposta preferita è un AR(1); un MA è accettabile se motivato da un'ACF che si annulla dopo pochi ritardi con una PACF che decresce; non lo sono un random walk, che avrebbe l'ACF vicina a 1 su molti ritardi, né un AR di ordine alto o un ARMA senza motivazione, quando la dipendenza è poco marcata.

> [!example] Svolgimento
> **Impostazione.** Si conta quanti ritardi dell'ACF escono dalle bande e si guarda dove, poi si legge la PACF.
>
> **(a)** La banda è $\pm1{,}96/\sqrt{ {{a04_02.T|m}} }=\pm{{a04_02.banda|m}}$. I ritardi dell'ACF fuori dalle bande sono ${{a04_02.fuori|m}}$ su $12$, i primi della serie.
>
> **(b)** L'ACF rientra subito nelle bande e vi resta: i residui sembrano stazionari.
>
> **(c)** L'ACF decade gradualmente e la PACF ha un solo ritardo fuori banda, il primo: un $AR(1)$, $\hat u_t=\varphi\,\hat u_{t-1}+\varepsilon_t$ con $\hat\varphi\approx\hat\rho_1\approx{{a04_02.rho1|m}}$.

> [!warning] Errore tipico
> Leggere come non stazionario un correlogramma con qualche barra fuori banda nei primi ritardi: conta la persistenza, cioè quanti ritardi restano fuori. Un altro errore è proporre un modello senza motivarlo con il grafico, oppure un AR di ordine alto: la PACF ha un solo picco. Un MA(${{a04_02.fuori|m}}$), letto dalle barre dell'ACF fuori banda, non è sbagliato se motivato, ma la PACF che si annulla dopo il primo ritardo rende l'AR(1) la lettura più naturale.

> [!success] Risposta
> **(a)** I ritardi dell'ACF fuori dalle bande $\pm{{a04_02.banda|m}}$ sono ${{a04_02.fuori|m}}$ su $12$. **(b)** Sì: l'ACF esce dalle bande solo nei primi ritardi e poi rientra, quindi i residui sembrano stazionari (è una lettura compatibile con la stazionarietà, non una prova formale), in accordo con il test di Engle-Granger della Domanda 8. **(c)** L'ACF decade gradualmente e la PACF ha un solo ritardo fuori banda: si propone un $AR(1)$, $\hat u_t=\varphi\,\hat u_{t-1}+\varepsilon_t$ con $\hat\varphi\approx\hat\rho_1\approx{{a04_02.rho1|m}}$, stazionario perché $|\varphi|<1$. Un MA(${{a04_02.fuori|m}}$), suggerito dall'ACF che si annulla dopo il ritardo ${{a04_02.fuori|m}}$, sarebbe difendibile solo leggendo la PACF come decrescente, mentre qui ha un solo picco; da escludere un random walk, perché l'ACF rientra subito nelle bande, e un AR di ordine alto o un ARMA, perché la dipendenza è poco marcata.
