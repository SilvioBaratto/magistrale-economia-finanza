{{testo:e03_01}}

> [!tip] Richiamo
> Con la dipendente in logaritmo, una variazione $\Delta x$ del regressore dà $\Delta\log(y)=\beta\,\Delta x$, e poiché $\Delta\log(y)\approx\Delta y/y$ la variazione percentuale attesa è circa $100\cdot\beta\,\Delta x$; il valore esatto è $100\,[\exp(\beta\,\Delta x)-1]$ e si dà in una Precisazione. Per decidere su $H_0:\beta=0$ contro $H_1:\beta\neq 0$ si calcola $t=\hat\beta/\widehat{\text{se}}(\hat\beta)$ e lo si confronta con $1{,}96$; equivalentemente si guarda l'intervallo di confidenza al 95\%, $\hat\beta\pm 1{,}96\,\widehat{\text{se}}(\hat\beta)$: se lo zero ne sta fuori si rifiuta.

> [!example] Svolgimento
> **Impostazione.** La (a) chiede un effetto in percentuale su una dipendente in logaritmo; la (b) è un test bilaterale su $\beta_1$.
>
> **(a)** Con $\Delta\text{istr}=1$: $\Delta\%\,\text{salario}\approx 100\times\hat\beta_1 = 100\times {{e03_01.beta|m}} = {{e03_01.pct|m}}\%$. *Precisazione.* Il valore esatto è $100\,[\exp(\hat\beta_1)-1]=100\,[\exp({{e03_01.beta|m}})-1]={{e03_01.esatto|m}}\%$.
>
> **(b)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$. La statistica è $t=\hat\beta_1/\widehat{\text{se}}(\hat\beta_1)={{e03_01.beta|m}}/{{e03_01.se|m}}={{e03_01.t|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\%, $\hat\beta_1\pm 1{,}96\,\widehat{\text{se}}(\hat\beta_1)={{e03_01.beta|m}}\pm 1{,}96\times{{e03_01.se|m}}=[{{e03_01.ic_lo|m}};\,{{e03_01.ic_hi|m}}]$, che non contiene lo zero.

> [!warning] Errore tipico
> Leggere $\hat\beta_1={{e03_01.beta|m}}$ come se fosse già una percentuale. Con la dipendente in logaritmo il coefficiente è una variazione in punti di $\log$: va moltiplicato per $100$.

> [!success] Risposta
> **(a)** Un anno di istruzione in più è associato, in media, a un salario più alto di circa ${{e03_01.pct|m}}\%$, a parità di esperienza (*Precisazione:* ${{e03_01.esatto|m}}\%$ in valore esatto). **(b)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$: $t={{e03_01.t|m}}$, in valore assoluto maggiore di $1{,}96$, quindi al 5\% si rifiuta $H_0$: l'istruzione è significativa.

![Intervallo di confidenza al 95\% per $\beta_1$, $[{{e03_01.ic_lo|m}};\,{{e03_01.ic_hi|m}}]$: lo zero è fuori dall'intervallo.]({{e03_01.fig.ic}}){width=85%}

{{testo:e03_02}}

> [!tip] Richiamo
> Con dipendente e regressore entrambi in logaritmo, $\Delta\log(y)=\beta\,\Delta\log(x)$ e, poiché $\Delta\log(z)\approx\Delta z/z$, si ha $\Delta y/y\approx\beta\,\Delta x/x$: $\beta$ è l'elasticità, il rapporto fra la variazione percentuale di $y$ e quella di $x$. Una variazione di $x$ del $m$ per cento fa variare $y$ di circa $\beta\,m$ per cento; il valore esatto è $100\,[(1+m/100)^{\beta}-1]$ e si dà in una Precisazione. Per decidere su $H_0:\beta=0$ contro $H_1:\beta\neq 0$ si calcola $t=\hat\beta/\widehat{\text{se}}(\hat\beta)$ e lo si confronta con $1{,}96$, oppure si guarda l'intervallo di confidenza al 95\%, $\hat\beta\pm 1{,}96\,\widehat{\text{se}}(\hat\beta)$.

> [!example] Svolgimento
> **Impostazione.** Dipendente e regressore sono in logaritmo: $\hat\beta_1$ si legge come elasticità e la variazione di `nox` entra già in percentuale, senza moltiplicare per $100$.
>
> **(a)** L'elasticità è $\hat\beta_1={{e03_02.beta|m}}$.
>
> **(b)** $\Delta\%\,\text{prezzo}\approx\hat\beta_1\times\Delta\%\,\text{nox}={{e03_02.beta|m}}\times {{e03_02.var|m}}={{e03_02.pct|m}}\%$. *Precisazione.* Il valore esatto è $100\,[(1+{{e03_02.var|m}}/100)^{\hat\beta_1}-1]=100\,[{{e03_02.fatt|m}}^{ {{e03_02.beta|m}} }-1]={{e03_02.esatto|m}}\%$.
>
> **(c)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$. La statistica è $t=\hat\beta_1/\widehat{\text{se}}(\hat\beta_1)={{e03_02.beta|m}}/{{e03_02.se|m}}={{e03_02.t|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\%, $\hat\beta_1\pm 1{,}96\,\widehat{\text{se}}(\hat\beta_1)={{e03_02.beta|m}}\pm 1{,}96\times{{e03_02.se|m}}=[{{e03_02.ic_lo|m}};\,{{e03_02.ic_hi|m}}]$, che non contiene lo zero. La variazione della (b) è circa ${{e03_02.var|m}}\,\beta_1$ per cento: verificare ${{e03_02.var|m}}\,\beta_1=0$ equivale a verificare $\beta_1=0$, quindi anche quella variazione è significativa. Per un intervallo sulla variazione va moltiplicato per ${{e03_02.var|m}}$ anche l'errore standard: ${{e03_02.var|m}}\times[{{e03_02.ic_lo|m}};\,{{e03_02.ic_hi|m}}]=[{{e03_02.ic_pct_lo|m}};\,{{e03_02.ic_pct_hi|m}}]$ per cento.
>
> **(d)** La variazione del prezzo per $+{{e03_02.var|m}}\%$ di `nox` è circa ${{e03_02.var|m}}\,\beta_1$ per cento, e «riduce di più del ${{e03_02.soglia|m}}\%$» è ${{e03_02.var|m}}\,\beta_1<-{{e03_02.soglia|m}}$, cioè $\beta_1<{{e03_02.b_soglia|m}}$. L'affermazione va in $H_1$ e l'uguaglianza in $H_0$: $H_0:\beta_1\geq{{e03_02.b_soglia|m}}$ contro $H_1:\beta_1<{{e03_02.b_soglia|m}}$. La statistica è $t=\bigl({{e03_02.beta|m}}-({{e03_02.b_soglia|m}})\bigr)/{{e03_02.se|m}}={{e03_02.t_soglia|m}}$, maggiore di $-1{,}645$: al 5\% non si rifiuta $H_0$. La stima puntuale (${{e03_02.pct|m}}\%$) va oltre la soglia, ma non in modo significativo. *Precisazione.* Con la via esatta l'affermazione è $(1+{{e03_02.var|m}}/100)^{\beta_1}-1<-{{e03_02.soglia|m}}/100$, cioè $\beta_1<\log({{e03_02.fatt_soglia|m}})/\log({{e03_02.fatt|m}})={{e03_02.b_soglia_es|m}}$: $t=\bigl({{e03_02.beta|m}}-({{e03_02.b_soglia_es|m}})\bigr)/{{e03_02.se|m}}={{e03_02.t_soglia_es|m}}$, e la conclusione non cambia.

> [!warning] Errore tipico
> Moltiplicare $\hat\beta_1$ per $100$, come si fa con un regressore in livello: con dipendente e regressore entrambi in logaritmo $\hat\beta_1$ è già il rapporto fra le due variazioni percentuali, e la variazione di `nox` del ${{e03_02.var|m}}\%$ si moltiplica per $\hat\beta_1$. L'approssimazione regge per variazioni piccole, come qui (la Precisazione lo mostra); per un raddoppio di `nox` non reggerebbe. Per la (d): concludere dalla sola stima, che va oltre la soglia, senza fare il test, oppure mettere l'affermazione in $H_0$.

> [!success] Risposta
> **(a)** L'elasticità del prezzo rispetto all'inquinamento è ${{e03_02.el|m}}$: ad ogni aumento dell'1\% di `nox` il prezzo atteso varia di circa ${{e03_02.el|m}}\%$, a parità di tutte le altre condizioni. **(b)** Con `nox` $+{{e03_02.var|m}}\%$ il prezzo varia di circa ${{e03_02.pct|m}}\%$ (*Precisazione:* ${{e03_02.esatto|m}}\%$ in valore esatto). **(c)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$: $t={{e03_02.t|m}}$, in valore assoluto maggiore di $1{,}96$, quindi al 5\% si rifiuta $H_0$: l'effetto è significativo. Lo è quindi anche la variazione della (b), che vale ${{e03_02.var|m}}\,\beta_1$. **(d)** No. $H_0:\beta_1\geq{{e03_02.b_soglia|m}}$ contro $H_1:\beta_1<{{e03_02.b_soglia|m}}$: $t={{e03_02.t_soglia|m}}$, maggiore di $-1{,}645$, quindi al 5\% non si rifiuta $H_0$. La stima (${{e03_02.pct|m}}\%$) supera la soglia, ma i dati non permettono di affermare che la riduzione sia di più del ${{e03_02.soglia|m}}\%$; il mancato rifiuto non prova neppure il contrario (via esatta: $t={{e03_02.t_soglia_es|m}}$, stessa conclusione).

![Variazione percentuale attesa del prezzo al variare di `nox`: retta di pendenza $\hat\beta_1={{e03_02.el|m}}$ con banda al 95\%. Per $+{{e03_02.var|m}}\%$ di `nox` il prezzo varia di ${{e03_02.pct|m}}\%$.]({{e03_02.fig.effetto}}){width=85%}

{{testo:e03_03}}

> [!tip] Richiamo
> Per lo stimatore di $\beta_j$ vale $\widehat{\text{Var}}(\hat\beta_j)=\dfrac{\hat\sigma^2}{\sum_i(x_{ij}-\bar x_j)^2}\cdot\dfrac{1}{1-R_j^2}$ e il secondo fattore è il $\text{VIF}_j$. Rispetto al caso di regressori indipendenti ($R_j^2=0$) la varianza è moltiplicata per il VIF e l'errore standard per $\sqrt{\text{VIF}_j}$. Con un VIF maggiore di $10$ (il docente dice 10 o 12, regola empirica) si parla di quasi-collinearità; il VIF si legge dalla tabella del software. La quasi-collinearità non distorce gli stimatori: ne gonfia soltanto gli errori standard e abbassa le statistiche $t$. Un VIF alto spiega perché una stima è imprecisa, ma da solo non basta ad affermare che la non significatività sia causata dalla collinearità: la stima potrebbe essere imprecisa anche per un effetto realmente piccolo.

> [!example] Svolgimento
> **Impostazione.** La (a) è un confronto di ogni VIF con la soglia $10$; la (b) è la radice quadrata del VIF di `reddito`; la (c) incrocia il VIF con la significatività del coefficiente.
>
> **(a)** Dalla tabella, i VIF di `reddito` (${{e03_03.vif|m}}$) e di `sq_reddito` (${{e03_03.vif_sq|m}}$) superano $10$; tutti gli altri stanno sotto soglia, il più alto è ${{e03_03.resto|m}}$. I regressori sopra soglia sono ${{e03_03.conta}}$.
>
> **(b)** $\sqrt{\text{VIF}}=\sqrt{{{e03_03.vif|m}}}={{e03_03.fattore|m}}$: l'errore standard di $\hat\beta_1$ è circa ${{e03_03.fattore|m}}$ volte quello che si avrebbe con regressori indipendenti.
>
> **(c)** Il coefficiente di `reddito` ha $t={{e03_03.t|m}}$, in valore assoluto minore di $1{,}96$: non è significativo. Il suo VIF supera $10$, quindi la collinearità riduce la precisione di $\hat\beta_1$. Il VIF da solo non permette però di affermare che la non significatività sia causata dalla collinearità. Qui la collinearità è strutturale (`reddito` e `sq_reddito`) e $\beta_1$ misura l'effetto marginale in $\text{reddito}=0$: la sua $t$ non giudica la rilevanza del reddito, che si giudica con $H_0:\beta_1=0$ e $\beta_2=0$ contro $H_1:$ almeno uno diverso da zero (test $F$), che con questa tabella si formula ma non si calcola.

> [!warning] Errore tipico
> Rispondere ${{e03_03.vif|m}}$ volte, cioè il VIF stesso: il VIF moltiplica la varianza, e l'errore standard ne è la radice. Un altro errore è dedurre dal VIF alto che le stime siano distorte: la quasi-collinearità gonfia la varianza, non crea distorsione. Il VIF alto fra $x$ e $x^2$ è strutturale (centrando $x$ scompare, senza cambiare adattamento né effetti marginali), e la $t$ di $\beta_1$ verifica l'effetto marginale in $\text{reddito}=0$, non la rilevanza del reddito.

> [!success] Risposta
> **(a)** Due regressori hanno un VIF superiore a $10$: `reddito` e `sq_reddito`, com'è naturale perché la seconda è il quadrato della prima. **(b)** L'errore standard di `reddito` è gonfiato di circa ${{e03_03.fattore|m}}$ volte. **(c)** In parte. Il VIF di `reddito` (${{e03_03.vif|m}}$) indica un errore standard circa ${{e03_03.fattore|m}}$ volte quello con regressori incorrelati: la collinearità riduce la precisione. Il VIF da solo non permette però di affermare che la non significatività sia causata dalla collinearità. Qui la collinearità è strutturale (`reddito` e `sq_reddito`) e $\beta_1$ misura l'effetto marginale in $\text{reddito}=0$. La rilevanza del reddito si giudica con $H_0:\beta_1=0$ e $\beta_2=0$ contro $H_1:$ almeno uno diverso da zero (test $F$), che con questa tabella si formula ma non si calcola.

![VIF di ogni regressore con la soglia $10$ (a sinistra) e fattore $\sqrt{\text{VIF}}$ di aumento dell'errore standard (a destra): in rosso i due regressori sopra soglia.]({{e03_03.fig.vif}}){width=85%}

{{testo:e03_04}}

> [!tip] Richiamo
> Con la dipendente in logaritmo $\Delta y/y\approx\beta\,\Delta x$, quindi $\Delta\%\,y\approx 100\,\beta\,\Delta x$ (il valore esatto è $100\,[\exp(\beta\,\Delta x)-1]$ e si dà in una Precisazione): l'effetto è una variazione relativa, non un importo. Per ottenere $\Delta x$ data una variazione relativa si inverte la formula, $\Delta x=(\Delta y/y)/\beta$ (esatto: $\Delta x=\log(1+\Delta y/y)/\beta$, con il logaritmo naturale). Per una dummy $\Delta x=1$ e la variazione percentuale è $100\,\beta$. Un importo in dollari si ottiene moltiplicando per il salario di partenza, $\Delta y\approx\beta\,y_0$ (esatto: $y_0\,[\exp(\beta)-1]$), e quindi dipende da $y_0$. Un'affermazione «di $X$ dollari» in più è un valore preciso, quindi il test è bilaterale: $H_0:\beta\,y_0=X$ equivale a $H_0:\beta=X/y_0$, con $t=(\hat\beta-X/y_0)/\widehat{\text{se}}(\hat\beta)$. Se $y_0$ non è noto il test non si può impostare. Un'affermazione «almeno il $s$ per cento» per $\Delta x$ unità è una disuguaglianza: va in $H_1$ e l'uguaglianza resta in $H_0$. Con la via approssimata $H_0:\beta\,\Delta x\leq s/100$ contro $H_1:\beta\,\Delta x>s/100$; con quella esatta la soglia diventa $\log(1+s/100)$, con il logaritmo naturale. La $t$ si confronta con $1{,}645$.

> [!example] Svolgimento
> **Impostazione.** La (a) inverte l'effetto marginale di `istr`; la (b) legge la dummy come percentuale; la (c) e la (d) portano la percentuale in dollari; la (e) chiede se il test è possibile senza il salario di partenza.
>
> **(a)** Si cerca $\Delta\text{istr}$ tale che $\Delta\text{salario}/\text{salario}={{e03_04.obiettivo|m}}/100$: $\Delta\text{istr}=\dfrac{ {{e03_04.obiettivo|m}}/100 }{ \hat\beta_1 }=\dfrac{ {{e03_04.obiettivo|m}}/100 }{ {{e03_04.b1|m}} }={{e03_04.anni|m}}$ anni. *Precisazione.* Con la via esatta $\Delta\text{istr}=\log({{e03_04.fatt_ob|m}})/\hat\beta_1=\log({{e03_04.fatt_ob|m}})/{{e03_04.b1|m}}={{e03_04.anni_esatti|m}}$ anni.
>
> **(b)** Per `sposato` $\Delta x=1$: $100\times\hat\beta_3=100\times{{e03_04.b3|m}}={{e03_04.pct|m}}\%$. *Precisazione.* Il valore esatto è $100\,[\exp(\hat\beta_3)-1]=100\,[\exp({{e03_04.b3|m}})-1]={{e03_04.pct_esatto|m}}\%$.
>
> **(c)** $\Delta\text{salario}\approx\hat\beta_3\times w_0={{e03_04.b3|m}}\times{{e03_04.w0|m}}={{e03_04.dollari|m}}$ dollari al mese. *Precisazione.* Il valore esatto è $w_0\,[\exp(\hat\beta_3)-1]={{e03_04.w0|m}}\times[\exp({{e03_04.b3|m}})-1]={{e03_04.dollari_esatto|m}}$ dollari.
>
> **(d)** Con $w_0={{e03_04.w0|m}}$ il test è possibile. L'affermazione equivale a $\beta_3\,w_0={{e03_04.riv|m}}$, cioè $\beta_3={{e03_04.riv|m}}/{{e03_04.w0|m}}={{e03_04.beta_riv|m}}$: $H_0:\beta_3={{e03_04.beta_riv|m}}$ contro $H_1:\beta_3\neq{{e03_04.beta_riv|m}}$. La statistica è $t=({{e03_04.b3|m}}-{{e03_04.beta_riv|m}})/{{e03_04.se3|m}}={{e03_04.t_riv|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\% per l'effetto in dollari, $\bigl(\hat\beta_3\pm 1{,}96\,\widehat{\text{se}}(\hat\beta_3)\bigr)\times w_0=[{{e03_04.ic_lo|m}};\,{{e03_04.ic_hi|m}}]$, che non contiene ${{e03_04.riv|m}}$. *Precisazione.* Se si interpreta l'aumento esattamente, ${{e03_04.riv|m}}/{{e03_04.w0|m}}={{e03_04.beta_riv|m}}$ è un aumento relativo del salario e l'ipotesi diventa $H_0:\exp(\beta_3)-1={{e03_04.beta_riv|m}}$, cioè $H_0:\beta_3=\log({{e03_04.fatt|m}})={{e03_04.beta_esatto|m}}$: $t=({{e03_04.b3|m}}-{{e03_04.beta_esatto|m}})/{{e03_04.se3|m}}={{e03_04.t_esatto|m}}$, e la conclusione non cambia.
>
> **(e)** Senza il salario $w_0$ del single il differenziale in dollari non si esprime con $\beta_3$: vale circa $\beta_3\,w_0$ e dipende da $w_0$, quindi $H_0:\beta_3\,w_0={{e03_04.riv|m}}$ non diventa un'ipotesi sul parametro e il test non si può impostare.
>
> **(f)** Due anni in più danno $\Delta\log(\text{salario})=2\beta_1$, cioè circa $100\times 2\times{{e03_04.b1|m}}={{e03_04.pct2|m}}\%$: la stima supera il ${{e03_04.soglia_pct|m}}\%$, ma va verificato che lo superi in modo significativo. «Almeno il ${{e03_04.soglia_pct|m}}\%$» è $2\beta_1\geq{{e03_04.soglia_pct|m}}/100$, cioè $\beta_1\geq{{e03_04.soglia_a|m}}$; l'affermazione va in $H_1$: $H_0:\beta_1\leq{{e03_04.soglia_a|m}}$ contro $H_1:\beta_1>{{e03_04.soglia_a|m}}$. La statistica è $t=({{e03_04.b1|m}}-{{e03_04.soglia_a|m}})/{{e03_04.se1|m}}={{e03_04.t_soglia|m}}$, maggiore di $1{,}645$: al 5\% si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\% per $\beta_1$, $[{{e03_04.ic1_lo|m}};\,{{e03_04.ic1_hi|m}}]$, che sta tutto sopra ${{e03_04.soglia_a|m}}$.
>
> **(g)** Con la via esatta la soglia è $\log({{e03_04.fatt_soglia|m}})$: $H_0:2\beta_1\leq\log({{e03_04.fatt_soglia|m}})$ contro $H_1:2\beta_1>\log({{e03_04.fatt_soglia|m}})$, cioè $H_0:\beta_1\leq{{e03_04.soglia_es|m}}$ contro $H_1:\beta_1>{{e03_04.soglia_es|m}}$. La statistica è $t=({{e03_04.b1|m}}-{{e03_04.soglia_es|m}})/{{e03_04.se1|m}}={{e03_04.t_soglia_es|m}}$, maggiore di $1{,}645$: al 5\% si rifiuta $H_0$. La variazione esatta stimata è $100\,[\exp(2\hat\beta_1)-1]={{e03_04.pct2_es|m}}\%$. Qui le due vie concordano; con soglie e variazioni grandi possono dividersi, come nell'appello del 13/06/2024 (D5), e allora si riportano entrambe.

> [!warning] Errore tipico
> Leggere ${{e03_04.b3|m}}$ o ${{e03_04.pct|m}}$ come dollari. Con la dipendente in logaritmo il coefficiente della dummy è una variazione relativa del salario e diventa un importo in dollari solo moltiplicandolo per il salario di partenza. Per lo stesso motivo non si può confrontare l'affermazione in dollari direttamente con $\hat\beta_3$, e senza il salario di partenza non si può confrontarla affatto. Per la (f) e la (g): concludere dalla sola stima (${{e03_04.pct2|m}}\%$ è più del ${{e03_04.soglia_pct|m}}\%$) senza il test, mettere l'uguaglianza in $H_1$, oppure calcolare la soglia esatta con il logaritmo in base 10: il logaritmo è naturale.

> [!success] Risposta
> **(a)** Servono circa ${{e03_04.anni|m}}$ anni di istruzione in più, a parità di tutte le altre condizioni (*Precisazione:* ${{e03_04.anni_esatti|m}}$ anni in valore esatto). **(b)** Uno sposato guadagna in media circa ${{e03_04.pct|m}}\%$ in più di un single con le stesse altre caratteristiche (*Precisazione:* ${{e03_04.pct_esatto|m}}\%$ in valore esatto). **(c)** Su un salario di ${{e03_04.w0|m}}$ dollari sono circa ${{e03_04.dollari|m}}$ dollari al mese (*Precisazione:* ${{e03_04.dollari_esatto|m}}$ dollari in valore esatto). **(d)** $H_0:\beta_3={{e03_04.beta_riv|m}}$ contro $H_1:\beta_3\neq{{e03_04.beta_riv|m}}$: $t={{e03_04.t_riv|m}}$, in valore assoluto maggiore di $1{,}96$, quindi al 5\% si rifiuta $H_0$: l'affermazione non è compatibile con i dati (l'intervallo di confidenza al 95\% per la differenza è $[{{e03_04.ic_lo|m}};\,{{e03_04.ic_hi|m}}]$ dollari; con la soglia esatta $t={{e03_04.t_esatto|m}}$ e la conclusione è la stessa). **(e)** Non è possibile: la differenza in dollari dipende dal salario del single, che non è dato, e senza di esso non si può impostare il test. **(f)** $H_0:\beta_1\leq{{e03_04.soglia_a|m}}$ contro $H_1:\beta_1>{{e03_04.soglia_a|m}}$: $t={{e03_04.t_soglia|m}}$, maggiore di $1{,}645$, quindi al 5\% si rifiuta $H_0$: due anni di istruzione in più fanno crescere il salario atteso di almeno il ${{e03_04.soglia_pct|m}}\%$, a parità di tutte le altre condizioni (stima circa ${{e03_04.pct2|m}}\%$). **(g)** Con la via esatta $H_0:2\beta_1\leq\log({{e03_04.fatt_soglia|m}})$ contro $H_1:2\beta_1>\log({{e03_04.fatt_soglia|m}})$: $t={{e03_04.t_soglia_es|m}}$, si rifiuta $H_0$ e la conclusione non cambia (variazione esatta stimata ${{e03_04.pct2_es|m}}\%$).

![Sopra: variazione percentuale attesa del salario al crescere dell'istruzione; l'obiettivo del ${{e03_04.obiettivo|m}}\%$ si raggiunge con ${{e03_04.anni|m}}$ anni in più. Sotto: intervallo di confidenza al 95\% per la differenza in dollari fra sposato e single, con l'affermazione di ${{e03_04.riv|m}}$ dollari fuori dall'intervallo.]({{e03_04.fig.effetto}}){width=85%}

{{testo:e03_05}}

> [!tip] Richiamo
> Con la dipendente in livello e un regressore in logaritmo, $\Delta y=\beta\,\Delta\log(x)$ e, siccome $\Delta\log(x)\approx\Delta x/x$, si ha $\Delta y\approx\beta\,(\Delta x/x)$. Un aumento relativo del reddito del $m$ per cento ($\Delta x/x=m/100$) fa variare $y$ di $\beta\,m/100$ unità di misura di $y$: non è una percentuale di $y$, e non dipende dal livello di partenza di $x$. Il valore esatto è $\Delta y=\beta\,\log(1+m/100)$ e, invertendo, $\Delta x/x=\exp(\Delta y/\beta)-1$: si dà in una Precisazione. Per decidere su $H_0:\beta=0$ contro $H_1:\beta\neq 0$ si calcola $t=\hat\beta/\widehat{\text{se}}(\hat\beta)$ e lo si confronta con $1{,}96$, oppure si guarda l'intervallo di confidenza al 95\%, $\hat\beta\pm 1{,}96\,\widehat{\text{se}}(\hat\beta)$.

> [!example] Svolgimento
> **Impostazione.** `rich` è in livello (migliaia di dollari) e `red` entra in logaritmo: $\hat\beta_1$ è in migliaia di dollari per unità di $\log(\text{red})$.
>
> **(a)** $\Delta\text{rich}\approx\hat\beta_1\times\dfrac{ {{e03_05.var|m}} }{100}={{e03_05.beta|m}}\times\dfrac{ {{e03_05.var|m}} }{100}={{e03_05.migliaia|m}}$ migliaia di dollari, cioè ${{e03_05.dollari|m}}$ dollari.
>
> **(b)** Da $\Delta\text{rich}=\hat\beta_1\,\Delta\text{red}/\text{red}$ si ha $\Delta\text{red}/\text{red}=\Delta\text{rich}/\hat\beta_1$, con $\Delta\text{rich}$ in migliaia di dollari: $\Delta\%\,\text{red}=100\times\dfrac{ {{e03_05.obiettivo|m}}/{{e03_05.scala|m}} }{ {{e03_05.beta|m}} }={{e03_05.pct|m}}\%$. *Precisazione.* Il valore esatto è $100\,[\exp(\Delta\text{rich}/\hat\beta_1)-1]=100\,[\exp(({{e03_05.obiettivo|m}}/{{e03_05.scala|m}})/{{e03_05.beta|m}})-1]={{e03_05.pct_esatto|m}}\%$.
>
> **(c)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$. La statistica è $t=\hat\beta_1/\widehat{\text{se}}(\hat\beta_1)={{e03_05.beta|m}}/{{e03_05.se|m}}={{e03_05.t|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\%, ${{e03_05.beta|m}}\pm 1{,}96\times{{e03_05.se|m}}=[{{e03_05.ic_lo|m}};\,{{e03_05.ic_hi|m}}]$, che non contiene lo zero.
>
> **(d)** La variazione attesa $\hat\beta_1\,\Delta\text{red}/\text{red}$ dipende solo dalla variazione relativa del reddito, non dal suo livello: per un aumento del ${{e03_05.var|m}}\%$ è ${{e03_05.migliaia|m}}$ migliaia di dollari sia con reddito ${{e03_05.ra|m}}$ sia con reddito ${{e03_05.rb|m}}$.

> [!warning] Errore tipico
> Leggere $\hat\beta_1={{e03_05.beta|m}}$ come una variazione percentuale della ricchezza, o moltiplicarlo per $100$, come si fa quando la dipendente è in logaritmo. Qui la dipendente è in livello: $\hat\beta_1$ è in migliaia di dollari e per una variazione relativa del reddito va diviso per $100$. Un altro errore è dimenticare di convertire le migliaia in dollari.

> [!success] Risposta
> **(a)** Con il reddito $+{{e03_05.var|m}}\%$ la ricchezza attesa aumenta di circa ${{e03_05.dollari|m}}$ dollari, a parità di tutte le altre condizioni. **(b)** Per ${{e03_05.obiettivo|m}}$ dollari in più il reddito deve crescere di circa il ${{e03_05.pct|m}}\%$ (*Precisazione:* ${{e03_05.pct_esatto|m}}\%$ in valore esatto). **(c)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$: $t={{e03_05.t|m}}$, in valore assoluto maggiore di $1{,}96$, quindi al 5\% si rifiuta $H_0$: il reddito è significativo. **(d)** Sì: a parità di variazione relativa del reddito, la variazione attesa di ricchezza è la stessa per i due redditi, perché dipende solo da $\beta_1\,\Delta\text{red}/\text{red}$.

![Ricchezza attesa in funzione del reddito, a età fissata: un aumento del ${{e03_05.var|m}}\%$ aggiunge circa ${{e03_05.migliaia|m}}$ migliaia di dollari sia partendo da ${{e03_05.ra|m}}$ sia da ${{e03_05.rb|m}}$.]({{e03_05.fig.curva}}){width=85%}

{{testo:e03_06}}

> [!tip] Richiamo
> Quando compaiono $x$ e $x^2$ l'effetto di $x$ dipende dal livello a cui lo si valuta. Da $\Delta\log(y)=\beta_2\,\Delta x+\beta_3\,\Delta(x^2)$ e $\Delta(x^2)\approx 2x\,\Delta x$ si ottiene l'effetto marginale $\Delta\log(y)\approx(\beta_2+2\beta_3 x)\,\Delta x$, in percentuale $100\,(\beta_2+2\beta_3 x)$. Si annulla in $x^*=-\beta_2/(2\beta_3)$. Con $\beta_3<0$ la derivata seconda $2\beta_3$ è negativa, la parabola è concava e $x^*$ è un massimo: l'effetto è positivo prima di $x^*$ e negativo dopo. Il massimo ha senso se cade nell'intervallo di esperienza osservato.

> [!example] Svolgimento
> **Impostazione.** La (a) è un test su $\beta_3$; la (b) valuta l'effetto marginale in un punto; la (c) cerca il punto in cui l'effetto marginale si annulla e verifica che sia un massimo.
>
> **(a)** $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$. Il rapporto $t$ vale ${{e03_06.t3|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$.
>
> **(b)** $100\,(\hat\beta_2+2\hat\beta_3\,x_0)=100\times\bigl({{e03_06.b2|m}}+2\times({{e03_06.b3|m}})\times{{e03_06.x0|m}}\bigr)={{e03_06.eff|m}}\%$.
>
> **(c)** $x^*=-\hat\beta_2/(2\hat\beta_3)=-{{e03_06.b2|m}}\,/\,\bigl(2\times({{e03_06.b3|m}})\bigr)={{e03_06.punto|m}}$ anni. La derivata seconda $2\hat\beta_3={{e03_06.derivata2|m}}$ è negativa: la parabola è concava e $x^*$ è un massimo. Il punto sta dentro l'intervallo osservato, da ${{e03_06.emin|m}}$ a ${{e03_06.emax|m}}$ anni. È una stima del punto di massimo, ottenuta con le stime al posto dei parametri: non è il vero massimo della popolazione.

> [!warning] Errore tipico
> Interpretare $\hat\beta_2$ da solo come effetto dell'esperienza: con il termine al quadrato nel modello l'effetto è $\hat\beta_2+2\hat\beta_3\,x$ e cambia con $x$. Un altro errore è fermarsi all'annullamento dell'effetto marginale senza verificare, con la derivata seconda, che sia un massimo e senza controllare che $x^*$ stia nell'intervallo di esperienza osservato: fuori da quell'intervallo è un'estrapolazione.

> [!success] Risposta
> **(a)** $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$: $t={{e03_06.t3|m}}$, quindi al 5\% si rifiuta $H_0$: la relazione non è lineare. **(b)** Con ${{e03_06.x0}}$ anni di esperienza l'effetto marginale è di circa ${{e03_06.eff|m}}\%$: un anno in più di esperienza è associato a un salario più alto di circa ${{e03_06.eff|m}}\%$, a parità di tutte le altre condizioni. **(c)** Il salario atteso è massimo a circa ${{e03_06.punto|m}}$ anni di esperienza: la derivata seconda $2\hat\beta_3={{e03_06.derivata2|m}}$ è negativa e il punto sta nel supporto del campione. Prima di ${{e03_06.punto|m}}$ anni il salario atteso cresce con l'esperienza, poi decresce. Il punto è una stima, non il vero massimo della popolazione.

![Effetto marginale dell'esperienza: positivo fino a ${{e03_06.punto|m}}$ anni, poi negativo.]({{e03_06.fig.effetto}}){width=85%}

{{testo:e03_07}}

> [!tip] Richiamo
> Se il modello completo ha $x_1$ e $x_2$ e si omette $x_2$, la stima di $\beta_1$ nel modello ristretto è $\tilde\beta_1=\hat\beta_1+\hat\beta_2\,\hat\delta_1$, dove $\hat\delta_1$ è il coefficiente di $x_1$ nella regressione di $x_2$ sui regressori inclusi. La distorsione c'è soltanto se valgono **entrambe** le condizioni: $x_2$ conta ($\beta_2\neq 0$) e $x_2$ è correlata con $x_1$ ($\delta_1\neq 0$). Se ne manca una, omettere $x_2$ non distorce la stima di $\beta_1$. Il mancato rifiuto di $H_0:\delta_1=0$ non prova che $\delta_1$ sia nullo: dice che i dati non lo distinguono da zero.

> [!example] Svolgimento
> **Impostazione.** Si controllano le due condizioni, una nel Modello 2 e una nella regressione ausiliaria.
>
> **(a)** $100\times(\tilde\beta_1-\hat\beta_1)=100\times({{e03_07.b1_ristretto|m}}-{{e03_07.b1_completo|m}})={{e03_07.a|m}}$ punti percentuali: la stima quasi non si muove.
>
> **(b)** $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$. Nel Modello 2 il rapporto $t$ di `ore` vale ${{e03_07.t_ore|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$, quindi `ore` conta.
>
> **(c)** $H_0:\delta_1=0$ contro $H_1:\delta_1\neq 0$. Nella regressione ausiliaria $\hat\delta_1={{e03_07.delta|m}}$ con $t={{e03_07.t_delta|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$, quindi non c'è evidenza di correlazione (parziale) fra `ore` e `istr`; il mancato rifiuto non prova che $\delta_1$ sia nullo.
>
> **(d)** Una delle due condizioni non risulta soddisfatta. Come verifica, $100\,\hat\beta_3\,\hat\delta_1=100\times{{e03_07.b_ore|m}}\times({{e03_07.delta|m}})={{e03_07.c|m}}$ punti percentuali, uguale alla differenza in (a): la distorsione stimata è piccola.

> [!warning] Errore tipico
> Concludere per la distorsione solo perché la variabile omessa è significativa nel Modello 2. Serve anche che sia correlata con il regressore incluso: se non lo è, il Modello 1 lascia `ore` nell'errore ma l'errore resta incorrelato con `istr`, e la stima del rendimento dell'istruzione cambia di poco. L'errore opposto è concludere, dal mancato rifiuto di $H_0:\delta_1=0$, che la correlazione sia assente: si può dire solo che non c'è evidenza di distorsione.

> [!success] Risposta
> **(a)** $100\,(\tilde\beta_1-\hat\beta_1)={{e03_07.a|m}}$ punti percentuali: la stima del rendimento dell'istruzione quasi non cambia. **(b)** $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$: $t={{e03_07.t_ore|m}}$, quindi al 5\% si rifiuta $H_0$: `ore` è rilevante per il salario. **(c)** $H_0:\delta_1=0$ contro $H_1:\delta_1\neq 0$: $t={{e03_07.t_delta|m}}$, quindi al 5\% non si rifiuta $H_0$: non c'è evidenza di correlazione (parziale) fra `ore` e `istr`, ma il mancato rifiuto non prova che $\delta_1$ sia nullo. **(d)** No, non possiamo affermarlo: il Modello 1 omette una variabile rilevante, ma non c'è evidenza di correlazione fra `ore` e `istr`, quindi non c'è evidenza di distorsione da variabile omessa su $\hat\beta_1$. Il mancato rifiuto non prova l'assenza di distorsione; la stima di $\beta_1$ cambia comunque di soli ${{e03_07.a|m}}$ punti percentuali.

![Coefficiente dell'istruzione, con intervallo al 95\%: nei due modelli i punti e gli intervalli sono quasi sovrapposti.]({{e03_07.fig.confronto}}){width=85%}

{{testo:e03_08}}

> [!tip] Richiamo
> Se si osserva $x^*=x+u$, con $u$ incorrelato con $x$ e con $\epsilon$, il modello $y=\alpha+\gamma\,x+\epsilon$ diventa $y=\alpha+\gamma\,x^*+\epsilon^*$ con $\epsilon^*=\epsilon-\gamma\,u$. Allora $\text{Cov}(x^*,\epsilon^*)=\text{Cov}(x+u,\,\epsilon-\gamma u)=-\gamma\,\text{Var}(u)\neq 0$: il regressore è endogeno anche se $u$ ha media nulla. Lo stimatore OLS converge a $\text{Cov}(x^*,y)/\text{Var}(x^*)=\gamma\,\text{Var}(x)/\bigl(\text{Var}(x)+\text{Var}(u)\bigr)$: la stima è attenuata verso zero e non è consistente.

> [!example] Svolgimento
> **Impostazione.** Si calcolano il fattore di attenuazione, il limite della stima e la covarianza che genera l'endogeneità, poi si confronta il limite con la tabella.
>
> **(a)** $\lambda=\dfrac{ {{e03_08.sx2|m}} }{ {{e03_08.sx2|m}}+{{e03_08.su2|m}} }={{e03_08.lam|m}}$.
>
> **(b)** Il limite è $\gamma\lambda={{e03_08.gamma|m}}\times{{e03_08.lam|m}}={{e03_08.limite|m}}$. La stima della tabella, ${{e03_08.b|m}}$, è molto più vicina a questo valore che a $\gamma$. Il limite si ricava sostituendo $y=\alpha+\gamma\,x^*+\epsilon^*$ nello stimatore: $\hat\gamma=\dfrac{\sum_i(x^*_i-\bar x^*)\,y_i}{\sum_i(x^*_i-\bar x^*)^2}=\gamma+\dfrac{\sum_i(x^*_i-\bar x^*)\,\epsilon^*_i}{\sum_i(x^*_i-\bar x^*)^2}$. Il secondo termine non si annulla al crescere di $n$: converge a $\text{Cov}(x^*,\epsilon^*)/\text{Var}(x^*)=-\gamma\,\text{Var}(u)/\bigl(\text{Var}(x)+\text{Var}(u)\bigr)=-{{e03_08.gamma|m}}\times{{e03_08.su2|m}}/({{e03_08.sx2|m}}+{{e03_08.su2|m}})={{e03_08.dist|m}}$, quindi $\hat\gamma$ converge a ${{e03_08.gamma|m}}+({{e03_08.dist|m}})={{e03_08.limite|m}}$.
>
> **(c)** $\text{Cov}(x^*,\epsilon^*)=-\gamma\,\text{Var}(u)=-{{e03_08.gamma|m}}\times{{e03_08.su2|m}}={{e03_08.cov|m}}$.
>
> **(d)** L'intervallo di confidenza al 95\% per il coefficiente di `red_dich` è $\hat\beta\pm 1{,}96\,\widehat{\text{se}}(\hat\beta)={{e03_08.b|m}}\pm 1{,}96\times{{e03_08.se|m}}=[{{e03_08.ic_lo|m}};\,{{e03_08.ic_hi|m}}]$ e $\gamma={{e03_08.gamma|m}}$ ne è fuori.
>
> **(e)** Nel modello scritto con $x^*$ l'errore $\epsilon^*=\epsilon-\gamma u$ contiene $u$, e $u$ è una parte di $x^*=x+u$: regressore ed errore sono correlati, anche se $u$ ha media nulla e non è correlato con $x$.
>
> **(f)** Che $x^*$ sia una misura non distorta di $x$ non evita il problema: l'errore di misura genera endogeneità (punto (c)). Di conseguenza lo stimatore OLS di $\gamma$ è distorto e non consistente: nel caso classico è attenuato verso zero e converge a $\gamma\lambda={{e03_08.limite|m}}$, non a $\gamma={{e03_08.gamma|m}}$, e la distorsione non scompare con $n$ grande. Se il modello avesse altri regressori correlati con $x$, anche i loro coefficienti potrebbero essere alterati.
>
> **(g)** No. Con $y^*=y+v$ il modello diventa $y^*=\alpha+\gamma\,x+(\epsilon+v)$: l'errore di misura finisce nell'errore del modello, che resta incorrelato con il regressore, quindi la stima di $\gamma$ non è distorta. Cresce soltanto la varianza dell'errore, e con essa gli errori standard. È la differenza con la (f): l'errore di misura sulla $y$ costa precisione, quello sulla $x$ crea endogeneità.

> [!warning] Errore tipico
> Ritenere innocuo l'errore di misura perché ha media zero. Contano la correlazione fra il regressore osservato e l'errore, non la media di $u$: $x^*$ contiene $u$. Un altro errore è pensare che la distorsione sparisca aumentando $n$: è una non consistenza, la stima converge a $\gamma\lambda$ e non a $\gamma$. Per la (g) l'errore opposto: credere che anche l'errore di misura sui consumi distorca la stima, mentre ne aumenta soltanto gli errori standard.

> [!success] Risposta
> **(a)** $\lambda={{e03_08.lam|m}}$. **(b)** Il coefficiente di `red_dich` converge a $\gamma\lambda={{e03_08.limite|m}}$, non a $\gamma={{e03_08.gamma|m}}$: la stima è attenuata. **(c)** $\text{Cov}(x^*,\epsilon^*)={{e03_08.cov|m}}$. **(d)** No: l'intervallo di confidenza al 95\% non contiene il valore vero, quindi al 5\% la stima non è compatibile con $\gamma$. **(e)** Il regressore osservato contiene l'errore di misura, che finisce anche nell'errore del modello: è endogeno, e gli stimatori OLS sono distorti e non consistenti. **(f)** Anche se la misura è non distorta, l'errore di misura genera endogeneità: la stima OLS di $\gamma$ è distorta e inconsistente, nel caso classico attenuata verso zero (converge a ${{e03_08.limite|m}}$ invece di ${{e03_08.gamma|m}}$), e la distorsione non sparisce con $n$ grande. **(g)** No: un errore di misura sulla variabile dipendente entra nell'errore del modello e resta incorrelato con $x$, quindi non distorce la stima di $\gamma$; aumenta solo gli errori standard.

![Consumi contro reddito vero e contro reddito dichiarato, con le due rette stimate: l'errore di misura appiattisce la pendenza.]({{e03_08.fig.rette}}){width=85%}

{{testo:e03_09}}

> [!tip] Richiamo
> Il teorema di Frisch-Waugh-Lovell dice che $\hat\beta_1$ della regressione multipla di $y$ su $x_1$ e $x_2$ si ottiene in tre passi: (1) si regredisce $x_1$ su $x_2$ e si prendono i residui $u_1$; (2) si regredisce $y$ su $x_2$ e si prendono i residui $u_y$; (3) si regredisce $u_y$ su $u_1$. La pendenza del passo (3) coincide con $\hat\beta_1$: è l'associazione fra $y$ e la parte di $x_1$ non spiegata da $x_2$. Il VIF di $x_1$ è $1/(1-R_1^2)$, con $R_1^2$ l'$R^2$ della regressione di $x_1$ sugli altri regressori, qui la (1).

> [!example] Svolgimento
> **Impostazione.** La (a) e la (b) si leggono dal passo (3); la (c) usa l'$R^2$ del passo (1).
>
> **(a)** Il coefficiente di `u_classe` nel passo (3) è $\hat\beta_1={{e03_09.beta_piena|m}}$.
>
> **(b)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$. La statistica è $t=\hat\beta_1/\widehat{\text{se}}(\hat\beta_1)={{e03_09.beta_piena|m}}/{{e03_09.se|m}}={{e03_09.t|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\%, ${{e03_09.beta_piena|m}}\pm 1{,}96\times{{e03_09.se|m}}=[{{e03_09.ic_lo|m}};\,{{e03_09.ic_hi|m}}]$, che contiene lo zero.
>
> **(c)** $R^2={{e03_09.r2|m}}$ nel passo (1), quindi $\text{VIF}=1/(1-R^2)=1/(1-{{e03_09.r2|m}})={{e03_09.vif|m}}$.
>
> **(d)** I residui di una regressione con la costante hanno media nulla; $u_{\text{punteggio}}$ e $u_{\text{classe}}$ hanno entrambi media zero, e la retta che li interpola passa per l'origine: la costante vale zero.
>
> **(e)** Il VIF della (c), ${{e03_09.vif|m}}$, è ben sotto la soglia empirica di $10$ o $12$: l'errore standard di $\hat\beta_1$ è gonfiato solo di $\sqrt{\text{VIF}}=\sqrt{ {{e03_09.vif|m}} }={{e03_09.fattore|m}}$ volte rispetto a regressori incorrelati. La non significatività quindi non dipende dalla collinearità: con questi dati, a parità di reddito, l'effetto di `classe` probabilmente non c'è, o è troppo piccolo per distinguerlo da zero. Il mancato rifiuto, però, non prova che $\beta_1$ sia nullo.

> [!warning] Errore tipico
> Leggere la pendenza del passo (1) o del passo (2) come effetto di `classe`: sono relazioni fra `reddito` e un'altra variabile. Un altro errore è stimare `punteggio` su `classe` senza controllare per `reddito`: la pendenza grezza è molto più negativa (figura a sinistra) perché assorbe l'effetto del reddito. Il passo (3) usa $n-2$ gradi di libertà anziché $n-3$, quindi la sua $t$ è appena più grande di quella della regressione completa: la decisione non cambia. Infine, attribuire la non significatività di `classe` alla collinearità solo perché `classe` e `reddito` sono correlate ($R^2={{e03_09.r2|m}}$ nel passo (1)): conta il VIF, che qui è basso.

> [!success] Risposta
> **(a)** $\hat\beta_1={{e03_09.beta|m}}$: a parità di reddito, un'unità in più di `classe` è associata a una variazione del punteggio di ${{e03_09.beta|m}}$ punti. **(b)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$: $t={{e03_09.t|m}}$, in valore assoluto minore di $1{,}96$, quindi al 5\% non si rifiuta $H_0$ (lo zero cade nell'intervallo di confidenza al 95\%): `classe` non è significativa al 5\%, ma il mancato rifiuto non prova che $\beta_1$ sia nullo. **(c)** $\text{VIF}={{e03_09.vif|m}}$, inferiore alla soglia empirica ($10$ o $12$). **(d)** I residui hanno media zero, quindi la retta fra i residui passa per l'origine. **(e)** No: il VIF di `classe` è ${{e03_09.vif|m}}$, sotto la soglia (errore standard gonfiato di soli ${{e03_09.fattore|m}}$ volte), quindi la non significatività non dipende dalla collinearità. Probabilmente, a parità di reddito, l'effetto della classe non c'è o è troppo piccolo per distinguerlo da zero, ma il mancato rifiuto non prova che sia nullo.

![A sinistra la nuvola grezza di `punteggio` contro `classe`, con la pendenza della regressione semplice; a destra i residui del passo (3), con pendenza $\hat\beta_1={{e03_09.beta|m}}$.]({{e03_09.fig.residui}}){width=85%}

{{testo:e03_10}}

> [!tip] Richiamo
> Con $x$ e $x^2$ nel modello l'effetto marginale è $\Delta\log(y)\approx(\beta_1+2\beta_2 x)\,\Delta x$, in percentuale $100\,(\beta_1+2\beta_2 x)$; è una retta in $x$ con pendenza $2\beta_2$, quindi decrescente se $\beta_2<0$. La decrescenza si afferma con $H_0:\beta_2\geq 0$ contro $H_1:\beta_2<0$, oppure con un intervallo di confidenza al 95\% di $\beta_2$ che contiene solo valori negativi, non dal solo segno della stima; e decrescente non vuol dire negativo. L'effetto si annulla in $x^*=-\beta_1/(2\beta_2)$, che è un massimo se la derivata seconda $2\beta_2$ è negativa e va confrontato con l'intervallo osservato di $x$; calcolato con le stime, $x^*$ è una stima, non il vero punto di massimo della popolazione. La non linearità si verifica con $H_0:\beta_2=0$. L'errore standard dell'effetto in $x_0$ è quello di una combinazione lineare: $\text{Var}(\hat\beta_1+2x_0\hat\beta_2)=\text{Var}(\hat\beta_1)+4x_0^2\,\text{Var}(\hat\beta_2)+4x_0\,\text{Cov}(\hat\beta_1,\hat\beta_2)$. Se $x$ è misurata in unità da $u$ dollari, $x^*$ va moltiplicato per $u$ per averlo in dollari. L'effetto marginale vale per variazioni piccole: per un aumento discreto di $x$ si usa $\Delta\log(y)=\beta_1\,\Delta x+\beta_2\,\Delta(x^2)$.

> [!example] Svolgimento
> **Impostazione.** Si verifica il segno e la significatività di $\beta_2$, si cerca il punto in cui l'effetto marginale si annulla e lo si converte in dollari, poi si valuta e si testa l'effetto in $x_0$ con la covarianza.
>
> **Non linearità e decrescenza.** $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$. La statistica è $t=\hat\beta_2/\widehat{\text{se}}(\hat\beta_2)={{e03_10.b2|m}}/{{e03_10.s2|m}}={{e03_10.t2|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$ e la relazione non è lineare. L'effetto marginale $\beta_1+2\beta_2\,\text{red}$ è una retta in `red` con pendenza $2\beta_2$: è decrescente se $\beta_2<0$, e la stima negativa da sola non basta. $H_0:\beta_2\geq 0$ contro $H_1:\beta_2<0$: $t={{e03_10.t2|m}}$ è minore di $-1{,}645$, al 5\% si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\%, ${{e03_10.b2|m}}\pm 1{,}96\times{{e03_10.s2|m}}=[{{e03_10.ic2_lo|m}};\,{{e03_10.ic2_hi|m}}]$, che contiene solo valori negativi: l'effetto marginale è decrescente. Decrescente non vuol dire negativo: fino a $\text{red}^*$ l'effetto resta positivo e diventa sempre più piccolo.
>
> **Massimo.** $\text{red}^*=-\hat\beta_1/(2\hat\beta_2)=-{{e03_10.b1|m}}\,/\,\bigl(2\times({{e03_10.b2|m}})\bigr)={{e03_10.punto_unita|m}}$. Un'unità di `red` vale ${{e03_10.unita|m}}$ dollari, quindi ${{e03_10.punto_unita|m}}\times{{e03_10.unita|m}}={{e03_10.punto|m}}$ dollari. La derivata seconda $2\hat\beta_2={{e03_10.derivata2|m}}$ è negativa: è un massimo, e sta dentro l'intervallo osservato di `red`, da ${{e03_10.rmin|m}}$ a ${{e03_10.rmax|m}}$. È una stima, ottenuta con le stime al posto dei parametri, non il vero punto di massimo della popolazione.
>
> **Effetto in $x_0$.** $100\,(\hat\beta_1+2\hat\beta_2\,x_0)=100\times\bigl({{e03_10.b1|m}}+2\times({{e03_10.b2|m}})\times{{e03_10.x0|m}}\bigr)={{e03_10.eff|m}}\%$. *Precisazione.* Per un aumento discreto di un'intera unità, da $\text{red}={{e03_10.x0|m}}$ a $\text{red}={{e03_10.x1|m}}$, è $100\,[\hat\beta_1+\hat\beta_2\,({{e03_10.x1|m}}^2-{{e03_10.x0|m}}^2)]=100\,[{{e03_10.b1|m}}+({{e03_10.b2|m}})\times({{e03_10.x1_quadro|m}}-{{e03_10.x0_quadro|m}})]={{e03_10.discreto|m}}\%$, minore dell'effetto marginale perché $\hat\beta_2<0$.
>
> **Significatività dell'effetto.** $H_0:\beta_1+2\times{{e03_10.x0|m}}\times\beta_2=0$ contro $H_1:\beta_1+2\times{{e03_10.x0|m}}\times\beta_2\neq 0$. Errore standard: $\widehat{\text{se}}=100\sqrt{\widehat{\text{se}}(\hat\beta_1)^2+4x_0^2\,\widehat{\text{se}}(\hat\beta_2)^2+4x_0\,\widehat{\text{Cov}}}=100\sqrt{{{e03_10.s1|m}}^2+4\times{{e03_10.x0|m}}^2\times{{e03_10.s2|m}}^2+4\times{{e03_10.x0|m}}\times({{e03_10.cov|m}})}={{e03_10.se_eff|m}}$. Il rapporto $t$ è ${{e03_10.eff|m}}/{{e03_10.se_eff|m}}={{e03_10.t_eff|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. In gretl lo stesso test si fa con Test, Vincoli lineari, imponendo $\beta_1+2x_0\,\beta_2=0$: con un solo vincolo il software riporta $F(1,\,{{e03_10.df_res|m}})=t^2\simeq{{e03_10.F_eff|m}}$, con lo stesso $p$-value, e il valore critico al 5\% è $1{,}96^2$. Il segno dell'effetto non lo dice la $F$ ma la stima, qui positiva.

> [!warning] Errore tipico
> Calcolare l'errore standard dell'effetto marginale senza il termine di covarianza: si otterrebbe ${{e03_10.se_ingenuo|m}}$ invece di ${{e03_10.se_eff|m}}$ e non si rifiuterebbe l'ipotesi. $\hat\beta_1$ e $\hat\beta_2$ sono fortemente correlati, perché `red` e `sq_red` si muovono insieme, e la covarianza (negativa) riduce la varianza della combinazione. Un altro errore è dimenticare l'unità di misura: ${{e03_10.punto_unita|m}}$ sono decine di migliaia di dollari, non dollari. Infine, decidere sull'effetto in $x_0$ con i rapporti $t$ di $\beta_1$ e di $\beta_2$ presi separatamente: nessuno dei due verifica la combinazione $\beta_1+2x_0\,\beta_2$, che richiede la covarianza o il test sul vincolo.

> [!success] Risposta
> **Effetto marginale decrescente.** L'effetto marginale del reddito è $\Delta\log(\text{spesa})/\Delta\text{red}\approx\beta_1+2\beta_2\,\text{red}$, una retta in `red` con pendenza $2\beta_2$. $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$: $t={{e03_10.t2|m}}$, in valore assoluto maggiore di $1{,}96$, quindi al 5\% si rifiuta $H_0$ e la relazione non è lineare. Per la decrescenza, $H_0:\beta_2\geq 0$ contro $H_1:\beta_2<0$: $t={{e03_10.t2|m}}$ è minore di $-1{,}645$ e si rifiuta $H_0$; equivalentemente l'intervallo di confidenza al 95\% di $\beta_2$, $[{{e03_10.ic2_lo|m}};\,{{e03_10.ic2_hi|m}}]$, contiene solo valori negativi. Sì, possiamo affermare che l'effetto marginale è decrescente; decrescente non vuol dire negativo: fino a $\text{red}^*$ l'effetto resta positivo e si riduce.
>
> **Reddito che massimizza la spesa.** $\text{red}^*=-\hat\beta_1/(2\hat\beta_2)={{e03_10.punto_unita|m}}$, cioè circa ${{e03_10.punto|m}}$ dollari. È un massimo perché la derivata seconda $2\hat\beta_2={{e03_10.derivata2|m}}$ è negativa, e cade nel supporto del campione. È una stima del punto di massimo, non il vero massimo della popolazione.
>
> **Effetto in $\text{red}={{e03_10.x0|m}}$.** L'effetto marginale è del ${{e03_10.eff|m}}\%$ per ogni (piccolo) aumento di una decina di migliaia di dollari, a parità di tutte le altre condizioni (*Precisazione:* per un aumento discreto di un'intera unità è ${{e03_10.discreto|m}}\%$). $H_0:\beta_1+2\times{{e03_10.x0|m}}\times\beta_2=0$ contro $H_1:\beta_1+2\times{{e03_10.x0|m}}\times\beta_2\neq 0$: con errore standard ${{e03_10.se_eff|m}}$ (che include la covarianza) $t={{e03_10.t_eff|m}}$, quindi al 5\% si rifiuta $H_0$: l'effetto in $x_0$ è significativamente diverso da zero, anche se già prossimo al punto di svolta.

![Effetto marginale del reddito con la banda al 95\% calcolata con la covarianza: positivo e significativo in $x_0={{e03_10.x0|m}}$ (punto verde), si annulla in ${{e03_10.punto_unita|m}}$ (linea tratteggiata verticale), dove la banda comprende lo zero.]({{e03_10.fig.effetto}}){width=85%}

{{testo:e03_11}}

> [!tip] Richiamo
> Con dipendente e regressore in logaritmo $\Delta y/y\approx\beta\,\Delta x/x$: $\beta$ è un'elasticità e una variazione di $x$ del $m$ per cento fa variare $y$ di circa $\beta\,m$ per cento. Con un regressore in livello $\Delta y/y\approx\beta\,\Delta x$, in percentuale $100\,\beta\,\Delta x$. Per confrontare due effetti li si porta entrambi in variazione percentuale di $y$. Il valore esatto si dà in una Precisazione: $100\,[(1+m/100)^{\beta}-1]$ per il regressore in logaritmo e $100\,[\exp(\beta\,\Delta x)-1]$ per quello in livello. Un'affermazione «$x$ aumenta del $m$ per cento e $y$ del $p$ per cento» equivale a un'elasticità $p/m$: «aumenta del $p$ per cento» è un valore preciso, quindi $H_0:\beta=p/m$ contro $H_1:\beta\neq p/m$, con $t=(\hat\beta-p/m)/\widehat{\text{se}}(\hat\beta)$.

> [!example] Svolgimento
> **Impostazione.** `mq` è in logaritmo (elasticità), `km` è in livello (semi-elasticità): le due vanno portate nella stessa unità, la variazione percentuale dell'affitto.
>
> **Superficie.** $\Delta\%\,\text{affitto}\approx\hat\beta_1\times\Delta\%\,\text{mq}={{e03_11.b1|m}}\times{{e03_11.ds|m}}={{e03_11.size|m}}\%$. *Precisazione.* Il valore esatto è $100\,[(1+{{e03_11.ds|m}}/100)^{\hat\beta_1}-1]=100\,[{{e03_11.fatt|m}}^{ {{e03_11.b1|m}} }-1]={{e03_11.size_esatto|m}}\%$.
>
> **Distanza.** $\Delta\%\,\text{affitto}\approx100\times\hat\beta_2\times\Delta\text{km}=100\times({{e03_11.b2|m}})\times{{e03_11.dkm|m}}={{e03_11.km|m}}\%$. *Precisazione.* Il valore esatto è $100\,[\exp(\hat\beta_2\,\Delta\text{km})-1]=100\,[\exp(({{e03_11.b2|m}})\times{{e03_11.dkm|m}})-1]={{e03_11.km_esatto|m}}\%$.
>
> **Compensazione.** Si cerca $s$ con $\hat\beta_1\,s+100\,\hat\beta_2\,\Delta\text{km}=0$, cioè $s=-100\,\hat\beta_2\,\Delta\text{km}/\hat\beta_1=-100\times({{e03_11.b2|m}})\times{{e03_11.dkm|m}}/{{e03_11.b1|m}}={{e03_11.compensa|m}}\%$. *Precisazione.* Il valore esatto è $100\,[\exp(-\hat\beta_2\,\Delta\text{km}/\hat\beta_1)-1]=100\,[\exp(-({{e03_11.b2|m}})\times{{e03_11.dkm|m}}/{{e03_11.b1|m}})-1]={{e03_11.compensa_esatta|m}}\%$.
>
> **Affermazione dell'agenzia.** Un aumento della superficie del ${{e03_11.ds|m}}\%$ che fa salire l'affitto del ${{e03_11.riv|m}}\%$ equivale a un'elasticità ${{e03_11.riv|m}}/{{e03_11.ds|m}}={{e03_11.el|m}}$: $H_0:\beta_1={{e03_11.el|m}}$ contro $H_1:\beta_1\neq{{e03_11.el|m}}$. La statistica è $t=({{e03_11.b1|m}}-{{e03_11.el|m}})/{{e03_11.se1|m}}={{e03_11.t_riv|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\% per $\beta_1$, $[{{e03_11.ic_lo|m}};\,{{e03_11.ic_hi|m}}]$, che contiene ${{e03_11.el|m}}$. *Precisazione.* Con la via esatta l'affermazione è $(1+{{e03_11.ds|m}}/100)^{\beta_1}=1+{{e03_11.riv|m}}/100$, cioè $\beta_1=\log({{e03_11.fatt_riv|m}})/\log({{e03_11.fatt|m}})={{e03_11.el_esatta|m}}$: $t=({{e03_11.b1|m}}-{{e03_11.el_esatta|m}})/{{e03_11.se1|m}}={{e03_11.t_riv_es|m}}$, in valore assoluto minore di $1{,}96$, e la conclusione non cambia.

> [!warning] Errore tipico
> Applicare $100\,\hat\beta$ anche a `l_mq`: la superficie è in logaritmo e $\hat\beta_1$ è già un'elasticità, mentre la regola $100\,\hat\beta\,\Delta x$ vale per `km`, che è in livello. Un altro errore è confrontare «${{e03_11.ds|m}}\%$ di superficie» con «${{e03_11.dkm|m}}$ chilometri» senza portarli entrambi in variazione percentuale dell'affitto.

> [!success] Risposta
> **Variazioni attese.** Con la superficie $+{{e03_11.ds|m}}\%$ l'affitto varia di circa ${{e03_11.size|m}}\%$ (*Precisazione:* ${{e03_11.size_esatto|m}}\%$); con ${{e03_11.dkm|m}}$ chilometri in più varia di circa ${{e03_11.km|m}}\%$ (*Precisazione:* ${{e03_11.km_esatto|m}}\%$), a parità di tutte le altre condizioni.
>
> **Compensazione.** Per compensare la perdita la superficie deve aumentare di circa ${{e03_11.compensa|m}}\%$ (*Precisazione:* ${{e03_11.compensa_esatta|m}}\%$ in valore esatto).
>
> **Affermazione dell'agenzia.** $H_0:\beta_1={{e03_11.el|m}}$ contro $H_1:\beta_1\neq{{e03_11.el|m}}$: $t={{e03_11.t_riv|m}}$, in valore assoluto minore di $1{,}96$, quindi al 5\% non si rifiuta $H_0$: l'affermazione è compatibile con i dati, ma il mancato rifiuto non prova che l'elasticità sia esattamente ${{e03_11.el|m}}$. (*Precisazione:* con la via esatta l'elasticità implicita è ${{e03_11.el_esatta|m}}$, $t={{e03_11.t_riv_es|m}}$, e la conclusione è la stessa.)

![Variazione percentuale dell'affitto per un aumento della superficie (retta blu) contro la perdita dovuta ai ${{e03_11.dkm|m}}$ chilometri in più (linea rossa): le due si pareggiano in $+{{e03_11.compensa|m}}\%$ di superficie.]({{e03_11.fig.pareggio}}){width=85%}

{{testo:e03_12}}

> [!tip] Richiamo
> Per lo stimatore di $\beta_j$ vale $\widehat{\text{Var}}(\hat\beta_j)=\dfrac{\hat\sigma^2}{\sum_i(x_{ij}-\bar x_j)^2}\cdot\dfrac{1}{1-R_j^2}$ e il secondo fattore è il $\text{VIF}_j$: rispetto a regressori indipendenti l'errore standard cresce di $\sqrt{\text{VIF}_j}$. Con un VIF maggiore di $10$ (il docente dice 10 o 12, regola empirica) si parla di quasi-collinearità, che gonfia gli errori standard ma non distorce le stime. Omettere invece un regressore rilevante e correlato con uno incluso distorce: eliminando `anz` ($\beta_3$) la stima di $\beta_2$ diventa $\tilde\beta_2=\hat\beta_2+\hat\beta_3\,\hat\delta_2$, dove $\hat\delta_2$ è il coefficiente di `esper` nella regressione di `anz` sui regressori inclusi. Che due regressori contino insieme si verifica con un test congiunto, $H_0:\beta_2=\beta_3=0$ contro $H_1:$ almeno uno diverso da zero (test $F$): i test $t$ singoli non bastano.

> [!example] Svolgimento
> **Impostazione.** Si leggono i VIF, li si confronta con il cambio degli errori standard fra i due modelli e si controlla che cosa succede alla stima quando si toglie `anz`.
>
> **VIF.** I VIF di `esper` (${{e03_12.vif|m}}$) e di `anz` (${{e03_12.vif_anz|m}}$) superano $10$, quello di `istr` è ${{e03_12.vif_istr|m}}$: c'è quasi-collinearità fra `esper` e `anz`, com'è naturale perché più si lavora e più cresce l'anzianità. L'errore standard di `esper` è gonfiato di $\sqrt{\text{VIF}}=\sqrt{{{e03_12.vif|m}}}={{e03_12.fattore|m}}$ volte rispetto a regressori indipendenti.
>
> **Errori standard.** $\widehat{\text{se}}_1/\widehat{\text{se}}_2={{e03_12.se1|m}}/{{e03_12.se2|m}}={{e03_12.rapporto|m}}$, vicino a $\sqrt{\text{VIF}}$: nel Modello 2 `esper` ha solo `istr` come altro regressore, e con esso è quasi incorrelata.
>
> **Test su $\beta_2$.** Nel Modello 1 $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$: $t=\hat\beta_2/\widehat{\text{se}}(\hat\beta_2)={{e03_12.b1|m}}/{{e03_12.se1|m}}={{e03_12.t1|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$. Nel Modello 2 $t={{e03_12.b2|m}}/{{e03_12.se2|m}}={{e03_12.t2|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$.
>
> **Salto della stima.** $100\times({{e03_12.b2|m}}-{{e03_12.b1|m}})={{e03_12.salto|m}}$ punti percentuali.
>
> **Eliminare `anz`.** No. I dati non separano i due effetti: il salto della stima da ${{e03_12.b1|m}}$ a ${{e03_12.b2|m}}$ è $\hat\beta_3\,\hat\delta_2$, con $\hat\delta_2$ il coefficiente di `esper` nella regressione ausiliaria di `anz`, e ha la stessa imprecisione di $\hat\beta_3$, che non è significativo. La quasi-collinearità non distorce le stime, ne aumenta gli errori standard; che `esper` e `anz` contino insieme si verifica con $H_0:\beta_2=\beta_3=0$ contro $H_1:$ almeno uno diverso da zero (test $F$), mentre quale delle due conti, con questi dati, non si può stabilire. Se `anz` è rilevante, eliminarla introduce una distorsione da variabile omessa.

> [!warning] Errore tipico
> Togliere `anz` perché fa risultare `esper` non significativa. Nel Modello 2 `esper` risulta significativa perché l'errore standard è più piccolo, ma i dati non separano i due effetti: se `anz` è rilevante, la stima di `esper` assorbe parte del suo effetto, sale e diventa distorta. La quasi-collinearità non si cura eliminando un regressore che può essere rilevante: si accetta l'errore standard più grande, si raccolgono più dati o si lavora su una combinazione delle due variabili. Un altro errore è leggere il test $F$ congiunto su $\beta_2=\beta_3=0$ come un test sulla sola `anz`: verifica il blocco `esper` e `anz`, non decide quale delle due conti.

> [!success] Risposta
> **Collinearità.** I VIF di `esper` (${{e03_12.vif|m}}$) e di `anz` (${{e03_12.vif_anz|m}}$) superano la soglia $10$: c'è quasi-collinearità, e l'errore standard di `esper` è gonfiato di circa $\sqrt{\text{VIF}}={{e03_12.fattore|m}}$ volte; nel Modello 1 è ${{e03_12.rapporto|m}}$ volte quello del Modello 2. Nel Modello 1 $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$: $t={{e03_12.t1|m}}$, in valore assoluto minore di $1{,}96$, quindi al 5\% non si rifiuta $H_0$ (compatibile con i dati, ma il mancato rifiuto non prova che $\beta_2$ sia nullo); nel Modello 2 $t={{e03_12.t2|m}}$ e si rifiuta $H_0$, con la stima che sale di ${{e03_12.salto|m}}$ punti percentuali. La quasi-collinearità spiega la scarsa precisione di $\hat\beta_2$ nel Modello 1 ed è dunque coerente con la sua non significatività, ma il VIF da solo non prova che ne sia la causa.
>
> **Eliminare `anz`.** No. La quasi-collinearità non distorce le stime, ne aumenta gli errori standard. Che `esper` e `anz` contino insieme si verifica con $H_0:\beta_2=0$ e $\beta_3=0$ contro $H_1:$ almeno uno diverso da zero (test $F$); quale delle due conti, con questi dati, non si può stabilire. Se `anz` è rilevante, toglierla introduce distorsione da variabile omessa.

![A sinistra `esper` contro `anz`: i punti stanno quasi su una retta. A destra il coefficiente di `esper` con intervallo al 95\%: largo e con lo zero dentro nel Modello 1, stretto nel Modello 2 dove può assorbire l'effetto di `anz`.]({{e03_12.fig.collinearita}}){width=85%}

{{testo:e03_13}}

> [!tip] Richiamo
> Se il modello completo ha $x_1$ e $x_2$ e si omette $x_2$, la stima di $\beta_1$ nel modello ristretto è $\tilde\beta_1=\hat\beta_1+\hat\beta_2\,\hat\delta_1$, dove $\hat\delta_1$ è il coefficiente di $x_1$ nella regressione di $x_2$ sui regressori inclusi. La distorsione c'è se $x_2$ conta ($\beta_2\neq 0$) **e** è correlata con $x_1$ ($\delta_1\neq 0$). Nel campione la formula è un'identità esatta. Si indica con $\tilde\beta_1$ la stima di $\beta_1$ nel Modello 1 e con $\hat\beta_1$ quella nel Modello 2.

> [!example] Svolgimento
> **Impostazione.** Si confrontano i due modelli e si usa la regressione ausiliaria per capire da dove viene la differenza.
>
> **Variazione della stima.** $100\times(\tilde\beta_1-\hat\beta_1)=100\times({{e03_13.b1_ristretto|m}}-{{e03_13.b1_completo|m}})={{e03_13.a|m}}$ punti percentuali.
>
> **Le due condizioni.** L'abilità conta nel Modello 2: $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$, $t={{e03_13.t_abil|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. L'abilità è correlata con l'istruzione: $H_0:\delta_1=0$ contro $H_1:\delta_1\neq 0$ nella regressione ausiliaria, $t={{e03_13.t_delta|m}}$: al 5\% si rifiuta $H_0$. Entrambe le condizioni sono soddisfatte.
>
> **Verifica con la formula.** $100\,\hat\beta_3\,\hat\delta_1=100\times{{e03_13.b_abil|m}}\times{{e03_13.delta|m}}={{e03_13.c|m}}$ punti percentuali: coincide con la variazione della stima.
>
> **Segno.** La differenza è positiva: $\tilde\beta_1>\hat\beta_1$. Con $\hat\beta_3>0$ e $\hat\delta_1>0$ l'omissione dell'abilità gonfia il rendimento dell'istruzione.

> [!warning] Errore tipico
> Concludere per la distorsione solo perché la stima cambia di molto, senza controllare che la variabile omessa sia rilevante e correlata con l'incluso. Oppure presentare il Modello 2 come privo di distorsione: potrebbero mancare altre variabili.

> [!success] Risposta
> Sì: il Modello 1 omette `abil`, che conta ($H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$ nel Modello 2: $t={{e03_13.t_abil|m}}$, in valore assoluto maggiore di $1{,}96$, si rifiuta $H_0$) ed è correlata con `istr` ($H_0:\delta_1=0$ contro $H_1:\delta_1\neq 0$ nella regressione ausiliaria: $t={{e03_13.t_delta|m}}$, si rifiuta $H_0$). Valgono entrambe le condizioni, quindi al 5\% c'è evidenza di distorsione da variabile omessa, cioè di endogeneità, nel Modello 1: la stima di $\beta_1$ passa dal Modello 2 al Modello 1 con una variazione di $100\,(\tilde\beta_1-\hat\beta_1)={{e03_13.a|m}}$ punti percentuali, uguale a $100\,\hat\beta_3\,\hat\delta_1={{e03_13.c|m}}$. Poiché $\hat\beta_3>0$ e $\hat\delta_1>0$, il Modello 1 sovrastima il rendimento dell'istruzione. Il Modello 2 non è per questo privo di distorsione: potrebbero mancare altre variabili.

![Coefficiente dell'istruzione, con intervallo al 95\%: senza abilità (Modello 1) e con abilità (Modello 2).]({{e03_13.fig.confronto}}){width=85%}

{{testo:e03_14}}

> [!tip] Richiamo
> Nel test bilaterale su un coefficiente si rifiuta $H_0:\beta=0$ al 5\% se $|t|>1{,}96$ e al 10\% se $|t|>1{,}645$; le stelle di gretl segnano $p<0{,}10$ (una stella), $p<0{,}05$ (due) e $p<0{,}01$ (tre). Una stella sola vuol dire «debolmente significativo»: al 5\% non si rifiuta, al 10\% sì. Il mancato rifiuto non prova che $\beta=0$: dice che i dati non bastano a escluderlo, e l'intervallo di confidenza contiene sia lo zero sia effetti rilevanti. Se si omette una variabile che conta ed è correlata con il regressore, la stima del modello corto è distorta: $\tilde\beta_1-\hat\beta_1=\hat\beta_2\,\hat\delta_1$, con $\hat\delta_1$ la pendenza della regressione della variabile omessa sul regressore.

> [!example] Svolgimento
> **Impostazione.** Si legge la riga di `classe` nel Modello 2 (statistica $t$ e p-value), si decide ai due livelli, si costruisce l'intervallo e si confrontano le stime dei due modelli.
>
> **(a)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$: $t={{e03_14.t|m}}$, $|t|<1{,}96$ e p-value ${{e03_14.p|m}}>0{,}05$: al 5\% non si rifiuta $H_0$.
>
> **(b)** Al 10\% il valore critico è $1{,}645$: $t={{e03_14.t|m}}$ ha valore assoluto maggiore di $1{,}645$ e il p-value ${{e03_14.p|m}}<0{,}10$ (la stella sola): si rifiuta $H_0$. Il coefficiente è debolmente significativo.
>
> **(c)** L'intervallo al 95\% è ${{e03_14.b|m}}\pm 1{,}96\times{{e03_14.se|m}}$, con estremo inferiore ${{e03_14.ic_lo|m}}$.
>
> **(d)** L'estremo superiore è ${{e03_14.ic_hi|m}}$: l'intervallo $[{{e03_14.ic_lo|m}};\,{{e03_14.ic_hi|m}}]$ contiene lo zero, in accordo con il mancato rifiuto al 5\%, ma include anche riduzioni del punteggio fino a ${{e03_14.ic_lo|m}}$ punti per uno studente in più.
>
> **(e)** No: il mancato rifiuto dice che i dati non permettono di escludere $\beta_1=0$, non che $\beta_1=0$.
>
> **(f)** ${{e03_14.b|m}}-({{e03_14.b_m1|m}})={{e03_14.diff|m}}$: la stima si riduce, in valore assoluto, a meno della metà. Nel Modello 1 la stima era ${{e03_14.b_m1|m}}$, fortemente significativa ($t={{e03_14.t_m1|m}}$).
>
> **(g)** Sì: `reddito` è significativo nel Modello 2 ($t={{e03_14.t2|m}}$) ed è correlato con `classe` (${{e03_14.corr|m}}$), quindi nel Modello 1 sta nell'errore e lo rende correlato con `classe`.
>
> **Precisazione.** Con un'affermazione orientata («classi più numerose abbassano il punteggio», $H_1:\beta_1<0$) il p-value unilaterale sarebbe ${{e03_14.p_uni|m}}$ e si rifiuterebbe al 5\%; qui il testo dice «influisca», senza verso, quindi il test è bilaterale.

> [!warning] Errore tipico
> Scrivere «non conta» o «l'effetto è zero» perché il p-value supera $0{,}05$; scrivere «accettiamo $H_0$»; leggere una stella come significativo al 5\%; dire che il Modello 2 è migliore perché ha l'$R^2$ più alto, invece di spiegare la differenza fra le stime con la variabile omessa.

> [!success] Risposta
> Nel Modello 2 $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$: $t={{e03_14.t|m}}$, $|t|<1{,}96$ e p-value ${{e03_14.p|m}}>0{,}05$, quindi al 5\% non si rifiuta $H_0$; al 10\% sì (${{e03_14.p|m}}<0{,}10$, la stella sola): il coefficiente è debolmente significativo. L'intervallo al 95\%, ${{e03_14.b|m}}\pm 1{,}96\times{{e03_14.se|m}}=[{{e03_14.ic_lo|m}};\,{{e03_14.ic_hi|m}}]$, contiene lo zero ma anche riduzioni del punteggio fino a ${{e03_14.ic_lo|m}}$ punti per uno studente in più: il mancato rifiuto non prova che la dimensione delle classi non conti, dice che i dati non bastano a escluderlo. Al 5\% non possiamo quindi affermare che, a parità di reddito, la dimensione delle classi influisca sul punteggio. Nel Modello 1 la stima era ${{e03_14.b_m1|m}}$, fortemente significativa: aggiungendo `reddito`, significativo e correlato con `classe` (${{e03_14.corr|m}}$), la stima cambia di ${{e03_14.diff|m}}$. Il Modello 1 soffre di distorsione da variabile omessa: parte dell'effetto attribuito alla dimensione delle classi è del reddito, che nel Modello 1 sta nell'errore e lo rende correlato con `classe`.

![Intervallo di confidenza al 95\% del coefficiente di `classe` nei due modelli: nel Modello 1 sta tutto sotto lo zero, nel Modello 2 contiene lo zero.]({{e03_14.fig.intervalli}}){width=85%}
