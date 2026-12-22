# Esercizio 1 — Gli stipendi dei calciatori professionisti

{{testo:a02_01}}

## Soluzione della Domanda 1 — La categoria di riferimento e le dummy di ruolo

> [!tip] Richiamo
> Con la costante nel modello, tre dummy che sommano a 1 non possono entrare insieme: la loro somma coincide con la colonna della costante e darebbe collinearità perfetta (la «trappola delle dummy»). Il programma ne omette una, ed è la categoria di riferimento. Ciascuna dummy rimasta ha un coefficiente $\delta$ che è il differenziale di $\log(\text{salario})$ rispetto alla categoria omessa, a parità delle altre variabili; la costante $\beta_0$ è il livello della categoria omessa. Con la dipendente in logaritmo il differenziale in percentuale è circa $100\,\delta$ e il valore esatto è $100[\exp(\delta)-1]$. Se si elimina la costante e si tengono tutte le dummy, ogni coefficiente diventa il livello della sua categoria: $\beta_0+\delta_j$ per le categorie incluse, $\beta_0$ per quella omessa.

> [!example] Svolgimento
> **Impostazione.** Si legge la categoria omessa dall'output e si spiega perché manca; la dummy rimasta si interpreta come differenziale in percentuale; poi si riscrive lo stesso modello senza costante.
>
> **Categoria omessa.** Nell'output compaiono `dif` e `att` ma non `cen`: è stata omessa la dummy dei centrocampisti, che sono la categoria di riferimento (codice ${{a02_01.base|m}}$). Il motivo è che $\text{dif}+\text{cen}+\text{att}=1$ per ogni calciatore: la somma delle tre dummy coincide con la colonna di uno della costante, e con la costante e tutte e tre le dummy le colonne dei regressori sarebbero linearmente dipendenti (collinearità perfetta): il programma ne elimina una.
>
> **Coefficiente di `att`.** $\hat\delta_3={{a02_01.b_att|m}}$: $100\times{{a02_01.b_att|m}}={{a02_01.pct_att|m}}\%$. Un attaccante guadagna in media circa il ${{a02_01.pct_att|m}}\%$ in più di un centrocampista con le stesse altre caratteristiche. **Precisazione.** Il valore esatto è $100[\exp({{a02_01.b_att|m}})-1]={{a02_01.pct_att_esatto|m}}\%$.
>
> **Senza la costante.** Il coefficiente di `att` è il livello degli attaccanti: $\hat\beta_0+\hat\delta_3={{a02_01.b_const|m}}+{{a02_01.b_att|m}}={{a02_01.liv_att|m}}$.

> [!warning] Errore tipico
> Dire che senza la costante il coefficiente di `att` resta ${{a02_01.b_att|m}}$: senza costante non c'è più una categoria di riferimento e ogni coefficiente è un livello, non un differenziale. Un altro errore è leggere il coefficiente di `dif`, ${{a02_01.b_dif|m}}$, come lo stipendio dei difensori invece che come il loro scarto rispetto ai centrocampisti.

> [!success] Risposta
> La categoria di riferimento è il centrocampista (`cen`, codice ${{a02_01.base|m}}$): poiché $\text{dif}+\text{cen}+\text{att}=1$ coincide con la costante, includere le tre dummy insieme alla costante darebbe collinearità perfetta e il programma ne ha omessa una. A parità delle altre variabili le tre casistiche sono: centrocampista $\beta_0$, difensore $\beta_0+\delta_1$, attaccante $\beta_0+\delta_3$ (più gli stessi termini in `gol`, `pres` ed `esper`), quindi $\delta_3$ è la differenza attesa di $\log(\text{salario})$ fra un attaccante e un centrocampista. Il coefficiente $\hat\delta_3={{a02_01.b_att|m}}$ dà $100\times{{a02_01.b_att|m}}={{a02_01.pct_att|m}}\%$: a parità delle altre variabili un attaccante guadagna in media circa il ${{a02_01.pct_att|m}}\%$ in più di un centrocampista (Precisazione: il valore esatto è $100[\exp({{a02_01.b_att|m}})-1]={{a02_01.pct_att_esatto|m}}\%$). Senza la costante il coefficiente di `att` diventa il livello degli attaccanti, $\hat\beta_0+\hat\delta_3={{a02_01.b_const|m}}+{{a02_01.b_att|m}}={{a02_01.liv_att|m}}$, e non è più ${{a02_01.b_att|m}}$.

![A sinistra, con la costante, i differenziali di `dif` e `att` rispetto al centrocampista, che sta a zero; a destra, senza la costante, gli stessi tre ruoli come livelli: il livello degli attaccanti è ${{a02_01.liv_att|m}}$.]({{a02_01.fig.ruoli}}){width=85%}

## Soluzione della Domanda 2 — Il ruolo ha rilevanza? Il sistema di ipotesi

> [!tip] Richiamo
> Per stabilire se un fattore qualitativo con più categorie conta si verificano insieme tutti i suoi differenziali: il ruolo non ha rilevanza se i tre ruoli hanno lo stesso livello atteso, cioè $H_0:\delta_1=\delta_2=\delta_3$ contro $H_1$: almeno una uguaglianza non vale. Le restrizioni indipendenti sono $q$, una in meno del numero di categorie. La statistica è la $F=\dfrac{(\text{SSR}_r-\text{SSR}_u)/q}{\text{SSR}_u/(n-k)}$, con $q$ restrizioni al numeratore e $n-k$ gradi di libertà al denominatore ($k$ è il numero dei parametri del modello non ristretto), oppure, in forma asintotica, il test di Wald con distribuzione $\chi^2_q$. I test $t$ dei singoli coefficienti non bastano: la statistica congiunta dipende anche dalla covarianza fra gli stimatori.

