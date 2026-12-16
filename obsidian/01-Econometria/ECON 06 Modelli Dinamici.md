---
title: "Introduzione ai Modelli Dinamici"
tags:
  - corso/econometria
  - tipo/lezione
corso: "[[Econometria]]"
source: "ECON_Teoria_06_Modelli-Dinamici.pdf"
pages: 108
text_layer: true
verified: true
generated: 2026-07-10
---

## Introduzione alle serie storiche

In econometria si fa largo uso di dati di serie storica, cioè osservazioni su una o più variabili economiche raccolte nel tempo. Gli eventi economici hanno una natura dinamica: il passato contribuisce a determinare, almeno in parte, il presente e, di conseguenza, la componente temporale pesa molto nella spiegazione e nell'interpretazione dei fatti economici. Per questo motivo in econometria sono stati sviluppati diversi modelli dinamici che catturano questo aspetto. I dati di serie storica sono ordinabili in modo oggettivo e universalmente accettato.

Questi dati sono molto diversi dai dati in cross-section: si tratta di dati **dipendenti**, cioè di osservazioni relative a un'unica entità che si protraggono nel tempo.

## Definizione di processo stocastico e serie storica

> [!abstract] Definizione
> In termini semplicistici, un **processo stocastico** è definito come una sequenza di variabili casuali $Y_t$ indicizzate da un indice $t$. Nel seguito, $t$ appartiene all'insieme dei numeri naturali $(0,1,\dots,t,\dots)$.
>
> Si assume che ognuna delle osservazioni sia descritta da una variabile casuale $Y_t$ per cui:
> - la media marginale di ogni $Y_t$ è $E[Y_t]=\mu_t$;
> - la varianza marginale di ogni $Y_t$ è $\mathrm{Var}(Y_t)=\sigma_t^2$;
> - l'**autocorrelazione** tra due qualsiasi elementi del processo è
> $$
> \mathrm{Corr}(Y_t,Y_s)=\frac{E[(Y_t-\mu_t)(Y_s-\mu_s)]}{\sqrt{\sigma_t^2\sigma_s^2}}.
> $$
>
> Una **serie storica** è una sequenza finita di variabili casuali in cui l'indice $t=1,\dots,T$ indica il tempo. Spesso con "serie storica" si intende anche la traiettoria osservata del processo stocastico.
>
> ![](assets/econ-06/fig01.png)
>
> **Figura 1** — Esempio di serie storica: Fed funds mensili osservati da luglio 1954 ad ottobre 2022. Il tasso di riferimento della Federal Reserve cresce marcatamente tra la fine degli anni '70 e i primi '80 (picco vicino al 20%) e poi scende fino a valori prossimi allo zero.
>
> ![](assets/econ-06/fig02.png)
>
> **Figura 2** — Stima della distribuzione di probabilità dei tassi per decadi. Si nota che la distribuzione di $Y_t$ tende a cambiare nel tempo (forma e posizione delle distribuzioni stimate cambiano decade per decade), quindi è difficile ipotizzare che le osservazioni siano identicamente distribuite.

Nel modello di regressione l'ipotesi I.I.D. comprende, oltre all'indipendenza, l'identica distribuzione delle osservazioni: tutte le unità provengono da una popolazione omogenea, descritta da un'unica distribuzione di probabilità e quindi da un'unica media e un'unica varianza.

## Notazione: ritardi, differenza prima, variazione percentuale

> [!abstract] Definizione
> Si consideri la variabile $Y$ che si assume osservabile nel tempo:
> - $Y_t$ è la realizzazione della variabile osservata al tempo $t$, $t=1,\dots,T$;
> - $Y_{t-j}$ è il ritardo $j$-esimo di $Y_t$;
> - la **differenza prima** di una variabile $Y_t$ è definita da
> $$\Delta Y_t = Y_t - Y_{t-1};$$
> - la **variazione percentuale** della serie $Y_t$ tra i periodi $t$ e $t-1$ è
> $$100\times\Delta\log Y_t = 100(\log Y_t - \log Y_{t-1}) \approx 100\times\frac{\Delta Y_t}{Y_{t-1}}.$$
>
> Infatti, sapendo che $\log(X+a)-\log X \approx a/X$ se $a\to 0$, si ha che
> $$
> 100\times[\log Y_t - \log Y_{t-1}] = 100\times[\log(Y_{t-1}+\Delta Y_t)-\log Y_{t-1}] \approx 100\times\frac{\Delta Y_t}{Y_{t-1}}, \quad \text{se } \Delta Y_t \to 0.
> $$

La differenza prima misura la variazione tra due periodi consecutivi, che per un'attività finanziaria è ciò che determina il guadagno o la perdita. Poiché una variazione assoluta non dice quanto pesi rispetto al livello della serie, si considera la differenza dei logaritmi, definita per serie a valori strettamente positivi, come i prezzi, e interpretabile come rendimento. La variazione su $j$ periodi è $Y_t-Y_{t-j}$ (con dati giornalieri un anno corrisponde a circa 252 giorni di contrattazione).

## La trasformazione logaritmica e la stabilizzazione della varianza

