{{testo:e04_01}}

> [!tip] Richiamo
> Con la dipendente in logaritmo, una dummy che passa da 0 a 1 fa variare $\log(y)$ di $\delta$, cioè $y$ di circa $100\,\delta$ per cento; il valore esatto è $100\,[\exp(\delta)-1]$ per cento. Le tre dummy di ruolo sommano a 1, come la costante: tenerle tutte e tre nel modello insieme alla costante darebbe collinearità perfetta (trappola delle dummy), perciò una va esclusa. La categoria esclusa è il riferimento e ogni coefficiente di dummy è la differenza attesa rispetto ad essa, a parità del resto; invertendo il confronto il segno cambia. Per decidere su $H_0:\delta=0$ si confronta il rapporto $t=\hat\delta/\widehat{\text{se}}(\hat\delta)$ con $1{,}96$ e lo si conferma con l'intervallo di confidenza al 95\%, $\hat\delta\pm 1{,}96\,\widehat{\text{se}}(\hat\delta)$. Il ruolo nel suo insieme è invece una questione congiunta: $H_0:\delta_1=\delta_2=0$ impone $s=2$ restrizioni e si verifica con un test $F$ (in forma asintotica, un test di Wald con distribuzione $\chi^2_s$), non con i due test $t$.

> [!example] Svolgimento
> **Impostazione.** `guardia` e `ala` sono confrontate con il centro, la categoria omessa.
>
> **(a)** Passando dal centro alla guardia, `guardia` va da 0 a 1 e `ala` resta 0: $\Delta\%\,\text{salario}\approx 100\,\hat\delta_1=100\times({{e04_01.bg|m}})\simeq{{e04_01.pct_g|m}}\%$.
>
> **(b)** Il confronto è invertito: $-100\,\hat\delta_1=-100\times({{e04_01.bg|m}})\simeq{{e04_01.pct_c|m}}\%$.
>
> **Precisazione.** Il valore esatto è $100\,[\exp(\hat\delta_1)-1]={{e04_01.pct_g_es|m}}\%$ passando dal centro alla guardia e $100\,[\exp(-\hat\delta_1)-1]={{e04_01.pct_c_es|m}}\%$ nel verso opposto: le due variazioni non sono simmetriche, perché $100\,\hat\delta_1$ è solo un'approssimazione.
>
> **(c)** $H_0:\delta_2=0$ contro $H_1:\delta_2\neq 0$. Il rapporto $t$ della tabella, stima diviso errore standard, è ${{e04_01.ta|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\%, $[{{e04_01.a_lo|m}};\,{{e04_01.a_hi|m}}]$, che contiene lo zero.
>
> **(d)** $H_0:\delta_1=0$ contro $H_1:\delta_1\neq 0$. Il rapporto $t$ è ${{e04_01.tg|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\%, $[{{e04_01.g_lo|m}};\,{{e04_01.g_hi|m}}]$, da cui lo zero è escluso. Per affermare che la guardia guadagna *meno* del centro non basta il segno della stima: si imposta $H_0:\delta_1\geq 0$ contro $H_1:\delta_1<0$, con valore critico $-1{,}645$, e $t={{e04_01.tg|m}}$ è minore di $-1{,}645$: si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\%, che contiene solo valori negativi: con una stima negativa e significativa al 5\% l'intervallo sta tutto sotto lo zero.
>
> **(e)** I ruoli sono tre e le tre dummy sommano a 1, come la costante: per evitare la collinearità perfetta una è stata esclusa, e quella esclusa, il centro, è la categoria di riferimento. $\delta_1$ è la differenza attesa di $\log(\text{salario})$ fra una guardia e un centro e $\delta_2$ fra un'ala e un centro, a parità di punti ed esperienza. In termini di valori attesi, a parità di punti ed esperienza: per un centro $E[\log(\text{salario})]=\alpha+\beta_1\,\text{punti}+\beta_2\,\text{esper}$, per una guardia $\alpha+\delta_1+\beta_1\,\text{punti}+\beta_2\,\text{esper}$, per un'ala $\alpha+\delta_2+\beta_1\,\text{punti}+\beta_2\,\text{esper}$. Le tre intercette sono $\alpha$, $\alpha+\delta_1$ e $\alpha+\delta_2$, e le differenze rispetto al centro sono $\delta_1$ e $\delta_2$.
>
> **(f)** Con il centro come riferimento il ruolo non conta se guardie e ali hanno lo stesso salario atteso dei centri: $H_0:\delta_1=0$ e $\delta_2=0$ contro $H_1$: almeno uno dei due coefficienti è diverso da zero. È un test $F$ di significatività congiunta con $s=2$ restrizioni, $F(2,\,n-5)$ (in forma asintotica, un test di Wald con distribuzione $\chi^2_2$). I due test $t$ non bastano: la statistica congiunta dipende anche da $\text{Cov}(\hat\delta_1,\hat\delta_2)$, che l'output non riporta, e l'output non riporta neppure il risultato di Test, Vincoli lineari. Con la sola tabella il test si formula ma non si calcola.

> [!warning] Errore tipico
> Leggere $\hat\delta_1$ come differenza fra guardia e ala, o fra guardia e le altre due categorie: ogni coefficiente confronta il ruolo con il centro e nient'altro. Un altro errore è rispondere ${{e04_01.pct_g|m}}\%$ anche alla (b): invertire il confronto cambia il segno. Non si deve nemmeno pensare che la dummy del centro sia stata dimenticata: è esclusa proprio per evitare la collinearità con la costante. Infine, per la (f), non si può contare i due test $t$ (uno significativo, l'altro no) e trarne una conclusione sul ruolo: l'ipotesi è congiunta e va formulata come tale.

> [!success] Risposta
> **(a)** Da un centro a una guardia il salario varia di circa ${{e04_01.pct_g|m}}\%$, a parità di tutte le altre condizioni. **(b)** Da una guardia a un centro varia di circa ${{e04_01.pct_c|m}}\%$. Precisazione: i valori esatti sono ${{e04_01.pct_g_es|m}}\%$ e ${{e04_01.pct_c_es|m}}\%$. **(c)** Non si rifiuta $H_0:\delta_2=0$: i dati sono compatibili con nessuna differenza fra un'ala e un centro, ma il mancato rifiuto non prova che guadagnino lo stesso. **(d)** Si rifiuta $H_0:\delta_1=0$; il test unilaterale, come l'intervallo di confidenza tutto negativo, conferma che una guardia guadagna significativamente meno di un centro. **(e)** Il centro è la categoria di riferimento, esclusa per la trappola delle dummy; $\delta_1$ e $\delta_2$ sono le differenze di $\log(\text{salario})$ rispetto al centro. **(f)** $H_0:\delta_1=0$ e $\delta_2=0$ contro $H_1$: almeno uno dei due coefficienti è diverso da zero; test $F$ con $s=2$ restrizioni, $F(2,\,n-5)$, o test di Wald $\chi^2_2$. I due test $t$ non bastano e la covarianza fra le stime non è nell'output: il test si formula ma non si calcola.

![Differenza di salario rispetto al centro, in percentuale, con intervallo di confidenza al 95\%: quello dell'ala contiene lo zero, quello della guardia no.]({{e04_01.fig.ruoli}}){width=85%}

{{testo:e04_02}}

> [!tip] Richiamo
> Il test $F$ confronta il modello completo con il modello ristretto, che impone $H_0$. Con $s$ restrizioni e $n-k-1$ gradi di libertà del modello completo ($k$ conta i regressori, costante esclusa),
> $$F=\frac{(\text{SSR}_r-\text{SSR}_c)/s}{\text{SSR}_c/(n-k-1)}=\frac{(R^2_c-R^2_r)/s}{(1-R^2_c)/(n-k-1)},$$
> dove la seconda forma vale perché i due modelli hanno la stessa variabile dipendente. $F$ è non negativa ($\text{SSR}_r\geq\text{SSR}_c$) e si rifiuta $H_0$ solo se $F$ supera il valore critico: il test è unilaterale destro. Le restrizioni si verificano con un solo test congiunto, mai con test $t$ ripetuti, che non permetterebbero di controllare il livello del 5\%. Il software dà direttamente il $p$-value di $F$ (in gretl, Test, Vincoli lineari); qui il testo fornisce il valore critico. Se il valore critico non fosse dato, con $n$ grande si legge la riga $\infty$ della tavola $F$ al 5\%: $F(2,\infty)={{e04_02.f2inf|m}}$ e $F(1,\infty)={{e04_02.f1inf|m}}$, che è $1{,}96^2$ (con un solo vincolo $F=t^2$). Il valore dato qui, ${{e04_02.fcrit|m}}$, è appena più grande perché i gradi di libertà del denominatore sono finiti. Le due forme valgono con errori standard classici: con errori standard robusti (HC1) gretl riporta la $F$ robusta, nella riga «Statistica test: F robusta($s$, $n-k-1$) = ..., con p-value = ...», e per $n$ grande $s\cdot F$ è approssimativamente una $\chi^2_s$ (test di Wald).
>
> **Precisazione (esame).** Negli appelli finora non si è chiesto di calcolare $F$ a mano: si chiede di definire un opportuno sistema di ipotesi (come nella Domanda 1, punto (f), e nella Domanda 10) e, se il testo non dà né la covarianza né la statistica, il test si formula ma non si calcola. Il docente avverte però che nel compito può esserci l'output del software da saper leggere (Test, Vincoli lineari: statistica $F$, gradi di libertà, $p$-value): si rifiuta $H_0$ se il $p$-value, calcolato sulla coda destra, è minore del livello. Il calcolo con le SSR o con gli $R^2$ serve a capire come è fatta la statistica.

> [!example] Svolgimento
> **Impostazione.** Le due variabili escluse dal modello ristretto danno le restrizioni; poi si usano le due somme dei quadrati dei residui, o i due $R^2$, stampati sotto le tabelle.
>
> **(a)** $H_0:\delta_2=\delta_3=0$ sono due restrizioni: $s={{e04_02.s|m}}$ (quanti regressori in meno ha il modello ristretto).
>
> **(b)** Il modello completo ha $k={{e04_02.k|m}}$ regressori: $n-k-1={{e04_02.n|m}}-{{e04_02.k|m}}-1={{e04_02.df|m}}$.
>
> **(c)** $F=\dfrac{ ({{e04_02.ssr_r|m}}-{{e04_02.ssr_c|m}})/{{e04_02.s|m}} }{ {{e04_02.ssr_c|m}}/{{e04_02.df|m}} }=\dfrac{ {{e04_02.dssr|m}}/{{e04_02.s|m}} }{ {{e04_02.ssr_c|m}}/{{e04_02.df|m}} }\simeq{{e04_02.F|m}}$.
>
> **(d)** $F=\dfrac{ ({{e04_02.r2_c|m}}-{{e04_02.r2_r|m}})/{{e04_02.s|m}} }{ (1-{{e04_02.r2_c|m}})/{{e04_02.df|m}} }\simeq{{e04_02.F_r2|m}}$: lo stesso valore della (c), a meno dell'arrotondamento delle somme dei quadrati e degli $R^2$ stampati.
>
> **(e)** $F\simeq{{e04_02.F|m}}$ è minore del valore critico ${{e04_02.fcrit|m}}$: al 5\% non si rifiuta $H_0$.

> [!warning] Errore tipico
> Scrivere $\text{SSR}_c-\text{SSR}_r$ al numeratore: sarebbe negativo, ma $F$ non può esserlo. Un altro errore è dimenticare di dividere per $s$ il numeratore, o contare male i parametri: il denominatore ha $n$ meno il numero di parametri stimati dal modello completo, costante compresa, cioè $n-k-1$ se $k$ esclude la costante (come qui) e $n-k$ se $k$ la include. E $F$ non è la somma dei due $t^2$ di $\delta_2$ e $\delta_3$: con stimatori incorrelati coincide con la loro media, in generale dipende anche dalla covarianza fra gli stimatori.

> [!success] Risposta
> **(a)** $s={{e04_02.s|m}}$. **(b)** $n-k-1={{e04_02.df|m}}$. **(c)** $F\simeq{{e04_02.F|m}}$ con le somme dei quadrati dei residui. **(d)** $F\simeq{{e04_02.F_r2|m}}$ con gli $R^2$, lo stesso valore. **(e)** $F$ è minore del valore critico ${{e04_02.fcrit|m}}$, quindi al 5\% non si rifiuta $H_0$: `balcone` e `box` non sono congiuntamente significative. I dati sono compatibili con nessun effetto delle due caratteristiche, ma il mancato rifiuto non prova che non influenzino il prezzo.

![Densità $F({{e04_02.s|m}},\,{{e04_02.df|m}})$ con la regione di rifiuto al 5\%: la statistica osservata ${{e04_02.F|m}}$ cade a sinistra del valore critico ${{e04_02.fcrit|m}}$, quindi non si rifiuta $H_0$.]({{e04_02.fig.f}}){width=85%}

{{testo:e04_03}}

> [!tip] Richiamo
> Una combinazione lineare di coefficienti ha varianza $\text{Var}(\hat\beta_1+\hat\beta_2)=\text{Var}(\hat\beta_1)+\text{Var}(\hat\beta_2)+2\,\text{Cov}(\hat\beta_1,\hat\beta_2)$: la tabella dà solo le varianze, la covarianza va presa dal testo. Il rapporto $t=(\hat\beta_1+\hat\beta_2-q)/\widehat{\text{se}}(\hat\beta_1+\hat\beta_2)$ si confronta con $1{,}96$; per una sola restrizione la statistica $F$ è $t^2$.

> [!example] Svolgimento
> **Impostazione.** L'ipotesi è una sola restrizione lineare, $\beta_1+\beta_2=1$: si stima la somma, se ne calcola l'errore standard con la covarianza e si fa un test $t$.
>
> **(a)** $\hat\beta_1+\hat\beta_2={{e04_03.b1|m}}+{{e04_03.b2|m}}={{e04_03.somma_p|m}}\simeq{{e04_03.somma|m}}$.
>
> **(b)** $\widehat{\text{se}}=\sqrt{ {{e04_03.s1|m}}^2+{{e04_03.s2|m}}^2+2\times({{e04_03.cov|m}}) }={{e04_03.se_p|m}}\simeq{{e04_03.se|m}}$.
>
> **(c)** $t=\dfrac{ {{e04_03.somma_p|m}}-1 }{ {{e04_03.se_p|m}} }\simeq{{e04_03.t|m}}$.
>
> **(d)** $H_0:\beta_1+\beta_2=1$ contro $H_1:\beta_1+\beta_2\neq 1$. $t\simeq{{e04_03.t|m}}$ è in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\% per $\beta_1+\beta_2$, $[{{e04_03.ic_lo|m}};\,{{e04_03.ic_hi|m}}]$, che non contiene $1$. Per concludere che i rendimenti sono decrescenti (somma minore di 1) non basta la stima puntuale: si imposta $H_0:\beta_1+\beta_2\geq 1$ contro $H_1:\beta_1+\beta_2<1$, con valore critico $-1{,}645$, e $t\simeq{{e04_03.t|m}}$ è minore di $-1{,}645$: si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza appena calcolato, che sta tutto sotto $1$.
>
> **(e)** $F=t^2=({{e04_03.t|m}})^2\simeq{{e04_03.F|m}}$.

> [!warning] Errore tipico
> Calcolare l'errore standard senza la covarianza, $\sqrt{ {{e04_03.s1|m}}^2+{{e04_03.s2|m}}^2 }\simeq{{e04_03.se_ing|m}}$ invece di ${{e04_03.se|m}}$: si otterrebbe $t\simeq{{e04_03.t_ing|m}}$ e non si rifiuterebbe $H_0$. Capitale e lavoro si muovono insieme, i loro coefficienti sono correlati negativamente e la covarianza (negativa) riduce la varianza della somma. Un altro errore è sommare direttamente i due errori standard.

> [!success] Risposta
> **(a)** $\hat\beta_1+\hat\beta_2\simeq{{e04_03.somma|m}}$. **(b)** L'errore standard della somma, con la covarianza, è circa ${{e04_03.se|m}}$. **(c)** $t\simeq{{e04_03.t|m}}$. **(d)** Si rifiuta $H_0$: i rendimenti di scala non sono costanti e, essendo la somma minore di 1 e il test unilaterale concorde, sono decrescenti. **(e)** $F=t^2\simeq{{e04_03.F|m}}$.

![Intervallo di confidenza al 95\% per $\beta_1+\beta_2$, $[{{e04_03.ic_lo|m}};\,{{e04_03.ic_hi|m}}]$: il valore $1$ dei rendimenti di scala costanti è fuori dall'intervallo.]({{e04_03.fig.ic}}){width=85%}

{{testo:e04_04}}

> [!tip] Richiamo
> Una variabile qualitativa con tre categorie si codifica con tre dummy mutuamente esclusive che sommano a 1. Con la costante nel modello se ne tengono due: la terza è la categoria di riferimento e ogni coefficiente di dummy è la differenza attesa rispetto ad essa, a parità del resto (tenerle tutte e tre con la costante dà collinearità perfetta). Il titolo di studio conta se almeno una di queste differenze non è nulla: $H_0:\delta_1=\delta_2=0$ contro $H_1$: almeno un $\delta_j\neq 0$, cioè $s$ restrizioni. Il modello ristretto esclude le dummy e
> $$F=\frac{(R^2_c-R^2_r)/s}{(1-R^2_c)/(n-k-1)},$$
> da confrontare con il valore critico: si rifiuta se $F$ lo supera. Questa forma vale con errori standard classici. Con errori standard robusti (HC1) si legge invece l'output di gretl, Test, Vincoli lineari: «Statistica test: F robusta($s$, $n-k-1$) = ..., con p-value = ...», e si rifiuta $H_0$ se il $p$-value è minore del livello scelto; per $n$ grande $s\cdot F$ è approssimativamente una $\chi^2_s$ (test di Wald). Cambiare la categoria di riferimento non cambia l'adattamento del modello.

> [!example] Svolgimento
> **Impostazione.** La (a) e la (b) traducono la domanda in un sistema d'ipotesi; poi si contano le restrizioni e si calcola $F$ dagli $R^2$ dei due modelli; la (h) legge l'output robusto.
>
> **(a)** Le dummy esplicite sono `obbligo` e `diploma`: la categoria di riferimento è la laurea, che ha entrambe le dummy a 0. $\delta_1$ è la differenza attesa di $\log(\text{salario})$ fra un lavoratore con la sola scuola dell'obbligo e un laureato (${{e04_04.d1|m}}$) e $\delta_2$ quella fra un diplomato e un laureato (${{e04_04.d2|m}}$). La dummy dei laureati non compare perché le tre dummy sommano a 1, come la costante: tenerle tutte darebbe collinearità perfetta.
>
> **(b)** $H_0:\delta_1=\delta_2=0$ contro $H_1:\delta_1\neq 0$ oppure $\delta_2\neq 0$. Se $H_0$ è vera il titolo di studio non ha rilevanza e il modello si riduce a quello ristretto.
>
> **(c)** Due uguaglianze: $s={{e04_04.s|m}}$.
>
> **(d)** Il modello completo ha $k={{e04_04.k|m}}$ regressori: $n-k-1={{e04_04.n|m}}-{{e04_04.k|m}}-1={{e04_04.df|m}}$.
>
> **(e)** $F=\dfrac{ ({{e04_04.r2_c|m}}-{{e04_04.r2_r|m}})/{{e04_04.s|m}} }{ (1-{{e04_04.r2_c|m}})/{{e04_04.df|m}} }=\dfrac{ {{e04_04.dr2|m}}/{{e04_04.s|m}} }{ (1-{{e04_04.r2_c|m}})/{{e04_04.df|m}} }\simeq{{e04_04.F|m}}$.
>
> **(f)** $F\simeq{{e04_04.F|m}}$ è maggiore del valore critico ${{e04_04.fcrit|m}}$: al 5\% si rifiuta $H_0$.
>
> **(g)** No. Con il diploma come riferimento le dummy cambierebbero (`obbligo` e `laurea`) ma il modello avrebbe gli stessi valori stimati, lo stesso $R^2$ e lo stesso modello ristretto: la stessa $F$.
>
> **(h)** Con errori standard robusti la statistica da usare è la $F$ robusta di gretl, ${{e04_04.F_rob|m}}$ con $s={{e04_04.s|m}}$ e $n-k-1={{e04_04.df|m}}$ gradi di libertà, e il $p$-value riportato è {{e04_04.p_rob}}, minore di $0{,}05$: al 5\% si rifiuta $H_0$. È una statistica diversa dalla $F$ della (e), che assume errori omoschedastici; qui le due portano alla stessa decisione. Il docente consiglia di usare sempre gli errori standard robusti («tutto il resto è ausiliario»): la decisione da riportare è quella della (h).

> [!warning] Errore tipico
> Decidere dai due rapporti $t$ delle dummy: quello di `obbligo` è ${{e04_04.t1|m}}$ e quello di `diploma` è ${{e04_04.t2|m}}$, ma ciascuno confronta una categoria con la laurea e non dice nulla sull'ipotesi congiunta; ripetere i test $t$ non controlla il livello del 5\%. Un altro errore è scrivere $H_0:\delta_1=\delta_2$, che confronta obbligo e diploma fra loro (una restrizione), e non $H_0:\delta_1=\delta_2=0$ (due). Infine, con errori standard robusti non si usa la $F$ calcolata con gli $R^2$: vale solo con errori classici.

> [!success] Risposta
> **(a)** La categoria di riferimento è la laurea; $\delta_1$ e $\delta_2$ sono le differenze rispetto ai laureati, a parità di tutte le altre condizioni, e la dummy dei laureati è omessa per evitare la collinearità perfetta con la costante. **(b)** $H_0:\delta_1=\delta_2=0$ contro $H_1:\delta_1\neq 0$ oppure $\delta_2\neq 0$. **(c)** $s={{e04_04.s|m}}$. **(d)** $n-k-1={{e04_04.df|m}}$. **(e)** $F\simeq{{e04_04.F|m}}$. **(f)** $F$ supera il valore critico ${{e04_04.fcrit|m}}$: al 5\% si rifiuta $H_0$ e il titolo di studio ha rilevanza nel modello. **(g)** No: la scelta della categoria di riferimento non cambia $F$. **(h)** La $F$ robusta ha $p$-value {{e04_04.p_rob}}, minore di $0{,}05$: si rifiuta $H_0$ anche con errori standard robusti.

![Densità $F({{e04_04.s|m}},\,{{e04_04.df|m}})$ con la regione di rifiuto al 5\%: la statistica osservata ${{e04_04.F|m}}$ cade nella regione di rifiuto, a destra del valore critico ${{e04_04.fcrit|m}}$.]({{e04_04.fig.f}}){width=85%}

{{testo:e04_05}}

> [!tip] Richiamo
> Con il termine $\beta_3(\text{donna}\times\text{istr})$ la variazione attesa per un anno di istruzione in più è $\Delta\log(y)=(\beta_1+\beta_3\,\text{donna})\,\Delta\text{istr}$: $\beta_1$ per gli uomini, $\beta_1+\beta_3$ per le donne, in percentuale circa $100\times$ questi valori (il valore esatto è $100\,[\exp(\cdot)-1]$). L'effetto dipende dal genere solo se $\beta_3\neq 0$, che si verifica con $H_0:\beta_3=0$. Il divario donna meno uomo a parità di esperienza e con $\text{istr}=e$ è la differenza dei due log-salari attesi, $\delta+\beta_3\,e$: dipende dal livello $e$ e coincide con $\delta$ solo per $e=0$. Poiché `d_istr` vale `istr` per le donne e $0$ per gli uomini, `donna` e `d_istr` sono molto correlate: i loro VIF sono alti e $\hat\delta$ è poco preciso. Centrare l'istruzione nell'interazione, `donna`$\times(\text{istr}-\overline{\text{istr}})$, non cambia il modello (stessi valori stimati e stesso $R^2$) e rende $\delta$ il divario all'istruzione media. Il genere conta se $\delta\neq 0$ oppure $\beta_3\neq 0$: è un'ipotesi congiunta, da verificare con un test $F$ con due restrizioni.

> [!example] Svolgimento
> **Impostazione.** La (a) e la (b) sono le due pendenze, la (c) è il test sull'interazione, la (d) la differenza fra le due rette in un punto.
>
> **(a)** Per un uomo `donna`$=0$ e l'effetto è $100\,\hat\beta_1=100\times{{e04_05.b1|m}}\simeq{{e04_05.eff_u|m}}\%$.
>
> **(b)** Per una donna `donna`$=1$: $100\,(\hat\beta_1+\hat\beta_3)=100\times({{e04_05.b1|m}}+({{e04_05.b4|m}}))\simeq{{e04_05.eff_d|m}}\%$.
>
> **Precisazione.** I valori esatti sono $100\,[\exp(\hat\beta_1)-1]={{e04_05.eff_u_es|m}}\%$ per un uomo e $100\,[\exp(\hat\beta_1+\hat\beta_3)-1]={{e04_05.eff_d_es|m}}\%$ per una donna.
>
> **(c)** $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$. Il rapporto $t$ della tabella è ${{e04_05.t4|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\%, $[{{e04_05.lo4|m}};\,{{e04_05.hi4|m}}]$, da cui lo zero è escluso.
>
> **(d)** Si scrivono i due valori attesi con la stessa esperienza e $\text{istr}=e_0$: per una donna $E[\log(\text{salario})]=\alpha+\delta+(\beta_1+\beta_3)\,e_0+\beta_2\,\text{esper}$, per un uomo $\alpha+\beta_1\,e_0+\beta_2\,\text{esper}$. La differenza, donna meno uomo, è $\delta+\beta_3\,e_0$: $100\,(\hat\delta+e_0\,\hat\beta_3)=100\times\bigl({{e04_05.b2|m}}+{{e04_05.e0|m}}\times({{e04_05.b4|m}})\bigr)\simeq{{e04_05.gap|m}}\%$. *Precisazione.* Il divario non è piccolo: il valore esatto è $100\,[\exp(\hat\delta+e_0\,\hat\beta_3)-1]={{e04_05.gap_es|m}}\%$.
>
> **(e)** No. $\hat\delta={{e04_05.b2|m}}$ è il divario per $\text{istr}=0$, un livello che non si osserva fra i lavoratori; il divario cambia con l'istruzione e a ${{e04_05.e0|m}}$ anni vale circa ${{e04_05.gap|m}}\%$, di segno opposto.
>
> **(f)** No, per due motivi. Primo, $\delta$ è il divario a $\text{istr}=0$, un livello che nel campione non c'è: il divario alle istruzioni osservate è $\delta+\beta_3\,\text{istr}$, a ${{e04_05.e0|m}}$ anni circa ${{e04_05.gap|m}}\%$. Secondo, i VIF di `donna` (${{e04_05.vif_d|m}}$) e di `d_istr` (${{e04_05.vif_di|m}}$) superano $10$: le due variabili sono quasi collineari e l'errore standard di $\hat\delta$ è gonfiato di circa $\sqrt{\text{VIF}}=\sqrt{ {{e04_05.vif_d|m}} }={{e04_05.fattore_d|m}}$ volte. La collinearità non distorce la stima, ne riduce la precisione: la $t$ di `donna` non prova che il divario sia nullo. Centrando l'istruzione nell'interazione, cioè usando `donna`$\times(\text{istr}-\overline{\text{istr}})$, il modello resta lo stesso, la collinearità sparisce e il coefficiente di `donna` diventa il divario all'istruzione media.
>
> **(g)** Il genere non conta se donne e uomini hanno la stessa intercetta e lo stesso rendimento dell'istruzione: $H_0:\delta=0$ e $\beta_3=0$ contro $H_1$: almeno uno dei due coefficienti è diverso da zero. L'ipotesi nulla impone $s={{e04_05.restrizioni|m}}$ restrizioni: il test è un $F$, $F({{e04_05.restrizioni|m}},\,n-5)$, a coda destra. I due test $t$ separati non bastano: la statistica congiunta dipende anche da $\text{Cov}(\hat\delta,\hat\beta_3)$, che l'output non riporta, come non riporta il risultato di Test, Vincoli lineari. Con la sola tabella il test si formula ma non si calcola.

> [!warning] Errore tipico
> Leggere $\hat\beta_1$ come rendimento dell'istruzione per tutti: vale per gli uomini, e per le donne va sommato $\hat\beta_3$. Un altro errore è interpretare la dummy `donna` da sola: qui $\hat\delta$ è positivo, ma il divario a ${{e04_05.e0|m}}$ anni di istruzione è negativo perché l'interazione $\hat\beta_3$ lo trascina verso il basso. Ancora, concludere dalla $t$ di `donna` (${{e04_05.t2|m}}$) che non ci sia divario di genere: $\delta$ è il divario a istruzione nulla ed è stimato con poca precisione per la collinearità con `d_istr`. E per dire se il genere conta non si usano i due test $t$ su $\delta$ e su $\beta_3$, ma il test $F$ congiunto.

> [!success] Risposta
> **(a)** Per un uomo un anno di istruzione in più aumenta il salario di circa ${{e04_05.eff_u|m}}\%$, a parità di tutte le altre condizioni. **(b)** Per una donna di circa ${{e04_05.eff_d|m}}\%$. Precisazione: i valori esatti sono ${{e04_05.eff_u_es|m}}\%$ e ${{e04_05.eff_d_es|m}}\%$. **(c)** Si rifiuta $H_0:\beta_3=0$: il rendimento dell'istruzione dipende dal genere. **(d)** A ${{e04_05.e0|m}}$ anni di istruzione il salario atteso di una donna differisce di circa ${{e04_05.gap|m}}\%$ da quello di un uomo con la stessa esperienza (*Precisazione:* ${{e04_05.gap_es|m}}\%$ in valore esatto). **(e)** No: $\delta$ è il divario solo per un'istruzione nulla; per gli altri livelli serve $\delta+\beta_3\,\text{istr}$. **(f)** No: $\delta$ è il divario a istruzione nulla, fuori dal campione, e `donna` e `d_istr` sono quasi collineari (VIF ${{e04_05.vif_d|m}}$ e ${{e04_05.vif_di|m}}$, errore standard di $\hat\delta$ gonfiato di circa ${{e04_05.fattore_d|m}}$ volte): la non significatività di $\hat\delta$ non prova l'assenza di divario, che a ${{e04_05.e0|m}}$ anni di istruzione è circa ${{e04_05.gap|m}}\%$. Centrando l'istruzione nell'interazione il modello non cambia e $\delta$ diventa il divario all'istruzione media. **(g)** $H_0:\delta=0$ e $\beta_3=0$ contro $H_1$: almeno uno dei due è diverso da zero; test $F$ con $s={{e04_05.restrizioni|m}}$ restrizioni, che con la sola tabella si formula ma non si calcola.

![Log-salario atteso in funzione dell'istruzione, a esperienza media: la retta delle donne ha pendenza minore e il divario (segmento verde) a ${{e04_05.e0|m}}$ anni vale circa ${{e04_05.gap|m}}\%$.]({{e04_05.fig.rette}}){width=85%}

{{testo:e04_06}}

> [!tip] Richiamo
> Con la costante e tre dummy per quattro gruppi, il gruppo con tutte le dummy a 0 è il riferimento e ogni $\delta_j$ è la differenza attesa rispetto ad esso, a parità di esperienza. La differenza fra due lavoratori è la differenza delle loro medie condizionate, una combinazione lineare dei coefficienti: per A (sposato laureato, esperienza $e_A$) e B (riferimento, esperienza $e_B$) vale $\delta_3+(e_A-e_B)\,\beta$. Per la varianza, con $d=e_A-e_B$,
> $$\text{Var}(\hat\delta_3+d\,\hat\beta)=\text{Var}(\hat\delta_3)+d^2\,\text{Var}(\hat\beta)+2\,d\,\text{Cov}(\hat\delta_3,\hat\beta),$$
> e l'intervallo di confidenza al 95\% è la stima $\pm\,1{,}96\,\widehat{\text{se}}$.

> [!example] Svolgimento
> **Impostazione.** Si scrive la differenza A meno B come combinazione lineare dei coefficienti, poi si stima, si calcola l'errore standard con la covarianza e si costruisce l'intervallo.
>
> **(a)** Il riferimento è il gruppo dei single non laureati (le tre dummy valgono 0). Per A: $E[\log(\text{salario})]=\alpha+\delta_3+\beta\,e_A$; per B: $\alpha+\beta\,e_B$. La differenza è $\delta_3+(e_A-e_B)\,\beta$, con $e_A-e_B={{e04_06.ea|m}}-{{e04_06.eb|m}}={{e04_06.dex|m}}$.
>
> **(b)** $\hat\delta_3+d\,\hat\beta={{e04_06.b1|m}}+{{e04_06.dex|m}}\times{{e04_06.b2|m}}={{e04_06.stima|m}}$, cioè circa ${{e04_06.diff|m}}\%$ (valore esatto $100\,[\exp({{e04_06.stima|m}})-1]={{e04_06.diff_es|m}}\%$).
>
> **(c)** $\widehat{\text{Var}}={{e04_06.s1|m}}^2+{{e04_06.dex|m}}^2\times{{e04_06.s2|m}}^2+2\times{{e04_06.dex|m}}\times({{e04_06.cov|m}})\simeq{{e04_06.var|m}}$, quindi $\widehat{\text{se}}\simeq{{e04_06.se_log|m}}$, cioè ${{e04_06.se|m}}$ punti percentuali.
>
> **(d)** $100\times({{e04_06.stima|m}}\pm 1{,}96\times{{e04_06.se_log|m}})=[{{e04_06.lo|m}};\,{{e04_06.hi|m}}]$ per cento.
>
> **(e)** $H_0:\delta_3+d\,\beta=0$ contro l'alternativa bilaterale. $t=\dfrac{ {{e04_06.stima|m}} }{ {{e04_06.se_log|m}} }\simeq{{e04_06.t|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo conferma l'intervallo di confidenza della (d), da cui lo zero è escluso.

> [!warning] Errore tipico
> Leggere $\hat\delta_3$ da solo come differenza fra A e B: vale solo per due lavoratori con la stessa esperienza, e qui A ha ${{e04_06.dex|m}}$ anni in più, che pesano $d\,\hat\beta$. Un altro errore è omettere la covarianza: l'errore standard sarebbe ${{e04_06.se_ing|m}}$ invece di ${{e04_06.se|m}}$. Fra una dummy di gruppo e l'esperienza la covarianza è diversa da zero perché gli sposati hanno in media più esperienza.

> [!success] Risposta
> **(a)** Il riferimento è il gruppo dei single non laureati; la differenza A meno B è $\delta_3+(e_A-e_B)\,\beta$. **(b)** A guadagna in media circa ${{e04_06.diff|m}}\%$ più di B (a parità di altre condizioni; Precisazione: il valore esatto è ${{e04_06.diff_es|m}}\%$). **(c)** L'errore standard è ${{e04_06.se|m}}$ punti percentuali. **(d)** L'intervallo al 95\% per la differenza è $[{{e04_06.lo|m}}\%;\,{{e04_06.hi|m}}\%]$. **(e)** Lo zero è fuori dall'intervallo e $|t|$ supera $1{,}96$: si rifiuta l'ipotesi di uguale salario atteso. Precisazione: il testo dà la covarianza fra $\hat\delta_3$ e $\hat\beta$; senza di essa ci si fermerebbe alla stima puntuale e a $H_0:\delta_3+d\,\beta=0$, perché gli errori standard individuali non bastano: il test si formula ma non si calcola.

![Intervallo di confidenza al 95\% per la differenza attesa fra A e B, in percentuale: $[{{e04_06.lo|m}};\,{{e04_06.hi|m}}]$, lo zero è fuori.]({{e04_06.fig.ic}}){width=85%}

{{testo:e04_07}}

> [!tip] Richiamo
> Il test di significatività congiunta confronta il modello completo con quello che ha la sola costante, per cui $R^2_r=0$ e $s=k$:
> $$F=\frac{R^2/k}{(1-R^2)/(n-k-1)} ,$$
> da confrontare con il valore critico. Ripetere i test $t$ non è una soluzione valida: se i test fossero indipendenti la probabilità di rifiutare almeno una volta quando $H_0$ è vera sarebbe $1-(1-0{,}05)^{k}$, molto più del 5\%. Inoltre con regressori molto correlati gli errori standard sono grandi e i singoli $t$ piccoli anche quando insieme i regressori spiegano molto.

> [!example] Svolgimento
> **Impostazione.** Si contano i coefficienti con $|t|>1{,}96$, poi si calcola $F$ dall'$R^2$ stampato sotto la tabella, con modello ristretto la sola costante.
>
> **(a)** I rapporti $t$ sono ${{e04_07.t1|m}}$, ${{e04_07.t2|m}}$ e ${{e04_07.t3|m}}$, tutti in valore assoluto minori di $1{,}96$: i coefficienti significativi sono ${{e04_07.conta|m}}$.
>
> **(b)** Tre uguaglianze, $\beta_1=0$, $\beta_2=0$, $\beta_3=0$: $s={{e04_07.s|m}}$.
>
> **(c)** $n-k-1={{e04_07.n|m}}-{{e04_07.s|m}}-1={{e04_07.df|m}}$.
>
> **(d)** $F=\dfrac{ {{e04_07.r2|m}}/{{e04_07.s|m}} }{ (1-{{e04_07.r2|m}})/{{e04_07.df|m}} }\simeq{{e04_07.F|m}}$.
>
> **(e)** $F\simeq{{e04_07.F|m}}$ è maggiore del valore critico ${{e04_07.fcrit|m}}$: al 5\% si rifiuta $H_0$.
>
> **(f)** $1-(1-0{,}05)^{ {{e04_07.s|m}} }={{e04_07.prob|m}}$.

> [!warning] Errore tipico
> Concludere dai tre $t$ non significativi che nessun punteggio conta. I tre test misurano in buona parte la stessa abilità, sono molto correlati e le stime individuali sono imprecise, ma insieme spiegano una parte importante del salario: il test $F$ rifiuta $H_0$. Per lo stesso motivo non si può decidere sul test congiunto guardando i singoli $t$: il valore ${{e04_07.prob|m}}$ è il livello del procedimento «tre test separati» solo se i test fossero indipendenti; con regressori correlati le $t$ non lo sono e il livello vero sta fra $0{,}05$ e quel valore. Questo esercizio mostra soprattutto una perdita di potenza dei test singoli: nessuna $t$ è significativa, ma $F$ rifiuta.

> [!success] Risposta
> **(a)** Nessuno dei tre coefficienti è significativo al 5\%: ${{e04_07.conta|m}}$. **(b)** $s={{e04_07.s|m}}$. **(c)** $n-k-1={{e04_07.df|m}}$. **(d)** $F\simeq{{e04_07.F|m}}$. **(e)** $F$ supera il valore critico ${{e04_07.fcrit|m}}$: al 5\% si rifiuta $H_0$, i tre punteggi sono congiuntamente significativi. **(f)** La probabilità è ${{e04_07.prob|m}}$, quasi il triplo del 5\%.

![A sinistra gli intervalli di confidenza al 95\% dei tre coefficienti: tutti contengono lo zero. A destra la densità $F({{e04_07.s|m}},\,{{e04_07.df|m}})$: la statistica ${{e04_07.F|m}}$ supera di molto il valore critico ${{e04_07.fcrit|m}}$.]({{e04_07.fig.congiunto}}){width=85%}

{{testo:e04_08}}

> [!tip] Richiamo
> Con il termine $\beta_3(\text{istr}\times\text{esper})$ la variazione attesa per un anno di istruzione in più è $\Delta\log(y)=(\beta_1+\beta_3\,\text{esper})\,\Delta\text{istr}$: l'effetto dipende dall'esperienza se e solo se $\beta_3\neq 0$. $\beta_1$ è l'effetto per $\text{esper}=0$, cioè per un lavoratore senza esperienza. Per $\text{esper}=x_0$ l'effetto è la combinazione lineare $\beta_1+x_0\,\beta_3$, in percentuale circa $100\,(\beta_1+x_0\,\beta_3)$ (il valore esatto è $100\,[\exp(\cdot)-1]$), con
> $$\text{Var}(\hat\beta_1+x_0\hat\beta_3)=\text{Var}(\hat\beta_1)+x_0^2\,\text{Var}(\hat\beta_3)+2\,x_0\,\text{Cov}(\hat\beta_1,\hat\beta_3).$$
> Si decide con il rapporto $t$ della combinazione, da confrontare con $1{,}96$; con $H_0:\beta_1+x_0\,\beta_3=0$ contro l'alternativa bilaterale, perché la domanda chiede solo se l'effetto è diverso da zero.

> [!example] Svolgimento
> **Impostazione.** La (a) dà l'effetto marginale; la (b) e la (c) sono i test sui due coefficienti; dalla (d) alla (f) si valuta l'effetto in $x_0$ e si verifica che non sia nullo.
>
> **(a)** $\Delta\log(\text{salario})\approx(\beta_1+\beta_3\,\text{esper})\,\Delta\text{istr}$ con $\Delta\text{istr}=1$: dipende dall'esperienza, attraverso $\beta_3$.
>
> **(b)** $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$: $t={{e04_08.t3|m}}$, in valore assoluto maggiore di $1{,}96$, al 5\% si rifiuta $H_0$ e l'effetto dell'istruzione dipende dall'esperienza.
>
> **(c)** $H_0:\beta_1=0$ contro $H_1:\beta_1\neq 0$: $t={{e04_08.t1|m}}$, in valore assoluto minore di $1{,}96$, non si rifiuta $H_0$. $\beta_1$ si riferisce a un lavoratore con $\text{esper}=0$.
>
> **(d)** $\hat\beta_1+x_0\,\hat\beta_3={{e04_08.b1|m}}+{{e04_08.x0|m}}\times{{e04_08.b3|m}}\simeq{{e04_08.eff_l|m}}$, cioè $100\,(\hat\beta_1+x_0\,\hat\beta_3)\simeq{{e04_08.eff|m}}\%$ (valore esatto $100\,[\exp({{e04_08.eff_l|m}})-1]={{e04_08.eff_es|m}}\%$).
>
> **(e)** $\widehat{\text{se}}=\sqrt{ {{e04_08.s1|m}}^2+{{e04_08.x0|m}}^2\times{{e04_08.s3|m}}^2+2\times{{e04_08.x0|m}}\times({{e04_08.cov|m}}) }\simeq{{e04_08.se_l|m}}$, cioè ${{e04_08.se|m}}$ punti percentuali.
>
> **(f)** $H_0:\beta_1+{{e04_08.x0|m}}\,\beta_3=0$ contro $H_1:\beta_1+{{e04_08.x0|m}}\,\beta_3\neq 0$. $t=\dfrac{ {{e04_08.eff_l|m}} }{ {{e04_08.se_l|m}} }\simeq{{e04_08.t_eff|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\% per l'effetto, $100\times({{e04_08.eff_l|m}}\pm 1{,}96\times{{e04_08.se_l|m}})=[{{e04_08.lo|m}};\,{{e04_08.hi|m}}]$ per cento, da cui lo zero è escluso.

> [!warning] Errore tipico
> Concludere dalla (c) che l'istruzione non conta: $\hat\beta_1$ non significativo dice solo che l'effetto per un lavoratore senza esperienza non si distingue da zero; con ${{e04_08.x0|m}}$ anni di esperienza l'effetto è circa ${{e04_08.eff|m}}\%$ ed è significativo. Un altro errore è dimenticare la covarianza: l'errore standard sarebbe ${{e04_08.se_ing|m}}$ invece di ${{e04_08.se|m}}$, il rapporto $t$ scenderebbe a ${{e04_08.t_ing|m}}$ e non si rifiuterebbe $H_0$. $\hat\beta_1$ e $\hat\beta_3$ sono fortemente correlati negativamente, perché `istr` e il prodotto si muovono insieme.

> [!success] Risposta
> L'effetto marginale dell'istruzione è $\beta_1+\beta_3\,\text{esper}$: dipende dall'esperienza se $\beta_3\neq 0$. $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$: $t={{e04_08.t3|m}}$, maggiore di $1{,}96$ in valore assoluto, quindi al 5\% si rifiuta $H_0$ e l'effetto dipende dall'esperienza. Non si rifiuta invece $H_0:\beta_1=0$ ($t={{e04_08.t1|m}}$), ma $\beta_1$ è l'effetto per un lavoratore senza esperienza, non per tutti: il mancato rifiuto non prova che quell'effetto sia nullo. Con ${{e04_08.x0|m}}$ anni di esperienza l'effetto è $\hat\beta_1+{{e04_08.x0|m}}\,\hat\beta_3={{e04_08.b1|m}}+{{e04_08.x0|m}}\times{{e04_08.b3|m}}\simeq{{e04_08.eff_l|m}}$, cioè circa ${{e04_08.eff|m}}\%$ in più per ogni anno di istruzione, a parità di tutte le altre condizioni (Precisazione: il valore esatto è ${{e04_08.eff_es|m}}\%$). Con la covarianza data, $\widehat{\text{se}}\simeq{{e04_08.se_l|m}}$ (${{e04_08.se|m}}$ punti percentuali) e $H_0:\beta_1+{{e04_08.x0|m}}\,\beta_3=0$ contro $H_1:\beta_1+{{e04_08.x0|m}}\,\beta_3\neq 0$ dà $t\simeq{{e04_08.t_eff|m}}$: si rifiuta $H_0$, l'effetto è significativamente diverso da zero. Senza la covarianza ci si fermerebbe alla stima puntuale e a $H_0$: gli errori standard individuali non bastano e il test si formula ma non si calcola.

![Effetto marginale dell'istruzione in funzione dell'esperienza, con la banda al 95\% calcolata con la covarianza: il punto ambra è $\hat\beta_1$ (esperienza nulla, banda che comprende lo zero), il punto verde è l'effetto a ${{e04_08.x0|m}}$ anni, circa ${{e04_08.eff|m}}\%$, significativamente diverso da zero.]({{e04_08.fig.effetto}}){width=85%}

{{testo:e04_09}}

> [!tip] Richiamo
> Con $\beta_2(\text{pub}\times\text{promo})$ l'effetto di mille euro in più di pubblicità è $\Delta\log(y)=(\beta_1+\beta_2\,\text{promo})\,\Delta\text{pub}$: $\beta_1$ senza promozione, $\beta_1+\beta_2$ con la promozione, in percentuale circa $100\times$ questi valori (il valore esatto è $100\,[\exp(\cdot)-1]$). La differenza fra due profili è la differenza delle medie condizionate: A (promo $=1$, pub $=p_A$) e B (promo $=0$, pub $=p_B$) differiscono di $\delta+(p_A-p_B)\,\beta_1+p_A\,\beta_2$. Per una combinazione $w_1\hat\delta+w_2\hat\beta_1+w_3\hat\beta_2$ la varianza contiene le tre varianze pesate e tre covarianze; il testo dà qui l'errore standard della differenza, come il 17/09/2026. Per una combinazione di due soli coefficienti, come $\beta_1+\beta_2$, basta la covarianza fra i due. Si decide con il rapporto $t=(\text{stima}-q)/\widehat{\text{se}}$ confrontato con $1{,}96$.

> [!example] Svolgimento
> **Impostazione.** La (a) e la (b) riguardano la combinazione $\beta_1+\beta_2$ (due termini, una covarianza); dalla (c) alla (e) il confronto fra A e B è una combinazione di tre termini, di cui il testo dà l'errore standard.
>
> **(a)** $100\,(\hat\beta_1+\hat\beta_2)=100\times({{e04_09.b2|m}}+({{e04_09.b3|m}}))\simeq{{e04_09.eff|m}}\%$ (valore esatto ${{e04_09.eff_es|m}}\%$).
>
> **(b)** $H_0:\beta_1+\beta_2={{e04_09.kappa|m}}$ contro $H_1:\beta_1+\beta_2\neq{{e04_09.kappa|m}}$. $\widehat{\text{se}}(\hat\beta_1+\hat\beta_2)=\sqrt{ {{e04_09.s2|m}}^2+{{e04_09.s3|m}}^2+2\times({{e04_09.cov|m}}) }\simeq{{e04_09.se_eff|m}}$, quindi $t=\dfrac{ {{e04_09.b_eff|m}}-{{e04_09.kappa|m}} }{ {{e04_09.se_eff|m}} }\simeq{{e04_09.t_riv|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\% per $\beta_1+\beta_2$, $[{{e04_09.eff_lo|m}};\,{{e04_09.eff_hi|m}}]$, cioè da circa ${{e04_09.eff_lo_pct|m}}\%$ a circa ${{e04_09.eff_hi_pct|m}}\%$, che contiene ${{e04_09.kappa|m}}$. L'affermazione è compatibile con i dati, ma il mancato rifiuto non prova che l'effetto sia esattamente il ${{e04_09.kappa_pct|m}}\%$: l'intervallo è largo e comprende anche altri valori.
>
> **(c)** Con $p_A-p_B={{e04_09.dpub|m}}$ la differenza è $\delta+{{e04_09.dpub|m}}\,\beta_1+{{e04_09.pa|m}}\,\beta_2$, stimata da $100\times\bigl({{e04_09.b1|m}}+{{e04_09.dpub|m}}\times{{e04_09.b2|m}}+{{e04_09.pa|m}}\times({{e04_09.b3|m}})\bigr)\simeq{{e04_09.diff|m}}\%$ (valore esatto $100\,[\exp({{e04_09.diff_u|m}})-1]={{e04_09.diff_es|m}}\%$).
>
> **(d)** Il testo dà l'errore standard della differenza in log, ${{e04_09.se_ab|m}}$: in punti percentuali $100\times{{e04_09.se_ab|m}}={{e04_09.se_diff|m}}$.
>
> **(e)** $H_0:\delta+{{e04_09.dpub|m}}\,\beta_1+{{e04_09.pa|m}}\,\beta_2=0$ contro l'alternativa bilaterale. $t=\dfrac{ {{e04_09.diff_u|m}} }{ {{e04_09.se_ab|m}} }\simeq{{e04_09.t_diff|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\%, $100\times({{e04_09.diff_u|m}}\pm 1{,}96\times{{e04_09.se_ab|m}})=[{{e04_09.lo|m}};\,{{e04_09.hi|m}}]$ per cento, da cui lo zero è escluso.

> [!warning] Errore tipico
> Scambiare $\beta_1$ con l'effetto con la promozione: $\hat\beta_1$ vale solo per i negozi senza promozione, per gli altri serve $\hat\beta_1+\hat\beta_2$. Un altro errore è confrontare A e B con il solo $\hat\delta$, trascurando che hanno anche una spesa pubblicitaria diversa, o ricavare l'errore standard della differenza dai soli errori standard della tabella: gli individuali non bastano, e per questo il testo dà quello della differenza. Il peso di $\beta_2$ è $p_A$ e non $p_A-p_B$: il prodotto $\text{pub}\times\text{promo}$ vale $p_A$ per A e $0$ per B.

> [!success] Risposta
> L'effetto di mille euro in più di pubblicità con la promozione è $\beta_1+\beta_2$, stimato da $100\times({{e04_09.b2|m}}+({{e04_09.b3|m}}))\simeq{{e04_09.eff|m}}\%$ (Precisazione: il valore esatto è ${{e04_09.eff_es|m}}\%$). $H_0:\beta_1+\beta_2={{e04_09.kappa|m}}$ contro $H_1:\beta_1+\beta_2\neq{{e04_09.kappa|m}}$: con la covarianza data $\widehat{\text{se}}\simeq{{e04_09.se_eff|m}}$ e $t\simeq{{e04_09.t_riv|m}}$, quindi al 5\% non si rifiuta $H_0$. L'affermazione del consulente è compatibile con i dati, ma il mancato rifiuto non prova che l'effetto sia esattamente il ${{e04_09.kappa_pct|m}}\%$ (l'intervallo al 95\% va da circa ${{e04_09.eff_lo_pct|m}}\%$ a circa ${{e04_09.eff_hi_pct|m}}\%$). La differenza attesa fra A e B è $\delta+{{e04_09.dpub|m}}\,\beta_1+{{e04_09.pa|m}}\,\beta_2$, stimata da circa ${{e04_09.diff|m}}\%$ (Precisazione: valore esatto ${{e04_09.diff_es|m}}\%$). $H_0:\delta+{{e04_09.dpub|m}}\,\beta_1+{{e04_09.pa|m}}\,\beta_2=0$ contro l'alternativa bilaterale: con l'errore standard dato, $t={{e04_09.diff_u|m}}/{{e04_09.se_ab|m}}\simeq{{e04_09.t_diff|m}}$ e si rifiuta $H_0$: le vendite attese di A e di B differiscono, e A vende di più. Senza la covarianza e senza l'errore standard dato dal testo ci si fermerebbe alla stima puntuale e alle due ipotesi: gli errori standard individuali non bastano, il test si formula ma non si calcola.

![A sinistra il log-vendite atteso in funzione della pubblicità, con e senza promozione; i punti sono i negozi A e B. A destra l'intervallo di confidenza al 95\% per la loro differenza, in percentuale: lo zero è fuori.]({{e04_09.fig.profili}}){width=85%}

{{testo:e04_10}}

> [!tip] Richiamo
> Senza costante e con $G$ dummy che sommano a 1, ogni coefficiente $\delta_j$ è il livello (l'intercetta) della zona $j$, non una differenza: le dummy sommano a 1, prendono il posto della costante e nessuna va eliminata (con la costante ne andrebbe tolta una, trappola delle dummy). Il modello equivalente con la costante e $G-1$ dummy, con la zona 4 di riferimento, ha costante $\delta_4$ e coefficienti $\delta_j-\delta_4$, stessa SSR e stessi valori stimati. La zona non ha rilevanza se i livelli sono uguali: $H_0:\delta_1=\delta_2=\delta_3=\delta_4$, cioè $G-1$ restrizioni indipendenti ($\delta_1-\delta_4=0$, $\delta_2-\delta_4=0$, $\delta_3-\delta_4=0$). Il test è un $F$ con $s=G-1$ restrizioni (in forma asintotica, un Wald $\chi^2_s$) e si calcola confrontando il modello completo con quello ristretto, che ha una costante comune:
> $$F=\frac{(\text{SSR}_r-\text{SSR}_c)/s}{\text{SSR}_c/(n-p)},$$
> con $p$ i parametri del modello completo. Qui si usano le SSR: l'$R^2$ di un modello senza costante non è calcolato rispetto alla media e non è confrontabile con quello del modello con la costante. All'esame, però, il testo non dà il modello ristretto né l'output di Test, Vincoli lineari: si definisce il sistema d'ipotesi e il test si formula ma non si calcola.

> [!example] Svolgimento
> **Impostazione.** Le richieste d'esame sono la (a) e la (b); la (c) e la (d) contano restrizioni e gradi di libertà; la costruzione di $F$ con le SSR serve a capire la statistica; la (g) e la (h) rileggono il modello con la zona 4 come riferimento.
>
> **(a)** Le quattro dummy sommano a 1, come farebbe la costante: sono già esaustive e il modello non ha costante, quindi non c'è collinearità perfetta e nessuna dummy va eliminata. $\delta_j$ è l'intercetta specifica della zona $j$; le differenze $\delta_j-\delta_k$ sono i divari a parità di `crime` e `rooms`. Le stime sono ${{e04_10.d1|m}}$, ${{e04_10.d2|m}}$, ${{e04_10.d3|m}}$ e ${{e04_10.d4|m}}$.
>
> **(b)** $H_0:\delta_1=\delta_2=\delta_3=\delta_4$ contro $H_1$: almeno una delle uguaglianze non vale. Sotto $H_0$ resta una sola costante comune. Il test è un $F$ con $s$ restrizioni, $F(s,\,n-p)$ (in forma asintotica, un Wald $\chi^2_s$); senza il modello ristretto né l'output di Test, Vincoli lineari, il test si formula ma non si calcola.
>
> **(c)** Tre uguaglianze indipendenti: $s={{e04_10.s|m}}$, pari alla differenza fra i parametri dei due modelli, ${{e04_10.p|m}}-{{e04_10.p_r|m}}$.
>
> **(d)** $n-p={{e04_10.n|m}}-{{e04_10.p|m}}={{e04_10.df|m}}$.
>
> **Per capire la statistica.** All'esame non è richiesto: servirebbe il modello ristretto, con una costante comune, qui stimato a parte.
>
> {{e04_10.tab.ristretto}}
>
> Le due SSR sono ${{e04_10.ssr_c|m}}$ per il modello completo e ${{e04_10.ssr_r|m}}$ per il ristretto, quindi $F=\dfrac{ ({{e04_10.ssr_r|m}}-{{e04_10.ssr_c|m}})/{{e04_10.s|m}} }{ {{e04_10.ssr_c|m}}/{{e04_10.df|m}} }=\dfrac{ {{e04_10.dssr|m}}/{{e04_10.s|m}} }{ {{e04_10.ssr_c|m}}/{{e04_10.df|m}} }\simeq{{e04_10.F|m}}$, maggiore del valore critico ${{e04_10.fcrit|m}}$ al 5\%: con questi dati si rifiuterebbe $H_0$.
>
> **(g)** Con la zona 4 di riferimento la costante è il livello della zona 4: $\hat\delta_4={{e04_10.cost|m}}$.
>
> **(h)** Il coefficiente di `zona1` è la differenza fra i livelli: $100\,(\hat\delta_1-\hat\delta_4)=100\times({{e04_10.d1|m}}-{{e04_10.d4|m}})\simeq{{e04_10.coef1|m}}\%$ (valore esatto ${{e04_10.coef1_es|m}}\%$).

> [!warning] Errore tipico
> Credere che manchi una dummy o che la costante sia stata dimenticata: qui la costante è assente per costruzione. Un altro errore è leggere $\delta_1$ come differenza rispetto a una zona di riferimento, mentre è il livello della zona 1. Infine non si deve calcolare $F$ con gli $R^2$ stampati da un software per il modello senza costante: non sono confrontabili con quelli del modello con la costante, e con le SSR il confronto è corretto in ogni caso.

> [!success] Risposta
> **(a)** Le quattro dummy sommano a 1 e sostituiscono la costante, che non c'è: nessuna va eliminata e ogni $\delta_j$ è il livello (l'intercetta) della zona $j$. **(b)** $H_0:\delta_1=\delta_2=\delta_3=\delta_4$ contro $H_1$: almeno una delle uguaglianze non vale. Sono $s={{e04_10.s|m}}$ restrizioni e la statistica è un $F({{e04_10.s|m}},\,n-{{e04_10.p|m}})$ (in forma asintotica, un Wald $\chi^2_{ {{e04_10.s|m}} }$). Senza il modello ristretto né l'output di Test, Vincoli lineari il test si formula ma non si calcola. Rispondere dunque se la zona ha rilevanza non è possibile dai soli dati della tabella: i singoli livelli non bastano, perché la statistica dipende anche dalle covarianze fra le stime. **(c)** $s={{e04_10.s|m}}$. **(d)** ${{e04_10.df|m}}$ gradi di libertà. **(g)** Riscritto con una costante e le dummy `zona1`, `zona2` e `zona3`, il modello ha come costante ${{e04_10.cost|m}}$. **(h)** Il coefficiente di `zona1` vale circa ${{e04_10.coef1|m}}\%$ (valore esatto ${{e04_10.coef1_es|m}}\%$): la differenza rispetto alla zona 4, a parità di tutte le altre condizioni.

![A sinistra i quattro livelli stimati $\hat\delta_j$ e la costante del modello ristretto (linea tratteggiata). A destra le differenze fra ciascuna zona e la zona 4, in percentuale, con intervallo al 95\%: sono i coefficienti del modello con la costante e le tre dummy, e il test $F$ le verifica insieme.]({{e04_10.fig.livelli}}){width=85%}

{{testo:e04_11}}

> [!tip] Richiamo
> Con la costante e le dummy `nord` e `sud` (riferimento: centro) le medie condizionate sono $E[y\mid\text{centro}]=\alpha$, $E[y\mid\text{nord}]=\alpha+\delta_1$ ed $E[y\mid\text{sud}]=\alpha+\delta_2$ (a parità del resto). Con il sud come riferimento e le dummy `centro` e `nord` le stesse medie sono $\alpha'$, $\alpha'+\delta_1'$ e $\alpha'+\delta_2'$: quindi $\alpha'=\alpha+\delta_2$, $\delta_1'=-\delta_2$ e $\delta_2'=\delta_1-\delta_2$. Il modello non cambia, cambia solo la lettura dei coefficienti. L'errore standard di una differenza è $\sqrt{\text{Var}(\hat\delta_1)+\text{Var}(\hat\delta_2)-2\,\text{Cov}(\hat\delta_1,\hat\delta_2)}$, e il test $F$ sull'irrilevanza dell'area, che confronta con un modello senza dummy, non dipende dal riferimento. In percentuale i coefficienti valgono circa $100\times$ il loro valore (il valore esatto è $100\,[\exp(\cdot)-1]$).

> [!example] Svolgimento
> **Impostazione.** Si leggono i due test della tabella, poi si ricostruiscono i coefficienti del modello con il Sud come riferimento come combinazioni lineari di quelli stampati.
>
> **(a)** $H_0:\delta_1=0$ contro $H_1:\delta_1\neq 0$: $t={{e04_11.tn|m}}$, in valore assoluto minore di $1{,}96$, al 5\% non si rifiuta $H_0$.
>
> **(b)** $H_0:\delta_2=0$ contro $H_1:\delta_2\neq 0$: $t={{e04_11.ts|m}}$, in valore assoluto minore di $1{,}96$, al 5\% non si rifiuta $H_0$.
>
> **(c)** $\hat\delta_1'=-\hat\delta_2$: $100\times(-({{e04_11.bs|m}}))\simeq{{e04_11.centro|m}}\%$ (valore esatto ${{e04_11.centro_es|m}}\%$).
>
> **(d)** $\hat\delta_2'=\hat\delta_1-\hat\delta_2$: $100\times({{e04_11.bn|m}}-({{e04_11.bs|m}}))\simeq{{e04_11.nord|m}}\%$ (valore esatto ${{e04_11.nord_es|m}}\%$).
>
> **(e)** $\widehat{\text{se}}(\hat\delta_2')=\sqrt{ {{e04_11.sn|m}}^2+{{e04_11.ss|m}}^2-2\times({{e04_11.cov|m}}) }\simeq{{e04_11.se_l|m}}$, cioè ${{e04_11.se|m}}$ punti percentuali.
>
> **(f)** $H_0:\delta_2'=0$ contro $H_1:\delta_2'\neq 0$. $t=\dfrac{ {{e04_11.diff_l|m}} }{ {{e04_11.se_l|m}} }\simeq{{e04_11.t_ns|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. Lo conferma l'intervallo di confidenza al 95\%, $100\times({{e04_11.diff_l|m}}\pm 1{,}96\times{{e04_11.se_l|m}})=[{{e04_11.lo|m}};\,{{e04_11.hi|m}}]$ per cento, da cui lo zero è escluso.
>
> **(g)** No: i valori stimati, la SSR e il modello ristretto senza dummy sono gli stessi, quindi $F$ non cambia.

> [!warning] Errore tipico
> Dedurre dal fatto che il Nord e il Sud non differiscono significativamente dal Centro che il Nord e il Sud non differiscono fra loro. Ogni test della tabella confronta un'area con il riferimento; il confronto fra Nord e Sud è un'altra combinazione lineare, $\delta_1-\delta_2$, con un altro errore standard. Se si omette la covarianza l'errore standard diventa ${{e04_11.se_ing|m}}$ invece di ${{e04_11.se|m}}$ e non si rifiuta: i due stimatori sono correlati positivamente perché condividono la stima del riferimento, e la covarianza riduce la varianza della differenza.

> [!success] Risposta
> Ogni test della tabella confronta un'area con il Centro. $H_0:\delta_1=0$ ($t={{e04_11.tn|m}}$) e $H_0:\delta_2=0$ ($t={{e04_11.ts|m}}$) non si rifiutano al 5\%: i dati sono compatibili con nessuna differenza dal Centro, ma il mancato rifiuto non prova che le aree abbiano lo stesso reddito. Nord e Sud si confrontano con $H_0:\delta_1-\delta_2=0$ contro $H_1:\delta_1-\delta_2\neq 0$: con la covarianza data, $\widehat{\text{se}}\simeq{{e04_11.se_l|m}}$ e $t={{e04_11.diff_l|m}}/{{e04_11.se_l|m}}\simeq{{e04_11.t_ns|m}}$, quindi si rifiuta $H_0$: Nord e Sud differiscono significativamente, a parità di tutte le altre condizioni, pur non differendo significativamente dal Centro. Con il Sud come riferimento, $\hat\delta_1'=-\hat\delta_2\simeq{{e04_11.centro|m}}\%$ e $\hat\delta_2'=\hat\delta_1-\hat\delta_2\simeq{{e04_11.nord|m}}\%$ (Precisazione: i valori esatti sono ${{e04_11.centro_es|m}}\%$ e ${{e04_11.nord_es|m}}\%$). Il test $F$ sull'irrilevanza dell'area non cambia: il modello, i valori stimati e il modello ristretto sono gli stessi. Senza la covarianza ci si fermerebbe alle stime puntuali e a $H_0:\delta_1-\delta_2=0$: gli errori standard individuali non bastano, il test si formula ma non si calcola.

![Coefficienti delle aree in percentuale, con intervallo al 95\%. A sinistra con il Centro come riferimento: entrambi gli intervalli comprendono lo zero. A destra con il Sud come riferimento: l'intervallo del Nord ne è fuori.]({{e04_11.fig.basi}}){width=85%}

{{testo:e04_12}}

> [!tip] Richiamo
> Il modello ristretto si ottiene imponendo $H_0$ nel modello completo e riscrivendolo: con $\beta_2=\beta_1$ e $\beta_3=0$ il termine $\beta_1\,\text{istr}+\beta_2\,\text{esper}$ diventa $\beta_1\,(\text{istr}+\text{esper})$ e `anz` sparisce. Con $s$ restrizioni la statistica è
> $$F=\frac{(\text{SSR}_r-\text{SSR}_c)/s}{\text{SSR}_c/(n-k-1)},$$
> da confrontare con il valore critico (in forma asintotica, $s\cdot F$ è un Wald $\chi^2_s$); all'esame, però, mancano le SSR del modello ristretto e l'output di Test, Vincoli lineari, quindi la congiunta si formula ma non si calcola. Per una sola restrizione lineare $\beta_1=\beta_2$ la statistica $F$ è il quadrato di $t=(\hat\beta_1-\hat\beta_2)/\widehat{\text{se}}$, con
> $$\widehat{\text{se}}=\sqrt{\text{Var}(\hat\beta_1)+\text{Var}(\hat\beta_2)-2\,\text{Cov}(\hat\beta_1,\hat\beta_2)},$$
> e qui la covarianza è data dal testo.

> [!example] Svolgimento
> **Impostazione.** La richiesta d'esame è il sistema d'ipotesi congiunto, il modello ristretto e il test sulla sola uguaglianza $\beta_1=\beta_2$; la costruzione di $F$ con le SSR serve a capire la statistica.
>
> **(a)** $\beta_1=\beta_2$ e $\beta_3=0$: $s={{e04_12.s|m}}$ (il modello completo ha $k={{e04_12.k|m}}$ regressori, il ristretto due).
>
> **(b)** $n-k-1={{e04_12.n|m}}-{{e04_12.k|m}}-1={{e04_12.df|m}}$.
>
> **Per capire la statistica.** All'esame non è richiesto: servirebbe il modello ristretto, qui stimato a parte con il regressore `istr_esper` $=$ `istr` $+$ `esper`.
>
> {{e04_12.tab.ristretto}}
>
> Le due SSR sono ${{e04_12.ssr_c|m}}$ per il modello completo e ${{e04_12.ssr_r|m}}$ per il ristretto, quindi $F=\dfrac{ ({{e04_12.ssr_r|m}}-{{e04_12.ssr_c|m}})/{{e04_12.s|m}} }{ {{e04_12.ssr_c|m}}/{{e04_12.df|m}} }=\dfrac{ {{e04_12.dssr|m}}/{{e04_12.s|m}} }{ {{e04_12.ssr_c|m}}/{{e04_12.df|m}} }\simeq{{e04_12.F|m}}$, maggiore del valore critico ${{e04_12.fcrit|m}}$ al 5\%: con questi dati si rifiuterebbe $H_0$.
>
> **(e)** $\hat\beta_1-\hat\beta_2={{e04_12.b1|m}}-{{e04_12.b2|m}}={{e04_12.dif|m}}$ e $\widehat{\text{se}}=\sqrt{ {{e04_12.s1|m}}^2+{{e04_12.s2|m}}^2-2\times({{e04_12.cov|m}}) }\simeq{{e04_12.se_dif|m}}$, quindi $t=\dfrac{ {{e04_12.dif|m}} }{ {{e04_12.se_dif|m}} }\simeq{{e04_12.t1|m}}$ e $F=t^2=({{e04_12.t1|m}})^2\simeq{{e04_12.F1|m}}$.
>
> **(f)** $H_0:\beta_1=\beta_2$ contro $H_1:\beta_1\neq\beta_2$. $|t|\simeq{{e04_12.t1|m}}$ è maggiore di $1{,}96$: al 5\% si rifiuta $H_0$.
>
> **(g)** Sotto $H_0$ si sostituisce $\beta_2=\beta_1$ e si pone $\beta_3=0$: $\beta_1\,\text{istr}+\beta_1\,\text{esper}=\beta_1\,(\text{istr}+\text{esper})$. Il modello ristretto ha come regressori la somma `istr_esper` e `donna`.

> [!warning] Errore tipico
> Imporre solo $\beta_3=0$, o solo $\beta_1=\beta_2$, nel modello ristretto: il numero di restrizioni $s$ e la SSR non sono più quelli di $H_0$. Un altro errore è togliere `istr` e `esper` dal modello ristretto invece di sostituirle con la loro somma: $\beta_1=\beta_2$ non significa $\beta_1=\beta_2=0$. Infine nella $t$ non va dimenticata la covarianza: in generale l'errore standard della differenza dipende dal termine $-2\,\widehat{\text{Cov}}$ (qui è piccolo, perché istruzione ed esperienza sono quasi incorrelate).

> [!success] Risposta
> $H_0:\beta_1=\beta_2$ e $\beta_3=0$ contro $H_1$: almeno una delle due condizioni non vale. Sono $s={{e04_12.s|m}}$ restrizioni e la statistica è un $F({{e04_12.s|m}},\,n-{{e04_12.k|m}}-1)$ (in forma asintotica, un Wald $\chi^2_{ {{e04_12.s|m}} }$); senza le SSR del modello ristretto né l'output di Test, Vincoli lineari, il test congiunto si formula ma non si calcola. Il modello ristretto si ottiene sostituendo $\beta_2=\beta_1$ e $\beta_3=0$: $\log(\text{salario})=\alpha+\beta_1\,(\text{istr}+\text{esper})+\delta\,\text{donna}+\epsilon$, stimato con il regressore `istr_esper` $=$ `istr` $+$ `esper`. Per la sola restrizione $\beta_1=\beta_2$ la covarianza è data: $\hat\beta_1-\hat\beta_2={{e04_12.b1|m}}-{{e04_12.b2|m}}={{e04_12.dif|m}}$, $\widehat{\text{se}}\simeq{{e04_12.se_dif|m}}$ e $t\simeq{{e04_12.t1|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0:\beta_1=\beta_2$ e un anno di istruzione e uno di esperienza non hanno lo stesso effetto (con $s=1$, $F=t^2\simeq{{e04_12.F1|m}}$).

![A sinistra le SSR del modello completo e del ristretto: imporre $H_0$ le fa crescere. A destra la densità $F({{e04_12.s|m}},\,{{e04_12.df|m}})$: la statistica ${{e04_12.F|m}}$ cade nella regione di rifiuto, oltre il valore critico ${{e04_12.fcrit|m}}$.]({{e04_12.fig.f}}){width=85%}

{{testo:e04_13}}

> [!tip] Richiamo
> Con la dipendente in livello e il regressore in logaritmo $\Delta E[y]=\beta\,\Delta\log x$, con $\Delta\log x\approx\Delta x/x$ (esatto: $\ln(1+p)$ per un aumento relativo $p$); con l'interazione il coefficiente è $\beta_1+\beta_5\,\text{fondo}$ e si scrivono i due casi. Le variabili sono in migliaia di euro: un importo in euro va diviso per mille. Un'ipotesi su una somma di coefficienti è una sola restrizione lineare, da verificare con un test $F$ (o con il $t$ sulla somma, che richiede la covarianza fra le due stime); se il testo non dà né la covarianza né la $F$ il sistema d'ipotesi si formula ma non si calcola. Con un regressore misurato con errore, $w=x+v$ con $v$ non distorto, il termine $v$ entra nell'errore del modello e lo rende correlato con $w$: endogeneità, con stima distorta verso zero (attenuazione), e più dati non eliminano la distorsione.

> [!example] Svolgimento
> **Impostazione.** Le unità sono migliaia di euro; l'interazione con `fondo` dà due coefficienti del reddito; la somma $\beta_1+\beta_5$ non si può testare con la sola tabella.
>
> **(a)** ${{e04_13.dy|m}}$ euro sono ${{e04_13.dy_k|m}}$ migliaia. Senza fondo $\Delta E[\text{ricch}]=\beta_1\,\Delta\log(\text{red})$, quindi $\Delta\log(\text{red})={{e04_13.dy_k|m}}/{{e04_13.b1|m}}={{e04_13.dlog_non|m}}$, cioè un aumento del reddito di circa il ${{e04_13.pct_non|m}}\%$ (*Precisazione:* ${{e04_13.pct_non_e|m}}\%$ in valore esatto). L'interazione è significativa ($t={{e04_13.t5|m}}$ per $\hat\beta_5$), quindi i due gruppi vanno distinti.
>
> **(b)** Con il fondo il coefficiente è $\beta_1+\beta_5$: $\Delta\log(\text{red})={{e04_13.dy_k|m}}/({{e04_13.b1|m}}+{{e04_13.b5|m}})={{e04_13.dlog_ader|m}}$, circa il ${{e04_13.pct_ader|m}}\%$ (*Precisazione:* ${{e04_13.pct_ader_e|m}}\%$ in valore esatto). Età e genere non entrano nella variazione: restano costanti.
>
> **(c)** Un aumento del ${{e04_13.p|m}}\%$ del reddito è $\Delta\log(\text{red})\approx{{e04_13.p_dec|m}}$, e ${{e04_13.dy2|m}}$ euro sono ${{e04_13.dy2_k|m}}$ migliaia: ${{e04_13.dy2_k|m}}=(\beta_1+\beta_5)\times{{e04_13.p_dec|m}}$, cioè $\beta_1+\beta_5=\kappa$ con $\kappa={{e04_13.dy2_k|m}}/{{e04_13.p_dec|m}}={{e04_13.kappa|m}}$ (con la via esatta $\kappa={{e04_13.dy2_k|m}}/\ln(1+{{e04_13.p|m}}/100)={{e04_13.kappa_e|m}}$). Il sistema è $H_0:\beta_1+\beta_5={{e04_13.kappa|m}}$ contro $H_1:\beta_1+\beta_5\neq{{e04_13.kappa|m}}$.
>
> **(d)** No: $\hat\beta_1+\hat\beta_5={{e04_13.somma|m}}$, ma l'errore standard della somma richiede $\widehat{\text{Cov}}(\hat\beta_1,\hat\beta_5)$, che la tabella non riporta, e il testo non dà la statistica $F$. Il test si formula ma non si calcola.
>
> **(e)** Sì: con $w=\text{eta}+v$ la parte $-\beta_2\,v$ dell'errore del modello è correlata con $w$, quindi $\text{Cov}(w,\epsilon-\beta_2 v)=-\beta_2\text{Var}(v)\neq 0$ e lo stimatore è distorto, anche se $v$ non è distorto.
>
> **(f)** Sì: la distorsione è verso zero (attenuazione) e più dati non la eliminano; possono risultare distorti anche gli altri coefficienti, se i loro regressori sono correlati con l'età.

> [!warning] Errore tipico
> Usare ${{e04_13.dy|m}}$ al posto di ${{e04_13.dy_k|m}}$ senza convertire le unità (la variazione del logaritmo del reddito verrebbe mille volte troppo grande); considerare un solo caso, ignorando l'interazione con `fondo`; mettere età e genere nella variazione di ricchezza; decidere su $H_0$ dalla distanza fra $\hat\beta_1+\hat\beta_5={{e04_13.somma|m}}$ e $\kappa$ senza l'errore standard della somma; fare due test $t$ separati su $\beta_1$ e su $\beta_5$ invece di uno sulla somma; dire che un errore di misura non distorto non crea problemi.

> [!success] Risposta
> A parità delle altre variabili $\Delta E[\text{ricch}]=(\beta_1+\beta_5\,\text{fondo})\,\Delta\log(\text{red})$, con la ricchezza in migliaia: ${{e04_13.dy|m}}$ euro sono ${{e04_13.dy_k|m}}$. Senza fondo $\Delta\log(\text{red})={{e04_13.dy_k|m}}/{{e04_13.b1|m}}={{e04_13.dlog_non|m}}$, cioè un aumento del reddito di circa il ${{e04_13.pct_non|m}}\%$; con il fondo ${{e04_13.dy_k|m}}/({{e04_13.b1|m}}+{{e04_13.b5|m}})={{e04_13.dlog_ader|m}}$, circa il ${{e04_13.pct_ader|m}}\%$ (valori esatti ${{e04_13.pct_non_e|m}}\%$ e ${{e04_13.pct_ader_e|m}}\%$). Per una donna di ${{e04_13.eta0|m}}$ anni con il fondo età e genere restano costanti e non entrano nella variazione: ${{e04_13.dy2_k|m}}=(\beta_1+\beta_5)\times{{e04_13.p_dec|m}}$, quindi $H_0:\beta_1+\beta_5={{e04_13.kappa|m}}$ contro $H_1:\beta_1+\beta_5\neq{{e04_13.kappa|m}}$, una restrizione lineare da verificare con un test $F$ (o con il $t$ sulla somma, che richiede la covarianza fra $\hat\beta_1$ e $\hat\beta_5$): il testo non dà né la covarianza né la $F$, quindi il test si formula ma non si calcola. L'età misurata con errore, $w=\text{eta}+v$, è correlata con l'errore del modello: c'è endogeneità, la stima del coefficiente dell'età è distorta verso zero anche se l'approssimazione è non distorta e più dati non eliminano la distorsione; possono risultare distorti anche gli altri coefficienti, se i loro regressori sono correlati con l'età.

![Ricchezza attesa contro reddito (scala logaritmica) per le famiglie senza e con il fondo, per una donna di ${{e04_13.eta0|m}}$ anni: lo stesso aumento di ricchezza di ${{e04_13.dy_k|m}}$ migliaia richiede un aumento del reddito del ${{e04_13.pct_non_e|m}}\%$ senza il fondo e del ${{e04_13.pct_ader_e|m}}\%$ con il fondo (valori esatti).]({{e04_13.fig.curve}}){width=85%}