> [!example] Svolgimento
> **Impostazione.** La domanda chiede di formulare il test, non di calcolarlo: l'output non riporta né la covarianza fra $\hat\delta_1$ e $\hat\delta_3$ né le somme dei quadrati dei residui di un modello senza le dummy di ruolo.
>
> **Sistema.** $H_0:\delta_1=\delta_2=\delta_3$ contro $H_1$: almeno una uguaglianza non vale. Con il centrocampista come riferimento, equivale ad annullare insieme i coefficienti di `dif` e `att`: $H_0:\delta_1=0$ e $\delta_3=0$.
>
> **Statistica.** Le restrizioni indipendenti sono $\delta_1-\delta_2=0$ e $\delta_2-\delta_3=0$: $q={{a02_01.q|m}}$. Il modello stima $k=7$ parametri (la costante e sei regressori), quindi il denominatore ha $n-k={{a02_01.n|m}}-7={{a02_01.gl|m}}$ gradi di libertà: la statistica è una $F$ con ${{a02_01.q|m}}$ e ${{a02_01.gl|m}}$ gradi di libertà e si rifiuta $H_0$ se supera il suo valore critico al 5\%. Con gli errori standard robusti, che si usano sempre, la versione appropriata è il test di Wald con matrice di covarianza robusta, $\chi^2_{ {{a02_01.q|m}} }$.

> [!warning] Errore tipico
> Contare tre restrizioni perché le dummy del testo sono tre: sono due le uguaglianze indipendenti, e il numeratore ha $q={{a02_01.q|m}}$ gradi di libertà. Un altro errore è decidere con due test $t$ separati sui coefficienti di `dif` e `att`, o inventare una statistica $F$ con numeri che l'output non fornisce: il test è congiunto e qui si formula soltanto.

> [!success] Risposta
> $H_0:\delta_1=\delta_2=\delta_3$ contro $H_1$: almeno una uguaglianza non vale (con `cen` come riferimento, $H_0:\delta_1=0$ e $\delta_3=0$, contro $H_1$: almeno uno dei due diverso da zero). Si usa un test $F$ con ${{a02_01.q|m}}$ restrizioni e ${{a02_01.gl|m}}$ gradi di libertà al denominatore (o, in forma asintotica, un test di Wald $\chi^2_{ {{a02_01.q|m}} }$): i test $t$ individuali non bastano, perché la statistica congiunta dipende anche dalla covarianza fra $\hat\delta_1$ e $\hat\delta_3$. L'output non la riporta e non contiene il modello senza le dummy di ruolo: il test si formula ma non si calcola.

## Soluzione della Domanda 3 — Il termine quadratico e la non linearità

> [!tip] Richiamo
> Con `esper` e `sq_esper` nel modello l'effetto marginale dell'esperienza è $\partial\log(\text{salario})/\partial\text{esper}=\beta_3+2\beta_4\,\text{esper}$, perché $\Delta(\text{esper}^2)\approx 2\,\text{esper}\,\Delta\text{esper}$: dipende dal livello di esperienza. La relazione è non lineare se $\beta_4\neq 0$, e si verifica con $H_0:\beta_4=0$ contro $H_1:\beta_4\neq 0$, rifiutando se $|t|>1{,}96$. L'effetto marginale è una retta in `esper` di pendenza $2\beta_4$: crescente se $\beta_4>0$, decrescente se $\beta_4<0$. Il segno della stima non basta: per affermare che è decrescente (l'affermazione sta in $H_1$) si usa il test unilaterale $H_0:\beta_4\ge 0$ contro $H_1:\beta_4<0$, con valore critico $-1{,}645$, oppure l'intervallo di confidenza al 95\% di $\beta_4$, che deve contenere solo valori negativi. «Decrescente» non significa «negativo». Con $\beta_4<0$ il salario atteso ha un massimo dove l'effetto marginale si annulla, $\text{esper}^*=-\beta_3/(2\beta_4)$: è una stima, e va controllato che cada nel supporto campionario.