> [!note] Dimostrazione
> Nell'analisi empirica spesso accade che, invece di analizzare la serie storica originale, risulti più conveniente considerare opportune trasformazioni monotone crescenti del tipo $Y_t = T(Z_t)$. In molti casi una trasformazione logaritmica consente di **stabilizzare la varianza** della serie trasformata.
>
> Si consideri la trasformazione generica $Y_t=T(Z_t)$ e il suo sviluppo in serie di Taylor al primo ordine attorno alla media di $Z_t$, cioè $\mu_t$:
> $$T(Z_t) \approx T(\mu_t) + T'(\mu_t)(Z_t-\mu_t).$$
>
> Si consideri una serie storica $Z_t$ la cui varianza sia proporzionale al quadrato della media, cioè $\mathrm{Var}(Z_t)=\sigma_t^2 = c\mu_t^2$, con $c$ costante positiva. Questa condizione si verifica spesso nelle serie storiche macroeconomiche e finanziarie.
>
> Considerando $Y_t = T(Z_t) = \log(Z_t)$, per cui $T'(\mu_t)=1/\mu_t$, si ottiene
> $$
> \mathrm{Var}(Y_t) \approx \mathrm{Var}\big(T(\mu_t)+T'(\mu_t)(Z_t-\mu_t)\big) = 0 + \frac{1}{\mu_t^2}\underbrace{\mathrm{Var}(Z_t)}_{\text{per ip. }\sigma_t^2=c\mu_t^2} = c\,\frac{1}{\mu_t^2}\mu_t^2 = c.
> $$
> Quindi la varianza della serie trasformata $Y_t=\log(Z_t)$ non dipende più da $t$ (in approssimazione di primo ordine, come lo sviluppo di Taylor): la trasformazione logaritmica ha stabilizzato la varianza.

## Distribuzioni condizionali e distribuzione congiunta

> [!abstract] Definizione
> I modelli per le serie storiche descrivono, come tutti i modelli di regressione, l'evoluzione delle **medie condizionali**. Rispetto ai modelli di regressione classica, mirano anche a misurare la relazione tra presente e passato di una certa variabile.
>
> Più in generale, lo scopo dei modelli per le serie storiche è approssimare le **distribuzioni condizionali** dei dati; in particolare cercano di approssimare
> $$
> p(Y_t|X_t) = p(Y_t|Y_{t-1},Y_{t-2},Y_{t-3},\dots).
> $$
> La distribuzione condizionale descrive, da un punto di vista statistico, il comportamento della variabile $Y_t$ una volta che si osserva tutto quello che è successo prima, avendo quindi informazioni esatte su $Y_{t-1},Y_{t-2},\dots$ fino a $Y_1$.
>
> In un'ottica di stima di massima verosimiglianza, tutte le distribuzioni condizionali contribuiscono a definire la **distribuzione congiunta**, cioè la distribuzione di probabilità dei dati nel loro insieme, $p(Y_1,Y_2,\dots,Y_T)$. In generale, la distribuzione congiunta si ottiene come prodotto delle distribuzioni condizionali:
> $$
> p(Y_1,Y_2,\dots,Y_T) = p(Y_1)p(Y_2|Y_1)\dots p(Y_t|Y_{t-1},Y_{t-2},\dots,Y_1)\dots p(Y_T|Y_{T-1},\dots,Y_1).
> $$

## Esempio: verosimiglianza di un modello AR(1) Normale

> [!example] Esempio
> Si consideri il modello di regressione
> $$
> Y_t = \alpha + \beta Y_{t-1} + \epsilon_t,
> $$
> che suggerisce che il dato odierno $Y_t$ dipenda dall'osservazione misurata nel periodo precedente, $Y_{t-1}$, più uno shock $\epsilon_t$ che misura una variazione della variabile dipendente oggi, non predicibile. Ad esempio $\epsilon_t$ può essere una variabile casuale con media 0 e varianza $\sigma^2$.
>
> In questo caso il generico regressore $X_t$ coincide con la variabile $Y$ osservata al periodo precedente, cioè $Y_{t-1}$. La distribuzione condizionale è descritta dalle seguenti medie e varianze:
> - media condizionale: $E[Y_t|Y_{t-1},Y_{t-2},\dots] = \alpha+\beta Y_{t-1}$;
> - varianza condizionale: $\mathrm{Var}[Y_t|Y_{t-1},Y_{t-2},\dots] = \sigma^2$.
>
> Ipotizzando che $\epsilon_t$ sia una v.c. Normale con media 0 e varianza $\sigma^2$, si ottiene
> $$
> p(Y_t|Y_{t-1},Y_{t-2},\dots,Y_1) \sim N\big(\underbrace{\alpha+\beta Y_{t-1}}_{E[Y|X]},\ \underbrace{\sigma^2}_{\mathrm{Var}[Y|X]}\big).
> $$
>
> Di conseguenza la funzione di verosimiglianza è
> $$
> p(Y_1,\dots,Y_T) = p(Y_1)p(Y_2|Y_1)p(Y_3|Y_2)\dots p(Y_T|Y_{T-1})
> $$
> $$
> \propto \prod_{t=2}^{T} \frac{1}{\sigma\sqrt{2\pi}}\exp\left[-\frac{1}{2\sigma^2}(Y_t-\alpha-\beta Y_{t-1})^2\right]
> = \frac{1}{(2\pi\sigma^2)^{(T-1)/2}}\exp\left\{-\frac{\sum_{t=2}^{T}(Y_t-\alpha-\beta Y_{t-1})^2}{2\sigma^2}\right\}.
> $$
>
> Il prodotto ha $T-1$ fattori, da $t=2$ a $t=T$, e il fattore $p(Y_1)$ è trascurato nella proporzionalità.

## La distribuzione marginale

> [!abstract] Definizione
> Scopo dell'analisi statistica delle serie storiche è descrivere come la distribuzione condizionale della variabile dipendente evolve nel tempo. La distribuzione condizionale non deve essere confusa con quella marginale, che descrive la variabile $Y$ al netto del fattore tempo.
>
> La distribuzione marginale di $Y_t$ può essere calcolata dalla distribuzione congiunta di $Y_t$ e $Y_{t-1}$ sommando le probabilità di tutti i possibili risultati per i quali $Y$ assume un valore specifico. Se $Y_{t-1}$ potesse assumere $k$ valori diversi $y_1,\dots,y_k$, allora la probabilità marginale che $Y_t$ assuma il valore $y$ è
> $$
> p(Y_t=y) = \sum_{i=1}^{k} \Pr(Y_t=y,\ Y_{t-1}=y_i).
> $$

## Esempio: distribuzioni marginale e condizionale nell'albero binomiale

> [!example] Esempio
> Si consideri un modello statistico, detto **albero binomiale**, che cerca di approssimare l'andamento di una serie storica finanziaria; è utilizzato di solito nel *pricing* di titoli derivati.
>
> Si consideri la variabile $S$ che descrive il prezzo nel tempo di una *security*. Si ipotizzi che oggi (giorno 0) il prezzo sia 4\$. Il giorno 1 il prezzo può raddoppiare (evento $H$) con probabilità 0.4, o dimezzarsi (evento $T$) con probabilità 0.6. Lo stesso accade per il giorno 2. $S_0,S_1,S_2$ sono le variabili che descrivono il prezzo nei tre giorni analizzati.
>
> ![](assets/econ-06/fig03.png)
>
> **Figura 3** — Esempio di albero binomiale: da $S_0=4$ si diramano $S_1(H)=8$ e $S_1(T)=2$; da $S_1(H)=8$ si diramano $S_2(HH)=16$ e $S_2(HT)=4$; da $S_1(T)=2$ si diramano $S_2(TH)=4$ e $S_2(TT)=1$. Sono riportate tutte le traiettorie possibili del prezzo nei due giorni successivi ad oggi, con le relative probabilità di transizione (0.4 per il ramo "raddoppia", 0.6 per il ramo "dimezza").
>
> La distribuzione condizionale tra un giorno è
> $$
> p(S_1=s_1|S_0=4) = \begin{cases} s_1=8, & p=0.4 \\ s_1=2, & p=0.6\end{cases}
> $$
>
> Le distribuzioni condizionali tra due giorni risultano
> $$
> p(S_2=s_2|S_1=8) = \begin{cases} s_2=16, & p=0.4 \\ s_2=4, & p=0.6\end{cases}
> \qquad
> p(S_2=s_2|S_1=2) = \begin{cases} s_2=4, & p=0.4 \\ s_2=1, & p=0.6\end{cases}
> $$
>
> La distribuzione marginale dopo il primo giorno è
> $$
> p(S_1=s_1) = \begin{cases} s_1=8, & p=0.4 \\ s_1=2, & p=0.6\end{cases}
> $$
>
> La distribuzione marginale tra due giorni risulta quindi
> $$
> p(S_2=s_2) = \begin{cases}
> s_2=16, & p=0.4^2 \\
> s_2=4, & p=0.4\times0.6+0.6\times0.4 \\
> s_2=1, & p=0.6^2
> \end{cases}
> $$
> si ottengono così i valori numerici $p(S_2=16)=0.16$, $p(S_2=4)=0.48$, $p(S_2=1)=0.36$, che sommano a 1. Si noti la differenza concettuale rispetto alle distribuzioni condizionali sopra riportate: la marginale "integra via" l'informazione su $S_1$.

## Autocorrelazione: definizione, ACF e PACF

> [!abstract] Definizione
> Nelle serie temporali è lecito aspettarsi che il valore di $Y$ al tempo $t$ sia dipendente dal proprio valore nel periodo precedente. La correlazione di una serie con i propri valori ritardati è detta **autocorrelazione** (o correlazione seriale): è la dipendenza lineare tra le realizzazioni di una variabile osservata in due istanti temporali diversi.
>
> Se, ad esempio, esiste un'autocorrelazione positiva, ci si aspetta che se $Y_{t-1}>0$, in media, anche $Y_t$ tenderà ad assumere valori positivi; oppure, al contrario, un'osservazione negativa sarà seguita da un'altra osservazione negativa.
>
> Si definisce la $j$-esima autocorrelazione $\rho_j$ come
> $$
> \rho_j = \frac{\mathrm{Cov}(Y_t,Y_{t-j})}{\sqrt{\mathrm{Var}(Y_t)\mathrm{Var}(Y_{t-j})}}.
> $$
>
> Lo stimatore della covarianza è
> $$
> \widehat{\mathrm{Cov}}(Y_t,Y_{t-j}) = \frac{1}{T-j-1}\sum_{t=j+1}^{T}(Y_t-\bar Y_{j+1,T})(Y_{t-j}-\bar Y_{1,T-j}),
> $$
> dove $\bar Y_{j+1,T}$ è la media campionaria calcolata sulle osservazioni $t=j+1,\dots,T$. Quindi lo stimatore della correlazione, nell'ipotesi che $\mathrm{Var}(Y_t)=\mathrm{Var}(Y_{t-j})$, è
> $$
> \hat\rho_j = \frac{\widehat{\mathrm{Cov}}(Y_t,Y_{t-j})}{\widehat{\mathrm{Var}}(Y_t)}.
> $$
>
> La **funzione di autocorrelazione (ACF)** descrive in maniera sintetica la struttura di correlazione tra $Y_t$ ed $Y_{t-j}$, indicata con $\rho_j$ per qualsiasi $j\ge 1$. Una rappresentazione grafica di tale dipendenza al variare di $j$ è detta **correlogramma**.
>
> Il coefficiente di **autocorrelazione parziale** misura la dipendenza di $Y_t$ da $Y_{t-j}$ al netto dei valori intermedi $Y_{t-1},\dots,Y_{t-j+1}$. La **funzione di autocorrelazione parziale (PACF)** descrive in maniera sintetica la sequenza di queste statistiche al variare di $j$. Per una serie stazionaria $\rho_j$ è il coefficiente di $Y_{t-j}$ nella regressione semplice di $Y_t$ su $Y_{t-j}$, mentre l'autocorrelazione parziale di ordine $j$ è il coefficiente di $Y_{t-j}$ nella regressione multipla di $Y_t$ su $Y_{t-1},\dots,Y_{t-j}$, cioè l'ultimo coefficiente della regressione; per $j=1$ le due coincidono.
>
> ![](assets/econ-06/fig04.png)
>
> **Figura 4** — Dipendenza tra $Y_t$ e $Y_{t-j}$, $j=1,2,3,10$ (serie "ar3"; i pannelli sono etichettati ar3_1, ar3_2, ar3_3, ar3_10): quattro scatterplot di $Y_t$ contro i propri ritardi mostrano che la nuvola di punti è più "allineata" (correlata) per ritardi bassi e diventa più dispersa (meno correlata) all'aumentare del ritardo.
>
> ![](assets/econ-06/fig05.png)
>
> **Figura 5** — Correlogramma della serie $Y_t$ (ar3): l'ACF decresce lentamente e resta oltre le bande per circa i primi dieci ritardi, mentre la PACF supera le bande solo ai primissimi ritardi (coerente con un processo autoregressivo di ordine basso); le bande tratteggiate rappresentano i limiti di significatività $\pm 1.96/\sqrt{T}$.

## Il test di Ljung-Box per l'autocorrelazione

> [!tip] Teorema
> La struttura di autocorrelazione di una serie storica fornisce importanti informazioni, utili (i) per identificare un modello appropriato per i dati e (ii) per verificare se il modello proposto è corretto. Occorre quindi controllare se le osservazioni presentano un'autocorrelazione seriale significativa. Tale verifica si basa sullo studio delle autocorrelazioni campionarie $\hat\rho_j$, $j=1,2,\dots$, che al variare del ritardo $j$ descrivono l'**autocorrelogramma**.
>
> Si dimostra che, sotto opportune ipotesi,
> $$
> \sqrt{T}\,\hat\rho_j \to N(0,1).
> $$
>
> Quindi, per verificare l'ipotesi nulla $H_0:\rho_j=0$ si può usare la statistica $\sqrt{T}\hat\rho_j$ e calcolare l'opportuno p-value con la distribuzione $N(0,1)$.
>
> Molto spesso si è interessati a verificare ipotesi più complesse, ad esempio l'ipotesi nulla congiunta $H_0:\rho_1=\rho_2=\dots=\rho_j=0$, cioè che le prime $j$ correlazioni siano nulle. Il **test di Ljung-Box** si basa sulla statistica
> $$
> Q_{LB}(j) = T(T+2)\sum_{i=1}^{j}\frac{\hat\rho_i^2}{T-i} \to \chi^2_j,
> $$
> ed è quindi possibile calcolare l'opportuno p-value.
>
> ![](assets/econ-06/fig06.png)
>
> **Figura 6** — Esempio di autocorrelogramma (serie "linvpc"): evidenzia la dipendenza tra un'osservazione della serie ed i suoi ritardi; sia ACF che PACF mostrano un picco marcato al primo ritardo, superiore alle bande di significatività.
>
> Come esempio numerico, si consideri la funzione di autocorrelazione di $y_t$ per 12 ritardi:
>
> | LAG | ACF | Q-stat. | [p-value] |
> |---|---|---|---|
> | 1 | 0.5941 *** | 15.1699 | [0.000] |
> | 2 | 0.1864 | 16.6981 | [0.000] |
> | 3 | -0.0987 | 17.1372 | [0.001] |
> | 4 | -0.0255 | 17.1674 | [0.002] |
> | 5 | 0.1031 | 17.6713 | [0.003] |
> | 6 | 0.1613 | 18.9365 | [0.004] |
> | 7 | 0.2280 | 21.5325 | [0.003] |
> | 8 | 0.1696 | 23.0087 | [0.003] |
> | 9 | 0.1315 | 23.9214 | [0.004] |
> | 10 | 0.0556 | 24.0896 | [0.007] |
> | 11 | 0.0110 | 24.0964 | [0.012] |
> | 12 | 0.0475 | 24.2268 | [0.019] |
>
> Tutti i p-value della statistica $Q_{LB}(j)$ sono piccoli (≤ 0.019): si rifiuta l'ipotesi nulla di assenza di autocorrelazione fino al ritardo 12.

## Modelli statici e il Capital Asset Pricing Model (CAPM)

> [!example] Esempio
> Il primo esempio di regressione statica riguarda la regressione semplice tra due variabili $Y$ ed $X$ in cui la relazione è definita da
> $$
> Y_t = \beta_0 + \beta_1 X_t + \epsilon_t, \qquad t=1,\dots,T.
> $$
> Il nome "statico" deriva dal fatto che si modella una relazione **contemporanea** tra le due grandezze. Questi modelli descrivono relazioni di lungo periodo, situazioni in cui l'economia si ipotizza essere in equilibrio. Sono proposti quando sembra ragionevole ipotizzare che $X$ abbia un impatto immediato su $Y$; quindi, se $\Delta\epsilon_t=0$, si può scrivere
> $$
> \Delta Y_t = \beta_1 \Delta X_t.
> $$
>
> Un esempio di modello statico è il CAPM. Un'idea rilevante della finanza moderna è che un investitore ha bisogno di un incentivo finanziario per assumere un rischio, cioè il rendimento atteso rischioso dovrebbe sempre essere maggiore di quello non rischioso. Il CAPM formalizza l'idea che il rischio dell'investimento è legato al rischio del mercato, approssimato tramite un **portafoglio di mercato**. Il CAPM si basa sulla relazione
> $$
> r_t - r_f = \beta(r_{mt}-r_f) + \epsilon_t,
> $$
> in cui $r_t$ ed $r_{mt}$ sono i rendimenti di un titolo rischioso e del portafoglio di mercato al tempo $t$, mentre $r_f$ è il rendimento di un titolo risk-free.
>
> ![](assets/econ-06/fig07.png)
>
> **Figura 7** — Serie storiche del rendimento dell'indice Standard & Poor's 500 (portafoglio di mercato) e del titolo rischioso Boeing Co., dal 1996 al 2006: le due serie mostrano un andamento comovente, con la volatilità di Boeing generalmente amplificata rispetto a quella dell'indice.
>
> Stime OLS usando le 130 osservazioni 1996:02-2006:11, variabile dipendente: return_ba
>
> | VARIABILE | COEFFICIENTE | ERRORE STD | STAT T | P-VALUE |
> |---|---|---|---|---|
> | return_sp | 0.781803 | 0.161229 | 4.849 | <0.00001 *** |
>
> Media della variabile dipendente = 0.729731; Deviazione standard della variabile dipendente = 8.77071; Somma dei quadrati dei residui = 8452.02; Errore standard dei residui = 8.09441; R-quadro = 0.154171; R-quadro corretto = 0.154171; Statistica F (1, 129) = 23.5132 (p-value < 0.00001); Statistica Durbin-Watson = 1.92748.
>
> Un titolo con $\beta$ minore di 1 risulta meno rischioso rispetto al portafoglio di mercato e ha quindi un eccesso di rendimento atteso minore rispetto al portafoglio stesso. In pratica, un incremento dell'1% al tempo $t$ dell'eccesso di rendimento del portafoglio di mercato (S&P500) comporta in media un incremento dello 0.78% del rendimento di Boeing (una regressione OLS misura un'associazione, non prova il nesso causale).
>
> Il valore di
> $$
> R^2 = \frac{\hat\beta_i^2 \hat\sigma_M^2}{\hat\sigma_i^2} = 0.15
> $$
> può essere interpretato come la percentuale di rischio sistematico sul rischio complessivo.

## Motivazioni per la specificazione dinamica dei modelli

Esistono almeno due ragioni per ricorrere alla specificazione dinamica dei modelli.
- Da un lato vi è l'esigenza di giungere ad una migliore comprensione del funzionamento nel tempo del sistema oggetto di studio, differenziando, ad esempio, il comportamento di breve periodo da quello di lungo periodo.
- Dall'altro lato vi può essere la necessità di disporre di un modello che, utilizzando osservazioni provenienti da serie storiche, abbia caratteristiche idonee a produrre buone previsioni.

Quindi l'idea è considerare modelli che, oltre a relazioni statiche tra variabili, incorporino relazioni tra variabili differite nel tempo, quindi dinamiche.

## Il processo white noise

> [!abstract] Definizione
> Una successione di variabili aleatorie $\epsilon_t$ si dice **white noise** (o rumore bianco) se ha le seguenti proprietà:
> $$
> E[\epsilon_t] = 0 \qquad \forall t
> $$
> $$
> E[\epsilon_t \epsilon_s] = \begin{cases}\sigma_\epsilon^2 & \text{se } t=s \\ 0 & \text{altrimenti.}\end{cases}
> $$
>
> Questo modello in generale non è adeguato per descrivere dati reali, che sono molto spesso dipendenti; viene tuttavia utilizzato spesso per definire il processo che descrive il termine di errore (in inglese *noise*) di modelli più generali.
>
> ![](assets/econ-06/fig08.png)
>
> **Figura 8** — Esempio di dati generati da un modello White Noise: la serie oscilla in modo irregolare attorno a zero, senza pattern visibile, con ampiezza compresa circa tra $-3$ e $3$.
>
> ![](assets/econ-06/fig09.png)
>
> **Figura 9** — Grafico dell'autocorrelogramma di un modello White Noise: né l'ACF né la PACF mostrano valori significativamente diversi da zero, coerentemente con l'assenza di dipendenza seriale.

## Modelli a media mobile MA(1) e MA(q)

> [!abstract] Definizione
> Una semplice estensione del modello White Noise si ottiene facendo dipendere l'osservazione presente dagli shock passati. Uno shock non è prevedibile con l'informazione del periodo precedente, ma può avere ripercussioni anche sul periodo successivo, per le aspettative e l'inerzia che genera: la dipendenza dallo shock passato descrive questo effetto. Questa categoria di modelli prende il nome di **Moving Average (MA)**. Il modello MA(1), in cui l'osservabile dipende esclusivamente dallo shock passato e da quello presente, è
> $$
> Y_t = \alpha + \epsilon_t + \theta\epsilon_{t-1}, \qquad \epsilon_t \sim WN(0,\sigma^2).
> $$
>
> L'autocorrelogramma di $Y_t$ si calcola come segue:
> $$
> \mathrm{Cov}(Y_t,Y_{t-j}) = \begin{cases}
> (1+\theta^2)\sigma^2 & \text{se } j=0 \\
> \theta\sigma^2 & \text{se } j=1 \\
> 0 & \text{altrimenti.}
> \end{cases}
> $$
>
> Nel caso $j=0$ si ha $\mathrm{Var}(Y_t)=\sigma^2+\theta^2\sigma^2$, perché $\mathrm{Cov}(\epsilon_t,\epsilon_{t-1})=0$; il risultato coincide con la varianza di un MA($q$) riportata più sotto.
>
> Per la dimostrazione si ricordi che la sequenza $\epsilon_t$ soddisfa $\mathrm{Cov}(\epsilon_t,\epsilon_{t-j})=0$ per $j\ge 1$. Di conseguenza
> $$
> \mathrm{Cov}(Y_t,Y_{t-1}) = \mathrm{Cov}(\alpha+\epsilon_t+\theta\epsilon_{t-1},\ \alpha+\epsilon_{t-1}+\theta\epsilon_{t-2}) = \theta\sigma^2.
> $$
> La correlazione a ritardi superiori a 1 risulta sempre nulla.
>
> ![](assets/econ-06/fig10.png)
>
> **Figura 10** — Grafico di una serie storica MA(1) con $\theta=-0.7$ e $\sigma=0.9$: la serie oscilla in modo irregolare, con frequenti inversioni di segno tra osservazioni consecutive, più "frastagliata" del white noise puro; con $\theta<0$ la correlazione al ritardo 1 è negativa ($\rho_1=\theta/(1+\theta^2)\approx-0.47$).
>
> Nella generalizzazione MA(q) l'osservazione di oggi dipende da $q$ shock passati:
> $$
> Y_t = \alpha + \epsilon_t + \theta_1\epsilon_{t-1} + \dots + \theta_q \epsilon_{t-q}.
> $$
> La media marginale è $E[Y_t]=\alpha$. La varianza marginale è
> $$
> \mathrm{Var}[Y_t] = \sigma^2\left(1+\theta_1^2+\dots+\theta_q^2\right).
> $$
> In generale, la funzione di autocorrelazione di un modello MA(q) assume valori diversi da 0 solo ai primi $q$ ritardi. Media, varianza e covarianze non dipendono da $t$, e le covarianze dipendono solo dal ritardo: un modello MA è quindi stazionario per qualunque valore dei parametri.
>
> Come esempio, si consideri il modello MA(2) $Y_t = \alpha + \epsilon_t + \theta_1\epsilon_{t-1}+\theta_2\epsilon_{t-2}$. La struttura di autocorrelazione si calcola come segue.
>
> A ritardo 1:
> $$
> \mathrm{Cov}(Y_t,Y_{t-1}) = \mathrm{Cov}(\epsilon_t+\theta_1\epsilon_{t-1}+\theta_2\epsilon_{t-2},\ \epsilon_{t-1}+\theta_1\epsilon_{t-2}+\theta_2\epsilon_{t-3}) = \sigma^2\theta_1+\sigma^2\theta_1\theta_2 = \theta_1\sigma^2(1+\theta_2).
> $$
>
> A ritardo 2:
> $$
> \mathrm{Cov}(Y_t,Y_{t-2}) = \mathrm{Cov}(\epsilon_t+\theta_1\epsilon_{t-1}+\theta_2\epsilon_{t-2},\ \epsilon_{t-2}+\theta_1\epsilon_{t-3}+\theta_2\epsilon_{t-4}) = \sigma^2\theta_2.
> $$
>
> Per ritardi $j>2$:
> $$
> \mathrm{Cov}(Y_t,Y_{t-j}) = \mathrm{Cov}(\epsilon_t+\theta_1\epsilon_{t-1}+\theta_2\epsilon_{t-2},\ \epsilon_{t-j}+\theta_1\epsilon_{t-j-1}+\theta_2\epsilon_{t-j-2}) = 0.
> $$
>
> ![](assets/econ-06/fig11.png)
>
> **Figura 11** — Grafico di una serie storica di un modello MA(2) con $\theta_1=-0.9,\theta_2=0.7,\sigma=0.9$: la serie oscilla in modo irregolare, con frequenti inversioni di segno come nel MA(1); con questi parametri $\rho_1<0$ ($\rho_1\approx-0.67$) e $\rho_2>0$ ($\rho_2\approx0.30$).
>
> ![](assets/econ-06/fig12.png)
>
> **Figura 12** — Autocorrelogramma del modello MA(2) precedente: l'ACF mostra valori significativi solo ai primi due ritardi, come previsto dalla teoria per un MA(2); anche la PACF è marcata soprattutto ai primi due ritardi (in teoria, per un MA, la PACF decade gradualmente senza annullarsi).

Un'ACF che si annulla bruscamente dopo un certo ritardo $q$, senza un decadimento graduale, suggerisce un modello MA($q$). La PACF decade invece senza annullarsi: un MA(1) con $|\theta|<1$ ammette infatti una rappresentazione equivalente in cui $Y_t$ dipende da tutto il proprio passato: si esprime lo shock $\epsilon_{t-1}$ tramite $Y_{t-1}$ e lo shock $\epsilon_{t-2}$ e si itera la sostituzione, che è un'identità e non cambia la natura del processo. Il peso di $Y_{t-k}$ risulta in valore assoluto $|\theta|^k$ e decresce con $k$. Nel MA(1) la PACF, che si ottiene da regressioni di $Y_t$ sui propri ritardi, risulta quindi diversa da zero a ogni ritardo e decrescente in valore assoluto.

## Esempio: il modello di Roll per il bid-ask spread (MA(1))

> [!example] Esempio
> In finanza il modello MA(1) può servire a descrivere l'andamento di un rendimento atteso in presenza di uno spread tra prezzi di domanda e di offerta.
>
> In alcuni mercati (NYSE) i *market maker* forniscono liquidità comprando e vendendo quantità rilevanti di asset in maniera anonima, senza modificarne sostanzialmente il prezzo. In cambio si riservano il diritto di vendere gli asset ad un prezzo leggermente maggiore rispetto a quello di acquisto. Essi acquistano un asset al prezzo *bid* $P_b$ e cercano di venderlo al prezzo *ask* $P_a$; la differenza $S=P_a-P_b$, detta **bid-ask spread**, è di solito piccola. Lo spread è anche un indicatore della liquidità del mercato: più è piccolo, più il mercato è liquido.
>
> Si consideri la serie storica dei prezzi intra-giornalieri di un asset finanziario osservata per 15 giorni nel mercato NYSE.
>
> ![](assets/econ-06/fig13.png)
>
> **Figura 13** — Prezzi intra-giornalieri dell'asset: la serie oscilla tra circa 1.05 e 1.23, con andamento a zig-zag rapido tipico dei dati ad alta frequenza intraday. L'asse orizzontale arriva a circa 12300 osservazioni, cioè al campione usato nella stima più sotto.
>
> Nel modello di Roll (1984) il prezzo osservato $P_t$ di un asset al tempo $t$ è
> $$
> P_t = P_t^* + I_t\frac{S}{2} = P_t^* + \begin{cases} +S/2 & \text{con prob. } 0.5 \\ -S/2 & \text{con prob. } 0.5 \end{cases}
> $$
> dove: $S=P_a-P_b$ è lo spread; $P_t^*$ è il prezzo teorico (fondamentale) dell'asset in un mercato senza frizioni; $I_t$ è una sequenza di variabili binarie indipendenti (ipotesi necessaria per la covarianza nulla a ritardi superiori a 1) con $P(I_t=-1)=P(I_t=1)=0.5$, interpretabile come indicatore del tipo d'ordine: $+1$ se la transazione è iniziata dall'acquirente, $-1$ se dal venditore.
>
> Ipotizzando che il prezzo fondamentale non cambi, si calcola il rendimento
> $$
> \Delta P_t = (I_t-I_{t-1})\frac{S}{2}.
> $$
> Si dimostra che:
> - $E[\Delta P_t] = 0$ (coerente con la teoria dei mercati efficienti);
> - $\mathrm{Var}(\Delta P_t) = S^2/2$;
> - $\mathrm{Cov}(\Delta P_t,\Delta P_{t-1}) = -S^2/4 \Rightarrow \mathrm{Corr}(\Delta P_t,\Delta P_{t-1}) = -0.5$;
> - $\mathrm{Cov}(\Delta P_t,\Delta P_{t-j}) = 0,\ \forall j>1$.
>
> Questo modello riproduce esattamente la struttura di autocorrelazione di un modello MA(1). Il bid-ask spread induce quindi una correlazione negativa a ritardo 1 nella serie osservata dei rendimenti: fenomeno chiamato in letteratura **bid-ask bounce**.
>
> Intuitivamente, ipotizzando $P_t^* = (P_a+P_b)/2$, il prezzo osservabile risulta essere $P_a$ o $P_b$. Supponendo che il prezzo osservabile passato ($t-1$) sia $P_a$, oggi il prezzo sarà ancora $P_a$ oppure più basso ($P_b$). Come conseguenza:
> $$
> \Delta P_t = \begin{cases} 0 & \text{con prob. } 0.5 \\ -S & \text{con prob. } 0.5 \end{cases}
> $$
> L'autocorrelazione negativa a ritardo 1 (e non a ritardi successivi) emerge quindi in modo evidente. Per la teoria dei mercati efficienti il prezzo è quello del periodo precedente più uno shock imprevedibile e i rendimenti sono white noise, privi di autocorrelazione; nei dati ad alta frequenza si osserva invece un'autocorrelazione significativa al ritardo 1, spiegata dalla presenza del market maker.
>
> ![](assets/econ-06/fig14.png)
>
> **Figura 14** — Struttura di autocorrelazione (ACF e PACF) dei rendimenti calcolati sui dati di Figura 13: si osserva un unico valore negativo significativo al ritardo 1 nell'ACF, in linea con quanto atteso per un modello MA(1); la PACF mostra invece una struttura decrescente su più ritardi, tipica della rappresentazione AR di un processo MA.
>
> I modelli MA si stimano tipicamente per massima verosimiglianza. L'autocorrelazione al ritardo 1 indotta dallo spread è prevedibile, perché dipende dall'organizzazione del mercato: stimare il MA(1) permette di eliminarla e di analizzare la parte stocastica dei rendimenti, quella rilevante per le misure di rischio e di investimento. Stima dei parametri del modello MA(1) $Y_t = \alpha + \theta\epsilon_{t-1}+\epsilon_t$:
>
> Modello 2: MA, usando le osservazioni 1:002-124:017 (T = 12316). Stimato usando il filtro di Kalman (MV esatta). Variabile dipendente: rendimenti. Errori standard basati sull'Hessiana.
>
> | | coefficiente | errore std. | z | p-value |
> |---|---|---|---|---|
> | const | -8.20737e-06 | 9.22571e-06 | -0.8896 | 0.3737 |
> | theta_1 | -0.815431 | 0.00521480 | -156.4 | 0.0000 *** |
>
> Media var. dipendente -8.80e-06; SQM var. dipendente 0.007132; Media innovazioni -7.63e-07; SQM innovazioni 0.005545; Log-verosimiglianza 46503.13; Criterio di Akaike -93000.26; Criterio di Schwarz -92978.01; Hannan-Quinn -92992.81. (Note: SQM = scarto quadratico medio; E.S. = errore standard)

## Modelli autoregressivi AR(1) e AR(p)

> [!abstract] Definizione
> I modelli specificati per dati di serie storica servono spesso a prevedere una variabile di interesse. Il primo modello considerato è il **Modello Autoregressivo**, in cui una variabile è spiegata dal proprio passato tramite ritardi. Il modello più semplice è quello autoregressivo del primo ordine, **AR(1)**:
> $$
> Y_t = \beta_0 + \beta_1 Y_{t-1} + \epsilon_t.
> $$
> L'autocorrelogramma tipico per questo modello tende a decrescere a zero: $Y_t$ dipende fortemente dalle osservazioni vicine ($Y_{t-1},Y_{t-2},\dots$) ma non da quelle lontane. Ad esempio, ciò che è successo 10 giorni fa potrebbe non essere interessante per prevedere ciò che accadrà domani, mentre lo è ciò che è accaduto ieri, l'altro ieri e così via, con importanza decrescente, fino a diventare nulla ad un numero elevato di ritardi.
>
> ![](assets/econ-06/fig15.png)
>
> **Figura 15** — Grafico di una serie autocorrelata al primo ordine: la serie oscilla con maggiore persistenza rispetto al white noise, alternando fasi più prolungate sopra e sotto lo zero.
>
> ![](assets/econ-06/fig16.png)
>
> **Figura 16** — Autocorrelogramma del modello AR(1): l'ACF decresce gradualmente verso zero all'aumentare del ritardo, mentre la PACF mostra un unico picco significativo al ritardo 1, coerente con la teoria del modello AR(1).
>
> Il modello AR(1) utilizza solo l'informazione fornita da $Y_{t-1}$ per prevedere $Y_t$. Un'estensione naturale è il modello autoregressivo di ordine $p$:
> $$
> Y_t = \beta_0 + \beta_1 Y_{t-1} + \dots + \beta_p Y_{t-p} + \epsilon_t.
> $$
> Serve quando l'informazione rilevante non si esaurisce nell'ultima osservazione: con vendite mensili di gelati, ad esempio, per prevedere le vendite di agosto è più informativa l'osservazione di agosto dell'anno precedente (ritardo 12) di quella di tre mesi prima, quando se ne vende meno. La previsione per $Y_{T+1}$ è data da
> $$
> \hat Y_{T+1|T} = \hat\beta_0 + \hat\beta_1 Y_T + \dots + \hat\beta_p Y_{T-p+1}.
> $$
> Per la previsione a due passi di un AR(1) la ricorsione $Y_{T+2}=\beta_0+\beta_1Y_{T+1}+\epsilon_{T+2}$ richiede $Y_{T+1}$, che al tempo $T$ non è osservato. Il termine d'errore futuro ha media nulla e si pone uguale a zero; $Y_{T+1}$ si sostituisce con la sua previsione e si ottiene $\hat Y_{T+2|T}=\hat\beta_0+\hat\beta_1\hat Y_{T+1|T}$. Iterando la sostituzione si ricavano le previsioni a un numero qualsiasi di passi, e lo stesso procedimento vale per modelli più complessi.
>
> ![](assets/econ-06/fig17.png)
>
> **Figura 17** — Grafico di una serie autocorrelata al terzo ordine (AR(3)): la serie mostra fasi sopra e sotto lo zero più prolungate rispetto all'AR(1), con più lenta reversione verso lo zero; l'ampiezza delle oscillazioni è però minore (valori tra circa $-2.5$ e $3$).
>
> ![](assets/econ-06/fig18.png)
>
> **Figura 18** — Autocorrelogramma del modello AR(3): l'ACF decresce lentamente, restando positiva fino a circa il ritardo 12, mentre la PACF supera le bande di confidenza solo ai primi due ritardi (il terzo, di circa 0.1, resta all'interno; fuori banda c'è solo un valore isolato al ritardo 19), in linea con la teoria per un AR($p$), la cui PACF si annulla oltre il ritardo $p$ (qui $p=3$).

Nella regressione di $Y_t$ sui ritardi da 1 a $j>p$, i ritardi oltre $p$ hanno coefficiente nullo, come ogni regressore in eccesso rispetto al processo che genera i dati. Di qui la forma della PACF di un AR($p$), diversa da zero fino al ritardo $p$ e nulla oltre: guardare fino a quale ritardo la PACF è significativa suggerisce quanti ritardi inserire nel modello. Sui dati reali i segnali sono meno netti che su dati simulati, per cui ACF e PACF indicano un punto di partenza e non il modello definitivo. Se il modello di partenza ha più ritardi del necessario, alcuni coefficienti risultano non significativi e si eliminano gradualmente. Se ne ha troppo pochi, i ritardi omessi confluiscono nel termine d'errore: i residui risultano autocorrelati, l'ACF dei residui lo mostra e si aggiungono ritardi finché i residui sono compatibili con un white noise.

## I modelli ARMA

> [!abstract] Definizione
> Un modello **ARMA($p$,$q$)** combina una componente autoregressiva con $p$ ritardi e una a media mobile con $q$ ritardi. L'ARMA(1,1), ad esempio, è
> $$
> Y_t=\beta_0+\beta_1Y_{t-1}+\epsilon_t+\theta\epsilon_{t-1}.
> $$

Un ARMA descrive con pochi parametri una dipendenza temporale persistente per la quale un AR puro richiederebbe molti ritardi: se la PACF è significativa per dodici ritardi, un AR usa dodici coefficienti, e più parametri si stimano con minore precisione (principio di parsimonia). Il prezzo è un'interpretazione più difficile, perché i modelli ARMA sono strumenti puramente statistici.

Quando né l'ACF né la PACF si annullano bruscamente ma entrambe decrescono gradualmente verso zero, è più utile una combinazione delle due componenti: in un ARMA gli effetti della parte autoregressiva e di quella a media mobile si mescolano.

## Il modello autoregressivo misto ADL(p,q)

> [!abstract] Definizione
> I modelli visti finora sono modelli statistici, utili per fare previsioni. In economia, però, interessano più spesso le relazioni causali tra variabili, cioè il tipo di dipendenza che esiste tra grandezze economiche. Per analizzarle, quando i dati sono espressi in forma di serie storica, si usano modelli più generali detti **modelli autoregressivi misti** o **ADL(p,q)** ("Autoregressive Distributed Lag"), definiti come segue:
> $$
> Y_t = \beta_0+\beta_1 Y_{t-1}+\dots+\beta_p Y_{t-p}+\delta_0 X_t+\delta_1 X_{t-1}+\dots+\delta_q X_{t-q}+\epsilon_t,
> $$
> in cui la dinamica riguarda sia la parte autoregressiva (relativa a $Y$) sia la componente detta **a ritardi distribuiti** (legata a $X$). Nella componente a ritardi distribuiti l'effetto di $X$ su $Y$ si distribuisce nel tempo: le vendite di auto, ad esempio, possono dipendere dagli incentivi fiscali del periodo corrente e di quelli precedenti.

## Le ipotesi per la stima OLS nei modelli dinamici: il problema dell'esogenità

> [!note] Dimostrazione
> Per fare inferenza è necessario prima verificare se sono soddisfatte le ipotesi per gli OLS. Si consideri ad esempio il modello AR(1)
> $$
> Y_t = \beta Y_{t-1} + \epsilon_t.
> $$
> Nel modello di regressione semplice deve valere, tra l'altro, $E[\epsilon_i|X_1,\dots,X_N]=0,\ \forall i$. Nel contesto dinamico AR(1), l'unico regressore è $X_t\equiv Y_{t-1}$. La condizione di esogenità diviene quindi $E[\epsilon_t|Y_0,\dots,Y_{T-1}]=0,\ \forall t$, poiché i regressori delle $T$ equazioni sono $Y_0,\dots,Y_{T-1}$.
>
> Si dimostra che l'esogenità stretta non vale nei modelli dinamici. Se vale $E[\epsilon_t|X_t]=E[\epsilon_t|Y_{t-1}]=0$, allora $\mathrm{Cov}[\epsilon_t, Y_{t-1}]=0$. Si calcoli però
> $$
> E[\epsilon_t X_{t+1}] = E[\epsilon_t Y_t] = E[\epsilon_t(\beta Y_{t-1}+\epsilon_t)] = \beta\underbrace{E[\epsilon_t Y_{t-1}]}_{=0 \text{ per ip.}} + E[\epsilon_t^2] \neq 0.
> $$
> Quindi, nel caso di modelli dinamici, non può essere utilizzata l'ipotesi di stretta esogenità e non si può parlare di non distorsione (unbiasedness) dello stimatore OLS. È però ancora possibile dimostrare, sotto opportune ipotesi, che lo stimatore OLS è consistente (l'eventuale distorsione sparisce per $T$ sufficientemente grande). Tra queste ipotesi, al posto dell'esogenità stretta basta l'**esogenità debole**: ciascun regressore è incorrelato con l'errore dello stesso istante, $\mathrm{Cov}(X_t,\epsilon_t)=0$, condizione che nell'AR(1), dove $X_t\equiv Y_{t-1}$, è $E[\epsilon_t Y_{t-1}]=0$. Non è necessaria la normalità degli errori, purché abbiano momenti finiti.
>
> Non si può utilizzare l'ipotesi di indipendenza del vettore $(Y,X_1,\dots,X_K)$: i dati in serie storica per loro natura non sono indipendenti. È comunque possibile indebolire tale ipotesi sostituendola con opportune condizioni di regolarità sulla forma di dipendenza, ad esempio richiedendo che la serie storica sia stazionaria. La stazionarietà sostituisce così l'indipendenza e l'identica distribuzione, perché per dati stazionari, con ulteriori condizioni di natura più tecnica, valgono la legge dei grandi numeri e il teorema del limite centrale.
>
> Una serie storica è definita **stazionaria (debolmente)** se:
> - la media di $Y_t$ non dipende dal tempo, $E[Y_t]=\mu$;
> - la varianza di $Y_t$ non dipende da $t$, $\mathrm{Var}(Y_t)=\sigma^2$;
> - la struttura di dipendenza lineare dipende solo dalla distanza tra due osservazioni: $\mathrm{Cov}(Y_s,Y_t)=\gamma_{t-s}$.
>
> La terza condizione interviene nella stima dei coefficienti: nell'AR(1) lo stimatore OLS di $\beta$ è il rapporto tra la covarianza campionaria di $Y_t$ e $Y_{t-1}$ e la varianza campionaria di $Y_{t-1}$, calcolate su tutte le coppie di osservazioni contigue. Se la dipendenza tra osservazioni contigue cambia nel tempo, la stima è una media dei coefficienti dei diversi periodi, pesata con il contributo di ciascun periodo alla varianza di $Y_{t-1}$ (coincide con la media semplice solo se le varianze sono uguali), e non coincide con nessuno di essi: per avere un unico parametro valido dall'inizio alla fine del campione la dipendenza deve essere stabile. La stabilità del parametro è anche ciò che consente di usare la dipendenza stimata per prevedere: se il coefficiente che lega oggi a ieri vale 0.7, lo stesso coefficiente lega domani a oggi.
>
> Un altro caso di endogenità si ha con errore autocorrelato ed endogena ritardata. Si consideri il modello
> $$
> Y_t = \beta_1+\beta_2 X_t+\beta_3 Y_{t-1}+\varepsilon_t, \qquad \varepsilon_t=\rho\varepsilon_{t-1}+\upsilon_t.
> $$
> È vero che $E(Y_{t-1}\varepsilon_t)=0$? Sostituendo,
> $$
> Y_t = \beta_1+\beta_2 X_t+\beta_3 Y_{t-1}+\underbrace{\rho\varepsilon_{t-1}+\upsilon_t}_{\varepsilon_t}.
> $$
> Se $\rho\neq 0$, $\varepsilon_t$ risulta chiaramente correlata con $Y_{t-1}$ (poiché $Y_{t-1}$ dipende, tramite la sua stessa equazione, da $\varepsilon_{t-1}$). Di conseguenza il modello non descrive una media condizionale corretta:
> $$
> E(Y_t|X_t,Y_{t-1}) = \beta_1+\beta_2 X_t+\beta_3 Y_{t-1}+\underbrace{E(\varepsilon_t|X_t,Y_{t-1})}_{\neq 0}.
> $$
> OLS, di conseguenza, non è consistente in questo caso.

## L'ipotesi di stazionarietà nel caso AR(1)

> [!note] Dimostrazione
> Si consideri il modello AR(1) definito da $Y_t = \beta_0+\beta_1 Y_{t-1}+\epsilon_t$, con $\epsilon_t\sim WN(0,\sigma^2)$. Si cercano le condizioni sotto cui il modello risulta stazionario. Per semplicità si ipotizzi $\beta_0=0$; risolvendo all'indietro:
> $$
> Y_t = \beta_1\underbrace{Y_{t-1}}_{\beta_1 Y_{t-2}+\epsilon_{t-1}}+\epsilon_t = \beta_1^2 Y_{t-2}+\beta_1\epsilon_{t-1}+\epsilon_t = \dots = \sum_{j=0}^{\infty}\beta_1^j \epsilon_{t-j}.
> $$
>
> Per la media si ha
> $$
> E[Y_t] = \sum_{j=0}^{\infty}\beta_1^j E[\epsilon_{t-j}] = 0,
> $$
> che non dipende da $t$.
>
> Senza l'ipotesi $\beta_0=0$ la media marginale si ricava come segue. Con $|\beta_1|<1$ il processo è stazionario, quindi $E[Y_t]=E[Y_{t-1}]=\mu$, e il valore atteso di $Y_t=\beta_0+\beta_1Y_{t-1}+\epsilon_t$ diventa $\mu=\beta_0+\beta_1\mu$, da cui
> $$
> E[Y_t]=\frac{\beta_0}{1-\beta_1}.
> $$
> La media condizionale $E[Y_t|Y_{t-1}]=\beta_0+\beta_1Y_{t-1}$ varia invece con $Y_{t-1}$. La stazionarietà è un'ipotesi sui momenti marginali e non su quelli condizionali; i due sono comunque legati, perché dalla media condizionale si ricava quella marginale.
>
> La varianza non dipende da $t$ solo se $|\beta_1|<1$:
> $$
> \mathrm{Var}(Y_t) = \mathrm{Var}(\epsilon_t)\sum_{j=0}^{\infty}\beta_1^{2j} = \frac{\sigma^2}{1-\beta_1^2}.
> $$
> Nota: si ricordi che $\sum_{j=0}^{\infty}x^j = \frac{1}{1-x} \iff |x|<1$. In questa applicazione $x\equiv\beta_1^2$.
>
> La covarianza dipende unicamente dalla distanza tra le due osservazioni. Tramite opportune sostituzioni all'indietro si può scrivere
> $$
> Y_t = \beta_1^s Y_{t-s} + \sum_{j=0}^{s-1}\beta_1^j \epsilon_{t-j},
> $$
> per cui la covarianza tra $Y_t$ ed $Y_{t-s}$ risulta
> $$
> \mathrm{Cov}(Y_t,Y_{t-s}) = E[Y_t Y_{t-s}] = E\left[\left(\beta_1^s Y_{t-s}+\sum_{j=0}^{s-1}\beta_1^j\epsilon_{t-j}\right)Y_{t-s}\right]
> $$
> $$
> = \beta_1^s\mathrm{Var}[Y_{t-s}]+\sum_{j=0}^{s-1}\mathrm{Cov}(Y_{t-s},\beta_1^j\epsilon_{t-j}) = \beta_1^s\mathrm{Var}(Y_t).
> $$
> Nell'ultimo passaggio le covarianze tra $Y_{t-s}$ e gli shock $\epsilon_{t-j}$, $j=0,\dots,s-1$, sono nulle, perché questi shock sono successivi a $t-s$ e uno shock non può influire su osservazioni precedenti.

Dalla covarianza ricavata segue che l'autocorrelazione dell'AR(1) a ritardo $s$ è $\rho_s=\beta_1^s$, che per $|\beta_1|<1$ tende a zero. In particolare $\rho_1=\beta_1$: il parametro coincide con l'autocorrelazione a ritardo 1 e si stima con $\hat\rho_1$, anche quando della serie si conosce soltanto l'ACF. La dipendenza tra $Y_t$ e $Y_{t-s}$ con $s\ge2$ è indiretta: $Y_{t-s}$ non compare nel modello, ma la ricorsione che lega ogni osservazione alla precedente induce una dipendenza anche con i ritardi più lontani, trasmessa attraverso $Y_{t-1}$, per cui al netto di $Y_{t-1}$ essa si annulla. L'ACF segnala che esiste dipendenza, ma da sola non permette di stabilire quanti ritardi includere nel modello.

## La rappresentazione a media mobile infinita e la risposta agli shock

La sostituzione all'indietro mostra che un AR(1) con $|\beta_1|<1$ è la somma della propria media e di una media mobile con infiniti shock passati, $Y_t=\dfrac{\beta_0}{1-\beta_1}+\sum_{j=0}^{\infty}\beta_1^j\epsilon_{t-j}$, detta rappresentazione MA($\infty$). Il coefficiente $\beta_1^j$ misura l'effetto su $Y_{t+j}$ di uno shock imprevisto al tempo $t$, e la sequenza di questi effetti al variare di $j$ è la funzione di risposta all'impulso (*impulse response function*), lo strumento principale con cui in macroeconomia si analizzano le politiche economiche. Se $|\beta_1|<1$ i pesi tendono a zero e l'effetto di uno shock si esaurisce: con $\beta_1=0.5$ si ha $0.5^{10}\approx 0.001$, per cui dopo dieci periodi lo shock ha praticamente esaurito il suo effetto.

La rappresentazione non è una peculiarità dell'AR(1). Secondo il teorema di Wold, un processo stazionario, a meno di un'eventuale componente deterministica, si scrive come la somma della propria media $\mu$ e di una combinazione lineare di shock passati, $Y_t=\mu+\sum_{j=0}^{\infty}\psi_j\epsilon_{t-j}$, senza che il teorema specifichi i pesi $\psi_j$. Nell'AR(1) sono $\psi_j=\beta_1^j$; in un MA($q$) sono nulli per $j>q$, per cui anche i modelli a media mobile rientrano nella rappresentazione. Poiché il risultato riguarda soltanto i processi stazionari, per un AR($p$) occorre la condizione di stazionarietà, che non si riduce a $|\beta_1|<1$ ma coinvolge $\beta_1,\dots,\beta_p$.

## Esempio: aggiustamento graduale verso un target (AR(1))

> [!example] Esempio
> Un modello AR(1) può descrivere la politica di una banca centrale che porta una variabile, ad esempio il tasso di interesse, verso un valore obiettivo senza un aggiustamento brusco, che potrebbe avere ripercussioni pesanti sull'economia: lo scarto dal target si riduce per passi successivi.
>
> Sia $i_t$ il tasso di interesse e $i^*$ il target fissato dalla banca centrale. Il tasso si sposta di una frazione $\lambda$ dello scarto dal target osservato nel periodo precedente:
> $$
> i_t = i_{t-1}+\lambda\,(i^*-i_{t-1}), \qquad 0<\lambda<1.
> $$
> Riscrivendo, $i_t=\lambda i^*+(1-\lambda)\,i_{t-1}$ è la parte sistematica di un AR(1), con intercetta $\beta_0=\lambda i^*$ e coefficiente $\beta_1=1-\lambda$.
>
> Sottraendo $i^*$ a entrambi i membri si ha $i^*-i_t=(1-\lambda)\,(i^*-i_{t-1})$, e per ricorsione $i^*-i_{t+h}=(1-\lambda)^{h+1}\,(i^*-i_{t-1})$. Dato che $0<\lambda<1$, il fattore tende a zero al crescere dell'orizzonte $h$: in assenza di shock $i_t$ converge a $i^*$. Il valore di $\lambda$ determina la rapidità del processo.

## Break strutturali e il test di Chow

> [!tip] Teorema
> Quando si analizzano modelli di serie storiche, può succedere che un evento esterno modifichi il tipo di relazione tra variabile dipendente e regressore. I parametri del modello di regressione in un sotto-campione (ad esempio le prime $T_1$ osservazioni) possono essere diversi da quelli del secondo sotto-campione (le osservazioni da $T_1+1$ a $T$). Si parla in questi casi di **break strutturale**. Un break strutturale viola la stazionarietà: se in un AR(1) cambiano $\beta_0$ o $\beta_1$, in generale la media marginale $\beta_0/(1-\beta_1)$ non è la stessa su tutto il campione e non esiste un unico parametro che leghi $Y_t$ a $Y_{t-1}$.
>
> Si scelga, per fissare le idee, il modello ADL(1,1)
> $$
> Y_t = \beta_0+\beta_1 Y_{t-1}+\delta_0 X_t+\delta_1 X_{t-1}+\epsilon_t,
> $$
> ipotizzando che un evento capace di causare un break strutturale sia avvenuto ad un tempo $\tau\in[1,T]$ noto.
>
> Il test di Chow verifica se i parametri del modello per le osservazioni precedenti a $\tau$ sono diversi da quelli per le osservazioni successive. Si costruisce una variabile dummy $D_t(\tau)$:
> $$
> D_t(\tau) = \begin{cases} 0 & \text{se } t\le\tau \\ 1 & \text{se } t>\tau. \end{cases}
> $$
> Il modello si riscrive come
> $$
> Y_t = \beta_0+\beta_1 Y_{t-1}+\delta_0 X_t+\delta_1 X_{t-1}+\gamma_0 D_t(\tau)+\gamma_1 D_t(\tau)Y_{t-1}+\gamma_2 D_t(\tau)X_t+\gamma_3 D_t(\tau)X_{t-1}+\epsilon_t,
> $$
> che assume le due forme:
> $$
> Y_t = \begin{cases}
> \beta_0+\beta_1 Y_{t-1}+\delta_0 X_t+\delta_1 X_{t-1}+\epsilon_t & t\le\tau \\
> (\beta_0+\gamma_0)+(\beta_1+\gamma_1)Y_{t-1}+(\delta_0+\gamma_2)X_t+(\delta_1+\gamma_3)X_{t-1}+\epsilon_t & t>\tau.
> \end{cases}
> $$
> Se non ci fosse rottura strutturale in $\tau$, le funzioni di regressione prima e dopo tale data dovrebbero coincidere. Il test di Chow verifica sotto $H_0$ l'uguaglianza a zero dei parametri $\gamma_i,\ \forall i$, cioè $\gamma_0=\gamma_1=\gamma_2=\gamma_3=0$. Se $H_0$ fosse vera, non si verificherebbe un cambiamento del modello in data $\tau$. Dal punto di vista pratico si tratta di calcolare un'opportuna statistica $F$. Se $H_0$ è rifiutata, almeno un parametro è cambiato tra i due periodi e il modello va stimato e analizzato separatamente nei due sottocampioni.
>
> In generale non è nota a priori la data $\tau$ in cui si verificherà il break strutturale. Si può affrontare il problema calcolando il test di Chow per ogni potenziale valore di $\tau$, ottenendo una sequenza di statistiche $F_\tau$: la statistica $F$ con valore più grande presumibilmente corrisponde al possibile break. La statistica **QLR** (Quandt Likelihood Ratio) è
> $$
> QLR = \max\{F(\tau_0),\dots,F(\tau_1)\},
> $$
> dove $\tau_0$ e $\tau_1$ escludono una quota iniziale e finale del campione, di solito il 15% come nell'esempio Exelon, perché agli estremi un sotto-campione è troppo piccolo per stimare i parametri. Essendo il massimo di una sequenza di statistiche $F$, la QLR non ha distribuzione $F$, né una distribuzione nota in forma chiusa: i valori critici sono diversi da quelli della $F$ e, come i p-value, si calcolano numericamente. Si considera il massimo perché è il caso più sfavorevole all'ipotesi di parametri costanti: se neppure il massimo è significativo non vi è evidenza di break in nessuna data, se lo è si rifiuta l'ipotesi di parametri costanti e vi è evidenza di almeno un break.

## Esempio: break strutturale nel titolo Exelon

> [!example] Esempio
> Si supponga di voler sottoporre a verifica il modello CAPM utilizzando gli extra-rendimenti mensili del titolo Exelon per il periodo 1991-2000, usando come proxy del mercato l'indice S&P 500.
>
> La verifica del CAPM su tutto il periodo evidenzia come il $\beta$ del titolo non sia significativamente diverso da zero (la stima è 0.0153, con $t=0.089$), risultato apparentemente strano. Un'analisi economica più dettagliata ha evidenziato come nel 1998, in corrispondenza di una breve crisi economica, il titolo Exelon abbia realizzato una serie di extra-rendimenti elevati in controtendenza con l'intero mercato. Ci si chiede quindi se nel 1998 si siano verificati break strutturali che spiegano un valore del $\beta$ così anomalo.
>
> Regressione sull'intero campione (extra-rendimenti dal 1991 al 2000). Stime OLS usando le 119 osservazioni 1991:02-2000:12, variabile dipendente: rend_exln
>
> | VARIABILE | COEFFICIENTE | ERRORE STD | STAT T | P-VALUE |
> |---|---|---|---|---|
> | const | 0.00529475 | 0.00662467 | 0.799 | 0.42577 |
> | rend_mkt | 0.0153368 | 0.171593 | 0.089 | 0.92893 |
>
> Errore standard dei residui = 0.0722002; R-quadro = 6.82742e-005; R-quadro corretto = -0.00847815.
>
> Test QLR (rapporto di verosimiglianza di Quandt) per break strutturale in un punto sconosciuto del campione, escludendo il 15 percento iniziale e finale: il massimo di $F(2,115)=7.6702$ corrisponde all'osservazione 1998:04, significativo al livello del 5 per cento (5% valore critico = 5.86). Il test suggerisce che la data $\tau$ più plausibile per il break strutturale corrisponde al mese di aprile 1998. Con la dummy pari a 1 da aprile 1998 il test di Chow sui due coefficienti aggiuntivi (quello della dummy, che sposta l'intercetta, e quello del prodotto tra dummy e rendimento del mercato, che sposta il $\beta$) coincide con il massimo precedente: $F(2,115)=7.6702$, con p-value 0.0007. I due coefficienti sono singolarmente significativi al 5%.
>
> Regressione sul primo sottocampione (febbraio 1991 - marzo 1998, prima del break). Modello 2: stime OLS usando le 86 osservazioni 1991:02-1998:03, variabile dipendente: rend_exln
>
> | VARIABILE | COEFFICIENTE | ERRORE STD | STAT T | P-VALUE |
> |---|---|---|---|---|
> | const | -0.00507088 | 0.00580824 | -0.873 | 0.38513 |
> | rend_mkt | 0.582303 | 0.181555 | 3.207 | 0.00190 *** |
>
> Ora il $\beta$ risulta significativamente diverso da 0.
>
> Regressione sul secondo sottocampione (aprile 1998 - dicembre 2000, dopo il break). Stime OLS usando le 33 osservazioni 1998:04-2000:12, variabile dipendente: rend_exln
>
> | VARIABILE | COEFFICIENTE | ERRORE STD | STAT T | P-VALUE |
> |---|---|---|---|---|
> | const | 0.0254586 | 0.0170836 | 1.490 | 0.14627 |
> | rend_mkt | -0.483655 | 0.328312 | -1.473 | 0.15079 |
>
> Ora il $\beta$ risulta non significativo, ma solo in questo sottocampione (si verifichi che applicando il test QLR nei due sottocampioni non si verificano altri break). Il coefficiente cambia segno, da 0.58 a $-0.48$, con ampiezza simile: il legame tra Exelon e S&P 500 è cambiato nel 1998, e la stima sull'intero campione, che combina i due periodi, risulta prossima a zero. Il coefficiente del prodotto tra dummy e rendimento del mercato, $-1.066$, è la differenza tra i $\beta$ dei due sottocampioni: $0.582-1.066=-0.484$.

