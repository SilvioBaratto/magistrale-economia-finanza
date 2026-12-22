{{testo:a01_01}}

## Soluzione della Domanda 1 — Effetti percentuali in un modello log-livello

> [!tip] Richiamo
> Con la dipendente in logaritmo, una variazione $\Delta x$ del regressore dà $\Delta\log(y)=\beta\,\Delta x$ e, poiché $\Delta\log(y)\approx\Delta y/y$, la variazione percentuale attesa è $100\cdot\beta\,\Delta x$. Per una dummy $\Delta x=1$ (si passa da non proprietario, la categoria di riferimento, a proprietario). Per ottenere una variazione relativa data $p/100$ si inverte la formula: $\Delta x=(p/100)/\beta$. Il valore esatto della variazione percentuale è $100\,[\exp(\beta\,\Delta x)-1]$.

> [!example] Svolgimento
> **Impostazione.** `spesa` è in logaritmo: i coefficienti di `proprietario` e di `eta` si leggono come variazioni relative della spesa. Il ${{a01_01.obiettivo|m}}\%$ si converte prima in ${{a01_01.obiettivo|m}}/100$.
>
> **Effetto di `proprietario`.** $\Delta\%\,\text{spesa}\approx 100\times\hat\beta_4=100\times{{a01_01.b_prop|m}}={{a01_01.pct|m}}\%$; il valore esatto è $100\,[\exp({{a01_01.b_prop|m}})-1]={{a01_01.pct_esatto|m}}\%$.
>
> **Anni di età.** Si cerca $\Delta\text{eta}$ tale che $\hat\beta_3\,\Delta\text{eta}=-{{a01_01.obiettivo|m}}/100$, quindi $\Delta\text{eta}=\dfrac{ -{{a01_01.obiettivo|m}}/100 }{ {{a01_01.b_eta|m}} }={{a01_01.anni|m}}$ anni. Con la riduzione esatta, da $\exp(\hat\beta_3\,\Delta\text{eta})=1-{{a01_01.obiettivo|m}}/100$ si ottiene $\Delta\text{eta}=\ln\bigl(1-{{a01_01.obiettivo|m}}/100\bigr)/\hat\beta_3={{a01_01.anni_esatti|m}}$ anni.

> [!warning] Errore tipico
> Leggere $\hat\beta_4={{a01_01.b_prop|m}}$ come se fosse già una percentuale: con la dipendente in logaritmo il coefficiente è una variazione in punti di $\log$ e va moltiplicato per $100$. Nella seconda richiesta l'errore speculare è usare ${{a01_01.obiettivo|m}}$ al posto di ${{a01_01.obiettivo|m}}/100$, che dà un'età cento volte troppo grande. Il segno: l'età deve *aumentare*, e la risposta è positiva perché sono negativi sia $\hat\beta_3$ sia la variazione richiesta.

> [!success] Risposta
> A parità di reddito ed età, $E[\log(\text{spesa})\mid\text{proprietario}=1]-E[\log(\text{spesa})\mid\text{proprietario}=0]=\beta_4$: con la dipendente in logaritmo la differenza percentuale è circa $100\,\beta_4=100\times{{a01_01.b_prop|m}}={{a01_01.pct|m}}\%$, cioè un proprietario spende in media circa il ${{a01_01.pct|m}}\%$ in più di un non proprietario (la categoria di riferimento) con lo stesso reddito e la stessa età. La stima però non è significativamente diversa da zero ($t={{a01_01.t_prop|m}}$, $|t|<1{,}96$): non possiamo affermare che i proprietari spendano di più, anche se il mancato rifiuto non prova che la differenza sia nulla. *Precisazione.* Il valore esatto è $100\,[\exp(\hat\beta_4)-1]={{a01_01.pct_esatto|m}}\%$.
>
> Da $\hat\beta_3\,\Delta\text{eta}=-{{a01_01.obiettivo|m}}/100$ si ricava $\Delta\text{eta}=\dfrac{ -{{a01_01.obiettivo|m}}/100 }{ {{a01_01.b_eta|m}} }={{a01_01.anni|m}}$: servono circa ${{a01_01.anni|m}}$ anni in più, a parità delle altre variabili. *Precisazione.* Con la riduzione esatta $\Delta\text{eta}=\ln\bigl(1-{{a01_01.obiettivo|m}}/100\bigr)/\hat\beta_3={{a01_01.anni_esatti|m}}$ anni.

![Spesa attesa, in logaritmo, al variare dell'età per i due gruppi, a reddito medio: la distanza verticale fra le rette è l'effetto di `proprietario` (${{a01_01.pct|m}}\%$), la pendenza dà ${{a01_01.stima|m}}\%$ ogni ${{a01_01.dx|m}}$ anni.]({{a01_01.fig.effetti}}){width=85%}

## Soluzione della Domanda 2 — Intervallo di confidenza per un effetto percentuale

> [!tip] Richiamo
> Se $\hat\beta\pm 1{,}96\,\widehat{\text{se}}(\hat\beta)$ è l'intervallo di confidenza al 95\% per $\beta$, moltiplicando stima ed errore standard per la costante $c=100\cdot\Delta x$ si ottiene l'intervallo per $\theta=c\,\beta$, la variazione percentuale attesa dovuta a $\Delta x$ unità del regressore. Un valore è compatibile con i dati, al 5\%, se cade nell'intervallo; equivalentemente se $|t|=|(\hat\theta-\text{valore})/\widehat{\text{se}}(\hat\theta)|<1{,}96$. Il mancato rifiuto non prova che il valore sia quello vero.