> [!example] Svolgimento
> **Impostazione.** Un test $t$ bilaterale su $\beta_4$ decide la non linearità; il test unilaterale (o l'intervallo) su $\beta_4$ dice se l'effetto marginale diminuisce; l'annullarsi dell'effetto marginale dà il punto di massimo.
>
> **Non linearità.** $H_0:\beta_4=0$ contro $H_1:\beta_4\neq 0$. Il rapporto $t$ vale ${{a02_01.t_q|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$.
>
> **Effetto marginale.** $\partial\log(\text{salario})/\partial\text{esper}=\hat\beta_3+2\hat\beta_4\,\text{esper}={{a02_01.b_esper|m}}+2\times({{a02_01.b_esper2|m}})\,\text{esper}$. La pendenza $2\hat\beta_4={{a02_01.der2|m}}$ è negativa, ma il segno della stima non basta. Con $H_0:\beta_4\ge 0$ contro $H_1:\beta_4<0$ la stessa $t={{a02_01.t_q|m}}$ è minore di $-1{,}645$: si rifiuta $H_0$. Equivalentemente, l'intervallo al 95\% ${{a02_01.b_esper2|m}}\pm 1{,}96\times{{a02_01.se_esper2|m}}=[{{a02_01.ic_q_lo|m}};\,{{a02_01.ic_q_hi|m}}]$ contiene solo valori negativi. L'effetto marginale è decrescente.
>
> **Massimo.** Si pone l'effetto marginale uguale a zero: $\text{esper}^*=-\dfrac{\hat\beta_3}{2\hat\beta_4}=-\dfrac{ {{a02_01.b_esper|m}} }{2\times({{a02_01.b_esper2|m}})}={{a02_01.esper_ottimo|m}}$ anni. Cade dentro il supporto del campione (da ${{a02_01.supp_min|m}}$ a ${{a02_01.supp_max|m}}$ anni) e la derivata seconda è negativa, quindi la parabola è concava e il punto è un massimo. Prima di ${{a02_01.esper_ottimo|m}}$ anni l'effetto marginale stimato è positivo, poi diventa negativo.

> [!warning] Errore tipico
> Leggere $\hat\beta_3={{a02_01.b_esper|m}}$ da solo come effetto dell'esperienza: con il termine al quadrato l'effetto cambia con il livello di esperienza. Un altro errore è decidere la decrescenza dal solo segno di $\hat\beta_4$ o dal test bilaterale di non linearità, senza test unilaterale o intervallo. C'è poi il trabocchetto di confondere «decrescente» con «negativo»: l'effetto marginale è positivo per i giovani e diminuisce, fino ad annullarsi a ${{a02_01.esper_ottimo|m}}$ anni. Infine, fermarsi all'annullarsi della derivata prima senza controllare che il punto sia un massimo, cioè che la derivata seconda sia negativa, e che stia nel supporto.

> [!success] Risposta
> Il termine al quadrato è significativo ($H_0:\beta_4=0$ contro $H_1:\beta_4\neq 0$, $t={{a02_01.t_q|m}}$, $|t|>1{,}96$): al 5\% si rifiuta $H_0$ e la relazione è non lineare. L'effetto marginale ${{a02_01.b_esper|m}}+2\times({{a02_01.b_esper2|m}})\,\text{esper}$ ha pendenza $2\hat\beta_4={{a02_01.der2|m}}$; per affermare che è decrescente si pone $H_0:\beta_4\ge 0$ contro $H_1:\beta_4<0$ e, con la stessa $t={{a02_01.t_q|m}}<-1{,}645$, si rifiuta $H_0$ (l'intervallo al 95\% di $\beta_4$, $[{{a02_01.ic_q_lo|m}};\,{{a02_01.ic_q_hi|m}}]$, contiene solo valori negativi). L'effetto è quindi decrescente, non negativo: è positivo fino a ${{a02_01.esper_ottimo|m}}$ anni. Il salario atteso stimato è massimo per $\text{esper}^*=-\hat\beta_3/(2\hat\beta_4)={{a02_01.esper_ottimo|m}}$ anni, un punto dentro il supporto del campione (da ${{a02_01.supp_min|m}}$ a ${{a02_01.supp_max|m}}$ anni) in cui la derivata seconda è negativa, a parità delle altre variabili.

![Effetto marginale stimato dell'esperienza, $\hat\beta_3+2\hat\beta_4\,\text{esper}$: decresce al crescere di `esper` e si annulla a ${{a02_01.esper_ottimo|m}}$ anni, dove il salario atteso è massimo.]({{a02_01.fig.effetto}}){width=85%}

## Soluzione della Domanda 4 — Breusch-Pagan contro White

> [!tip] Richiamo
> Il software scrive per entrambi i test $H_0$: omoschedasticità; in realtà $H_0$ è che i coefficienti della regressione ausiliaria di $\hat\epsilon^2$ siano tutti nulli, cioè che non ci sia la forma di eteroschedasticità che il test cerca. I due test differiscono per i regressori ausiliari, quindi per le alternative contro cui hanno potenza: Breusch-Pagan usa i regressori del modello e cerca una dipendenza lineare di $\hat\epsilon^2$ da essi; White aggiunge quadrati e prodotti dei regressori continui e coglie anche dipendenze non lineari, ma con molti regressori ausiliari ha meno potenza a parità di campione. In entrambi $LM=nR^2\sim\chi^2$ con tanti gradi di libertà quanti sono i regressori ausiliari, e si rifiuta $H_0$ al 5\% se il p-value, sulla coda destra, è minore di $0{,}05$. Basta che uno dei due test rifiuti per concludere che c'è eteroschedasticità; un test che non rifiuta non dimostra l'omoschedasticità. L'eteroschedasticità riguarda $\text{Var}(\epsilon|X)$ e non $E[\epsilon|X]$: non dice nulla sull'endogeneità. Gli errori standard robusti (HC1) si usano sempre, qualunque sia l'esito dei test: i test servono a capire da che cosa dipende la varianza condizionale, e un rifiuto conferma soltanto che gli errori standard classici sarebbero sbagliati.

> [!example] Svolgimento
> **Impostazione.** Si confronta ogni p-value con $0{,}05$ (in entrambi $H_0$ è l'assenza della forma di eteroschedasticità cercata dal test, che il software chiama omoschedasticità), poi si dice che cosa se ne ricava.
>
> **Breusch-Pagan**, con ${{a02_01.gl_bp|m}}$ gradi di libertà: p-value {{a02_01.p_bp}}, maggiore di $0{,}05$: al 5\% non si rifiuta $H_0$. Il test non trova una dipendenza lineare di $\hat\epsilon^2$ dai regressori, il che non prova l'omoschedasticità.
>
> **White**, con ${{a02_01.gl_w|m}}$ gradi di libertà: p-value {{a02_01.p_w}}, minore di $0{,}05$: si rifiuta $H_0$. Basta che uno dei due test rifiuti: c'è evidenza di eteroschedasticità. I due esiti non si contraddicono: i test hanno alternative diverse.
>
> **$E[\epsilon|X]\neq 0$?** No: l'eteroschedasticità è una proprietà della varianza dell'errore dato $X$, non della sua media, e non implica correlazione fra errore e regressori.
>
> **Errori standard robusti.** Sì, come in ogni regressione: si usano sempre, e i test non servono a sceglierli. Il rifiuto di White conferma soltanto che gli errori standard classici sarebbero sbagliati; il test dice piuttosto da che cosa dipende la varianza: White, che include i quadrati, coglie una varianza che cambia in modo non lineare con le presenze.

> [!warning] Errore tipico
> Concludere dal non rifiuto di Breusch-Pagan che gli errori siano omoschedastici. Quel test cerca soltanto una dipendenza lineare di $\hat\epsilon^2$ dai regressori: una varianza più alta agli estremi delle presenze, come quella della Figura 1\.3, ha una retta di regressione piatta e gli sfugge, mentre White, che include i quadrati, la rileva. Un altro errore è dedurre dall'eteroschedasticità che $E[\epsilon|X]\neq 0$: sono proprietà diverse dell'errore. Infine, motivare gli errori standard robusti con il rifiuto di White, come se senza quel rifiuto non servissero: si usano sempre.

> [!success] Risposta
> Il software indica per entrambi i test $H_0$: omoschedasticità; più precisamente $H_0$ è che non ci sia la forma di eteroschedasticità cercata dal test (coefficienti della regressione ausiliaria tutti nulli). Con Breusch-Pagan (p-value {{a02_01.p_bp}} $>0{,}05$) al 5\% non si rifiuta $H_0$, senza che ciò provi l'omoschedasticità; con White (p-value {{a02_01.p_w}} $<0{,}05$) si rifiuta $H_0$, e basta che uno dei due rifiuti: c'è evidenza di eteroschedasticità. I due esiti non si contraddicono, perché hanno alternative diverse (lineare contro anche non lineare). Non possiamo affermare che $E[\epsilon|X]\neq 0$: l'eteroschedasticità riguarda $\text{Var}(\epsilon|X)$, non la media. Sì, è opportuno usare errori standard robusti (HC1), come sempre: il rifiuto di White conferma soltanto che quelli classici sarebbero sbagliati.

![Residui al quadrato contro le presenze: la media per classe ha forma di U, la retta di Breusch-Pagan è piatta, la parabola di White segue i dati.]({{a02_01.fig.varianza}}){width=85%}

## Soluzione della Domanda 5 — Gol e salario: effetti in percentuale

> [!tip] Richiamo
> Con la dipendente in logaritmo, $\Delta\log(y)=\beta\,\Delta x$ e, poiché $\Delta\log(y)\approx\Delta y/y$, la variazione percentuale attesa è circa $100\,\beta\,\Delta x$, a parità delle altre variabili; il valore esatto è $100[\exp(\beta\,\Delta x)-1]$. Per ottenere la variazione del regressore necessaria a un obiettivo percentuale $m$ si inverte la formula: $\Delta x=m/(100\,\beta)$ con l'approssimazione, $\Delta x=\log(1+m/100)/\beta$ con il valore esatto.

> [!example] Svolgimento
> **Impostazione.** Il modello è log-livello rispetto a `gol`: $\hat\beta_1$ è una variazione relativa per gol, da moltiplicare per $100$ e per i gol aggiunti.
>
> **Variazione percentuale.** $\Delta\%\,\text{salario}\approx100\times\hat\beta_1\times\Delta\text{gol}=100\times{{a02_01.b_gol|m}}\times{{a02_01.dgol|m}}={{a02_01.pct_gol|m}}\%$. **Precisazione.** Il valore esatto è $100[\exp({{a02_01.dgol|m}}\times{{a02_01.b_gol|m}})-1]={{a02_01.pct_gol_esatto|m}}\%$.
>
> **Obiettivo.** Da $100\,\hat\beta_1\,\Delta\text{gol}={{a02_01.obiettivo|m}}$ si ha $\Delta\text{gol}=\dfrac{ {{a02_01.obiettivo|m}} }{100\times{{a02_01.b_gol|m}} }={{a02_01.gol_servono|m}}$. **Precisazione.** Con il valore esatto, $\Delta\text{gol}=\dfrac{\log(1+{{a02_01.obiettivo|m}}/100)}{ {{a02_01.b_gol|m}} }={{a02_01.gol_servono_esatto|m}}$.

> [!warning] Errore tipico
> Leggere $\hat\beta_1={{a02_01.b_gol|m}}$ come una variazione percentuale (senza moltiplicare per $100$) o dimenticare di moltiplicare per i gol aggiunti. Un altro errore è calcolare $\Delta\text{gol}$ come ${{a02_01.obiettivo|m}}\times\hat\beta_1$ invece di dividere: il coefficiente è un effetto per gol, e per raggiungere un obiettivo si divide l'obiettivo per l'effetto.

> [!success] Risposta
> A parità delle altre variabili, ${{a02_01.dgol|m}}$ gol in più fanno aumentare il salario atteso di circa $100\times{{a02_01.b_gol|m}}\times{{a02_01.dgol|m}}={{a02_01.pct_gol|m}}\%$ (Precisazione: il valore esatto è $100[\exp({{a02_01.dgol|m}}\times{{a02_01.b_gol|m}})-1]={{a02_01.pct_gol_esatto|m}}\%$). Per un incremento atteso del ${{a02_01.obiettivo|m}}\%$ servono circa $\dfrac{ {{a02_01.obiettivo|m}} }{100\times{{a02_01.b_gol|m}} }={{a02_01.gol_servono|m}}$ gol in più (Precisazione: con il valore esatto sono $\log(1+{{a02_01.obiettivo|m}}/100)/{{a02_01.b_gol|m}}={{a02_01.gol_servono_esatto|m}}$ gol).

![Variazione percentuale attesa del salario al crescere dei gol, secondo l'approssimazione $100\,\hat\beta_1\,\Delta\text{gol}$: ${{a02_01.dgol|m}}$ gol valgono ${{a02_01.pct_gol|m}}\%$ e l'obiettivo del ${{a02_01.obiettivo|m}}\%$ si raggiunge con ${{a02_01.gol_servono|m}}$ gol.]({{a02_01.fig.gol}}){width=85%}

## Soluzione della Domanda 6 — Le presenze: un test unilaterale su una soglia

> [!tip] Richiamo
> L'affermazione «una presenza in più fa crescere il salario di meno dell'$m\%$» è, con la dipendente in logaritmo, $\beta<c$ con $c=m/100$: è l'ipotesi alternativa, e il sistema è $H_0:\beta\ge c$ contro $H_1:\beta<c$, unilaterale a sinistra. Con una soglia non nulla la statistica è $t=(\hat\beta-c)/\widehat{\text{se}}(\hat\beta)$, calcolata sul valore di frontiera, e al 5\% si rifiuta $H_0$ se $t<-1{,}645$. Rifiutare $H_0$ significa che i dati sostengono l'affermazione; non rifiutare significa soltanto che non c'è evidenza sufficiente.

> [!example] Svolgimento
> **Impostazione.** Si traduce la percentuale in una soglia sul coefficiente, prima dell'algebra, poi si fa un test a una coda a sinistra.
>
> **Soglia.** La dipendente è in logaritmo, quindi il coefficiente è una variazione relativa e non una percentuale: $c=\dfrac{ {{a02_01.riv|m}} }{100}={{a02_01.soglia|m}}$.
>
> **Sistema.** $H_0:\beta_2\ge c={{a02_01.soglia|m}}$ contro $H_1:\beta_2<c={{a02_01.soglia|m}}$: l'affermazione sta in $H_1$.
>
> **Statistica.** $t=\dfrac{\hat\beta_2-c}{\widehat{\text{se}}(\hat\beta_2)}=\dfrac{ {{a02_01.b_pres|m}}-{{a02_01.soglia|m}} }{ {{a02_01.se_pres|m}} }={{a02_01.t_riv|m}}$.
>
> **Decisione.** ${{a02_01.t_riv|m}}<-1{,}645$: al 5\% si rifiuta $H_0$. La conclusione non dipende dagli errori standard usati: con quelli robusti (HC1), che si usano sempre, il rapporto $t$ è più piccolo in valore assoluto ma resta sotto $-1{,}645$.

> [!warning] Errore tipico
> Guardare il rapporto $t$ della tabella, ${{a02_01.t_pres|m}}$, che verifica $H_0:\beta_2=0$ e risponde a un'altra domanda. Un altro errore è cercare la regione di rifiuto dalla parte sbagliata, $t>1{,}645$, o confrontare $t$ con $1{,}96$: con l'alternativa $\beta_2<c$ si rifiuta solo per valori molto negativi di $t$.

> [!success] Risposta
> L'affermazione è $\beta_2<c$ con $c=\dfrac{ {{a02_01.riv|m}} }{100}={{a02_01.soglia|m}}$ (la dipendente è in logaritmo). $H_0:\beta_2\ge c$ contro $H_1:\beta_2<c$, test unilaterale con l'affermazione in $H_1$. $t=\dfrac{ {{a02_01.b_pres|m}}-{{a02_01.soglia|m}} }{ {{a02_01.se_pres|m}} }={{a02_01.t_riv|m}}<-1{,}645$: al 5\% si rifiuta $H_0$, quindi i dati consentono di sostenere che una presenza in più faccia aumentare il salario atteso di meno dell'${{a02_01.riv|m}}\%$, a parità delle altre variabili. La conclusione resta la stessa con gli errori standard robusti.

![Regione di rifiuto a sinistra al 5\% (sotto $-1{,}645$) e rapporto $t={{a02_01.t_riv|m}}$ osservato: cade nella regione di rifiuto.]({{a02_01.fig.soglia}}){width=85%}

# Esercizio 2 — Consumo di elettricità e PIL

{{testo:a02_02}}

## Soluzione della Domanda 7 — Le serie hanno una radice unitaria?

> [!tip] Richiamo
> Il test ADF ha $H_0$: radice unitaria (la serie è integrata, non stazionaria) contro $H_1$: stazionarietà. La componente deterministica si sceglie dal grafico: il trend solo se una retta descrive tutto il campione (una tendenza netta e persistente per tutto il periodo), altrimenti la sola costante, che si toglie solo se la serie ha media zero. Con la costante e due ritardi della differenza la regressione è $\Delta y_t=\alpha+\gamma\,y_{t-1}+\delta_1\,\Delta y_{t-1}+\delta_2\,\Delta y_{t-2}+e_t$ e il sistema è $H_0:\gamma=0$ contro $H_1:\gamma<0$; nella forma in livelli, $y_t=\alpha+\beta\,y_{t-1}+\dots$ con $\beta=\gamma+1$, lo stesso test è $H_0:\beta=1$ contro $H_1:\beta<1$. I ritardi delle differenze sono variabili di controllo che eliminano l'autocorrelazione dei residui e non si interpretano. Il test è a una coda, a sinistra: si rifiuta se la statistica è minore del valore critico dato dal testo, qui ${{a02_02.cv|m}}$. Sotto $H_0$ la statistica non segue la $t$ di Student né la normale, quindi non valgono i loro quantili. Una serie è integrata di ordine $d$ se occorre differenziarla $d$ volte per renderla stazionaria: si testa il livello e, se non si rifiuta, la differenza prima. Il mancato rifiuto non dimostra la radice unitaria.

> [!example] Svolgimento
> **Impostazione.** Si sceglie la componente deterministica dal grafico, si scrive la regressione, poi si confronta ogni statistica con ${{a02_02.cv|m}}$, a sinistra del quale si rifiuta.
>
> **Componente deterministica.** Nella Figura 2\.1 le due serie salgono, restano ferme per lunghi tratti e alla fine scendono: nessuna retta descrive tutto il campione, quindi niente trend. Resta la costante, perché le serie non hanno media zero.
>
> **Regressione e ipotesi.** $\Delta y_t=\alpha+\gamma\,y_{t-1}+\delta_1\,\Delta y_{t-1}+\delta_2\,\Delta y_{t-2}+e_t$, dove $y$ è $\log(\text{elet})$ o $\log(\text{pil})$; $H_0:\gamma=0$ (radice unitaria) contro $H_1:\gamma<0$ (stazionarietà).
>
> **Livelli.** Per $\log(\text{elet})$ la statistica è ${{a02_02.t_y|m}}>{{a02_02.cv|m}}$ e per $\log(\text{pil})$ è ${{a02_02.t_x|m}}>{{a02_02.cv|m}}$: al 5\% non si rifiuta $H_0$ per nessuna delle due. I dati sono compatibili con una radice unitaria, ma il mancato rifiuto non la dimostra: non c'è evidenza di stazionarietà in livello.
>
> **Differenze prime.** Per $\Delta\log(\text{elet})$ la statistica è ${{a02_02.t_dy|m}}<{{a02_02.cv|m}}$ e per $\Delta\log(\text{pil})$ è ${{a02_02.t_dx|m}}<{{a02_02.cv|m}}$: si rifiuta $H_0$, le differenze sono stazionarie. Una sola differenziazione basta, quindi l'ordine di integrazione è ${{a02_02.ord_y|m}}$ per entrambe le serie.

> [!warning] Errore tipico
> Rifiutare quando la statistica è maggiore del valore critico, come in un test $t$ a coda destra: nel test ADF si rifiuta per valori molto negativi, e una statistica meno negativa del valore critico cade dalla parte di $H_0$. Un altro errore è fermarsi al livello e dire soltanto «non stazionaria»: l'ordine di integrazione richiede anche il test sulla differenza prima. Infine, mescolare le due parametrizzazioni, che costa punti: nella regressione in differenze $H_0$ è $\gamma=0$, non $\gamma=1$; in quella in livelli è $\beta=1$, non $\beta=0$. Scelta una forma, si fa il test coerente con quella.

> [!success] Risposta
> Dal grafico le serie cambiano andamento nel tempo e nessuna retta descrive tutto il campione: regressione ADF con la sola costante e due ritardi della differenza, $\Delta y_t=\alpha+\gamma\,y_{t-1}+\delta_1\,\Delta y_{t-1}+\delta_2\,\Delta y_{t-2}+e_t$; $H_0:\gamma=0$ (radice unitaria) contro $H_1:\gamma<0$ (stazionarietà), con rifiuto per statistiche minori di ${{a02_02.cv|m}}$. Nei livelli ${{a02_02.t_y|m}}$ e ${{a02_02.t_x|m}}$ sono maggiori di ${{a02_02.cv|m}}$: al 5\% non si rifiuta $H_0$, i dati sono compatibili con una radice unitaria ma il mancato rifiuto non la dimostra, quindi le serie non risultano stazionarie. Nelle differenze prime ${{a02_02.t_dy|m}}$ e ${{a02_02.t_dx|m}}$ sono minori di ${{a02_02.cv|m}}$: si rifiuta $H_0$, le differenze sono stazionarie e l'ordine di integrazione è ${{a02_02.ord_y|m}}$ per entrambe, $I(1)$.

![Le statistiche ADF dei livelli stanno a destra del valore critico ${{a02_02.cv|m}}$ (non si rifiuta), quelle delle differenze a sinistra (si rifiuta): entrambe le serie sono compatibili con $I(1)$.]({{a02_02.fig.adf}}){width=85%}

## Soluzione della Domanda 8 — Engle-Granger e regressione in livelli

> [!tip] Richiamo
> Una regressione fra livelli è una relazione di lungo periodo ben definita solo se le serie sono integrate e cointegrate, cioè se i residui sono stazionari. Il test di Engle-Granger è un test di radice unitaria sui residui $\hat u_t$: $H_0$ è la radice unitaria nei residui, cioè l'assenza di cointegrazione, e si rifiuta se il p-value è minore di $0{,}05$. Presuppone serie $I(1)$: se le serie fossero stazionarie anche i residui lo sarebbero e il test dovrebbe rifiutare, quindi un p-value alto sarebbe incredibile. Se non si rifiuta, non c'è evidenza di cointegrazione e la regressione in livelli non può essere letta come relazione di lungo periodo: va trattata come potenzialmente spuria, con $R^2$ alto e rapporti $t$ enormi che non hanno il significato usuale. Il mancato rifiuto non prova però l'assenza di cointegrazione, e la relazione va studiata in differenze.

> [!example] Svolgimento
> **Impostazione.** Si decide con il p-value, si controlla la premessa del test con gli ordini di integrazione della Domanda 7 e si valuta che cosa vale il coefficiente di `l_pil`.
>
> **Decisione.** $H_0$: assenza di cointegrazione. Il p-value ${{a02_02.p_eg|m}}$ è maggiore di $0{,}05$: al 5\% non si rifiuta $H_0$, non abbiamo evidenza di cointegrazione; il mancato rifiuto non prova che la cointegrazione manchi.
>
> **Credibilità.** Il test presuppone serie $I(1)$. Per la Domanda 7 le due serie non rifiutano la radice unitaria nei livelli e la rifiutano nelle differenze: sono compatibili con $I(1)$, la premessa è soddisfatta e il test è applicabile. Un p-value alto è quindi un esito credibile; se invece le serie fossero risultate stazionarie, i residui lo sarebbero stati e un p-value alto non sarebbe stato credibile.
>
> **Coefficiente di `l_pil`.** La regressione ha $\hat\beta={{a02_02.b_stat|m}}$, $t={{a02_02.t_stat|m}}$ e $R^2={{a02_02.r2|m}}$, ma senza cointegrazione va trattata come potenzialmente spuria: il coefficiente non si può leggere come elasticità di lungo periodo e il rapporto $t$ non ha il significato usuale. Non si può interpretarlo come relazione di lungo periodo.

> [!warning] Errore tipico
> Fidarsi di $R^2={{a02_02.r2|m}}$ e di $t={{a02_02.t_stat|m}}$ e concludere che $\log(\text{pil})$ spieghi $\log(\text{elet})$ nel lungo periodo: con serie integrate non cointegrate sono valori tipici di una regressione spuria. Un altro errore è leggere un p-value alto come prova di cointegrazione: $H_0$ è l'assenza di cointegrazione, e non rifiutarla significa che non c'è evidenza di cointegrazione.

> [!success] Risposta
> $H_0$: assenza di cointegrazione. Il p-value ${{a02_02.p_eg|m}}$ supera $0{,}05$: al 5\% non si rifiuta $H_0$, non c'è evidenza di cointegrazione (il mancato rifiuto non prova che manchi). Il risultato è credibile: il test presuppone serie $I(1)$ e, per la Domanda 7, entrambe le serie sono compatibili con una radice unitaria nei livelli e stazionarie nelle differenze. Non possiamo quindi parlare di una relazione di cointegrazione. Il coefficiente di `l_pil`, ${{a02_02.b_stat|m}}$, non si può interpretare come relazione di lungo periodo: la regressione in livelli va trattata come potenzialmente spuria: con serie non stazionarie e non cointegrate la $t$ non ha distribuzione normale (non vale il teorema del limite centrale) e porta a rifiutare $\beta=0$ in modo sistematico, per cui $R^2={{a02_02.r2|m}}$ e $t={{a02_02.t_stat|m}}$ non provano alcuna relazione. La relazione fra le due serie va studiata in differenze.

![A sinistra i residui della regressione in livelli, che vagano senza tornare a zero; a destra la loro ACF, che decade lentamente: i residui non sembrano stazionari, il p-value ${{a02_02.p_eg|m}}$ non rifiuta.]({{a02_02.fig.residui}}){width=85%}

## Soluzione della Domanda 9 — Il test QLR sulla regressione in differenze

> [!tip] Richiamo
> Il test QLR verifica che i parametri siano stabili quando la data di un'eventuale rottura non è nota: calcola il test di Chow (qui su intercetta e pendenza) per ogni data candidata, escludendo il 15\% iniziale e finale del campione, e ne prende il massimo. Quel massimo non ha distribuzione $F$ né $\chi^2$: si legge il p-value approssimato che dà il software. $H_0$: parametri stabili in ogni data; $H_1$: un break in almeno una data. Si rifiuta se il p-value è minore di $0{,}05$, e la data in cui si raggiunge il massimo stima la data della rottura. Se si rifiuta, almeno un effetto marginale è cambiato: la regressione sull'intero campione mescola due regimi, la sua pendenza non descrive nessuno dei due e il modello va ristimato sui sottocampioni.

> [!example] Svolgimento
> **Impostazione.** Si decide con il p-value del test QLR, poi si leggono le pendenze dei due sottocampioni separati dalla data del massimo.
>
> **Sistema.** $H_0$: intercetta e pendenza stabili in ogni data, contro $H_1$: un break in almeno una data.
>
> **Decisione.** Il p-value ${{a02_02.p_qlr|m}}$ è minore di $0{,}05$: al 5\% si rifiuta $H_0$, i parametri non sono stabili e c'è un break strutturale. La data del massimo colloca la rottura fra il {{a02_02.anno_t}} e il {{a02_02.anno_u}}.
>
> **Conseguenza.** La pendenza sull'intero campione, ${{a02_02.b_intero|m}}$, è una media fra due regimi diversi, ${{a02_02.b_primo|m}}$ prima e ${{a02_02.b_secondo|m}}$ dopo il break: la stima di $\beta$ passa dal primo al secondo sottocampione di ${{a02_02.b_secondo|m}}-{{a02_02.b_primo|m}}={{a02_02.salto|m}}$.

> [!warning] Errore tipico
> Leggere il p-value al contrario: $H_0$ è la stabilità dei parametri, quindi un p-value piccolo indica un break, non la sua assenza. Un altro errore è non rifiutare perché la pendenza dell'intero campione è molto significativa: la significatività media non esclude che il parametro cambi nel tempo. Infine, rifare il test a mano con molti test di Chow, ciascuno confrontato con la $F$ ordinaria: il massimo di molte statistiche supera quei valori critici anche senza break, per questo si usa il p-value del test QLR.

> [!success] Risposta
> $H_0$: parametri stabili in ogni data, contro $H_1$: un break in almeno una data. Il p-value del test QLR, ${{a02_02.p_qlr|m}}$, è minore di $0{,}05$: al 5\% si rifiuta $H_0$, e la data del massimo colloca la rottura fra il {{a02_02.anno_t}} e il {{a02_02.anno_u}}. No, non possiamo affermare che i break strutturali non siano un problema: almeno un effetto marginale è cambiato, e la stima sull'intero campione, ${{a02_02.b_intero|m}}$, è una media di due regimi, ${{a02_02.b_primo|m}}$ prima e ${{a02_02.b_secondo|m}}$ dopo (la stima di $\beta$ varia di ${{a02_02.salto|m}}$, cioè cala). La relazione va ristimata sui due sottocampioni.

![Statistica di Chow a ogni data ammissibile: il massimo, nel {{a02_02.anno_t}}, supera il valore critico al 5\% del test QLR, coerentemente con il p-value ${{a02_02.p_qlr|m}}$; la linea tratteggiata è la $F$ ordinaria, che non vale per il massimo.]({{a02_02.fig.qlr}}){width=85%}

## Soluzione della Domanda 10 — ACF e PACF: stazionarietà e scelta fra AR e MA

> [!tip] Richiamo
> ACF e PACF campionarie si leggono rispetto alla banda di significatività al 5\%, $\pm 1{,}96/\sqrt{n}$. Si descrive prima l'ACF, poi la PACF. Una serie stazionaria ha un ACF che decade e rientra nella banda; il correlogramma è compatibile con la stazionarietà ma non la prova in modo formale. In un AR($p$) la PACF si annulla dopo il ritardo $p$ e l'ACF decade gradualmente; in un MA($q$) è l'ACF ad annullarsi di colpo dopo il ritardo $q$, mentre la PACF decade. Si sceglie il modello più parsimonioso che riproduce il profilo; spesso non esiste una risposta univoca.

> [!example] Svolgimento
> **Impostazione.** Si calcola la banda, si descrivono ACF e PACF e si guarda quale delle due funzioni si interrompe.
>
> La banda è $\pm 1{,}96/\sqrt{ {{a02_02.n_d|m}} }=\pm{{a02_02.banda|m}}$.
>
> **ACF.** Vale circa ${{a02_02.acf1|m}}$, ${{a02_02.acf2|m}}$ e ${{a02_02.acf3|m}}$ ai primi tre ritardi, poi decade e rientra nella banda: il profilo è compatibile con la stazionarietà, in accordo con il test ADF sulla differenza della Domanda 7.
>
> **PACF.** Esce dalla banda soltanto al ritardo 1 (circa ${{a02_02.pacf1|m}}$) e poi vi resta (ritardo 2: circa ${{a02_02.pacf2|m}}$), mentre l'ACF decade gradualmente: è la configurazione di un AR, non di un MA.
>
> **Modello.** La PACF si annulla dopo il ritardo ${{a02_02.ordine|m}}$: si propone un AR(${{a02_02.ordine|m}}$), $\text{Dpil}_t=c+\phi\,\text{Dpil}_{t-1}+\epsilon_t$, con $\hat\phi$ vicino a ${{a02_02.pacf1|m}}$.

> [!warning] Errore tipico
> Contare i ritardi dell'ACF fuori banda e proporre un MA($q$) con quell'ordine: un MA si riconosce da un ACF che si annulla di colpo, qui invece l'ACF decade gradualmente. Un altro errore è leggere l'ACF persistente come radice unitaria: rientra nella banda dopo pochi ritardi, quindi il correlogramma è compatibile con la stazionarietà.

> [!success] Risposta
> Il correlogramma è compatibile con la stazionarietà: l'ACF (circa ${{a02_02.acf1|m}}$, ${{a02_02.acf2|m}}$ e ${{a02_02.acf3|m}}$ ai primi tre ritardi) decade e rientra nella banda $\pm{{a02_02.banda|m}}$, in accordo con la Domanda 7. La PACF esce dalla banda solo al ritardo 1 (circa ${{a02_02.pacf1|m}}$) e poi si annulla: è il profilo di un AR(${{a02_02.ordine|m}}$), $\text{Dpil}_t=c+\phi\,\text{Dpil}_{t-1}+\epsilon_t$ con $\hat\phi$ vicino a ${{a02_02.pacf1|m}}$. Un MA(${{a02_02.ordine_ma|m}}$), per le ${{a02_02.ordine_ma|m}}$ barre dell'ACF fuori banda, sarebbe un'alternativa accettabile solo se motivata, ma qui la PACF si interrompe dopo il primo ritardo invece di decadere, ed è meno parsimonioso. Non sono risposte accettabili un random walk (l'ACF rientra nella banda dopo pochi ritardi) né un AR di ordine più alto (la PACF ha un solo picco). La scelta non è univoca e conta la motivazione: l'AR(${{a02_02.ordine|m}}$) è la più semplice.

![ACF e PACF campionarie (punti) di $\text{Dpil}$ contro il profilo teorico di un AR(1) (barre): la PACF si annulla dopo il primo ritardo, l'ACF decade.]({{a02_02.fig.teoria}}){width=85%}
