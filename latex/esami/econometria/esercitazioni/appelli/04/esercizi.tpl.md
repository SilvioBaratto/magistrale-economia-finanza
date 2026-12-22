<!-- ex a04_01 -->
# Esercizio 1 — Prezzi delle case, inquinamento e distanza dal centro

Nome: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Matricola: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

> [!abstract] Dati
> In $n = {{a04_01.n}}$ aree urbane sono state osservate le seguenti variabili:
>
> - `prezzo`: prezzo mediano delle abitazioni dell'area, in migliaia di euro;
> - `nox`: concentrazione di ossidi di azoto nell'area (inquinamento dell'aria);
> - `crime`: tasso di criminalità, numero di reati per mille abitanti;
> - `rooms`: numero medio di stanze per abitazione;
> - `lontano`: variabile dummy, uguale a 1 se l'area dista più di 10 chilometri dal centro e a 0 altrimenti.
>
> Si consideri il modello
>
> $$\log(\text{prezzo}) = \beta_0 + \beta_1\,\text{l\_nox} + \beta_2\,\text{crime} + \beta_3\,\text{rooms} + \beta_4\,\text{lontano} + \beta_5\,\text{d\_nox} + \epsilon ,$$
>
> dove $\text{l\_nox}=\log(\text{nox})$ e $\text{d\_nox}=\text{lontano}\cdot(\text{l\_nox}-c)$, con $c={{a04_01.c|m}}$ il logaritmo di un livello di riferimento dell'inquinamento. Le stime OLS, con errori standard robusti all'eteroschedasticità (variante HC1), sono riportate di seguito.
>
> {{a04_01.tab.ols}}
>
> Se non specificato diversamente, si consideri sempre un livello di significatività $\alpha = 5\%$.

**Domande:**

> [!question] Testo della domanda
> **Domanda 1 *(3 punti)*.** Per le aree vicine al centro ($\text{lontano}=0$) si calcoli l'elasticità del prezzo rispetto all'inquinamento e si dica se un aumento di `nox` dell'{{a04_01.var}}\% sia coerente con una riduzione del prezzo atteso del {{a04_01.rid}}\%, a parità delle altre variabili. Si motivi la risposta.
>
> <!-- (a) Quanto vale l'elasticità del prezzo rispetto all'inquinamento nelle aree vicine? -->
> <!-- (b) Di quanto varia in percentuale il prezzo atteso se `nox` aumenta dell'{{a04_01.var}}\%, a parità delle altre variabili? -->
> <!-- (c) Con H_0: {{a04_01.var}} beta_1 = -{{a04_01.rid}}, cioè beta_1 = {{a04_01.soglia1}}, contro l'alternativa bilaterale, si rifiuta o non si rifiuta H_0? -->

> [!question] Testo della domanda
> **Domanda 2 *(4 punti)*.** Per le aree lontane dal centro ($\text{lontano}=1$) si calcoli l'elasticità del prezzo rispetto all'inquinamento e si dica se essa differisca in modo significativo da quella delle aree vicine. Sapendo che la covarianza fra gli stimatori di $\beta_1$ e $\beta_5$ (stimata con la correzione HC1) è ${{a04_01.cov|m}}$, si decida inoltre se, per le aree lontane, l'inquinamento incida sul prezzo.
>
> <!-- (a) Quanto vale l'elasticità del prezzo rispetto all'inquinamento per le aree lontane? -->
> <!-- (b) Si rifiuta o non si rifiuta H_0: beta_5 = 0 contro H_1: beta_5 diverso da 0, cioè l'elasticità dipende dalla distanza dal centro? -->
> <!-- (c) Per le aree lontane, si rifiuta o non si rifiuta H_0: beta_1 + beta_5 = 0 contro H_1: beta_1 + beta_5 diverso da 0, cioè l'inquinamento incide sul prezzo? -->

> [!question] Testo della domanda
> **Domanda 3 *(3 punti)*.** Un comitato di quartiere sostiene che un reato in più per mille abitanti riduca il prezzo atteso del {{a04_01.riv}}\%, a parità delle altre variabili. Si costruisca un opportuno test per verificare questa affermazione e si decida.
>
> <!-- (a) Quanto vale il rapporto t per H_0: 100 beta_2 = -{{a04_01.riv}} contro H_1: 100 beta_2 diverso da -{{a04_01.riv}}? -->
> <!-- (b) Si rifiuta o non si rifiuta H_0? -->