## Trend deterministico e trend stocastico

> [!abstract] Definizione
> Le variabili economiche sono spesso influenzate da una componente detta **trend**, cioè un movimento persistente di lungo periodo di una variabile nel corso del tempo. Esistono due tipi di trend, che producono effetti molto diversi sulle serie dei dati:
> - **Trend deterministico**: la componente tendenziale è descritta da una funzione $g(\cdot)$ non aleatoria del tempo, ad esempio $g(t)=t$ oppure $g(t)=\alpha_1 t+\alpha_2 t^2+\dots+\alpha_p t^p$, con gli $\alpha_i$ costanti non aleatorie (in pratica incognite, da stimare ad esempio con OLS).
> - **Trend stocastico**: la componente tendenziale varia nel tempo in maniera aleatoria; ad esempio può manifestarsi come un prolungato periodo di crescita della serie seguito da un prolungato periodo di stabilità o di decrescita.
>
> ![](assets/econ-06/fig19.png)
>
> **Figura 19** — Esempio di trend deterministico del tipo $Y_t = \alpha_0+\alpha_1 t+\alpha_2 t^2+\epsilon_t$: la serie cresce in modo regolare, curvilineo, con oscillazioni casuali di ampiezza contenuta attorno alla curva deterministica.
>
> ![](assets/econ-06/fig20.png)
>
> **Figura 20** — Esempio di trend stocastico: la serie mostra fasi prolungate di crescita e decrescita irregolari, senza seguire un percorso deterministico prevedibile, scendendo fino a circa $-13$ nell'arco delle osservazioni mostrate.

