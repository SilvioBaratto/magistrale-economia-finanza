{{testo:e05_01}}

> [!tip] Richiamo
> L'omoschedasticità richiede che $\text{Var}(\epsilon_i\mid X)=\sigma^2$ sia la stessa per ogni osservazione. I residui $\hat\epsilon_i$ sono la proxy osservabile degli errori, quindi il grafico di $\hat\epsilon$ contro $\hat y$ deve mostrare una fascia orizzontale di ampiezza costante attorno allo zero. Se l'ampiezza cresce o diminuisce con $\hat y$, la varianza condizionale dipende dai regressori: c'è eteroschedasticità. Gli stimatori OLS restano non distorti e consistenti, ma gli errori standard calcolati come radice di $\hat\sigma^2/\sum_i(x_i-\bar x)^2$ non sono consistenti e i test $t$ che li usano non sono affidabili.

> [!example] Svolgimento
> **Impostazione.** Si guarda l'ampiezza verticale dei residui al variare di $\hat y$: la media complessiva dei residui è zero per costruzione (con la costante); per l'omoschedasticità conta l'ampiezza della dispersione, mentre un andamento sistematico della posizione dei residui segnalerebbe non linearità.
>
> **(a)** Nel Modello A i residui sono poco dispersi per $\hat y$ piccolo e sempre più dispersi al crescere di $\hat y$: è una forma a ventaglio. La deviazione standard dei residui nel quarto quartile dei valori predetti è circa ${{e05_01.rapporto_a|m}}$ volte quella del primo. Il grafico non è coerente con l'omoschedasticità: suggerisce eteroschedasticità, ma un grafico è solo indicativo.
>
> **(b)** Nel Modello B i residui formano una fascia orizzontale di ampiezza costante: il rapporto fra le deviazioni standard del quarto e del primo quartile è ${{e05_01.rapporto_b|m}}$. Il grafico è coerente con l'omoschedasticità, che però non dimostra.
>
> **(c)** Nel Modello A la varianza degli errori dipende da $\hat y$, quindi $\hat\sigma^2/\sum_i(x_i-\bar x)^2$ non stima correttamente la varianza di $\hat\beta_1$: i test $t$ usuali non sono affidabili e vanno sostituiti da quelli con errori standard robusti.

> [!warning] Errore tipico
> Guardare la posizione dei residui invece della loro ampiezza: la media complessiva dei residui è zero per costruzione (con la costante), mentre per l'omoschedasticità conta l'ampiezza della dispersione; un andamento sistematico della posizione dei residui segnalerebbe invece non linearità. Un altro errore è concludere dal Modello B che l'omoschedasticità sia dimostrata: il grafico è solo indicativo, e anche un test che non rifiuta non dimostra l'omoschedasticità.

> [!success] Risposta
> **(a)** No: la dispersione dei residui del Modello A aumenta con $\hat y$ (ventaglio). **(b)** Sì: nel Modello B la dispersione è costante; il grafico è coerente con l'omoschedasticità ma non la dimostra. **(c)** No: con l'eteroschedasticità gli errori standard usuali non sono consistenti, quindi per i test $t$ del Modello A servono errori standard robusti.

![Deviazione standard dei residui in ciascun quartile dei valori predetti: nel Modello A cresce (il quarto quartile vale circa ${{e05_01.rapporto_a|m}}$ volte il primo), nel Modello B resta costante.]({{e05_01.fig.quartili}}){width=85%}

{{testo:e05_02}}

> [!tip] Richiamo
> Il test di Breusch-Pagan cerca una forma precisa di eteroschedasticità, $\text{Var}(\epsilon\mid X)=\delta_0+\delta_1X_1+\dots+\delta_kX_k$: il sistema di ipotesi è $H_0:\delta_1=\dots=\delta_k=0$ (nessuna eteroschedasticità di questa forma) contro $H_1$: almeno un $\delta_j\neq 0$. Il programma chiama $H_0$ «omoschedasticità», ma è solo l'assenza della forma considerata: la varianza potrebbe dipendere dai regressori in un altro modo. Poiché $\epsilon^2$ non è osservabile, si stima la regressione ausiliaria di $\hat\epsilon^2$ sui regressori e si calcola $LM=nR^2_{\hat\epsilon^2}$, che sotto $H_0$ è approssimativamente $\chi^2_k$; la regione di rifiuto è la coda destra e si rifiuta $H_0$ se $LM$ supera il valore critico. Se non si rifiuta, non si accetta $H_0$, e tanto meno l'omoschedasticità in generale. Il test di White aggiunge ai regressori ausiliari i quadrati e i prodotti: in entrambi i test $H_0$ dice che i coefficienti della regressione ausiliaria sono tutti nulli, ma le regressioni ausiliarie sono diverse, e quindi lo sono le alternative contro cui i test hanno potenza.

> [!example] Svolgimento
> **Impostazione.** La statistica si ricava da $n$ e da $R^2$ della regressione ausiliaria, poi si confronta con il valore critico della $\chi^2_{{{e05_02.k}}}$.
>
> **(a)** $LM=nR^2={{e05_02.n}}\times{{e05_02.r2|m}}={{e05_02.lm|m}}$.
>
> **(b)** $LM={{e05_02.lm|m}}>{{e05_02.crit|m}}$, il valore critico al 5\%: si rifiuta $H_0$. Al 5\% c'è evidenza che la varianza degli errori dipenda dai regressori, cioè di eteroschedasticità.
>
> **(c)** Sì, ma non per effetto del test: gli errori standard robusti si usano in ogni regressione, perché l'omoschedasticità non si può mai dimostrare. Il rifiuto conferma soltanto che qui quelli usuali sarebbero sbagliati, e dice che la varianza degli errori dipende dai regressori: un'informazione utile per capire che cosa manca al modello.

