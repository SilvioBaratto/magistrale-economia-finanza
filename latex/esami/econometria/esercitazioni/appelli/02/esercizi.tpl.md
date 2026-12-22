# Esercizio 1 — Gli stipendi dei calciatori professionisti

Nome: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Matricola: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<!-- ex a02_01 -->
> [!abstract] Dati
> Per $n = {{a02_01.n|m}}$ calciatori professionisti di campo (portieri esclusi) sono state osservate le seguenti variabili:
>
> - `salario`: stipendio annuo lordo (in migliaia di euro);
> - `gol`: gol segnati nell'ultima stagione;
> - `pres`: presenze nell'ultima stagione;
> - `esper`: anni di esperienza da professionista (nel campione da {{a02_01.supp_min}} a {{a02_01.supp_max}}), e `sq_esper` il suo quadrato;
> - `dif`, `cen`, `att`: variabili dummy che identificano in maniera univoca il ruolo del calciatore. `dif` vale 1 per i difensori, `cen` per i centrocampisti e `att` per gli attaccanti, e 0 altrimenti. Si noti che $\text{dif}+\text{cen}+\text{att}=1$ per ogni calciatore.
>
> Si consideri il modello
>
> $$\log(\text{salario})=\beta_0+\beta_1\,\text{gol}+\beta_2\,\text{pres}+\beta_3\,\text{esper}+\beta_4\,\text{esper}^2+\delta_1\,\text{dif}+\delta_2\,\text{cen}+\delta_3\,\text{att}+\epsilon .$$
>
> Salvo diversa indicazione i test sono al livello di significatività del 5\%. Le stime sono riportate di seguito; il programma ha omesso automaticamente una delle variabili.

> [!abstract] Dati
> **Stime OLS.**
>
> {{a02_01.tab.ols}}

> [!question] Testo della domanda
> **Domanda 1 *(3 punti)*.** Si dica, motivandone la risposta, quale ruolo rappresenta la categoria di riferimento e perché il programma ha omesso una delle tre variabili dummy. Si interpreti il coefficiente di `att`. Se si stimasse il modello senza costante includendo tutte e tre le dummy di ruolo, quanto varrebbe il coefficiente di `att`?
>
> <!-- (a) Si indichi con 1 il ruolo di difensore, con 2 quello di centrocampista e con 3 quello di attaccante: quale ruolo è la categoria di riferimento, cioè quale dummy è stata omessa dall'output? Si risponda con il numero del ruolo. -->
> <!-- (b) Di quanto è più alto, in percentuale e in media, il salario di un attaccante rispetto a quello di un calciatore del ruolo di riferimento, a parità di altre caratteristiche? Si usi l'approssimazione logaritmica, cioè 100 volte il coefficiente. -->
> <!-- (c) Si supponga di ristimare il modello eliminando la costante e mantenendo tutte e tre le dummy di ruolo, oltre alle altre variabili: quanto varrebbe il coefficiente stimato di `att`? -->

> [!question] Testo della domanda
> **Domanda 2 *(3 punti)*.** Si proponga un sistema di ipotesi per verificare se il ruolo del calciatore rappresenta un fattore discriminante per questo modello, indicando la statistica test da utilizzare.
>
> <!-- (a) Quante restrizioni contiene l'ipotesi nulla? -->
> <!-- (b) Con quanti gradi di libertà al denominatore si valuta la statistica F del test? -->

> [!question] Testo della domanda
> **Domanda 3 *(3 punti)*.** Si dica, motivandone la risposta, se l'esperienza ha un impatto non lineare sul salario e se l'effetto marginale risulta crescente o decrescente. Si valuti il livello di esperienza che garantisce un salario atteso massimo.
>
> <!-- (a) Si decida se rifiutare o non rifiutare H0: β4 = 0 contro H1: β4 ≠ 0. -->
> <!-- (b) Con evidenza statistica (test unilaterale o intervallo di confidenza su β4), l'effetto marginale dell'esperienza sul log(salario) diminuisce al crescere dell'esperienza? Si risponda sì o no. -->
> <!-- (c) A quanti anni di esperienza il salario atteso è massimo? Si risponda con due decimali. -->