## Il random walk e la sua non stazionarietà

> [!note] Dimostrazione
> In economia il caso più rilevante è quello dei trend stocastici, perché spesso non è credibile supporre che una serie storica economica sia predicibile in maniera deterministica. Uno dei modelli più semplici che generano trend stocastici è un AR(1) in cui $\beta_1=1$, detto **random walk**:
> $$
> Y_t = Y_{t-1}+\epsilon_t.
> $$
> L'idea di base è che quello che si osserverà domani, $Y_{t+1}$, sia uguale a quello che si osserva oggi, $Y_t$, più uno shock con media nulla. Tale modello sembra ragionevole soprattutto in applicazioni finanziarie, dove si pensa che la migliore previsione del prezzo di domani sia il prezzo osservato oggi (teoria dei mercati efficienti).
>
> ![](assets/econ-06/fig21.png)
>
> **Figura 21** — Grafico di $Y_t=Y_{t-1}+\epsilon_t$: la serie mostra un tipico andamento "a deriva", con lunghe escursioni non prevedibili, muovendosi tra circa $-6$ e $8$.
>
> ![](assets/econ-06/fig22.png)
>
> **Figura 22** — Correlogramma di $Y_t=Y_{t-1}+\epsilon_t$: l'ACF decresce molto lentamente restando elevata anche a ritardi alti, mentre la PACF mostra un solo picco significativo al ritardo 1, tipica "firma" di non stazionarietà.
>
> Si dimostra ora che il random walk non è stazionario. Si tratta di un caso particolare del modello AR(1) con $\beta_0=0,\beta_1=1$. Se fosse stazionario, si dovrebbe avere $\mathrm{Var}(Y_t)=\sigma_Y^2,\ \forall t$. Tuttavia
> $$
> \mathrm{Var}(Y_t) = \mathrm{Var}(Y_{t-1})+\mathrm{Var}(\epsilon_t),
> $$
> condizione vera solo se $\mathrm{Var}(\epsilon_t)=0$, il che è impossibile poiché $\mathrm{Var}(\epsilon_t)=\sigma^2$ per ipotesi.
>
> Scrivendo $Y_t$ in funzione degli errori passati, ipotizzando per semplicità $Y_0=0$, si ottiene
> $$
> Y_1=\epsilon_1,\quad Y_2=Y_1+\epsilon_2=\epsilon_1+\epsilon_2,\quad\dots,\quad Y_t = \epsilon_1+\dots+\epsilon_t = \underbrace{\sum_{j=1}^{t}\epsilon_j}_{\text{trend stocastico}}.
> $$
> Nella somma ogni shock entra con peso 1: a differenza dell'AR(1) con $|\beta_1|<1$, in cui i pesi $\beta_1^j$ tendono a zero, l'effetto di uno shock sul random walk non si esaurisce e uno shock lontano nel tempo pesa quanto uno recente.
> Quindi
> $$
> \mathrm{Var}(Y_t) = \mathrm{Var}\left(\sum_{j=1}^{t}\epsilon_j\right) = t\sigma^2,
> $$
> che dipende da $t$: la varianza diverge con $t$, e le autocorrelazioni non sono nemmeno definite (in senso teorico: $\mathrm{Corr}(Y_t,Y_{t-h})=\sqrt{(t-h)/t}$ dipende da $t$ e non solo dal ritardo $h$). Le autocorrelazioni campionarie però si possono comunque calcolare, e tendono ad essere prossime a uno anche ad elevati ritardi.

