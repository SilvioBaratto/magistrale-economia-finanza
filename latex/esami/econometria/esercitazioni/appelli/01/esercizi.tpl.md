<!-- ex a01_01 -->
# Esercizio 1 — La spesa dei consumatori: reddito, età e proprietà della casa

**Nome:** ______  **Matricola:** ______

> [!abstract] Dati
> Si vuole analizzare quali variabili determinano la spesa mensile dei consumatori. A questo proposito sono state raccolte le seguenti osservazioni su un campione di $n = {{a01_01.n}}$ individui:
>
> - `spesa`: spesa mensile media (in dollari);
> - `reddito`: reddito personale, misurato in decine di migliaia di dollari (un'unità di `reddito` vale {{a01_01.unita}} dollari);
> - `eta`: età dell'individuo, in anni;
> - `proprietario`: variabile binaria che vale 1 se l'individuo è proprietario dell'abitazione in cui vive e 0 altrimenti.
>
> Nel campione `reddito` varia tra ${{a01_01.rmin|m}}$ e ${{a01_01.rmax|m}}$. Si consideri il modello
>
> $$\log(\text{spesa}) = \beta_0 + \beta_1\,\text{reddito} + \beta_2\,\text{reddito}^2 + \beta_3\,\text{eta} + \beta_4\,\text{proprietario} + \epsilon ,$$
>
> in cui il quadrato del reddito compare nella tabella come `sq_reddito`. Le stime OLS sono riportate di seguito. Se non specificato diversamente, si consideri sempre un livello di significatività $\alpha = 5\%$ per i test.
>
> {{a01_01.tab.ols}}

> [!question] Testo della domanda
> **Domanda 1 *(3 punti)*.** Si interpreti il coefficiente di `proprietario`. Di quanti anni deve aumentare l'età, a parità delle altre variabili, perché la spesa attesa si riduca del ${{a01_01.obiettivo}}\%$?
> <!-- (a) Di quanto varia in percentuale, in media, la spesa di un proprietario rispetto a quella di un non proprietario con lo stesso reddito e la stessa età? -->
> <!-- (b) Di quanti anni deve aumentare l'età, a parità delle altre variabili, perché la spesa attesa si riduca del {{a01_01.obiettivo}}%? -->

> [!question] Testo della domanda
> **Domanda 2 *(3 punti)*.** Una rivista sostiene che, a parità delle altre variabili, ${{a01_01.dx}}$ anni di età in più riducono la spesa attesa del ${{a01_01.rid}}\%$. Si costruisca un opportuno intervallo di confidenza approssimato al 95\% per verificare se l'affermazione risulta plausibile sulla base dei dati. Si motivi la risposta.
> <!-- (a) Qual è l'estremo inferiore dell'intervallo di confidenza al 95% per la variazione percentuale attesa 100 per {{a01_01.dx}} per beta3 della spesa quando l'età aumenta di {{a01_01.dx}} anni? -->
> <!-- (b) Qual è l'estremo superiore dell'intervallo? -->
> <!-- (c) L'affermazione della rivista, cioè 100 per {{a01_01.dx}} per beta3 uguale a -{{a01_01.rid}}, è compatibile con i dati, ossia il valore -{{a01_01.rid}} cade nell'intervallo? Si risponda sì o no. -->

> [!question] Testo della domanda
> **Domanda 3 *(3 punti)*.** Si dica se la relazione tra reddito e spesa risulta non lineare e se l'effetto marginale del reddito è decrescente. Possiamo valutare per quale valore del reddito l'effetto marginale si annulla, e tale valore è interpretabile alla luce del campo di variazione osservato? Si motivi la risposta.
> <!-- (a) Al livello del 5%, si decida se rifiutare o non rifiutare H0: beta2 = 0 contro H1: beta2 diverso da 0, cioè se la relazione fra reddito e log(spesa) è lineare. -->
> <!-- (b) Sulla base del modello stimato e con evidenza statistica, l'effetto marginale del reddito su log(spesa) è decrescente al crescere del reddito? Si risponda sì o no. -->
> <!-- (c) A quale valore di reddito, in decine di migliaia di dollari, l'effetto marginale si annulla? -->
> <!-- (d) Il valore trovato in (c) cade nel campo di variazione osservato del reddito? Si risponda sì o no. -->

> [!abstract] Dati della Domanda 4
> Per ciascun regressore si è calcolato il fattore di inflazione della varianza $\text{VIF}(j)=1/(1-R(j)^2)$, dove $R(j)$ è il coefficiente di correlazione multipla fra la variabile $j$ e le altre variabili indipendenti del modello.
>
> **Fattori di inflazione della varianza (VIF).**
>
> {{a01_01.tab.vif}}

> [!question] Testo della domanda
> **Domanda 4 *(4 punti)*.** Sulla base di questi risultati cosa possiamo concludere? Possiamo affermare che la non significatività del coefficiente di `proprietario` dipenda da un problema di collinearità dei regressori? Rispetto al caso ideale in cui i regressori fossero indipendenti fra loro, di quanto ci si aspetta possa aumentare l'errore standard dei coefficienti legati al reddito? Si motivi la risposta.
> <!-- (a) Si usi la soglia 10 per il VIF. Quanti regressori presentano un VIF superiore alla soglia? -->
> <!-- (b) Il coefficiente di proprietario non risulta significativo al livello del 5%: la quasi-collinearità può spiegare questa non significatività? Si risponda sì o no. -->
> <!-- (c) Rispetto al caso ideale di regressori indipendenti, di quante volte ci si aspetta che sia gonfiato l'errore standard del coefficiente di reddito? -->
> <!-- (d) E quello del coefficiente di sq_reddito? -->

> [!abstract] Dati della Domanda 5
> Sul modello stimato vengono eseguiti due test di eteroschedasticità:
>
> {{a01_01.tab.het}}

> [!question] Testo della domanda
> **Domanda 5 *(3 punti)*.** Si commentino criticamente i risultati dei due test al livello del 5\%. Possiamo concludere che il modello sia omoschedastico? Inoltre, l'eventuale eteroschedasticità implicherebbe $E[\epsilon\mid X]\neq 0$? Si motivi la risposta.
> <!-- (a) Per il test di White si decida se rifiutare o non rifiutare al livello del 5% l'ipotesi nulla del test, cioè che non ci sia la forma di eteroschedasticità che il test considera (il software la chiama omoschedasticità). -->
> <!-- (b) Per il test di Breusch-Pagan si decida se rifiutare o non rifiutare al livello del 5% l'ipotesi nulla del test, cioè che non ci sia la forma di eteroschedasticità che il test considera (il software la chiama omoschedasticità). -->
> <!-- (c) Sulla base dei due test si può concludere che il modello sia certamente omoschedastico? Si risponda sì o no. -->
> <!-- (d) L'eventuale eteroschedasticità implicherebbe E[eps | X] diverso da 0? Si risponda sì o no. -->
<!-- /ex -->

<!-- ex a01_02 -->
# Esercizio 2 — Indice azionario: prezzi spot e futures

> [!abstract] Dati
> Si considerano i prezzi mensili di un indice azionario (`spot`) e dei relativi contratti futures sullo stesso indice (`futures`), osservati per $n = {{a01_02.n}}$ mesi, da gennaio 2012 a dicembre 2019. La figura rappresenta le due serie.
>
> ![Prezzi mensili dello spot e dei futures dell'indice.]({{a01_02.fig.serie}}){width=85%}

> [!abstract] Dati della Domanda 6
> Per valutare la stazionarietà di queste due serie sono state stimate le seguenti regressioni di Dickey-Fuller aumentate, con una costante. Il valore critico del test al 5\% è ${{a01_02.cv|m}}$ in entrambi i casi.
>
> {{a01_02.tab.adf_f}}
>
> {{a01_02.tab.adf_s}}

> [!question] Testo della domanda
> **Domanda 6 *(3 punti)*.** Si dica se le serie sono stazionarie o non stazionarie, motivando brevemente la risposta.
> <!-- (a) Qual è il valore della statistica t del test ADF per spot? -->
> <!-- (b) Per futures, si decida se rifiutare o non rifiutare H0 (radice unitaria). -->
> <!-- (c) Per spot, si decida se rifiutare o non rifiutare H0 (radice unitaria). -->

> [!abstract] Dati della Domanda 7
> Si è stimata con gli OLS la relazione di lungo periodo $\text{spot}_t=a+b\,\text{futures}_t+u_t$ e si è applicato il test di Engle-Granger ai residui $\hat u_t$: il test ha p-value ${{a01_02.p_eg|m}}$.

> [!question] Testo della domanda
> **Domanda 7 *(3 punti)*.** Si consideri una combinazione lineare dei prezzi `spot` e `futures` e si verifichi se risulta possibile parlare di una relazione di cointegrazione tra le due variabili oppure no, motivandone la risposta.
> <!-- (a) Al livello del 5%, si decida se rifiutare o non rifiutare H0 del test di Engle-Granger, specificandone l'ipotesi nulla. -->
> <!-- (b) Tenendo conto anche del risultato della domanda 6, spot e futures sono cointegrate? Si risponda sì o no. -->

> [!abstract] Dati della Domanda 8
> Il modello a correzione dell'errore
>
> $$\Delta\text{spot}_t = \gamma_0 + \gamma_1\,\Delta\text{futures}_t + \lambda\,\text{ecm}_{t-1} + \epsilon_t ,\qquad \text{ecm}_{t-1}=\text{spot}_{t-1}-\hat a-\hat b\,\text{futures}_{t-1} ,$$
>
> viene stimato tramite OLS su $n = {{a01_02.n_ecm}}$ osservazioni, con errori standard HAC (kernel di Bartlett, larghezza di banda ${{a01_02.banda}}$), come segue:
>
> {{a01_02.tab.ecm}}

> [!question] Testo della domanda
> **Domanda 8 *(3 punti)*.** Si dica se questo modello risulta ben definito, anche sulla base dei risultati riportati ai punti precedenti. Si motivi la risposta.
> <!-- (a) Al livello del 5%, si decida se rifiutare o non rifiutare H0: lambda = 0 contro H1: lambda diverso da 0. -->
> <!-- (b) Il modello risulta ben definito, anche sulla base dei risultati delle domande 6 e 7? Si risponda sì o no. -->

> [!question] Testo della domanda
> **Domanda 9 *(4 punti)*.** Si valuti la velocità di adattamento del modello rispetto a un disequilibrio nella relazione di lungo periodo. Si determini se possibile il numero di periodi necessario perché venga assorbita una quota almeno pari a ${{a01_02.q}}\%$ del disequilibrio iniziale, ipotizzando che in $t-1$ si osservi un disequilibrio $z_{t-1}=\text{ecm}_{t-1}\neq 0$, che da $t$ in poi i prezzi `futures` restino costanti, che gli shock siano nulli e che si trascuri la costante. Si motivi la risposta.
> <!-- (a) Il periodo t è il primo periodo di aggiustamento. Quale quota del disequilibrio iniziale, in percentuale, viene assorbita nel primo periodo di aggiustamento? -->
> <!-- (b) Dopo k periodi di aggiustamento il disequilibrio residuo è z_{t+k-1}. Qual è il minimo numero intero k di periodi dopo il quale è stata assorbita una quota almeno pari a {{a01_02.q}}% del disequilibrio iniziale? -->

> [!abstract] Dati della Domanda 10
> La figura riporta la funzione di autocorrelazione (ACF) e di autocorrelazione parziale (PACF) campionarie della serie delle differenze prime dei prezzi `futures`, `d_futures`.
>
> ![ACF e PACF della serie `d_futures`: la fascia colorata è la banda al 95\% attorno allo zero.]({{a01_02.fig.correlogramma}}){width=85%}

> [!question] Testo della domanda
> **Domanda 10 *(3 punti)*.** Si dica se la serie possa sembrare stazionaria ed eventualmente si proponga un modello di tipo AR oppure MA per descriverla, motivandone la risposta.
> <!-- (a) La serie può sembrare stazionaria? Si risponda sì o no. -->
> <!-- (b) Il modello proposto è di tipo AR (sì) oppure MA (no)? Si risponda sì o no. -->
> <!-- (c) Qual è l'ordine del modello proposto? -->
<!-- /ex -->

# Brutta copia {-}

Usate questo foglio per la brutta copia. Non staccatelo dal resto del compito. Quello che viene scritto di seguito non verrà comunque valutato.