> [!abstract] Dati
> Per valutare l'ipotesi di eteroschedasticità sono stati eseguiti due test sui residui $\hat\epsilon$. L'ipotesi nulla in entrambi i casi è che i coefficienti del modello usato per il test siano congiuntamente non significativi.
>
> {{a02_01.tab.bp}}
>
> {{a02_01.tab.white}}

> [!question] Testo della domanda
> **Domanda 4 *(4 punti)*.** Si commentino criticamente i risultati dei due test al livello del 5\%. Possiamo affermare che $E[\epsilon|X]\neq 0$? È opportuno utilizzare errori standard robusti? Si motivi la risposta.
>
> <!-- (a) Con il test di Breusch-Pagan si rifiuta o non si rifiuta l'ipotesi nulla del test, cioè che non ci sia la forma di eteroschedasticità che il test considera (il software la chiama omoschedasticità)? -->
> <!-- (b) Con il test di White si rifiuta o non si rifiuta l'ipotesi nulla del test, cioè che non ci sia la forma di eteroschedasticità che il test considera (il software la chiama omoschedasticità)? -->
> <!-- (c) È opportuno usare errori standard robusti all'eteroschedasticità? Si risponda sì o no. -->
> <!-- (d) I due test permettono di affermare che E[ε|X] ≠ 0? Si risponda sì o no. -->

> [!question] Testo della domanda
> **Domanda 5 *(3 punti)*.** Si dica di quanto varia in percentuale il salario atteso di un calciatore che segna ${{a02_01.dgol|m}}$ gol in più, a parità delle altre caratteristiche. Di quanto dovrebbe aumentare il numero di gol segnati per osservare un incremento atteso del salario del ${{a02_01.obiettivo|m}}\%$?
>
> <!-- (a) Di quanto varia in percentuale, in media, il salario di un calciatore che segna {{a02_01.dgol|m}} gol in più, a parità di altre caratteristiche? Si usi l'approssimazione logaritmica, cioè 100 volte il coefficiente. -->
> <!-- (b) Di quanti gol in più dovrebbe aumentare il numero di gol perché il salario atteso aumenti del {{a02_01.obiettivo|m}}%, a parità di altre caratteristiche? Si usi l'approssimazione logaritmica. -->

> [!question] Testo della domanda
> **Domanda 6 *(3 punti)*.** Un dirigente sostiene che una presenza in più faccia aumentare il salario atteso di meno dell'${{a02_01.riv|m}}\%$. Si definisca un opportuno sistema di ipotesi e si dica se, al livello del 5\%, i dati consentono di sostenere questa affermazione. Si motivi la risposta.
>
> <!-- (a) Si indichi con c la soglia su β2 (il valore del coefficiente, non una percentuale) che traduce l'affermazione: quanto vale c? -->
> <!-- (b) Si calcoli il rapporto t = (stima di β2 meno c) diviso l'errore standard di β2, con gli errori standard della tabella. -->
> <!-- (c) Al livello del 5%, si decida se rifiutare o non rifiutare H0: β2 maggiore o uguale a c contro H1: β2 minore di c, con il quantile unilaterale 1,645. -->
<!-- /ex -->

# Esercizio 2 — Consumo di elettricità e PIL

Nome: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Matricola: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<!-- ex a02_02 -->
> [!abstract] Dati
> Si dispone di osservazioni annuali dal ${{a02_02.anno0|m}}$ al ${{a02_02.anno1|m}}$ ($T={{a02_02.T|m}}$) sul consumo di elettricità pro capite (`elet`) e sul PIL pro capite (`pil`) di un Paese. L'analisi è condotta sui logaritmi delle due serie, rappresentati nella Figura 2\.1. Salvo diversa indicazione i test sono al livello di significatività del 5\%.
>
> ![Le serie $\log(\text{elet})$ e $\log(\text{pil})$.]({{a02_02.fig.serie}}){width=85%}

> [!abstract] Dati
> Per la Domanda 7 si è eseguito il test di Dickey-Fuller aumentato, con due ritardi della differenza, sui livelli e sulle differenze prime delle due serie. Il valore critico al 5\% è ${{a02_02.cv|m}}$.
>
> {{a02_02.tab.adf}}