## Random walk con drift

> [!abstract] Definizione
> Di frequente le serie economiche mostrano una tendenza sistematica. In questo caso una buona previsione non potrà essere data semplicemente dall'osservazione al tempo $t$, ma dovrà essere corretta per tenere conto della tendenza sistematica.
>
> L'estensione più ovvia del modello random walk è il **Random Walk con drift**:
> $$
> Y_t = \beta_0+Y_{t-1}+\epsilon_t = \beta_0 t+Y_0+\sum_{j=1}^{t}\epsilon_j.
> $$
> - Se $\beta_0>0$ allora $Y_t$ tenderà in media a crescere;
> - Se $\beta_0<0$ allora $Y_t$ tenderà in media a decrescere.
>
> La previsione associata a questo modello è il valore osservato oggi più il drift $\beta_0$.
>
> ![](assets/econ-06/fig23.png)
>
> **Figura 23** — Grafico di $Y_t=0.5+Y_{t-1}+\epsilon_t$: la serie mostra una crescita netta e progressiva, da circa 0 fino a circa 120, sovrapposta a fluttuazioni casuali di breve periodo; il drift positivo domina l'andamento di lungo periodo.

## Conseguenze dei trend stocastici per la stima OLS

> [!tip] Teorema
> L'ipotesi di stazionarietà è necessaria per l'inferenza. La sua violazione ha due conseguenze:
>
> 1. Se un regressore $X_{jt}$ ha un trend stocastico, la distribuzione della statistica $t=\dfrac{\hat\beta_j-\beta_{j0}}{\hat\sigma_{\hat\beta_j}}$ ha una distribuzione diversa da quella Gaussiana sotto $H_0$, con la conseguenza che l'abituale procedura di verifica d'ipotesi porta a risultati errati.
>
> 2. Se la serie $Y_t$ è correttamente descritta da un modello random walk, ma per errore si stima un modello AR(1), si può dimostrare che lo stimatore è consistente ma distorto: infatti, per il modello con costante, $E[\hat\beta_1] \approx 1-5.3/T$. Inoltre, la distribuzione asintotica di $\hat\beta_1$ risulta non Gaussiana ed asimmetrica (verso lo zero).
>
> ![Densità simulate della statistica t nella regressione tra random walk indipendenti e nel caso standard N(0,1).](assets/econ-06/fig24.png)
>
> **Figura 24** — Distribuzione della statistica $t$ nel caso standard (area azzurra, $N(0,1)$) e nel caso in cui $X$ ed $Y$ sono random walk (area rosa), con $T=500$: la densità dell'area rosa risulta molto più dispersa della Normale standard (la massa principale cade tra circa $-40$ e $40$, contro l'intervallo $\pm3$ della $N(0,1)$), mostrando che la statistica $t$ calcolata sotto trend stocastici non è confrontabile con i valori critici usuali di una $N(0,1)$.