> [!example] Svolgimento
> **Impostazione.** Si costruisce l'intervallo per $\theta=c\,\beta_3$ con $c=100\cdot{{a01_01.dx|m}}$ e lo si confronta con il valore sostenuto dalla rivista.
>
> **Intervallo.** Stima: $c\,\hat\beta_3=100\times{{a01_01.dx|m}}\times({{a01_01.b_eta|m}})={{a01_01.stima|m}}$. Errore standard: $c\,\widehat{\text{se}}(\hat\beta_3)=100\times{{a01_01.dx|m}}\times{{a01_01.se_eta|m}}={{a01_01.se_pct|m}}$. Intervallo al 95\%: ${{a01_01.stima|m}}\pm 1{,}96\times{{a01_01.se_pct|m}}=[{{a01_01.ic_lo|m}};\,{{a01_01.ic_hi|m}}]$.
>
> **Confronto con l'affermazione.** $H_0:\theta=-{{a01_01.rid|m}}$ contro $H_1:\theta\neq -{{a01_01.rid|m}}$. Il valore $-{{a01_01.rid|m}}$ sta dentro l'intervallo. Lo stesso dice $t=({{a01_01.stima|m}}+{{a01_01.rid|m}})/{{a01_01.se_pct|m}}={{a01_01.t_riv|m}}$, in valore assoluto minore di $1{,}96$.

> [!warning] Errore tipico
> Costruire l'intervallo per $\beta_3$ e confrontarlo con ${{a01_01.rid|m}}\%$ senza cambiare scala: l'affermazione riguarda ${{a01_01.dx|m}}$ anni e una percentuale, mentre $\beta_3$ è per un anno e in punti di $\log$. Un altro errore è moltiplicare la stima per $c$ e non l'errore standard, ottenendo un intervallo troppo stretto, oppure concludere dal mancato rifiuto che l'effetto sia esattamente $-{{a01_01.rid|m}}\%$.

> [!success] Risposta
> Per $\theta=100\cdot{{a01_01.dx|m}}\,\beta_3$ la stima è $\hat\theta=100\times{{a01_01.dx|m}}\times({{a01_01.b_eta|m}})={{a01_01.stima|m}}$ e l'errore standard è $100\times{{a01_01.dx|m}}\times{{a01_01.se_eta|m}}={{a01_01.se_pct|m}}$, quindi l'intervallo al 95\% è ${{a01_01.stima|m}}\pm 1{,}96\times{{a01_01.se_pct|m}}=[{{a01_01.ic_lo|m}};\,{{a01_01.ic_hi|m}}]$. Con $H_0:\theta=-{{a01_01.rid|m}}$ contro $H_1:\theta\neq-{{a01_01.rid|m}}$, il valore $-{{a01_01.rid|m}}$ cade nell'intervallo ($t={{a01_01.t_riv|m}}$, $|t|<1{,}96$): al 5\% non si rifiuta $H_0$. L'affermazione della rivista è compatibile con i dati, ma il mancato rifiuto non prova che l'effetto sia esattamente $-{{a01_01.rid|m}}\%$. *Precisazione.* Se la percentuale è intesa come variazione esatta, il valore da confrontare è $100\ln\bigl(1-{{a01_01.rid|m}}/100\bigr)={{a01_01.rid_log|m}}$, ancora dentro l'intervallo: stessa conclusione.

![Intervallo di confidenza al 95\% per la variazione percentuale attesa a ${{a01_01.dx|m}}$ anni in più, $[{{a01_01.ic_lo|m}};\,{{a01_01.ic_hi|m}}]$: il valore $-{{a01_01.rid|m}}$ cade dentro.]({{a01_01.fig.ic}}){width=85%}

## Soluzione della Domanda 3 — Il termine quadratico, la curvatura e il punto di svolta

> [!tip] Richiamo
> Il termine al quadrato misura la curvatura della relazione. Per decidere se è lineare si verifica $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$ con il rapporto $t=\hat\beta_2/\widehat{\text{se}}(\hat\beta_2)$: si rifiuta se $|t|>1{,}96$. Con $x$ e $x^2$ nel modello l'effetto marginale è $\beta_1+2\beta_2x$, una retta in $x$ di pendenza $2\beta_2$: decrescente se $\beta_2<0$, crescente se $\beta_2>0$. Per affermare che è decrescente (l'affermazione sta in $H_1$) si usa il test unilaterale $H_0:\beta_2\ge 0$ contro $H_1:\beta_2<0$, con valore critico $-1{,}645$. L'effetto marginale si annulla in $x^*=-\beta_1/(2\beta_2)$: con $\beta_2<0$ è un massimo (derivata seconda $2\beta_2<0$), positivo prima di $x^*$ e negativo dopo. Se $x^*$ cade fuori dal campo osservato del regressore, è un'estrapolazione.