> [!question] Testo della domanda
> **Domanda 4 *(3 punti)*.** Un'agenzia immobiliare afferma che {{a04_01.delta}} stanze in più fanno aumentare il prezzo atteso di più del {{a04_01.perc}}\%, a parità delle altre variabili. Si definisca un opportuno sistema di ipotesi e si decida se i dati sostengono questa affermazione, motivandone la risposta.
>
> <!-- (a) Con H_0: {{a04_01.delta}} beta_3 <= {{a04_01.lim}} contro H_1: {{a04_01.delta}} beta_3 > {{a04_01.lim}}, qual è la soglia s tale che H_0 equivale a beta_3 <= s? -->
> <!-- (b) Quanto vale il rapporto t = (beta_3 stimato - s) / errore standard di beta_3 stimato? -->
> <!-- (c) Si rifiuta o non si rifiuta H_0? -->

> [!question] Testo della domanda
> **Domanda 5 *(3 punti)*.** A parità delle altre variabili e per un livello di inquinamento pari a quello di riferimento ($\text{l\_nox}=c$), di quanto differisce in percentuale il prezzo atteso di un'area lontana dal centro rispetto a quello di un'area vicina? La differenza è statisticamente significativa? Si motivi la risposta.
>
> <!-- (a) Di quanto differisce in percentuale il prezzo atteso di un'area lontana rispetto a quello di un'area vicina (prezzo dell'area lontana meno prezzo dell'area vicina)? -->
> <!-- (b) Si rifiuta o non si rifiuta H_0: beta_4 = 0 contro H_1: beta_4 diverso da 0? -->

> [!abstract] Dati della Domanda 6
> Per valutare la presenza di eteroschedasticità si è eseguito il test di White, la cui ipotesi nulla è che i coefficienti della regressione ausiliaria siano congiuntamente nulli: la regressione ausiliaria di $\hat\epsilon^2$ ha come regressori `l_nox`, `crime` e `rooms`, i loro quadrati e prodotti a coppie (${{a04_01.gl}}$ regressori oltre alla costante; la dummy `lontano` e il termine `d_nox` non sono inclusi).
>
> {{a04_01.tab.white}}

> [!question] Testo della domanda
> **Domanda 6 *(3 punti)*.** Si commenti criticamente il risultato del test e si dica se, sulla base di esso, possiamo affermare che $E[\epsilon\mid X]\neq 0$, cioè che gli stimatori OLS dei coefficienti sono distorti. Si motivi la risposta.
>
> <!-- (a) Si rifiuta o non si rifiuta l'ipotesi nulla del test di White (coefficienti della regressione ausiliaria congiuntamente nulli)? -->
> <!-- (b) Sulla base di questo risultato si può affermare che E[epsilon|X] diverso da 0, cioè che gli stimatori OLS sono distorti? Si risponda sì o no. -->
> <!-- (c) In presenza di questo risultato servono errori standard robusti all'eteroschedasticità? Si risponda sì o no. -->
<!-- /ex -->

<!-- ex a04_02 -->
# Esercizio 2 — Frumento e mais: prezzi giornalieri

> [!abstract] Dati
> Sono state rilevate su base giornaliera, dal 2 gennaio 2023 al 23 febbraio 2024 ($T = {{a04_02.T}}$ osservazioni), le quotazioni in dollari per tonnellata del frumento (`frumento`) e del mais (`mais`). Le variabili `l_frumento` e `l_mais` sono i loro logaritmi: $y_t=\text{l\_frumento}_t$ e $x_t=\text{l\_mais}_t$.

> [!question] Testo della domanda
> **Domanda 7 *(3 punti)*.** I test ADF delle due serie, con costante e un ritardo della differenza, forniscono p-value pari a ${{a04_02.p_f|m}}$ per `l_frumento` e ${{a04_02.p_m|m}}$ per `l_mais`. Si decida se le due serie hanno un comportamento non stazionario, motivandone la risposta.
>
> <!-- (a) Per l_frumento si rifiuta o non si rifiuta H_0 (radice unitaria)? -->
> <!-- (b) Per l_mais si rifiuta o non si rifiuta H_0 (radice unitaria)? -->
> <!-- (c) Le due serie hanno entrambe un comportamento non stazionario (una radice unitaria)? Si risponda sì o no. -->

