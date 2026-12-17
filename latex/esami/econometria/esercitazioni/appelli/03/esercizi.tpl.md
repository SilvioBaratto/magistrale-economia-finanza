<!-- ex a03_01 -->
# Esercizio 1 — Formazione finanziata e tasso di scarto

\noindent Nome: \underline{\hspace{7cm}} \hfill Matricola: \underline{\hspace{4cm}}

> [!abstract] Dati
> Un'agenzia regionale ha finanziato corsi di formazione per i dipendenti di alcune aziende manifatturiere. Per misurare l'effetto della formazione sulla qualità della produzione, su $n = {{a03_01.n}}$ aziende sono state osservate le seguenti variabili:
>
> - `scarto`: tasso di scarto, cioè il numero di pezzi difettosi ogni 100 pezzi prodotti;
> - `fin`: variabile dummy, uguale a 1 se l'azienda ha ricevuto il finanziamento per la formazione e a 0 altrimenti;
> - `ore`: ore annue di formazione per dipendente;
> - `vendite`: fatturato annuo, in milioni di euro.
>
> Si consideri il Modello 1
>
> $$\log(\text{scarto}) = \beta_0 + \beta_1\,\text{fin} + \beta_2\,\text{ore} + \beta_3\,\text{ore\_fin} + \epsilon ,$$
>
> dove $\text{ore\_fin}=\text{ore}\times\text{fin}$. Le stime sono riportate di seguito.
>
> **Stime OLS del Modello 1.** Errori standard robusti rispetto all'eteroschedasticità, variante HC1.
>
> {{a03_01.tab.m1}}

> [!note] Nota
> Se non specificato diversamente, si consideri sempre un livello di significatività $\alpha=5\%$.

> [!question] Testo della domanda
> **Domanda 1 *(3 punti)*.** Si calcoli la variazione percentuale attesa del tasso di scarto associata a un'ora di formazione in più per dipendente, per le aziende finanziate e per quelle non finanziate. Si verifichi se tale effetto dipende dal finanziamento, definendo le ipotesi nulla e alternativa. Si motivi la risposta.
>
> <!-- (a) Di quanto varia in percentuale, in media, il tasso di scarto di un'azienda finanziata per un'ora di formazione in più per dipendente? -->
> <!-- (b) E quello di un'azienda non finanziata? -->
> <!-- (c) Al livello del 5%, si decida se rifiutare o non rifiutare $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$ (cioè se l'effetto di un'ora di formazione sul tasso di scarto dipende dal finanziamento). -->

Risposta:

> [!question] Testo della domanda
> **Domanda 2 *(4 punti)*.** Si considerino due aziende. L'azienda A ha ricevuto il finanziamento e fornisce ${{a03_01.ore_a}}$ ore annue di formazione per dipendente; l'azienda B non lo ha ricevuto e ne fornisce ${{a03_01.ore_b}}$. Si definisca il differenziale atteso di $\log(\text{scarto})$ fra A e B e se ne calcoli la stima. Per la combinazione lineare rilevante l'errore standard robusto è pari a ${{a03_01.se_comb|m}}$. Si definisca un opportuno sistema di ipotesi per verificare se le due aziende hanno tassi di scarto attesi diversi oppure no. Si motivi la risposta.
>
> <!-- (a) Si definisca il differenziale atteso di log(scarto) fra A e B (A meno B) e se ne calcoli la stima. -->
> <!-- (b) Al livello del 5%, si decida se rifiutare o non rifiutare $H_0:\text{E}[\log(\text{scarto})\mid A]=\text{E}[\log(\text{scarto})\mid B]$ (i valori attesi di log(scarto) coincidono) contro l'alternativa bilaterale. -->

Risposta:

> [!question] Testo della domanda
> **Domanda 3 *(3 punti)*.** Possiamo affermare che, in un'azienda non finanziata, ${{a03_01.ore3}}$ ore annue di formazione in più per dipendente riducano il tasso di scarto di più del ${{a03_01.riv3}}\%$? Si definisca un opportuno sistema di ipotesi e si motivi la risposta.
>
> <!-- (a) Quanto vale la statistica $t$ del test, calcolata come (stima meno valore sotto $H_0$) diviso errore standard, per $H_0:{{a03_01.ore3|m}}\,\beta_2\geq -{{a03_01.riv3|m}}/100$ contro $H_1:{{a03_01.ore3|m}}\,\beta_2< -{{a03_01.riv3|m}}/100$? -->
> <!-- (b) Al livello del 5%, si decida se rifiutare o non rifiutare $H_0$ (test unilaterale). -->

Risposta:

![Residui del Modello 1 contro i valori predetti.]({{a03_01.fig.residui}}){width=85%}

> [!question] Testo della domanda
> **Domanda 4 *(3 punti)*.** La Figura 1 evidenzia la relazione tra residui e valori predetti del Modello 1. Sulla base del grafico, possiamo concludere qualcosa relativamente all'ipotesi di omoschedasticità o di eteroschedasticità? L'eventuale eteroschedasticità implicherebbe $\text{E}[\epsilon\mid X]\neq 0$? Qual è il ruolo degli errori standard robusti usati nelle stime? Si motivi la risposta.
>
> <!-- (a) Dal grafico, la varianza dei residui del Modello 1 sembra costante al variare dei valori predetti? Si risponda sì o no. -->
> <!-- (b) L'eventuale eteroschedasticità implicherebbe E[epsilon|X] diverso da zero? Si risponda sì o no. -->
> <!-- (c) Gli errori standard usuali dell'OLS, calcolati assumendo l'omoschedasticità, sarebbero affidabili per i test $t$ sui coefficienti del Modello 1? Si risponda sì o no. -->

Risposta:

> [!abstract] Dati della Domanda 5
> Si consideri ora il Modello 2, che aggiunge $\log(\text{vendite})$ per tenere conto della dimensione aziendale,
>
> $$\log(\text{scarto}) = \beta_0 + \beta_1\,\text{fin} + \beta_2\,\text{ore} + \beta_3\,\text{ore\_fin} + \beta_4\,\log(\text{vendite}) + \epsilon ,$$
>
> le cui stime, con gli stessi errori standard robusti HC1, sono riportate di seguito (`l_vendite` è $\log(\text{vendite})$).
>
> {{a03_01.tab.m2}}
>
> Si è stimata infine la regressione ausiliaria $\log(\text{vendite})=\delta_0+\delta_1\,\text{fin}+\delta_2\,\text{ore}+\delta_3\,\text{ore\_fin}+u$, anch'essa con errori standard robusti HC1.
>
> {{a03_01.tab.aux}}

> [!question] Testo della domanda
> **Domanda 5 *(3 punti)*.** Comparando queste stime con quelle del Modello 1, possiamo affermare che la stima dell'effetto delle ore nel Modello 1 soffra di distorsione da variabile omessa? Se ne quantifichino entità e segno. Si motivi la risposta.
>
> <!-- (a) Si indichi con $\tilde\beta_2$ la stima di $\beta_2$ nel Modello 1 e con $\hat\beta_2$ quella nel Modello 2. Quanto vale, in punti percentuali, $100\,(\tilde\beta_2-\hat\beta_2)$? -->
> <!-- (b) Al livello del 5%, si decida se rifiutare o non rifiutare $H_0:\beta_4=0$ contro $H_1:\beta_4\neq 0$ nel Modello 2. -->
> <!-- (c) Al livello del 5%, la stima di $\beta_2$ nel Modello 1 soffre di distorsione da variabile omessa dovuta a `l_vendite`? Si risponda sì o no. -->

Risposta:

> [!question] Testo della domanda
> **Domanda 6 *(3 punti)*.** Si consideri il Modello 2 e un'azienda non finanziata con tasso di scarto pari a ${{a03_01.s0}}$. Un consulente sostiene che una giornata di formazione in più per dipendente ({{a03_01.giornata}} ore) riduca il tasso di scarto di ${{a03_01.c6|m}}$ punti. Si dica se l'affermazione è compatibile con i dati, definendo un opportuno sistema di ipotesi (si usi $\Delta\text{scarto}\approx\text{scarto}\times\Delta\log(\text{scarto})$). Si motivi la risposta.
>
> <!-- (a) Di quanti punti varia, secondo la stima del Modello 2, il tasso di scarto di questa azienda (scarto pari a {{a03_01.s0}}, cioè {{a03_01.s0}} pezzi difettosi ogni 100) se la formazione aumenta di una giornata per dipendente, pari a {{a03_01.giornata}} ore? -->
> <!-- (b) Al livello del 5%, si decida se rifiutare o non rifiutare $H_0$: la variazione attesa dello scarto è di $-{{a03_01.c6|m}}$ punti, contro l'alternativa bilaterale. -->

Risposta:
<!-- /ex -->

<!-- ex a03_02 -->
# Esercizio 2 — PIL di due paesi: stazionarietà, cointegrazione e correzione dell'errore

> [!abstract] Dati
> Si considera il prodotto interno lordo reale trimestrale di due paesi, dal primo trimestre 1985 al quarto trimestre 2015 ($T = {{a03_02.T}}$ trimestri):
>
> - `pil_a`: PIL reale del paese A, in 100 volte il logaritmo;
> - `pil_b`: PIL reale del paese B, in 100 volte il logaritmo.
>
> Una variazione di una unità vale quindi circa un punto percentuale. L'andamento delle due serie è riportato nella Figura 2.

![Serie storiche del PIL trimestrale dei due paesi: `pil_a` (a sinistra) e `pil_b` (a destra).]({{a03_02.fig.serie}}){width=85%}