> [!warning] Errore tipico
> Confrontare $R^2$ con il valore critico senza moltiplicarlo per $n$, oppure decidere dai singoli rapporti $t$ della regressione ausiliaria quando il testo dà $LM$ o permette di calcolarlo, come qui con $n$ e $R^2$: l'ipotesi è congiunta ($\delta_1=\delta_2=\delta_3=0$) e la statistica da usare è $LM=nR^2$. Se invece il testo dà solo la tabella della regressione ausiliaria, senza $R^2$, $LM$ né $F$, si legge il coefficiente significativo (indica eteroschedasticità, e il suo segno la direzione) e si dichiara che il test congiunto non è disponibile. Con un solo regressore ausiliario, come nell'Esercizio 4, il $t$ o l'intervallo di confidenza dell'unico coefficiente bastano.

> [!success] Risposta
> **(a)** $LM=nR^2={{e05_02.n}}\times{{e05_02.r2|m}}={{e05_02.lm|m}}$. **(b)** $LM$ supera il valore critico ${{e05_02.crit|m}}$ della $\chi^2_{{{e05_02.k}}}$ al 5\%, quindi si rifiuta $H_0$: c'è evidenza di eteroschedasticità. **(c)** Sì, sempre: gli errori standard robusti si usano in ogni caso; il rifiuto conferma che qui quelli usuali sarebbero sbagliati e che la varianza dipende dai regressori.

![Statistica $LM={{e05_02.lm|m}}$ nella coda della $\chi^2_{{{e05_02.k}}}$: ben oltre il valore critico ${{e05_02.crit|m}}$.]({{e05_02.fig.chi2}}){width=85%}

{{testo:e05_03}}

> [!tip] Richiamo
> Sotto eteroschedasticità $\hat\beta_j$ resta non distorto e consistente, ma l'errore standard usuale non è consistente. White stima la varianza vera con i residui: $\widehat{\text{Var}}(\hat\beta_j)=\dfrac{\sum_i\hat r_{ij}^2\,\hat\epsilon_i^2}{\bigl(\sum_i\hat r_{ij}^2\bigr)^2}$, dove $\hat r_{ij}$ è il residuo della regressione di $x_j$ sugli altri regressori; i software moltiplicano per $n/(n-k-1)$ (variante HC1). I coefficienti non cambiano, e quindi nemmeno i residui: cambiano solo gli errori standard e quindi $t=\hat\beta_j/\widehat{\text{se}}(\hat\beta_j)$, gli intervalli, i p-value e le statistiche $F$. Per lo stesso motivo un test di Breusch-Pagan o di White, che usa i residui, dà lo stesso risultato con gli errori standard robusti o con quelli usuali. Si rifiuta $H_0:\beta_j=0$ se $|t|>1{,}96$.