> [!abstract] Dati della Domanda 8
> Si è stimata con OLS la relazione di lungo periodo $y_t=\alpha+\beta\,x_t+u_t$. Il test ADF di Engle-Granger sui residui $\hat u_t$ assume il valore ${{a04_02.eg|m}}$, a fronte di un valore critico al 5\% pari a ${{a04_02.eg_crit|m}}$. La relazione è stata stimata anche con lo stimatore DOLS, con errori standard HAC (i coefficienti di anticipi e ritardi di $\Delta x_t$ sono omessi dalla tabella).
>
> {{a04_02.tab.dols}}

> [!question] Testo della domanda
> **Domanda 8 *(4 punti)*.** Possiamo parlare di una relazione di cointegrazione oppure no? Si motivi la risposta. Un analista sostiene che l'elasticità di lungo periodo del frumento rispetto al mais sia unitaria, cioè $H_0:\beta={{a04_02.b0|m}}$. Si verifichi, se possibile, questa affermazione.
>
> <!-- (a) Possiamo parlare di una relazione di cointegrazione? Si risponda sì o no. -->
> <!-- (b) Con la stima DOLS e l'errore standard HAC, quanto vale il rapporto t per H_0: beta = {{a04_02.b0}} contro H_1: beta diverso da {{a04_02.b0}}? -->
> <!-- (c) Si rifiuta o non si rifiuta H_0? -->
> <!-- (d) Quanto vale l'estremo superiore dell'intervallo di confidenza al 95% per beta? -->

> [!abstract] Dati della Domanda 9
> Il modello a correzione dell'errore
>
> $$\Delta y_t=\gamma_0+\gamma_1\,\Delta x_t+\gamma_2\,\Delta x_{t-1}+\lambda\,\text{ecm}_{t-1}+\epsilon_t ,\qquad \text{ecm}_{t-1}=y_{t-1}-\hat\alpha-\hat\beta\,x_{t-1} ,$$
>
> in cui $\hat\alpha$ e $\hat\beta$ sono le stime OLS della relazione di lungo periodo, viene stimato tramite OLS come segue.
>
> {{a04_02.tab.ecm}}

> [!question] Testo della domanda
> **Domanda 9 *(3 punti)*.** Si dica se il modello risulta ben definito. In quanti periodi (il primo è il periodo $t$) possiamo attenderci che venga assorbito almeno il ${{a04_02.q}}\%$ di un disequilibrio $z_{t-1}=\text{ecm}_{t-1}\neq 0$ osservato in $t-1$, ipotizzando che il prezzo del mais resti costante, che gli shock siano nulli e che si trascuri la costante?
>
> <!-- (a) Il modello risulta ben definito? Si risponda sì o no. -->
> <!-- (b) Al livello del 5%, si rifiuta o non si rifiuta H_0: lambda = 0 contro H_1: lambda diverso da 0? -->
> <!-- (c) Qual è il minimo numero intero h di periodi dopo il quale almeno il {{a04_02.q}}% del disequilibrio iniziale è stato assorbito? -->
> <!-- (d) Quale quota del disequilibrio iniziale, in percentuale, risulta effettivamente assorbita dopo il numero di periodi trovato in (c)? -->

> [!abstract] Dati della Domanda 10
> La figura riporta l'autocorrelogramma (ACF, in alto) e l'autocorrelogramma parziale (PACF, in basso) dei residui $\hat u_t$ della relazione di lungo periodo, sui primi 12 ritardi, con le bande di confidenza al 95\%.
>
> ![ACF e PACF dei residui della relazione di lungo periodo.]({{a04_02.fig.correlogramma}}){width=85%}

> [!question] Testo della domanda
> **Domanda 10 *(3 punti)*.** Sulla base del grafico, si dica se i residui possano sembrare stazionari ed eventualmente si proponga un modello di tipo AR oppure MA per descriverli, motivandone la risposta.
>
> <!-- (a) Quanti dei primi 12 ritardi dell'ACF dei residui escono dalle bande di confidenza? -->
> <!-- (b) Sulla base del correlogramma, i residui sembrano stazionari? Si risponda sì o no. -->
> <!-- (c) Quale modello si propone per i residui: AR(p) oppure MA(q)? Si indichi il modello con il suo ordine. -->
<!-- /ex -->

# Brutta copia {.unnumbered}

Usate questo foglio per la brutta copia. Non staccatelo dal resto del compito. Quello che viene scritto di seguito non verrà comunque valutato.