> [!example] Svolgimento
> **Impostazione.** Il test su $\beta_2$ decide la non linearità e, a una coda, la decrescenza; poi si ricava il punto in cui l'effetto marginale si annulla e lo si confronta con il campo osservato.
>
> **Non linearità.** $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$. Il rapporto $t$ vale ${{a01_01.t_sq|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$.
>
> **Effetto marginale decrescente.** $\hat\beta_2={{a01_01.b_sq|m}}<0$, quindi la pendenza $2\hat\beta_2$ è negativa. Con $H_0:\beta_2\ge 0$ contro $H_1:\beta_2<0$ la stessa $t={{a01_01.t_sq|m}}$ è minore di $-1{,}645$: si rifiuta $H_0$.
>
> **Punto di annullamento.** $x^*=-\hat\beta_1/(2\hat\beta_2)=-{{a01_01.b_red|m}}\,/\,\bigl(2\times({{a01_01.b_sq|m}})\bigr)={{a01_01.punto|m}}$, in decine di migliaia di dollari: circa {{a01_01.punto_mila}} mila dollari di reddito.
>
> **Campo osservato.** Il reddito osservato va da ${{a01_01.rmin|m}}$ a ${{a01_01.rmax|m}}$ e ${{a01_01.punto|m}}$ sta in questo intervallo.

> [!warning] Errore tipico
> Guardare il segno di $\hat\beta_1={{a01_01.b_red|m}}$, positivo, e concludere che l'effetto è crescente: la dipendenza dell'effetto marginale dal reddito passa da $2\beta_2$, non da $\beta_1$. Un altro errore è decidere la decrescenza dal solo segno di $\hat\beta_2$, senza test unilaterale o intervallo, o leggere «decrescente» come «negativo»: è il trabocchetto del docente, perché fino a $x^*$ l'effetto resta positivo e diventa solo sempre più piccolo. Altri errori: dire che l'effetto è decrescente anche quando il test su $\beta_2$ non rifiuta, oppure dimenticare il fattore $2$ nel punto di svolta, calcolando $-\hat\beta_1/\hat\beta_2$, o lasciare il risultato in decine di migliaia di dollari quando si parla di dollari.

> [!success] Risposta
> Non linearità: $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$, $t=\hat\beta_2/\widehat{\text{se}}(\hat\beta_2)={{a01_01.t_sq|m}}$, $|t|>1{,}96$: si rifiuta $H_0$ e la relazione fra reddito e $\log(\text{spesa})$ non è lineare. L'effetto marginale è $\beta_1+2\beta_2\,\text{reddito}=({{a01_01.b_red|m}})+2\times({{a01_01.b_sq|m}})\,\text{reddito}$, una retta di pendenza $2\hat\beta_2$ negativa. Il segno della stima però non basta: per affermare che l'effetto è decrescente si pone $H_0:\beta_2\ge 0$ contro $H_1:\beta_2<0$ e, con la stessa $t={{a01_01.t_sq|m}}<-1{,}645$, si rifiuta $H_0$. Decrescente non vuol dire negativo: l'effetto marginale resta positivo fino a ${{a01_01.punto|m}}$ e diventa negativo solo dopo. Si annulla in $x^*=-\hat\beta_1/(2\hat\beta_2)=-{{a01_01.b_red|m}}/\bigl(2\times({{a01_01.b_sq|m}})\bigr)={{a01_01.punto|m}}$, cioè circa {{a01_01.punto_mila}} mila dollari di reddito: è una stima del punto di massimo (derivata seconda $2\hat\beta_2<0$), prima del quale la spesa cresce con il reddito e dopo il quale decresce. Il valore cade nel campo osservato, da ${{a01_01.rmin|m}}$ a ${{a01_01.rmax|m}}$, quindi non è un'estrapolazione.

![Rapporto $t$ del termine al quadrato, ${{a01_01.t_sq|m}}$, nella regione di rifiuto $|t|>1{,}96$ del test bilaterale al 5\%.]({{a01_01.fig.test_sq}}){width=85%}

![Effetto marginale del reddito, $\hat\beta_1+2\hat\beta_2\,\text{reddito}$: si annulla in ${{a01_01.punto|m}}$; la fascia colorata è il campo osservato.]({{a01_01.fig.svolta}}){width=85%}

## Soluzione della Domanda 4 — Quasi-collinearità: che cosa spiega e che cosa no

> [!tip] Richiamo
> Il fattore di inflazione della varianza è $\text{VIF}_j=1/(1-R_j^2)$, dove $R_j^2$ è l'$R^2$ della regressione di $x_j$ sugli altri regressori. Con un VIF maggiore di $10$ (regola empirica: 10 o 12) si parla di quasi-collinearità. La quasi-collinearità gonfia l'errore standard del coefficiente del regressore coinvolto e ne abbassa la statistica $t$: può dunque spiegare la non significatività di un coefficiente solo se il VIF di *quel* regressore è alto. Rispetto al caso ideale di regressori incorrelati ($R_j^2=0$) la varianza è moltiplicata per il VIF e l'errore standard per $\sqrt{\text{VIF}_j}$, perché $\widehat{\text{Var}}(\hat\beta_j)=\dfrac{\hat\sigma^2}{\sum_i(x_{ij}-\bar x_j)^2}\cdot\dfrac{1}{1-R_j^2}$.

> [!example] Svolgimento
> **Impostazione.** Si confronta ogni VIF con la soglia $10$, si incrocia il VIF di `proprietario` con la sua significatività e si prende la radice quadrata dei VIF dei due termini di reddito.
>
> **Regressori sopra soglia.** I VIF di `reddito` (${{a01_01.vif_red|m}}$) e di `sq_reddito` (${{a01_01.vif_sq|m}}$) superano $10$; gli altri stanno sotto soglia e il più alto è ${{a01_01.resto|m}}$. I regressori sopra soglia sono ${{a01_01.conta|m}}$.
>
> **`proprietario`.** Ha $t={{a01_01.t_prop|m}}$, in valore assoluto minore di $1{,}96$: non è significativo. Il suo VIF è ${{a01_01.vif_prop|m}}$, molto sotto $10$: `proprietario` è quasi incorrelato con gli altri regressori e il suo errore standard non è gonfiato.
>
> **Inflazione dell'errore standard.** $\sqrt{\text{VIF}(\text{reddito})}=\sqrt{ {{a01_01.vif_red|m}} }={{a01_01.f_red|m}}$ e $\sqrt{\text{VIF}(\text{sq\_reddito})}=\sqrt{ {{a01_01.vif_sq|m}} }={{a01_01.f_sq|m}}$. Per `reddito` l'errore standard stimato è ${{a01_01.se_red|m}}$; con regressori indipendenti sarebbe ${{a01_01.se_red|m}}/{{a01_01.f_red|m}}={{a01_01.se_ideale|m}}$.

> [!warning] Errore tipico
> Rispondere «sì» perché nella tabella c'è collinearità: quella fra `reddito` e `sq_reddito` è strutturale, dato che la seconda è il quadrato della prima, e riguarda i due coefficienti di reddito, non quello di `proprietario`, la cui non significatività ha un'altra origine: l'effetto stimato è piccolo rispetto alla sua incertezza. Un altro errore è rispondere ${{a01_01.vif_red|m}}$ volte, cioè il VIF stesso: il VIF moltiplica la varianza, e l'errore standard ne è la radice. Infine, dedurre dal VIF alto che le stime siano distorte: la quasi-collinearità gonfia soltanto gli errori standard e, qui, i due coefficienti restano comunque significativi ($t={{a01_01.t_red|m}}$ e $t={{a01_01.t_sq|m}}$).

> [!success] Risposta
> Il VIF di `reddito` (${{a01_01.vif_red|m}}$) e di `sq_reddito` (${{a01_01.vif_sq|m}}$) supera $10$: sono ${{a01_01.conta|m}}$ regressori sopra soglia, mentre `eta` e `proprietario` stanno ben sotto (il più alto è ${{a01_01.resto|m}}$). La collinearità riguarda i due termini di reddito, strutturale perché l'uno è il quadrato dell'altro, e non può spiegare la non significatività di `proprietario`: il suo VIF è ${{a01_01.vif_prop|m}}$ e la sua $t={{a01_01.t_prop|m}}$ ($|t|<1{,}96$) non dipende dalla collinearità: evidentemente il coefficiente non è significativo perché probabilmente l'effetto della proprietà della casa non c'è (il mancato rifiuto, però, non prova che sia nullo). Rispetto a regressori indipendenti l'errore standard è gonfiato di $\sqrt{\text{VIF}}$: $\sqrt{ {{a01_01.vif_red|m}} }={{a01_01.f_red|m}}$ volte per `reddito` e $\sqrt{ {{a01_01.vif_sq|m}} }={{a01_01.f_sq|m}}$ volte per `sq_reddito`. La quasi-collinearità aumenta gli errori standard ma non distorce le stime: i due coefficienti restano significativi.

![VIF di ogni regressore con la soglia $10$ tratteggiata: in rosso i due regressori sopra soglia, `reddito` e `sq_reddito`.]({{a01_01.fig.vif}}){width=85%}

![Intervallo di confidenza al 95\% per $\hat\beta_1$ con l'errore standard stimato, ${{a01_01.se_red|m}}$, e con quello dei regressori indipendenti, ${{a01_01.se_ideale|m}}$: il primo è ${{a01_01.f_red|m}}$ volte più largo.]({{a01_01.fig.inflazione}}){width=85%}

## Soluzione della Domanda 5 — White e Breusch-Pagan: che cosa dicono e che cosa no

> [!tip] Richiamo
> I due test regrediscono $\hat\epsilon^2$ su variabili diverse. Breusch-Pagan usa i regressori del modello, quindi cerca una dipendenza *lineare* della varianza da essi. White usa anche quadrati e prodotti: è più generale ma, con molti regressori nella regressione ausiliaria, può avere poca potenza. Il software scrive $H_0$: omoschedasticità, ma in realtà $H_0$ è che i coefficienti della regressione ausiliaria siano tutti nulli, cioè che non ci sia *quella forma* di eteroschedasticità; $H_1$ è l'eteroschedasticità della forma considerata. Si decide con il p-value della statistica $LM$, sulla coda destra. Le alternative sono diverse, quindi gli esiti possono discordare: basta che uno dei due test rifiuti per concludere che c'è eteroschedasticità, e il mancato rifiuto non dimostra l'omoschedasticità. L'eteroschedasticità riguarda $\text{Var}(\epsilon\mid X)$ e non $E[\epsilon\mid X]$: non rende gli stimatori OLS distorti o inconsistenti, ma rende sbagliata la formula usuale degli errori standard. Gli errori standard robusti (HC1) si usano comunque sempre: i test non servono a sceglierli, ma a capire da che cosa dipende la varianza condizionale.

> [!example] Svolgimento
> **Impostazione.** Si legge il p-value di ciascun test al 5\% e poi si distingue che cosa un test dimostra e che cosa no.
>
> **White.** $LM={{a01_01.lm_w|m}}$ con ${{a01_01.gl_w|m}}$ gradi di libertà e p-value ${{a01_01.p_w|m}}<0{,}05$: si rifiuta $H_0$.
>
> **Breusch-Pagan.** $LM={{a01_01.lm_bp|m}}$ con ${{a01_01.gl_bp|m}}$ gradi di libertà e p-value ${{a01_01.p_bp|m}}>0{,}05$: non si rifiuta $H_0$.
>
> **Conclusione.** I due esiti non sono contraddittori: hanno alternative diverse, e la forma della varianza che White coglie (con quadrati e prodotti) sfugge alla regressione lineare di Breusch-Pagan. Basta che uno dei due test rifiuti: c'è evidenza di eteroschedasticità, e il mancato rifiuto di Breusch-Pagan non prova il contrario.

> [!warning] Errore tipico
> Concludere dal mancato rifiuto di Breusch-Pagan che il modello è omoschedastico, oppure dire che i due test si contraddicono. Un altro errore è dedurre dall'eteroschedasticità che $E[\epsilon\mid X]\neq 0$, cioè che le stime OLS siano distorte o che ci sia endogeneità: l'eteroschedasticità non dice nulla su $\text{Cov}(\epsilon,X)$; invalida gli errori standard classici, non le stime. Infine, usare gli errori standard robusti *perché* un test rifiuta: si usano sempre, e il rifiuto conferma soltanto che quelli classici sarebbero sbagliati.

> [!success] Risposta
> Il software indica per entrambi i test $H_0$: omoschedasticità; più precisamente $H_0$ è che i coefficienti della regressione ausiliaria siano nulli, cioè che non ci sia la forma di eteroschedasticità cercata dal test, contro $H_1$: eteroschedasticità di quella forma. White: $LM={{a01_01.lm_w|m}}$ con ${{a01_01.gl_w|m}}$ gradi di libertà, p-value ${{a01_01.p_w|m}}<0{,}05$: al 5\% si rifiuta $H_0$, c'è evidenza di eteroschedasticità. Breusch-Pagan: $LM={{a01_01.lm_bp|m}}$ con ${{a01_01.gl_bp|m}}$ gradi di libertà, p-value ${{a01_01.p_bp|m}}>0{,}05$: non si rifiuta $H_0$, ma il mancato rifiuto non prova l'omoschedasticità. I due risultati non sono contraddittori: Breusch-Pagan cerca solo una dipendenza lineare della varianza dai regressori, White include quadrati e prodotti e ne coglie anche una non lineare, per esempio a U nell'età. Basta che uno dei due test rifiuti: non possiamo concludere che il modello sia omoschedastico, anzi c'è evidenza di eteroschedasticità. L'eteroschedasticità riguarda $\text{Var}(\epsilon\mid X)$ e non implica $E[\epsilon\mid X]\neq 0$: le stime OLS restano corrette. Gli errori standard robusti (HC1) si usano comunque sempre; il rifiuto di White conferma soltanto che quelli classici sarebbero sbagliati, e le decisioni delle domande 1-3 non cambiano con gli errori standard robusti.

![Residui al quadrato in funzione dell'età: la retta è quasi piatta, la parabola segue la forma a U della varianza.]({{a01_01.fig.varianza}}){width=85%}

{{testo:a01_02}}

## Soluzione della Domanda 6 — Test ADF: leggere la riga giusta

> [!tip] Richiamo
> La regressione di Dickey-Fuller aumentata è $\Delta y_t=\alpha+\delta\,y_{t-1}+\gamma_1\,\Delta y_{t-1}+\gamma_2\,\Delta y_{t-2}+\epsilon_t$. La radice unitaria si verifica con $H_0:\delta=0$ contro $H_1:\delta<0$ (con $\delta=\beta-1$ equivale a $\beta=1$ contro $\beta<1$) e la statistica del test è il rapporto $t$ della sola riga del livello ritardato $y_{t-1}$, da confrontare con il valore critico ${{a01_02.cv|m}}$ nella coda sinistra: si rifiuta $H_0$ (serie stazionaria) se $t<{{a01_02.cv|m}}$, altrimenti la serie è compatibile con una radice unitaria. La costante e le differenze ritardate non entrano nel test. Sotto $H_0$ la statistica non è normale, quindi non si usa $1{,}96$. Il mancato rifiuto non dimostra la radice unitaria, ma la conclusione pratica è che i dati non sono in grado di rifiutare il random walk: la serie si tratta come non stazionaria e, se il testo non ne indica l'ordine d'integrazione, come $I(1)$.

> [!example] Svolgimento
> **Impostazione.** Si individua in ciascuna tabella la riga del livello ritardato (`futures_1`, `spot_1`) e si confronta il suo $t$ con ${{a01_02.cv|m}}$.
>
> **Statistica per `spot`.** Nella tabella di `spot` la riga `spot_1` ha $t={{a01_02.t_s|m}}$.
>
> **`futures`.** La riga `futures_1` dà $t={{a01_02.t_f|m}}>{{a01_02.cv|m}}$: la statistica sta a destra del valore critico, fuori dalla regione di rifiuto, e non si rifiuta $H_0$.
>
> **`spot`.** $t={{a01_02.t_s|m}}>{{a01_02.cv|m}}$: non si rifiuta $H_0$.

> [!warning] Errore tipico
> Leggere la riga sbagliata. Nella tabella di `spot` la riga `d_spot_1` ha $t={{a01_02.t_ds|m}}$, minore di ${{a01_02.cv|m}}$, ma è il coefficiente di una differenza ritardata e non fa parte del test (lo stesso vale per `d_futures_1`). Un altro errore è confrontare il $t$ con $\pm 1{,}96$ come per un test normale. Con i numeri negativi si sbaglia facilmente il verso: il test è unilaterale a sinistra e una statistica meno negativa del valore critico cade dalla parte di $H_0$. Infine, scrivere «si accetta $H_0$»: le ipotesi non si accettano, si dice che i dati non sono in grado di rifiutare il random walk, e per questo le serie si trattano come non stazionarie.

> [!success] Risposta
> Regressione ADF con costante: $\Delta x_t=a+\delta\,x_{t-1}+\gamma_1\Delta x_{t-1}+\gamma_2\Delta x_{t-2}+\epsilon_t$, con $H_0:\delta=0$ (radice unitaria) contro $H_1:\delta<0$ (stazionarietà): test unilaterale sinistro, con statistica il $t$ di $x_{t-1}$ da confrontare con il valore critico ${{a01_02.cv|m}}$ dato dal testo, non con $1{,}96$ (sotto $H_0$ non è normale). `futures`: $t={{a01_02.t_f|m}}>{{a01_02.cv|m}}$; `spot`: $t={{a01_02.t_s|m}}>{{a01_02.cv|m}}$. Per nessuna delle due serie si rifiuta $H_0$ al 5\%: i risultati sono compatibili con una radice unitaria e non danno evidenza a favore della stazionarietà dei livelli. I dati non sono in grado di rifiutare il random walk: le serie si trattano come non stazionarie e, poiché il testo non ne indica l'ordine, come $I(1)$. Il mancato rifiuto non dimostra la radice unitaria, ma basta per non regredire una serie sull'altra in livelli senza aver verificato la cointegrazione (domanda 7).

![Statistiche $t$ del livello ritardato per `spot` e `futures` rispetto al valore critico ${{a01_02.cv|m}}$: entrambe fuori dalla regione di rifiuto.]({{a01_02.fig.adf}}){width=85%}

## Soluzione della Domanda 7 — Engle-Granger e cointegrazione

> [!tip] Richiamo
> Due serie non stazionarie sono cointegrate se esiste una loro combinazione lineare stazionaria. Il test di Engle-Granger verifica la radice unitaria sui residui $\hat u_t$ della relazione di lungo periodo: $H_0$ è l'assenza di cointegrazione, $H_1$ la stazionarietà dei residui. Con un p-value minore di $0{,}05$ si rifiuta $H_0$. Si parla di cointegrazione quando le serie sono non stazionarie (qui si assume $I(1)$) e il test di Engle-Granger rifiuta. Per i residui stimati servono valori critici specifici di Engle-Granger, non quelli dell'ADF univariato.

> [!example] Svolgimento
> **Impostazione.** Si decide il test con il p-value e lo si combina con la non stazionarietà accertata nella domanda 6.
>
> **Test di Engle-Granger.** $H_0$: assenza di cointegrazione. Il p-value ${{a01_02.p_eg|m}}$ è minore di $0{,}05$: si rifiuta $H_0$ e i residui di lungo periodo risultano stazionari.
>
> **Cointegrazione.** Nella domanda 6 `spot` e `futures` risultano non stazionarie (compatibili con $I(1)$) e i residui della relazione di lungo periodo sono stazionari: le due serie sono cointegrate.

> [!warning] Errore tipico
> Leggere il p-value come se $H_0$ fosse la cointegrazione: nel test di Engle-Granger $H_0$ è l'assenza di cointegrazione, quindi un p-value piccolo porta a *rifiutare* $H_0$ e a concludere che c'è cointegrazione. Un altro errore, che il docente indica come tipico, è concludere «cointegrazione» dal solo p-value di Engle-Granger: anche una combinazione di serie stazionarie è stazionaria, e non è cointegrazione. Servono due ingredienti: ogni serie è individualmente un random walk (domanda 6) e la loro combinazione è stazionaria (questo test).

> [!success] Risposta
> Si stima $\text{spot}_t=a+b\,\text{futures}_t+u_t$ e si applica un test di radice unitaria ai residui $\hat u_t$: $H_0$ assenza di cointegrazione (i residui hanno una radice unitaria), $H_1$ cointegrazione (i residui sono stazionari). Il p-value ${{a01_02.p_eg|m}}$ è minore di $0{,}05$: al 5\% si rifiuta $H_0$. Poiché dalla domanda 6 le serie risultano non stazionarie (si assume che siano $I(1)$), ci sono entrambi gli ingredienti della cointegrazione: `spot` e `futures` sono individualmente non stazionarie (random walk), ma lo scostamento dalla relazione di lungo periodo è stazionario. Il test fornisce quindi evidenza a favore della cointegrazione. *Precisazione.* Per i residui stimati valgono valori critici di Engle-Granger e non quelli dell'ADF: qui la decisione usa il p-value del test di Engle-Granger.

![A sinistra i residui della relazione di lungo periodo, che oscillano attorno a zero; a destra il p-value di Engle-Granger, ${{a01_02.p_eg|m}}$, nella regione di rifiuto sotto $0{,}05$.]({{a01_02.fig.eg}}){width=85%}

## Soluzione della Domanda 8 — Il modello a correzione dell'errore è ben definito?

> [!tip] Richiamo
> Il modello $\Delta y_t=\gamma_0+\gamma_1\,\Delta x_t+\lambda\,\text{ecm}_{t-1}+\epsilon_t$ è bilanciato se tutti i termini sono stazionari: $\Delta y_t$ e $\Delta x_t$ lo sono se le serie hanno una sola radice unitaria, e $\text{ecm}_{t-1}$ lo è solo se le serie sono cointegrate. È ben definito se, oltre a essere bilanciato, ha il coefficiente di correzione $\lambda$ negativo (e maggiore di $-1$) e significativo: altrimenti non c'è un meccanismo che riporti il sistema verso l'equilibrio, e con $\lambda>0$ il disequilibrio crescerebbe anche in un modello bilanciato. La significatività di $\lambda$ si legge dal rapporto $t$ di `ecm_1`, calcolato con gli errori standard che dà il testo (qui HAC).

> [!example] Svolgimento
> **Impostazione.** Si controlla prima il bilanciamento del modello, poi il segno e la significatività di $\hat\lambda$.
>
> **Bilanciamento.** Dalle domande 6 e 7 le serie sono non stazionarie (si assume $I(1)$) e cointegrate, quindi $\Delta\text{spot}_t$, $\Delta\text{futures}_t$ e $\text{ecm}_{t-1}$ sono tutti stazionari.
>
> **Test su $\lambda$.** $H_0:\lambda=0$ contro $H_1:\lambda\neq 0$. Il rapporto $t$ di `ecm_1` vale ${{a01_02.t_lam|m}}$, in valore assoluto maggiore di $1{,}96$: si rifiuta $H_0$. Inoltre $\hat\lambda={{a01_02.lam|m}}$ è negativo.

> [!warning] Errore tipico
> Giudicare il modello dal solo coefficiente di aggiustamento: un $\hat\lambda$ negativo e significativo non basta se non c'è cointegrazione, perché allora $\text{ecm}_{t-1}$ non è stazionario e la regressione è sbilanciata. Un altro errore è guardare il $t$ della costante o di `d_futures` invece di quello di `ecm_1`.

> [!success] Risposta
> Il modello $\Delta\text{spot}_t=\gamma_0+\gamma_1\Delta\text{futures}_t+\lambda\,\text{ecm}_{t-1}+\epsilon_t$ è bilanciato: le differenze prime sono $I(0)$ (serie $I(1)$) e lo è anche $\text{ecm}_{t-1}$, perché le serie sono cointegrate (domande 6 e 7). Si verifica $H_0:\lambda=0$ contro $H_1:\lambda\neq 0$ con gli errori standard HAC: $t=\hat\lambda/\widehat{\text{se}}(\hat\lambda)={{a01_02.t_lam|m}}$, $|t|>1{,}96$, si rifiuta $H_0$. Il coefficiente $\hat\lambda={{a01_02.lam|m}}$ è negativo e maggiore di $-1$, come in un meccanismo di correzione: se $\text{ecm}_{t-1}>0$ lo spot è sopra la relazione di lungo periodo e il termine ne riduce la variazione; ogni mese viene riassorbita una quota di circa ${{a01_02.primo|m}}\%$ del disequilibrio. Il modello è ben definito.

![Intervallo di confidenza al 95\% per $\lambda$ con errore standard HAC: stima ${{a01_02.lam|m}}$, lo zero è fuori dall'intervallo.]({{a01_02.fig.lambda}}){width=85%}

## Soluzione della Domanda 9 — Velocità di assorbimento del disequilibrio

> [!tip] Richiamo
> Sia $z_t=\text{ecm}_t$ il disequilibrio. Con $\Delta x=0$, shock e costante nulli, $\Delta y_t=\lambda\,z_{t-1}$ e, poiché $x_t=x_{t-1}$, $z_t=z_{t-1}+\Delta y_t=(1+\lambda)\,z_{t-1}$: ogni periodo si assorbe la quota $|\lambda|$ del disequilibrio *rimasto*, non di quello iniziale. Convenzione temporale: il disequilibrio $z_{t-1}$ si osserva in $t-1$ e il primo periodo di aggiustamento è $t$. Si procede con la tabella dei passi: nel primo periodo si assorbe $|\lambda|$ del disequilibrio iniziale, nel secondo $|\lambda|$ di ciò che è rimasto, e così via, sommando finché il totale raggiunge la quota richiesta. Come verifica, dopo $k$ periodi resta $(1+\lambda)^k z_{t-1}$ e la quota assorbita è $1-(1+\lambda)^k$. Il calcolo ha senso solo con $\lambda$ negativo e maggiore di $-1$: con $\lambda\ge 0$ il disequilibrio non si riassorbe e la risposta è «non si può», il tempo sarebbe infinito.

> [!example] Svolgimento
> **Impostazione.** Il calcolo è possibile perché $\hat\lambda={{a01_02.lam|m}}$ è negativo e maggiore di $-1$. Si costruisce la tabella dei passi finché la quota assorbita raggiunge ${{a01_02.q|m}}\%$.
>
> **Primo periodo.** Nel primo periodo $\Delta\text{spot}_t=\hat\lambda\,z_{t-1}$ è assorbita la quota $-100\,\hat\lambda=-100\times({{a01_02.lam|m}})={{a01_02.primo|m}}\%$ del disequilibrio.
>
> **Tabella dei passi.** Ogni periodo si assorbe il ${{a01_02.primo|m}}\%$ di ciò che resta: nel secondo periodo il ${{a01_02.primo|m}}\%$ del ${{a01_02.res1|m}}\%$ rimasto, cioè il ${{a01_02.ass2|m}}\%$ del disequilibrio iniziale, e così via.
>
> | periodo | assorbito nel periodo | assorbito in totale | ancora da assorbire |
> |---|---|---|---|
> | $t$ | ${{a01_02.ass1|m}}\%$ | ${{a01_02.cum1|m}}\%$ | ${{a01_02.res1|m}}\%$ |
> | $t+1$ | ${{a01_02.ass2|m}}\%$ | ${{a01_02.cum2|m}}\%$ | ${{a01_02.res2|m}}\%$ |
> | $t+2$ | ${{a01_02.ass3|m}}\%$ | ${{a01_02.cum3|m}}\%$ | ${{a01_02.res3|m}}\%$ |
> | $t+3$ | ${{a01_02.ass4|m}}\%$ | ${{a01_02.cum4|m}}\%$ | ${{a01_02.res4|m}}\%$ |
>
> Dopo ${{a01_02.km|m}}$ periodi l'assorbito è ${{a01_02.cum3|m}}\%$, ancora sotto ${{a01_02.q|m}}\%$; dopo ${{a01_02.k|m}}$ periodi è ${{a01_02.cum4|m}}\%$: servono $k={{a01_02.k|m}}$ periodi.
>
> **Verifica.** Con $1+\hat\lambda={{a01_02.phi|m}}$, la condizione $(1+\hat\lambda)^k\le 1-{{a01_02.q|m}}/100={{a01_02.obiettivo|m}}$ dà $k\ge\ln({{a01_02.obiettivo|m}})/\ln({{a01_02.phi|m}})={{a01_02.log|m}}$, cioè $k={{a01_02.k|m}}$.

> [!warning] Errore tipico
> Dividere la quota per il coefficiente, $q/|\hat\lambda|$, o sommare $|\hat\lambda|$ a ogni periodo, come se ogni periodo assorbisse la stessa frazione del disequilibrio *iniziale*: ogni periodo assorbe la frazione $|\hat\lambda|$ del disequilibrio *rimasto*, che diminuisce. Un altro errore è fermarsi un periodo prima: dopo ${{a01_02.km|m}}$ periodi l'assorbito è ${{a01_02.cum3|m}}\%$, sotto la quota richiesta. Infine, va dichiarata la convenzione temporale: qui $k$ conta i periodi di aggiustamento a partire da $t$, con il disequilibrio osservato in $t-1$; contare un periodo in più o in meno cambia il risultato di un'unità.

> [!success] Risposta
> Con $\Delta\text{futures}=0$, shock e costante nulli, $z_t=(1+\lambda)\,z_{t-1}$: ogni mese si assorbe la quota $|\hat\lambda|$ del disequilibrio rimasto (convenzione: il disequilibrio $z_{t-1}$ si osserva in $t-1$, il primo aggiustamento è in $t$). Il calcolo è possibile perché $\hat\lambda={{a01_02.lam|m}}$ è negativo e maggiore di $-1$. Passo per passo: in $t$ si assorbe il ${{a01_02.ass1|m}}\%$; in $t+1$ il ${{a01_02.primo|m}}\%$ del ${{a01_02.res1|m}}\%$ rimasto, cioè il ${{a01_02.ass2|m}}\%$ (in totale ${{a01_02.cum2|m}}\%$); in $t+2$ il ${{a01_02.ass3|m}}\%$ (totale ${{a01_02.cum3|m}}\%$); in $t+3$ il ${{a01_02.ass4|m}}\%$ (totale ${{a01_02.cum4|m}}\%$). La quota richiesta, ${{a01_02.q|m}}\%$, è raggiunta dopo $k={{a01_02.k|m}}$ periodi di aggiustamento. Non è $q/|\hat\lambda|$: ogni periodo assorbe la frazione $|\hat\lambda|$ del disequilibrio rimasto, che diminuisce.

![Quota di disequilibrio ancora presente dopo $h$ periodi, $(1+\hat\lambda)^h$: scende sotto ${{a01_02.obiettivo|m}}$ per $h={{a01_02.k|m}}$.]({{a01_02.fig.assorbimento}}){width=85%}

## Soluzione della Domanda 10 — ACF, PACF e scelta di un modello

> [!tip] Richiamo
> Si descrive prima l'ACF, poi la PACF. Una serie stazionaria ha un'ACF che si attenua e rientra nella banda $\pm 1{,}96/\sqrt{T}$, non la persistenza prolungata di una serie con radice unitaria; la figura è compatibile con la stazionarietà ma non è una prova formale. Un AR($p$) ha una PACF che si annulla dopo il ritardo $p$ e un'ACF che decade; un MA($q$) ha un'ACF che si annulla dopo il ritardo $q$ e una PACF che decade. Si sceglie il modello più parsimonioso; spesso non esiste una risposta univoca.

> [!example] Svolgimento
> **Impostazione.** Si guardano i ritardi che escono dalla banda nell'ACF e nella PACF.
>
> **Stazionarietà.** L'ACF si attenua rapidamente: $\hat\rho_1={{a01_02.acf1|m}}$, $\hat\rho_2={{a01_02.acf2|m}}$, poi i valori rientrano nella banda $\pm{{a01_02.banda_acf|m}}$. Non c'è la persistenza di una serie con radice unitaria: la serie può sembrare stazionaria.
>
> **AR o MA.** La PACF ha un solo valore fuori banda, al ritardo 1 ($\hat\phi_{11}={{a01_02.pacf1|m}}$), poi tutti dentro: un AR(1), $x_t=c+\phi\,x_{t-1}+\epsilon_t$, con $\phi\approx\hat\rho_1\approx{{a01_02.phi_ar|m}}$.

> [!warning] Errore tipico
> Scambiare i ruoli di ACF e PACF: una PACF che si annulla dopo il ritardo 1 indica un AR(1), non un MA(1). Un altro errore è leggere un coefficiente negativo come una violazione della stazionarietà: la condizione è $|\phi|<1$, e qui $\phi$ è negativo ma in valore assoluto minore di $1$, quindi l'ACF alterna di segno e si attenua.

> [!success] Risposta
> L'ACF oscilla e si attenua rapidamente, con $\hat\rho_1={{a01_02.acf1|m}}$ e $\hat\rho_2={{a01_02.acf2|m}}$, poi i valori rientrano nella banda $\pm{{a01_02.banda_acf|m}}$ e non mostrano la persistenza di una serie con radice unitaria: la serie può sembrare stazionaria (non è una prova formale). La PACF ha un solo valore fuori banda, al ritardo 1 ($\hat\phi_{11}={{a01_02.pacf1|m}}$), e poi tutti dentro. Una proposta ragionevole è un AR(1), $x_t=c+\phi\,x_{t-1}+\epsilon_t$ con $\phi\approx\hat\rho_1\approx{{a01_02.phi_ar|m}}$, stazionario perché $|\phi|<1$. Un modello MA richiederebbe più ritardi (ACF) e sarebbe meno parsimonioso; spesso non esiste una risposta univoca.