> [!example] Svolgimento
> **Impostazione.** Cambia solo il denominatore del rapporto $t$: si confrontano i due errori standard di $\hat\beta_2$ e si rifà il test con ciascuno.
>
> **(a)** $\dfrac{\widehat{\text{se}}_{\text{rob}}}{\widehat{\text{se}}_{\text{us}}}=\dfrac{ {{e05_03.se_robusto|m}} }{ {{e05_03.se_usuale|m}} }={{e05_03.fattore|m}}$.
>
> **(b)** Con gli errori standard usuali $t={{e05_03.b|m}}/{{e05_03.se_usuale|m}}={{e05_03.t_usuale|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$. Con gli errori standard usuali `giardino` risulta significativo, a parità delle altre variabili.
>
> **(c)** Con gli errori standard robusti $t={{e05_03.b|m}}/{{e05_03.se_robusto|m}}={{e05_03.t_robusto|m}}$, in valore assoluto minore di $1{,}96$: non si rifiuta $H_0$. Al 5\% non abbiamo evidenza sufficiente per concludere che `giardino` influisca sul prezzo, a parità delle altre variabili; il mancato rifiuto non prova che $\beta_2=0$. L'intervallo di confidenza al 95\% robusto, $[{{e05_03.ic_lo|m}};\,{{e05_03.ic_hi|m}}]$, contiene lo zero.
>
> **(d)** No: il coefficiente di `giardino` è ${{e05_03.b|m}}$ in entrambe le tabelle, e lo stesso vale per gli altri coefficienti. Gli errori standard robusti correggono solo la precisione delle stime.
>
> **(e)** No: il test di Breusch-Pagan regredisce i residui al quadrato sui regressori, e i residui dipendono solo dai coefficienti stimati, che sono gli stessi nelle due tabelle. Gli errori standard robusti cambiano l'inferenza sui coefficienti, non i residui.

> [!warning] Errore tipico
> Credere che gli errori standard robusti modifichino le stime dei coefficienti, oppure fermarsi alla tabella con gli errori standard usuali. Un altro errore è pensare che quelli robusti siano sempre più grandi: qui lo sono, ma il segno della correzione dipende da dove si concentrano i residui grandi rispetto ai $\hat r_{ij}^2$.

> [!success] Risposta
> **(a)** L'errore standard robusto è ${{e05_03.fattore|m}}$ volte quello usuale. **(b)** Con gli errori standard usuali si rifiuta $H_0$ ($t={{e05_03.t_usuale|m}}$). **(c)** Con quelli robusti non si rifiuta ($t={{e05_03.t_robusto|m}}$): la conclusione sul giardino cambia, ma il mancato rifiuto non prova che il giardino sia irrilevante. **(d)** No, i coefficienti sono gli stessi. Gli errori standard robusti si usano sempre, quindi la conclusione da tenere è quella della (c); il divario rispetto agli usuali suggerisce eteroschedasticità. **(e)** No: i residui non cambiano, quindi nemmeno il test.

![Intervalli di confidenza al 95\% per il coefficiente di `giardino`: con gli errori standard robusti l'intervallo, $[{{e05_03.ic_lo|m}};\,{{e05_03.ic_hi|m}}]$, contiene lo zero; con quelli usuali no.]({{e05_03.fig.intervalli}}){width=85%}

{{testo:e05_04}}

> [!tip] Richiamo
> I residui al quadrato $\hat\epsilon_i^2$ sono la proxy della varianza condizionale. Poiché $\hat y$ è una combinazione di tutti i regressori, la regressione su $\hat y$ guarda tutte le $x$ insieme con un solo coefficiente: è un parente del test di Breusch-Pagan. Si stima la regressione ausiliaria $\hat\epsilon^2=a+b\,\hat y+u$ e si verifica $H_0:b=0$ con la statistica $t=\hat b/\widehat{\text{se}}(\hat b)$: se $|t|>1{,}96$ si rifiuta, cioè c'è evidenza che la varianza dei residui dipenda dai valori predetti. Il segno di $\hat b$ dice in che direzione: con $\hat b>0$ la varianza cresce con $\hat y$, con $\hat b<0$ decresce. La varianza stimata per un valore $y_0$ è $\hat a+\hat b\,y_0$.

> [!example] Svolgimento
> **Impostazione.** Il grafico e la pendenza $\hat b$ danno la stessa informazione: la direzione della dispersione. Il test su $b$ la rende formale.
>
> **(a)** Nel grafico i residui sono molto dispersi per $\hat y$ piccolo e si stringono verso destra. Lo conferma $\hat b={{e05_04.b|m}}<0$: la varianza dei residui sembra diminuire al crescere di $\hat y$. Il grafico è solo indicativo: il test sulla pendenza lo verifica.
>
> **(b)** $H_0:b=0$ contro $H_1:b\neq 0$. Il rapporto $t$ vale $t=\hat b/\widehat{\text{se}}(\hat b)={{e05_04.b|m}}/{{e05_04.se_b|m}}={{e05_04.t|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$. Al 5\% c'è evidenza che la varianza dei residui dipenda dai valori predetti.
>
> **(c)** $\hat a+\hat b\,y_0={{e05_04.a|m}}+({{e05_04.b|m}})\times{{e05_04.y0|m}}={{e05_04.var|m}}$, e la deviazione standard è $\sqrt{ {{e05_04.var|m}} }={{e05_04.sd|m}}$.
>
> **Precisazione.** La retta ausiliaria è un'approssimazione lineare della varianza: si annulla per $\hat y=-\hat a/\hat b={{e05_04.soglia|m}}$, oltre il massimo dei valori predetti osservati, e più in là darebbe una varianza negativa, priva di senso. Va usata solo nel campo dei valori predetti del campione, come qui in $\hat y={{e05_04.y0|m}}$.
>
> **(d)** Sì, ma non per effetto del test: gli errori standard robusti si usano in ogni regressione. Il rifiuto di $H_0:b=0$ conferma che qui quelli usuali sarebbero sbagliati e dice in che direzione si muove la varianza: decresce al crescere di $\hat y$.

> [!warning] Errore tipico
> Leggere la risposta «no» alla (a) come assenza di eteroschedasticità: il test cerca una dipendenza in qualunque direzione, e una varianza che decresce con $\hat y$ è eteroschedasticità quanto una che cresce. Un altro errore è interpretare $\hat a+\hat b\,y_0$ come deviazione standard, senza la radice quadrata.

> [!success] Risposta
> **(a)** No: la dispersione dei residui diminuisce al crescere di $\hat y$ ($\hat b={{e05_04.b|m}}$). **(b)** $t={{e05_04.t|m}}$, si rifiuta $H_0:b=0$: al 5\% c'è evidenza che la varianza dipenda dai valori predetti. **(c)** Per $\hat y={{e05_04.y0|m}}$ la varianza stimata è ${{e05_04.var|m}}$ e la deviazione standard circa ${{e05_04.sd|m}}$; la retta vale solo nel campo dei valori predetti osservati, perché si annulla in ${{e05_04.soglia|m}}$. **(d)** Sì, sempre; il test conferma che qui quelli usuali sarebbero sbagliati.

![Residui al quadrato contro valori predetti: la retta ausiliaria è decrescente e in $\hat y={{e05_04.y0|m}}$ vale ${{e05_04.var|m}}$.]({{e05_04.fig.ausiliaria}}){width=85%}

{{testo:e05_05}}

> [!tip] Richiamo
> In entrambi i test $H_0$ dice che i coefficienti della regressione ausiliaria sono tutti nulli, cioè che non c'è la forma di eteroschedasticità che quel test considera: il programma la chiama «omoschedasticità» (o «eteroschedasticità non presente»), ma non è l'omoschedasticità in generale. Breusch-Pagan regredisce $\hat\epsilon^2$ sui $k$ regressori e usa $LM=nR^2\sim\chi^2_k$; White aggiunge i quadrati e i prodotti dei regressori e usa $LM=nR^2\sim\chi^2_{\#\text{vincoli}}$, con molti più vincoli. Le alternative sono diverse, quindi i due test possono dare esiti opposti senza contraddizione. Si rifiuta $H_0$ al 5\% se il p-value, calcolato sulla coda destra, è minore di $0{,}05$. Basta che uno dei due rifiuti per concludere che c'è eteroschedasticità, almeno della forma che quel test considera. Se nessuno dei due rifiuta non si conclude l'omoschedasticità: White ha poca potenza quando i regressori ausiliari sono molti, a Breusch-Pagan mancano i quadrati, e l'errore del secondo tipo non è controllato. Gli errori standard robusti si usano sempre, qualunque sia l'esito: i test servono a capire da che cosa dipende la varianza condizionale, cosa che può indicare che cosa manca al modello, non a scegliere gli errori standard.

> [!example] Svolgimento
> **Impostazione.** Si confronta ogni p-value con $0{,}05$, poi si ragiona sul perché i due test possono discordare.
>
> **(a)** Breusch-Pagan, con ${{e05_05.gl_bp}}$ gradi di libertà: p-value {{e05_05.p_bp}}, minore di $0{,}05$: si rifiuta $H_0$, c'è evidenza di eteroschedasticità.
>
> **(b)** White, con ${{e05_05.gl_w}}$ gradi di libertà: p-value {{e05_05.p_w}}, maggiore di $0{,}05$: non si rifiuta $H_0$. Con il test di White non c'è evidenza sufficiente di eteroschedasticità, ma questo non prova l'omoschedasticità.
>
> **(c)** No. Non rifiutare non significa accettare: White spende ${{e05_05.gl_w}}$ vincoli, fra quadrati e prodotti, e se la dipendenza è semplice (lineare in un regressore) ha meno potenza di Breusch-Pagan, che ne usa ${{e05_05.gl_bp}}$.
>
> **(d)** Sì: basta che uno dei due test rifiuti, e Breusch-Pagan rileva una dipendenza significativa di $\hat\epsilon^2$ dai regressori. I due esiti sono coerenti, perché le alternative sono diverse.
>
> **(e)** No. Gli errori standard robusti si usano comunque in ogni regressione, perché l'omoschedasticità non si può mai dimostrare. I test servono a capire da quale variabile dipende la varianza condizionale, e quindi, eventualmente, che cosa manca al modello.

> [!warning] Errore tipico
> Considerare i due test in contraddizione e fidarsi di quello che non rifiuta, oppure dedurre dal non rifiuto di White che il modello sia omoschedastico. I test hanno alternative diverse, quindi i risultati possono discordare senza paradosso, e un test che non rifiuta non dimostra l'ipotesi nulla.

> [!success] Risposta
> **(a)** Si rifiuta $H_0$ (p-value {{e05_05.p_bp}}). **(b)** Non si rifiuta $H_0$ (p-value {{e05_05.p_w}}): non c'è evidenza sufficiente di eteroschedasticità secondo White, compatibile con i dati ma senza provare l'omoschedasticità. **(c)** No: il non rifiuto non accetta l'omoschedasticità, e White ha meno potenza perché usa più vincoli. **(d)** Sì: basta che uno dei due test rifiuti, e Breusch-Pagan rifiuta; i due esiti non si contraddicono perché le alternative sono diverse. **(e)** No: gli errori standard robusti si usano sempre; i test servono a capire da che cosa dipende la varianza condizionale, per esempio se al modello manca qualcosa.

![Breusch-Pagan (a sinistra) e White (a destra): solo il primo cade nella regione di rifiuto al 5\%.]({{e05_05.fig.test}}){width=85%}

{{testo:e05_06}}

> [!tip] Richiamo
> L'omoschedasticità non serve per la non distorsione e la consistenza di OLS: bastano $E[\epsilon\mid X]=0$ e le ipotesi usuali. Serve per la formula dell'errore standard. Con $\text{Var}(\epsilon_i\mid x_i)=\sigma_i^2$ la varianza vera di $\hat\beta_1$ è $\sum_i(x_i-\bar x)^2\sigma_i^2/\bigl[\sum_i(x_i-\bar x)^2\bigr]^2$, mentre $\hat\sigma^2/\sum_i(x_i-\bar x)^2$ non converge ad essa nemmeno per $n$ grande. Qui $\sigma_i^2=x_i^2$: la varianza vera tende a $E[x^4]/n=3/n$ e quella usuale a $1/n$, quindi l'errore standard usuale è sotto di un fattore $\sqrt{3}$ a ogni $n$. L'errore standard di White (HC1) è consistente.

> [!example] Svolgimento
> **Impostazione.** Si leggono tre cose dalla tabella: dove stanno le medie delle stime, quanto è larga la dispersione vera rispetto a quella usuale, e quante volte si rifiuta una $H_0$ vera.
>
> **(a)** Per ogni $n$ la media delle stime è vicina a ${{e05_06.beta|m}}$: lo scarto massimo vale ${{e05_06.z_max|m}}$ volte l'errore di simulazione, meno di $2$. OLS non è distorto, come atteso perché $E[\epsilon\mid x]=0$.
>
> **(b)** Per $n={{e05_06.n3}}$: ${{e05_06.dev|m}}/{{e05_06.mse_u|m}}={{e05_06.rapporto|m}}$, vicino al valore teorico $\sqrt 3={{e05_06.teorico|m}}$. Il $t$ usuale divide per un errore standard troppo piccolo.
>
> **(c)** Con il $t$ usuale si rifiuta la $H_0$ vera nel ${{e05_06.rif_u|m}}\%$ dei campioni, non nel $5\%$: lo scarto dal $5\%$ supera ${{e05_06.tol|m}}$ punti. Il problema non si attenua al crescere di $n$.
>
> **(d)** Con il $t$ robusto la frequenza è ${{e05_06.rif_r|m}}\%$, entro ${{e05_06.tol|m}}$ punti dal $5\%$.

> [!warning] Errore tipico
> Dedurre dagli errori standard sbagliati che anche le stime siano distorte, oppure aspettarsi che il problema sparisca con campioni grandi. Le stime sono non distorte e consistenti; è l'errore standard usuale a non essere consistente, e la frequenza di rifiuto resta lontana dal $5\%$ anche per $n={{e05_06.n3}}$.

> [!success] Risposta
> **(a)** No: la media delle stime resta entro due errori di simulazione dal valore vero per ogni $n$. **(b)** Circa ${{e05_06.rapporto|m}}$: la dispersione vera delle stime è molto maggiore dell'errore standard usuale. **(c)** No: il $t$ usuale rifiuta la $H_0$ vera nel ${{e05_06.rif_u|m}}\%$ dei casi, anche con $n={{e05_06.n3}}$. **(d)** Sì: il $t$ robusto rifiuta nel ${{e05_06.rif_r|m}}\%$ dei casi.

![Frequenza di rifiuto della $H_0$ vera al crescere di $n$: con gli errori standard usuali resta lontana dal $5\%$, con quelli robusti vi si avvicina.]({{e05_06.fig.frequenze}}){width=85%}

{{testo:e05_07}}

> [!tip] Richiamo
> La varianza di White è $\widehat{\text{Var}}(\hat\beta_j)=\dfrac{1}{\sum_i\hat r_{ij}^2}\cdot\dfrac{\sum_i\hat r_{ij}^2\,\hat\epsilon_i^2}{\sum_i\hat r_{ij}^2}$, dove $\hat r_{ij}$ è il residuo della regressione di $x_j$ sugli altri regressori (la variante HC1 la moltiplica per $n/(n-k-1)$). Il secondo fattore è la media dei $\hat\epsilon_i^2$ pesata con i $\hat r_{ij}^2$, mentre l'errore standard usuale, $\widehat{\text{Var}}(\hat\beta_j)=\hat\sigma^2/\sum_i\hat r_{ij}^2$, usa la media semplice. Se i residui grandi stanno dove $\hat r_{ij}^2$ è piccolo, cioè fra le osservazioni centrali del regressore, l'errore standard robusto è più piccolo di quello usuale. Intervallo al 95\%: $\hat\beta\pm 1{,}96\,\widehat{\text{se}}$.

> [!example] Svolgimento
> **Impostazione.** Si rifà lo stesso test con i due errori standard di $\hat\beta_2$ e si costruisce l'intervallo robusto.
>
> **(a)** $\dfrac{\widehat{\text{se}}_{\text{rob}}}{\widehat{\text{se}}_{\text{us}}}=\dfrac{ {{e05_07.se_robusto|m}} }{ {{e05_07.se_usuale|m}} }={{e05_07.fattore|m}}$.
>
> **(b)** $t={{e05_07.b|m}}/{{e05_07.se_usuale|m}}={{e05_07.t_usuale|m}}$, in valore assoluto minore di $1{,}96$: non si rifiuta $H_0$. Con gli errori standard usuali non abbiamo evidenza sufficiente per concludere che `scarto` influisca sulla resa, a parità delle altre variabili; il mancato rifiuto non prova che $\beta_2=0$.
>
> **(c)** $t={{e05_07.b|m}}/{{e05_07.se_robusto|m}}={{e05_07.t_robusto|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$.
>
> **(d)** L'estremo inferiore è ${{e05_07.b|m}}-1{,}96\times{{e05_07.se_robusto|m}}={{e05_07.ic_lo|m}}$; l'estremo superiore è ${{e05_07.ic_hi|m}}$. Lo zero è fuori dall'intervallo.

> [!warning] Errore tipico
> Credere che gli errori standard robusti siano sempre più grandi, e quindi più prudenti, di quelli usuali. Qui sono circa ${{e05_07.fattore|m}}$ volte quelli usuali: la correzione può andare in entrambe le direzioni, e può far diventare significativo un coefficiente che con gli errori standard usuali non lo era.

> [!success] Risposta
> **(a)** Il rapporto è ${{e05_07.fattore|m}}$: l'errore standard robusto è più piccolo. **(b)** Con gli errori standard usuali non si rifiuta $H_0:\beta_2=0$ ($t={{e05_07.t_usuale|m}}$), senza che questo provi $\beta_2=0$. **(c)** Con quelli robusti si rifiuta ($t={{e05_07.t_robusto|m}}$): la conclusione cambia. **(d)** L'intervallo robusto al 95\% è $[{{e05_07.ic_lo|m}};\,{{e05_07.ic_hi|m}}]$, con estremo inferiore ${{e05_07.ic_lo|m}}$.

![A sinistra, residui contro `scarto`: sono più dispersi al centro che agli estremi, dove $\hat r_{ij}^2$ è grande. A destra, gli intervalli al 95\% per $\beta_2$: quello robusto è più stretto e non contiene lo zero.]({{e05_07.fig.scarto}}){width=85%}

{{testo:e05_08}}

> [!tip] Richiamo
> Il grafico di $\hat\epsilon$ contro $\hat y=X\hat\beta$ è solo indicativo: guarda la dispersione rispetto a una sola combinazione dei regressori. La varianza $\text{Var}(\epsilon\mid X)$ può dipendere da un singolo regressore che pesa poco su $\hat y$: allora il grafico appare omogeneo, ma la regressione ausiliaria di $\hat\epsilon^2$ sui regressori (Breusch-Pagan, con $H_0$: nessuna eteroschedasticità lineare nei regressori) lo rileva e rifiuta $H_0$ se il p-value è minore di $0{,}05$. Gli errori standard robusti si usano sempre: sono validi anche in omoschedasticità, e l'omoschedasticità non si può dimostrare, né con un grafico pulito né con un test che non rifiuta. La statistica $t$ robusta è $\hat\beta_j/\widehat{\text{se}}_{\text{rob}}(\hat\beta_j)$, da confrontare con $1{,}96$.

> [!example] Svolgimento
> **Impostazione.** Grafico e test rispondono a domande diverse: il grafico guarda $\hat y$, il test guarda tutti i regressori. Poi si rifà il $t$ con gli errori standard robusti.
>
> **(a)** I residui formano una nuvola di ampiezza costante rispetto a $\hat y$, senza ventaglio: è coerente con l'omoschedasticità.
>
> **(b)** Per Breusch-Pagan $H_0$ è l'assenza di eteroschedasticità lineare nei regressori (il programma la chiama omoschedasticità). Il p-value è {{e05_08.p_bp}}, minore di $0{,}05$: al 5\% si rifiuta $H_0$ e c'è evidenza di eteroschedasticità. Il test rileva una dipendenza della varianza dai regressori; la figura mostra che riguarda `formazione`, che incide poco sui valori predetti, dove il grafico non la mostra.
>
> **(c)** No: gli errori standard robusti si usano sempre, e qui il grafico non permette nemmeno di escludere l'eteroschedasticità, che il test rileva.
>
> **(d)** $t_{\text{rob}}=\hat\beta_2/\widehat{\text{se}}_{\text{rob}}={{e05_08.b|m}}/{{e05_08.se_rob|m}}={{e05_08.t_rob|m}}$.
>
> **(e)** $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$. $|t|={{e05_08.t_rob|m}}>1{,}96$: al 5\% si rifiuta $H_0$ anche con gli errori standard robusti.

> [!warning] Errore tipico
> Concludere dal grafico pulito che l'omoschedasticità valga e che gli errori standard robusti siano inutili. Il grafico contro $\hat y$ può nascondere una varianza che dipende da un solo regressore; nessun test può dimostrare l'omoschedasticità: può solo rilevare l'eteroschedasticità, e un grafico pulito non basta a escluderla.

> [!success] Risposta
> **Grafico e test.** Il grafico non mostra ventagli ed è coerente con l'omoschedasticità, ma guarda una sola combinazione dei regressori e non la dimostra. Per Breusch-Pagan $H_0$ è l'assenza di eteroschedasticità lineare nei regressori (il programma la chiama omoschedasticità), contro $H_1$: la varianza dipende da almeno un regressore; il p-value è {{e05_08.p_bp}}, minore di $0{,}05$, quindi al 5\% si rifiuta $H_0$. La dipendenza della varianza riguarda `formazione`, che pesa poco su $\hat y$. Quindi no, non possiamo escludere gli errori standard robusti: si usano sempre, e il test conferma che qui quelli usuali sarebbero sbagliati.
>
> **Formazione.** $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$. $t_{\text{rob}}=\hat\beta_2/\widehat{\text{se}}_{\text{rob}}={{e05_08.b|m}}/{{e05_08.se_rob|m}}={{e05_08.t_rob|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$. `formazione` è significativa anche con gli errori standard robusti, a parità delle altre variabili.

![A sinistra i residui contro $\hat y$ formano una nuvola; a destra, contro `formazione`, si allargano nettamente: la dipendenza della varianza riguarda questo regressore.]({{e05_08.fig.confronto}}){width=85%}

{{testo:e05_09}}

> [!tip] Richiamo
> Per $q$ restrizioni lineari la statistica $F$ usuale è $F=\dfrac{(\text{SSR}_R-\text{SSR}_U)/q}{\text{SSR}_U/(n-k-1)}$, con $\text{SSR}_R$ e $\text{SSR}_U$ le somme dei quadrati dei residui del modello ristretto e di quello completo; sotto eteroschedasticità questa $F$ non è affidabile. La versione robusta è una statistica di Wald, $F=\frac1q\,(R\hat\beta)'\bigl(R\hat V_{\text{rob}}R'\bigr)^{-1}(R\hat\beta)$ con $\hat V_{\text{rob}}$ la matrice di covarianza di White: non si ricava dalle somme dei quadrati, la fornisce il software. Con entrambe si decide dal p-value (si rifiuta $H_0$ se è minore di $0{,}05$), che equivale a confrontare $F$ con il valore critico della $F_{ {{e05_09.q}},\,{{e05_09.gl}} }$ al 5\%, ${{e05_09.crit|m}}$. Per White, $H_0$ è che i coefficienti della regressione ausiliaria (regressori, quadrati e prodotti) siano tutti nulli: nessuna eteroschedasticità di questa forma (il programma la chiama omoschedasticità). La $F$ da usare è quella robusta, sempre: il test di White non serve a sceglierla, ma se rifiuta conferma che qui la $F$ usuale sarebbe sbagliata.

> [!example] Svolgimento
> **Impostazione.** Il sistema di ipotesi è $H_0:\beta_2=\beta_3=0$ contro $H_1$: almeno uno dei due coefficienti è diverso da zero ($q={{e05_09.q}}$ restrizioni). Il test di White dice se la $F$ usuale è affidabile; poi si confrontano le due $F$.
>
> **(a)** Il p-value di White è {{e05_09.p_w}}, minore di $0{,}05$: si rifiuta $H_0$: c'è evidenza di eteroschedasticità, e la $F$ usuale qui non è affidabile.
>
> **(b)** $F$ usuale: $F={{e05_09.F_us|m}}$, p-value {{e05_09.p_us}}, minore di $0{,}05$ (equivalente a $F>{{e05_09.crit|m}}$): con gli errori standard usuali si rifiuta $H_0$.
>
> **(c)** $F$ robusta: $F={{e05_09.F_rob|m}}$, p-value {{e05_09.p_rob}}, maggiore di $0{,}05$: con gli errori standard robusti non si rifiuta $H_0$.
>
> **(d)** Sì: la conclusione cambia, da «rifiuta» a «non rifiuta».

> [!warning] Errore tipico
> Usare la $F$ usuale, o sceglierla perché il test di White non rifiuta: l'omoschedasticità non si può dimostrare, quindi si usa sempre la $F$ robusta, e con l'eteroschedasticità quella usuale può portare a rifiutare un'ipotesi nulla vera. Un altro errore è cercare di ricavare la $F$ robusta dalle somme dei quadrati dei residui: la formula con $\text{SSR}$ vale solo sotto omoschedasticità.

> [!success] Risposta
> **Ipotesi.** $H_0:\beta_2=\beta_3=0$ contro $H_1$: almeno uno fra $\beta_2$ e $\beta_3$ è diverso da zero ($q={{e05_09.q}}$ restrizioni): i test $t$ singoli non bastano per verificare un'ipotesi congiunta.
>
> **White.** $H_0$: i coefficienti della regressione ausiliaria (regressori, quadrati e prodotti) sono tutti nulli, cioè nessuna eteroschedasticità di questa forma. Il p-value è {{e05_09.p_w}}, minore di $0{,}05$: al 5\% si rifiuta $H_0$, c'è evidenza di eteroschedasticità e la $F$ usuale non è affidabile.
>
> **Le due $F$.** Con gli errori standard usuali $F={{e05_09.F_us|m}}$, p-value {{e05_09.p_us}}: al 5\% si rifiuta $H_0$. Con quelli robusti $F={{e05_09.F_rob|m}}$, p-value {{e05_09.p_rob}}: al 5\% non si rifiuta $H_0$. Non c'è evidenza sufficiente che `formazione` e `ricerca` siano congiuntamente rilevanti; il mancato rifiuto non prova che $\beta_2=\beta_3=0$.
>
> **Conclusione.** Le due conclusioni sono opposte: si dà credito alla $F$ robusta, che si usa comunque sempre; il rifiuto di White conferma soltanto che qui la $F$ usuale sarebbe sbagliata.

![$F$ usuale (a sinistra) e $F$ robusta (a destra) contro il valore critico al 5\%: la prima cade nella regione di rifiuto, la seconda no.]({{e05_09.fig.f}}){width=85%}

{{testo:e05_10}}

> [!tip] Richiamo
> Eteroschedasticità ed endogeneità sono due questioni distinte. L'eteroschedasticità riguarda $E[\epsilon^2\mid X]$ e lascia $\hat\beta$ non distorto e consistente, perché per questo basta $E[\epsilon\mid X]=0$; rende però sbagliato l'errore standard usuale. Un errore correlato con il regressore, $\text{Cov}(x,\epsilon)\neq 0$, distorce $\hat\beta$: nel modello semplice $\hat\beta_1\to\beta_1+\text{Cov}(x,\epsilon)/\text{Var}(x)$. Gli errori standard robusti correggono la varianza di $\hat\beta$, non la sua distorsione. Per White e Breusch-Pagan $H_0$ è l'assenza della forma di eteroschedasticità che ciascun test considera (il programma la chiama omoschedasticità): un test che rifiuta dice solo che $E[\epsilon^2\mid X]$ non è costante, non che $E[\epsilon\mid X]\neq 0$. I residui OLS sono ortogonali ai regressori per costruzione, quindi nessun test sui residui può rivelare una correlazione con $X$.

> [!example] Svolgimento
> **Impostazione.** I due test guardano la varianza condizionale $E[\epsilon^2\mid X]$; l'endogeneità riguarda la media condizionale $E[\epsilon\mid X]$ e quindi $\text{Cov}(x,\epsilon)$.
>
> **(a)** White, con ${{e05_10.gl_w}}$ gradi di libertà: p-value {{e05_10.p_w}}, minore di $0{,}05$: al 5\% si rifiuta $H_0$, c'è evidenza di eteroschedasticità.
>
> **(b)** Breusch-Pagan, con ${{e05_10.gl_bp}}$ gradi di libertà: p-value {{e05_10.p_bp}}, minore di $0{,}05$: al 5\% si rifiuta $H_0$, stessa conclusione.
>
> **(c)** No: rifiutare l'omoschedasticità non dice che $E[\epsilon\mid X]\neq 0$. Lo stesso esito si ottiene con errori a media condizionale nulla ma varianza che dipende dai regressori.
>
> **(d)** No: gli errori standard robusti correggono la varianza stimata di $\hat\beta$, quindi l'inferenza, non la distorsione. Se $\text{Cov}(x,\epsilon)\neq 0$ l'intervallo robusto resta centrato su una stima distorta.

> [!warning] Errore tipico
> Leggere il rifiuto del test di White come prova che il modello è endogeno o che le stime sono distorte, e pensare che gli errori standard robusti rimedino a una distorsione. Il test riguarda la varianza di $\epsilon$ e i robusti correggono solo gli errori standard: un'eventuale distorsione resta.

> [!success] Risposta
> **Test.** Per entrambi $H_0$ è che i coefficienti della regressione ausiliaria siano tutti nulli (nessuna eteroschedasticità della forma considerata; il programma la chiama omoschedasticità), contro $H_1$: eteroschedasticità. White ha p-value {{e05_10.p_w}} e Breusch-Pagan {{e05_10.p_bp}}, entrambi minori di $0{,}05$: al 5\% si rifiutano le due $H_0$ e c'è evidenza di eteroschedasticità.
>
> **$E[\epsilon\mid X]$.** No, non possiamo affermare che $E[\epsilon\mid X]\neq 0$: i test riguardano la varianza condizionale, $E[\epsilon^2\mid X]$, non la media; il rifiuto non dice nulla su $E[\epsilon\mid X]$ né su $\text{Cov}(\epsilon,X)$.
>
> **Errori standard robusti.** No: correggono gli errori standard, quindi l'inferenza, ma non la distorsione dovuta a una correlazione fra errore e regressori. Si usano comunque sempre, perché proteggono l'inferenza da un'eteroschedasticità che non si può mai escludere; una distorsione, se c'è, resta.

{{testo:e05_11}}

> [!tip] Richiamo
> Con l'omoschedasticità $\text{Var}(\epsilon\mid X)$ non dipende dai regressori, quindi nella regressione di $\hat\epsilon^2$ sui regressori i coefficienti sono tutti nulli: $H_0:b_1=\dots=b_5=0$ dice che non c'è eteroschedasticità di questa forma (il programma la chiama omoschedasticità, ma è solo l'assenza della forma considerata). Se il testo dà $LM$ o $F$ si usa quel test congiunto; se dà solo la tabella dei coefficienti, senza $R^2$, $LM$ né $F$, si legge il coefficiente significativo e si dichiara che il test congiunto non è disponibile. Gli errori standard robusti cambiano errori standard, rapporti $t$, p-value e statistiche $F$, non i coefficienti né i residui: per questo la regressione di $\hat\epsilon^2$, e con essa i test di Breusch-Pagan e di White, dà lo stesso risultato con gli errori standard usuali o con quelli robusti. Questi test non servono a scegliere gli errori standard, che si usano sempre: servono a capire da quale variabile dipende la varianza condizionale. Un test che non rifiuta non dimostra l'omoschedasticità.

> [!example] Svolgimento
> **Impostazione.** Il testo non dà né $R^2$ né $LM$ né $F$ della regressione di $\hat\epsilon^2$: si legge la tabella, coefficiente per coefficiente.
>
> **(a)** Il numero di coefficienti significativi al 5\% (p-value minore di $0{,}05$, costante esclusa) è ${{e05_11.conta|m}}$: quello di `figli_lred`. Per tutti gli altri il p-value è maggiore di $0{,}05$.
>
> **(b)** $t=\hat b_5/\widehat{\text{se}}={{e05_11.b5|m}}/{{e05_11.se5|m}}={{e05_11.t5|m}}$, in valore assoluto maggiore di $1{,}96$.
>
> **(c)** $H_0:b_5=0$ contro $H_1:b_5\neq 0$. Il p-value è {{e05_11.p5}}, minore di $0{,}05$: al 5\% si rifiuta $H_0$.
>
> **(d)** No: senza $R^2$, $LM$ né $F$ non si può calcolare il test congiunto di $H_0:b_1=\dots=b_5=0$, e dai soli rapporti $t$ non si ricava. Si legge il coefficiente significativo e si dichiara che il test congiunto non è disponibile.
>
> **(e)** No: il coefficiente di `figli_lred` è significativo e positivo, quindi la varianza condizionale degli errori cresce con il reddito nelle famiglie con figli. L'output non è coerente con l'omoschedasticità.
>
> **(f)** No: con gli errori standard usuali coefficienti e residui sono gli stessi, cambiano solo errori standard, $t$ e p-value. I residui al quadrato sono quindi gli stessi, e la regressione di $\hat\epsilon^2$ non cambia, come non cambiano i test di Breusch-Pagan e di White.
>
> **(g)** No: gli errori standard robusti si usano sempre. L'analisi serve a capire da quale variabile dipende la varianza condizionale, e può indicare che cosa manca al modello; se nessun coefficiente fosse significativo, il mancato rifiuto non proverebbe l'omoschedasticità, perché il test cerca solo questa forma di eteroschedasticità.

> [!warning] Errore tipico
> Concludere l'omoschedasticità dai coefficienti non significativi, trascurando quello significativo; calcolare un $LM$ senza $R^2$; credere che con gli errori standard usuali i residui, e quindi la regressione di $\hat\epsilon^2$, cambino; usare il test per scegliere gli errori standard («usateli sempre»); leggere il mancato rifiuto come prova dell'omoschedasticità, mentre non si accetta mai $H_0$.

> [!success] Risposta
> Con l'omoschedasticità la varianza degli errori non dipende dai regressori, quindi nella regressione di $\hat\epsilon^2$ ci si aspetta $H_0:b_1=\dots=b_5=0$ (nessuna eteroschedasticità di questa forma). Il testo non dà né $LM$ né $F$: il test congiunto non è calcolabile e si legge la tabella. Il coefficiente di `figli_lred` vale ${{e05_11.b5|m}}$, con $t={{e05_11.t5|m}}$ e p-value {{e05_11.p5}}: al 5\% si rifiuta $b_5=0$, mentre gli altri coefficienti hanno p-value maggiore di $0{,}05$. L'output non è coerente con l'omoschedasticità: la varianza condizionale cresce con il reddito nelle famiglie con figli. Con gli errori standard usuali non cambierebbe nulla: coefficienti e residui sono gli stessi, cambiano solo errori standard, $t$ e p-value, quindi la regressione dei residui al quadrato, come i test di Breusch-Pagan e di White, darebbe lo stesso risultato. Gli errori standard robusti si usano sempre: l'analisi serve a capire da quale variabile dipende la varianza condizionale, che può indicare che cosa manca al modello. Anche se nessun coefficiente fosse significativo non si potrebbe concludere l'omoschedasticità, perché il mancato rifiuto non la prova, né rinunciare agli errori standard robusti.

![Rapporti $t$ dei coefficienti della regressione dei residui al quadrato: solo quello di `figli_lred` (in rosso) esce dalla banda $\pm 1{,}96$.]({{e05_11.fig.ausiliaria}}){width=85%}