> [!question] Testo della domanda
> **Domanda 7 *(4 punti)*.** Si proponga un test di radice unitaria di tipo ADF adeguato per le due serie, definendo con precisione la regressione (un'analisi preliminare indica per ciascuna serie una dinamica AR({{a03_02.p}})), l'ipotesi nulla e quella alternativa. Con quale valore critico al 5\% (${{a03_02.cv_c|m}}$ con la sola costante, ${{a03_02.cv_t|m}}$ con costante e trend) va confrontata la statistica? Si motivi la risposta.
>
> <!-- (a) La regressione di Dickey-Fuller di ciascuna serie deve includere il trend deterministico, secondo la regola pratica delle slide? Si risponda sì o no. -->
> <!-- (b) Quanti coefficienti (costante compresa) ha la regressione di Dickey-Fuller di ciascuna serie? -->
> <!-- (c) Con quale valore critico va confrontata la statistica $t$? -->

Risposta:

> [!abstract] Dati della Domanda 8
> Le statistiche $t$ del test di Dickey-Fuller aumentato per le due serie, calcolate con la regressione della Domanda 7, sono le seguenti.
>
> {{a03_02.tab.adf}}
>
> Si considera inoltre la relazione di lungo periodo $\text{pil\_a}_t=\alpha+\beta\,\text{pil\_b}_t+u_t$, stimata con OLS.
>
> {{a03_02.tab.lungo}}
>
> Il test di Engle-Granger sui residui della relazione di lungo periodo ha p-value ${{a03_02.p_eg|m}}$.

> [!question] Testo della domanda
> **Domanda 8 *(3 punti)*.** Si dica se le serie risultano stazionarie oppure no. Possiamo parlare di una relazione di cointegrazione oppure no? Si motivi la risposta.
>
> <!-- (a) Al livello del 5%, per `pil_a` si decida se rifiutare o non rifiutare $H_0:\delta=0$ (radice unitaria). -->
> <!-- (b) Si decida lo stesso per `pil_b`. -->
> <!-- (c) Si decida se rifiutare o non rifiutare l'ipotesi nulla di assenza di cointegrazione del test di Engle-Granger. -->
> <!-- (d) Si può parlare di una relazione di cointegrazione fra `pil_a` e `pil_b`? Si risponda sì o no. -->

Risposta:

> [!abstract] Dati della Domanda 9
> Il modello a correzione dell'errore
>
> $$\Delta\text{pil\_a}_t=\gamma_0+\gamma_1\,\Delta\text{pil\_b}_t+\lambda\,\text{ecm}_{t-1}+\epsilon_t ,\qquad \text{ecm}_{t-1}=\text{pil\_a}_{t-1}-\hat\alpha-\hat\beta\,\text{pil\_b}_{t-1} ,$$
>
> viene stimato tramite OLS come segue, usando le osservazioni dal 1985:2 al 2015:4 ($T = {{a03_02.n_ecm}}$).
>
> {{a03_02.tab.ecm}}
>
> Il correlogramma dei residui, con ACF in alto e PACF in basso sui primi 12 ritardi e le bande di confidenza al 95\%, è riportato in Figura 3.

![ACF e PACF dei residui del modello a correzione dell'errore.]({{a03_02.fig.correlogramma}}){width=85%}

> [!question] Testo della domanda
> **Domanda 9 *(3 punti)*.** Il modello risulta bilanciato? Occorre ri-specificare la dinamica di breve o di lungo periodo? Si motivi la risposta.
>
> <!-- (a) Il modello è bilanciato, cioè con variabili dello stesso ordine di integrazione, e ha un meccanismo di correzione dell'errore, al livello del 5%? Si risponda sì o no. -->
> <!-- (b) Quanti dei primi 12 ritardi dell'ACF dei residui escono dalle bande di confidenza al 95%? -->
> <!-- (c) Occorre ri-specificare la dinamica di breve periodo del modello, per esempio aggiungendo ritardi di $\Delta\text{pil\_a}$ e di $\Delta\text{pil\_b}$? Si risponda sì o no. -->
> <!-- (d) Occorre ri-specificare la relazione di lungo periodo? Si risponda sì o no. -->

Risposta:

> [!question] Testo della domanda
> **Domanda 10 *(3 punti)*.** Si ipotizzi che al tempo $t$ si osservi $\text{pil\_a}_t-\hat\alpha-\hat\beta\,\text{pil\_b}_t={{a03_02.d|m}}$. Cosa ci si aspetta per la crescita di `pil_a` nel periodo successivo (più veloce o più lenta)? Ponendo pari a zero costante, $\Delta\text{pil\_b}_{t+1}$ e shock, quale quota del disequilibrio viene assorbita in $t+1$? Si motivi la risposta.
>
> <!-- (a) La variazione attesa $\Delta\text{pil\_a}_{t+1}$ è inferiore a quella che si avrebbe con $\text{ecm}_t=0$, a parità di $\Delta\text{pil\_b}_{t+1}$ e di shock nullo? Si risponda sì o no. -->
> <!-- (b) Quanto vale, in punti e con il suo segno, la differenza fra la variazione attesa $\Delta\text{pil\_a}_{t+1}$ con $\text{ecm}_t={{a03_02.d|m}}$ e quella con $\text{ecm}_t=0$ (la prima meno la seconda)? -->
> <!-- (c) Si supponga che `pil_b` non cresca in $t+1$ ($\Delta\text{pil\_b}_{t+1}=0$) e che costante e shock siano trascurabili: quale percentuale del disequilibrio $\text{ecm}_t$ viene assorbita nel periodo $t+1$? -->

Risposta:
<!-- /ex -->

\newpage

> [!note] Brutta copia
> Usate questo foglio per la brutta copia. Non staccatelo dal resto del compito. Quello che viene scritto di seguito non verrà comunque valutato.