## La regressione spuria

> [!tip] Teorema
> Si consideri la regressione
> $$
> Y_t = \beta_0+\beta_1 X_t+\epsilon_t
> $$
> in cui sia $X_t$ che $Y_t$ sono descritti da random walk indipendenti. Il vero valore di $\beta_1$ è 0 per costruzione. Si dimostra che:
> - lo stimatore OLS $\hat\beta_1$ non converge a 0, ma ad una variabile casuale non Gaussiana e non necessariamente a media nulla;
> - la statistica $t$ ha una distribuzione molto lontana da una Normale standard (si veda la Figura 24);
> - l'$R^2$ della regressione non tende a 0 né a 1, ma converge a una variabile casuale non degenere che può assumere valori elevati (Phillips 1986), e quindi il modello potrebbe sembrare avere un buon adattamento anche se non è correttamente specificato.
>
> ![](assets/econ-06/fig25.png)
>
> **Figura 25** — Grafico delle serie storiche indipendenti $(X,Y)$, entrambe simulate come random walk indipendenti dal 1971 al 2008: le due serie mostrano andamenti di lungo periodo apparentemente correlati (una cresce mentre l'altra decresce, o viceversa) pur essendo generate in modo completamente indipendente. È l'illusione visiva alla base della regressione spuria.
>
> Come esempio numerico, si consideri la regressione tra $Y$ ed $X$ simulate al computer tramite due random walk indipendenti. Stime OLS usando le 150 osservazioni 1971:2-2008:3, variabile dipendente: Y, errori standard HAC (Kernel di Bartlett)
>
> | | coefficiente | errore std. | t-ratio | p-value |
> |---|---|---|---|---|
> | const | -2.99441 | 0.675510 | -4.433 | 1.80E-05 |
> | X | -0.792102 | 0.0829947 | -9.544 | 4.05E-017 |
>
> Errore standard della regressione = 3.31238; R-quadro = 0.75623; R-quadro corretto = 0.75458.
>
> Si noti che si rifiuta l'ipotesi nulla $H_0:\beta_1=0$ nonostante $X$ e $Y$ siano per costruzione indipendenti; è l'evidenza empirica del fenomeno della regressione spuria.

## Modelli per variabili non stazionarie: trend deterministico e stocastico

> [!abstract] Definizione
> La non stazionarietà di una serie può essere descritta da componenti deterministiche oppure stocastiche. Una formalizzazione generale è
> $$
> Y_t = TD_t + Y_t^*,
> $$
> dove: $TD_t$ è la componente deterministica, che potrebbe essere una semplice costante $TD_t=\kappa$, una retta $TD_t=\kappa+\delta t$ oppure un polinomio di secondo grado $TD_t=\kappa+\delta t+\gamma t^2$; $Y_t^*$ è la componente stocastica del processo generatore di $Y_t$; $Y_t$ è la serie storica osservabile.
>
> Se la componente stocastica $Y_t^*$ è stazionaria, allora $Y_t$ è detto **trend stazionario**, nel senso che il processo $Y_t-TD_t=Y_t^*$ è stazionario. In questi casi è possibile stimare la componente deterministica tramite OLS per poi descrivere la componente residuale (l'andamento di breve periodo) tramite un modello stazionario.
>
> Se invece $Y_t^*$ fosse un random walk, la componente di lungo periodo è descritta da
> $$
> Y_t^* = \sum_{i=1}^{t}\epsilon_i + Y_0^*,
> $$
> e si parla di presenza di **trend stocastico**.
>
> Ipotizzando $Y_t^* = Y_{t-1}^*+\epsilon_t$ (random walk), con semplici passaggi algebrici il modello per $Y_t$ diventa
> $$
> Y_t = TD_t+Y_t^* = TD_t+Y_{t-1}^*+\epsilon_t = TD_t - TD_{t-1} + \underbrace{Y_{t-1}}_{Y_{t-1}^*}+\epsilon_t.
> $$
>
> - Nel caso di trend deterministico costante, $TD_t=\kappa$, la serie originale è descritta da un random walk:
> $$
> Y_t = Y_{t-1}+\epsilon_t.
> $$
> - Nel caso di trend lineare, $TD_t=\kappa+\delta t$, si ricava un random walk con drift:
> $$
> Y_t = \delta+Y_{t-1}+\epsilon_t = Y_0+\delta t+\sum_{j=1}^{t}\epsilon_j.
> $$
> - Nel caso di trend polinomiale di grado 2, poiché $TD_t-TD_{t-1}=\delta+\gamma\left(t^2-(t-1)^2\right)=(\delta-\gamma)+2\gamma t$, si ottiene
> $$
> Y_t = (\delta-\gamma)+2\gamma t+Y_{t-1}+\epsilon_t.
> $$

## Verifica della non stazionarietà: il test di Dickey-Fuller

> [!tip] Teorema
> Quando si usano serie storiche di dati economici, è necessario verificare se sono stazionarie. Esistono diversi test per verificare la presenza di una **radice unitaria**, cioè la presenza di una componente di tipo random walk nei dati.
>
> Si consideri innanzitutto il modello AR(1),
> $$
> Y_t = \beta_0+\beta_1 Y_{t-1}+\epsilon_t, \qquad \mathrm{Cov}(\epsilon_t,\epsilon_{t-j})=0,\ \forall j\ge1.
> $$
> Il random walk è un caso particolare di questo modello in cui $\beta_1=1$. L'idea alla base del test di **Dickey-Fuller (DF)** per verificare la non stazionarietà è di stimare il modello AR(1) e verificare il sistema d'ipotesi
> $$
> H_0:\beta_1=1 \quad \text{vs.} \quad H_1:\beta_1<1.
> $$
>
> Spesso in pratica risulta più utile considerare il modello AR(1) equivalente, riparametrizzato come
> $$
> \Delta Y_t = \beta_0+\delta Y_{t-1}+\epsilon_t, \qquad \delta=\beta_1-1,
> $$
> con la conseguenza che l'ipotesi di interesse diventa
> $$
> H_0:\delta=0 \quad \text{vs.} \quad H_1:\delta<0.
> $$
> Il sistema di ipotesi si verifica tramite la solita statistica $t=\hat\delta/\hat\sigma_{\hat\delta}$. La distribuzione asintotica di tale statistica non è una Normale standard e dipende dal modello utilizzato per la stima di $\delta$.
>
> Ipotizzando che il vero processo generatore dei dati sia il random walk $Y_t=Y_{t-1}+\epsilon_t$, $\epsilon_t\sim WN(0,\sigma^2)$, la statistica $t$ del test DF può essere calcolata sulla base di diversi modelli, ad esempio:
> - $Y_t = \beta_1 Y_{t-1}+\epsilon_t$;
> - $Y_t = \beta_0+\beta_1 Y_{t-1}+\epsilon_t$.
>
> Si può dimostrare che la distribuzione asintotica della statistica $t$ dipende dal modello utilizzato (Figura 26). È comunque possibile calcolare per via numerica i valori critici ed i p-value; i pacchetti econometrici disponibili forniscono tali quantità. Si rifiuta $H_0$ quando la statistica $t$ è minore del valore critico, e la serie è allora compatibile con un processo stazionario; se non si rifiuta, i dati non permettono di escludere il random walk. Il modello senza costante, $Y_t=\beta_1Y_{t-1}+\epsilon_t$, implica una media nulla: sotto l'alternativa il processo è stazionario con media zero, sotto la nulla è un random walk con $Y_0=0$. Se la serie ha media diversa da zero il modello non la descrive e non è adatto a decidere sulla sua stazionarietà.
>
> ![](assets/econ-06/fig26.png)
>
> **Figura 26** — Distribuzione asintotica della statistica $t$ (o $DF$) al variare del modello: se $|\beta_1|<1$, $t \to N(0,1)$; se $\beta_1=1,\beta_0=0$ la distribuzione è non standard (Dickey-Fuller, $t_{\beta_0=0,\beta_1=1}$); la curva Dickey-Fuller con drift ($t_{\beta_0\neq0,\beta_1=1}$), anch'essa non standard, è la $t$ del modello stimato con la costante $\beta_0$ quando il vero processo è un random walk senza drift, come nel testo, mentre con un vero drift $\beta_0\neq0$ la $t$ calcolata con la costante è asintoticamente $N(0,1)$ (West 1988). Il grafico sovrappone le tre densità: la $N(0,1)$ è simmetrica e centrata in 0, mentre le due densità di Dickey-Fuller (senza e con drift) sono spostate verso sinistra (picco attorno a $-0.7$ senza drift e a $-1.5$ con drift) e asimmetriche, con coda sinistra più lunga. Il valore critico al 5% unilaterale a sinistra risulta $-2.85$ per il test DF con drift, $-1.95$ per il test senza drift, ed $-1.64$ per una $N(0,1)$ (i valori asintotici tabulati da MacKinnon sono $-2.86$ e $-1.94$ per i due test DF).

## Il test aumentato di Dickey-Fuller (ADF)

> [!note] Dimostrazione
> Il test DF fornisce una decisione corretta sulla non stazionarietà se la serie originale è descritta da un modello AR(1) con errori incorrelati, cioè $\mathrm{Cov}(\epsilon_t,\epsilon_{t-j})=0,\ \forall j\ge1$. In pratica questa ipotesi è spesso poco credibile. Nel caso di autocorrelazione dei residui, la distribuzione asintotica della statistica $t$ risulta non trattabile.
>
> Per ovviare a questo inconveniente è stato proposto il test **Augmented Dickey-Fuller (ADF)**, che estende il test DF a un modello autoregressivo generico di ordine $p$. Come prima, la statistica test verifica sotto $H_0$ la presenza di radici unitarie. Si ipotizzi che i dati seguano un processo AR(p):
> $$
> Y_t = \beta_0+\beta_1 Y_{t-1}+\dots+\beta_p Y_{t-p}+\epsilon_t.
> $$
> Una rappresentazione equivalente del modello, utile ai fini del calcolo del test, è
> $$
> \Delta Y_t = \beta_0^*+\delta Y_{t-1}+\beta_1^*\Delta Y_{t-1}+\dots+\beta_{p-1}^*\Delta Y_{t-p+1}+\epsilon_t.
> $$
> In questa parametrizzazione $\delta=\beta_1+\dots+\beta_p-1$, che per $p=1$ si riduce a $\delta=\beta_1-1$. Il caso $\delta=0$ è equivalente alla presenza di radice unitaria; se $\delta<0$ vale la condizione di stazionarietà. L'alternativa è unilaterale, poiché se la serie fosse stazionaria $\delta$ risulterebbe negativo:
> $$
> H_0:\delta=0 \quad \text{vs.} \quad H_1:\delta<0.
> $$
>
> Per un processo AR(2), cioè $p=2$, la derivazione è la seguente:
> $$
> Y_t = \phi_1 Y_{t-1}+\phi_2 Y_{t-2}+\epsilon_t = \phi_1 Y_{t-1}+(\phi_2 Y_{t-1}-\phi_2 Y_{t-1})+\phi_2 Y_{t-2}+\epsilon_t
> $$
> $$
> = (\phi_1+\phi_2)Y_{t-1}-\phi_2\Delta Y_{t-1}+\epsilon_t = \phi Y_{t-1}+\alpha\Delta Y_{t-1}+\epsilon_t \qquad (\phi\equiv\phi_1+\phi_2,\ \alpha=-\phi_2).
> $$
> Il primo regressore è quello del solito modello per il test DF; il secondo è la parte *augmented*, che se omessa introdurrebbe autocorrelazione nel termine d'errore della procedura standard del test DF.
>
> Sotto l'ipotesi nulla, la statistica $t$ si distribuisce seguendo una distribuzione non standard, che asintoticamente coincide con quella del test DF con le stesse componenti deterministiche, per cui i valori critici non dipendono da $p$ (Said e Dickey 1984). Anche per il test ADF risulta possibile calcolare p-value e valori critici tramite simulazione. Il numero $p-1$ di differenze ritardate non è noto a priori: si fissa un numero massimo di differenze ritardate e una procedura di selezione del modello sceglie quante includerne, eliminando quelle superflue, in modo che i residui risultino incorrelati. Il massimo va commisurato alla numerosità campionaria, perché con poche osservazioni un numero elevato di ritardi non lascia dati sufficienti per stimare tutti i parametri; la scelta entro il massimo si basa di solito su un criterio di informazione, come quello di Akaike (AIC).
>
> Un'ulteriore generalizzazione consiste nell'ipotizzare un modello in cui, oltre alla componente AR(p), si aggiunge un trend deterministico:
> $$
> Y_t = \beta_0+\alpha_1 t+\alpha_2 t^2+\beta_1 Y_{t-1}+\dots+\beta_p Y_{t-p}+\epsilon_t.
> $$
> Anche in questo caso è possibile calcolare la statistica test in maniera equivalente al caso precedente; quello che cambia in questa versione del test è la sua distribuzione asintotica, spostata ancora più a sinistra rispetto al caso con la sola costante.

## Quale test di radice unitaria utilizzare?

Si ricordi che una serie storica può essere rappresentata dal modello $Y_t = TD_t+Y_t^*$. Risulta rilevante saper discriminare quale componente sia la causa della non stazionarietà, definendo un test che discrimini se una serie storica è (i) caratterizzata da trend stocastico, nel qual caso $Y_t^*$ è assimilabile a un random walk; oppure (ii) da un trend deterministico, nel qual caso la componente $TD_t$ risulta statisticamente significativa; oppure ancora (iii) se la non stazionarietà dipende da entrambi i fattori.

![](assets/econ-06/fig27.png)

**Figura 27** — $Y_t = TD_t+Y_t^*$: la linea verde $Y_t$ è la serie osservata (con andamento crescente da circa 2 a fine 2004 fino a circa 24-26 nel 2021), combinazione del trend deterministico $TD_t$ (retta arancione crescente) e della dinamica stocastica $Y_t^*$ (serie viola senza trend, che oscilla tra circa $-4$ e $5$).

Si consideri dapprima un trend deterministico costante: si ipotizzi $TD_t=\kappa$ e $Y_t^*=\alpha Y_{t-1}^*+\epsilon_t$. Ne consegue che
$$
Y_t = TD_t+Y_t^* = \kappa+\alpha Y_{t-1}^*+\epsilon_t = \kappa(1-\alpha)+\alpha Y_{t-1}+\epsilon_t.
$$
Se fosse vera l'ipotesi nulla di non stazionarietà di $Y_t^*$, cioè $\alpha=1$, si ottiene
$$
Y_t = Y_{t-1}+\epsilon_t = Y_0+\sum_{j=0}^{t-1}\epsilon_{t-j}.
$$
Sotto la nulla, il modello diventa un random walk senza costante ma con valore iniziale $Y_0$ non necessariamente pari a 0.

Si consideri poi un trend deterministico lineare. Se $TD_t=\kappa+\delta t$,
$$
Y_t = TD_t+Y_t^* = \kappa+\delta t+\alpha Y_{t-1}^*+\epsilon_t = \kappa(1-\alpha)+\delta\alpha+\delta(1-\alpha)t+\alpha Y_{t-1}+\epsilon_t.
$$
Se fosse vera l'ipotesi nulla $\alpha=1$, si ottiene
$$
Y_t = \delta+Y_{t-1}+\epsilon_t,
$$
cioè, sotto la nulla, un random walk con drift, con valore iniziale $Y_0$ non necessariamente pari a 0.

Una regola approssimativa per decidere quale test utilizzare è la seguente:
- se la serie storica non evidenzia un andamento tendenziale netto, si può usare il primo test (componente deterministica definita solo da una costante): sia sotto l'ipotesi nulla che sotto l'alternativa il processo ha media costante;
- se la serie storica evidenzia un andamento tendenziale di tipo lineare, si usa il secondo test: i processi compatibili sotto entrambe le ipotesi sono compatibili con un trend. Sotto la nulla il trend è causato dal drift del random walk; sotto l'alternativa è indotto dalla retta deterministica.

Se la serie ha un trend e il test lo omette, il modello non descrive i dati: la componente tendenziale non specificata è assorbita dal coefficiente stimato di $Y_{t-1}$ e il p-value risulta artificialmente alto. Quando il grafico della serie non chiarisce se sia presente un trend marcato, si possono stimare entrambe le specificazioni e decidere sull'insieme dei risultati. Per i consumi aggregati americani, ad esempio, il test con costante e trend dà un p-value di circa 0.51, mentre quello con la sola costante, che omette il trend, ne dà uno prossimo a 1.

> [!example] Esempio
> Si consideri la serie dei prezzi giornalieri dell'indice Standard & Poor's 500, della quale si vuole stabilire se sia un random walk. La serie sale, scende e risale, quindi non è compatibile con un trend lineare unico dall'inizio alla fine del campione: si usa il test con la sola costante, per cui sotto $H_0$ la serie è un random walk senza drift e sotto $H_1$ è stazionaria con media costante. Il numero di differenze ritardate, scelto con il criterio di Akaike entro un massimo di 28, è 13. Il p-value, calcolato con la distribuzione del test di Dickey-Fuller e non con la Normale, è circa 0.36: non si rifiuta $H_0$ e i dati non permettono di escludere il random walk.

## La differenziazione come soluzione alla non stazionarietà

Il trend, o comunque gli andamenti di tipo evolutivo che spesso caratterizzano le serie economiche, impongono di apportare alcune trasformazioni ai dati prima di poterne fare un'analisi statistica corretta. La **differenziazione** dei dati è una trasformazione tipica utilizzata per rendere stazionarie serie integrate del primo ordine, cioè serie le cui differenze sono stazionarie. Un random walk $Y_t=Y_{t-1}+\epsilon_t$ è di questo tipo, perché $\Delta Y_t=\epsilon_t$ è un white noise. Si considera allora
$$
\Delta Y_t = \beta_0+\beta_1\Delta X_t+\epsilon_t.
$$

In maniera analoga è possibile considerare la **differenza logaritmica**, anche se in questo caso i risultati devono essere interpretati in termini di tassi di crescita (o incrementi percentuali):
$$
\Delta\log(Y_t) = \beta_0+\beta_1\Delta\log(X_t)+\epsilon_t.
$$

L'**ordine di integrazione** di una serie è il numero di differenze prime necessarie per renderla stazionaria. Lo si determina applicando il test ADF alla serie e alle sue differenze: se sul livello non si rifiuta $H_0$ e sulla differenza prima la si rifiuta, la serie è integrata di ordine uno.

## Riepilogo delle ipotesi OLS per le serie storiche e distribuzione asintotica

> [!tip] Teorema
> Le ipotesi necessarie per ottenere stimatori OLS ottimali nel caso di modelli dinamici sono:
> - il modello è lineare;
> - il vettore $(Y_t,X_t)$ è stazionario, ed inoltre la dipendenza seriale tra $(Y_t,X_t)$ e $(Y_{t-j},X_{t-j})$ diventa nulla per $j$ grande;
> - $Y_t$ ed $X_t$ possiedono almeno i primi 8 momenti;
> - i regressori sono esogeni, nel senso che $E[\epsilon_t|X_{1,t},\dots,X_{K,t}]=0$;
> - vale la condizione di omoschedasticità;
> - non c'è perfetta collinearità.
>
> Se valgono le ipotesi precedenti, per la distribuzione asintotica degli stimatori OLS si dimostra che:
>
> (i) lo stimatore $\hat\beta_j$ è consistente:
> $$
> \hat\beta_j \xrightarrow{p} \beta_j \qquad \forall j;
> $$
>
> (ii) lo stimatore $\hat\beta_j$ è asintoticamente Normale:
> $$
> \hat\beta_j \stackrel{a}{\sim} N\left(\beta_j,\sigma_{\hat\beta_j}^2\right) \qquad \forall j;
> $$
>
> (iii) la variabile casuale $t$, definita come $t=\dfrac{\hat\beta_j-\beta_j}{\hat\sigma_{\hat\beta_j}}$, converge ad una Normale standard:
> $$
> t=\frac{\hat\beta_j-\beta_j}{\hat\sigma_{\hat\beta_j}} \xrightarrow{d} N(0,1);
> $$
>
> (iv) lo stimatore $\hat\sigma_{\hat\beta_j}$ viene calcolato come nel caso del modello di regressione con errori omoschedastici.