> [!question] Testo della domanda
> **Domanda 7 *(3 punti)*.** Si definisca con precisione la regressione ADF utilizzata, l'ipotesi nulla e quella alternativa. Si dica se le serie sono stazionarie e se ne determini l'ordine di integrazione.
>
> <!-- (a) Per log(elet) in livello, si decida se rifiutare o non rifiutare l'ipotesi nulla di radice unitaria. -->
> <!-- (b) Lo stesso per log(pil) in livello. -->
> <!-- (c) Qual è l'ordine di integrazione di log(elet), cioè quante volte occorre differenziare la serie per ottenerne una stazionaria? -->

> [!abstract] Dati
> Per la Domanda 8 la relazione fra i livelli
>
> $$\log(\text{elet}_t)=\alpha+\beta\,\log(\text{pil}_t)+u_t$$
>
> è stata stimata con OLS (nella tabella `l_pil` è $\log(\text{pil})$).
>
> {{a02_02.tab.statica}}

> [!question] Testo della domanda
> **Domanda 8 *(4 punti)*.** Il test di Engle-Granger sui residui $\hat u_t$ fornisce un p-value di ${{a02_02.p_eg|m}}$. Si dica se questo risultato risulta credibile sulla base dei risultati precedenti. Possiamo parlare di una relazione di cointegrazione oppure no? Si interpreti, se possibile, il coefficiente di `l_pil`. Si motivi la risposta.
>
> <!-- (a) Al livello del 5%, si decida se rifiutare o non rifiutare l'ipotesi nulla del test di Engle-Granger, che è l'assenza di cointegrazione. -->
> <!-- (b) Alla luce dei risultati della Domanda 7, l'esito del test è credibile, cioè coerente con gli ordini di integrazione delle due serie? Si risponda sì o no. -->
> <!-- (c) La regressione in livelli è ben definita, cioè i suoi coefficienti si possono leggere come una relazione di lungo periodo fra le due serie? Si risponda sì o no. -->

> [!abstract] Dati
> Per la Domanda 9 si considera la relazione fra le differenze, $\Delta\log(\text{elet}_t)=\alpha+\beta\,\text{Dpil}_t+u_t$, con $\text{Dpil}=\Delta\log(\text{pil})$. Il test QLR calcolato su questa regressione fornisce un p-value pari a ${{a02_02.p_qlr|m}}$ in corrispondenza del {{a02_02.anno_t}}. La tabella riporta le stime di $\beta$ sull'intero campione e sui due sottocampioni separati da quella data.
>
> {{a02_02.tab.qlr}}

> [!question] Testo della domanda
> **Domanda 9 *(3 punti)*.** Possiamo affermare che i break strutturali non sono un problema per la regressione in differenze? Si motivi la risposta.
>
> <!-- (a) Al livello del 5%, si decida se rifiutare o non rifiutare l'ipotesi nulla di stabilità dei parametri. -->
> <!-- (b) I break strutturali sono un problema per la regressione stimata sull'intero campione? Si risponda sì o no. -->
> <!-- (c) Di quanto cambia la stima di β passando dal primo al secondo sottocampione, cioè stima nel secondo meno stima nel primo? -->

> [!abstract] Dati
> La Figura 2\.2 riporta l'autocorrelogramma (ACF, in alto) e l'autocorrelogramma parziale (PACF, in basso) della serie $\text{Dpil}=\Delta\log(\text{pil})$, sui primi ${{a02_02.k|m}}$ ritardi. La fascia azzurra è la banda di significatività al 5\%, $\pm 1{,}96/\sqrt{ {{a02_02.n_d|m}} }$.
>
> ![ACF e PACF della serie $\text{Dpil}$.]({{a02_02.fig.correlogramma}}){width=85%}

> [!question] Testo della domanda
> **Domanda 10 *(3 punti)*.** Sulla base della Figura 2\.2, si dica se la serie $\text{Dpil}$ risulta stazionaria, ed eventualmente si proponga un modello di tipo AR oppure MA per descriverla, motivandone la risposta.
>
> <!-- (a) La serie sembra stazionaria? Si risponda sì o no. -->
> <!-- (b) Il modello proposto è di tipo AR? Si risponda sì o no. -->
> <!-- (c) Qual è l'ordine del modello proposto? -->
<!-- /ex -->

# Brutta copia {-}

Usate questo foglio per la brutta copia. Non staccatelo dal resto del compito. Quello che viene scritto di seguito non verrà comunque valutato.
