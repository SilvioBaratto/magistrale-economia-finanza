{{testo:a03_01}}

## Soluzione della Domanda 1 — Effetto di un'ora di formazione, con e senza finanziamento

> [!tip] Richiamo
> Con il termine $\beta_3\,(\text{ore}\times\text{fin})$ l'effetto di un'ora di formazione dipende dal finanziamento. Da $\Delta\log(y)=\beta_2\,\Delta\text{ore}+\beta_3\,\Delta(\text{ore}\times\text{fin})$ e da $\Delta(\text{ore}\times\text{fin})=\text{fin}\,\Delta\text{ore}$ si ottiene $\Delta\log(y)=(\beta_2+\beta_3\,\text{fin})\,\Delta\text{ore}$: l'effetto vale $\beta_2$ per le aziende non finanziate ($\text{fin}=0$) e $\beta_2+\beta_3$ per quelle finanziate ($\text{fin}=1$). Con la dipendente in logaritmo la risposta principale è «circa $100\,\beta\,\%$»; il valore esatto $100\,[\exp(\beta)-1]$ va in una Precisazione. Se $\beta_3=0$ il finanziamento non cambia l'effetto di un'ora: lo si verifica con $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$ e il rapporto $t$ confrontato con $1{,}96$.

> [!example] Svolgimento
> **Impostazione.** La prima richiesta valuta l'effetto marginale delle ore per $\text{fin}=1$ e per $\text{fin}=0$; la seconda è un test su $\beta_3$.
>
> **Aziende finanziate.** $100\,(\hat\beta_2+\hat\beta_3)=100\times\bigl({{a03_01.b2|m}}+({{a03_01.b3|m}})\bigr)={{a03_01.eff_fin|m}}\%$.
>
> **Aziende non finanziate.** $100\,\hat\beta_2=100\times({{a03_01.b2|m}})={{a03_01.eff_nofin|m}}\%$.
>
> **Dipendenza dal finanziamento.** $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$. La statistica è $t=\hat\beta_3/\widehat{\text{se}}(\hat\beta_3)={{a03_01.b3|m}}/{{a03_01.s3|m}}={{a03_01.t_b3|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$.

> [!warning] Errore tipico
> Leggere $\hat\beta_2={{a03_01.b2|m}}$ come l'effetto delle ore per tutte le aziende. Con l'interazione $\hat\beta_2$ vale solo per le aziende non finanziate; per quelle finanziate serve $\hat\beta_2+\hat\beta_3$. Un altro errore è dimenticare di moltiplicare per $100$: i coefficienti di un modello con la dipendente in logaritmo sono variazioni relative, non percentuali.

> [!success] Risposta
> L'effetto marginale di un'ora di formazione è $\partial\,\text{E}[\log(\text{scarto})\mid X]/\partial\,\text{ore}=\beta_2+\beta_3\,\text{fin}$: vale $\beta_2+\beta_3$ per le aziende finanziate e $\beta_2$ per le non finanziate. Per un'azienda finanziata un'ora di formazione in più varia il tasso di scarto di circa $100\,(\hat\beta_2+\hat\beta_3)={{a03_01.eff_fin|m}}\%$, per una non finanziata di circa $100\,\hat\beta_2={{a03_01.eff_nofin|m}}\%$, a parità di tutte le altre condizioni. Con $H_0:\beta_3=0$ contro $H_1:\beta_3\neq 0$ si ha $t={{a03_01.t_b3|m}}$, $|t|>1{,}96$: al 5\% si rifiuta $H_0$, quindi l'effetto dell'ora di formazione dipende dal finanziamento. L'intervallo di confidenza al 95\% per $100\,\beta_3$, $[{{a03_01.ic_b3_lo|m}};\,{{a03_01.ic_b3_hi|m}}]$, contiene solo valori negativi: la riduzione dello scarto per ora di formazione è più forte nelle aziende finanziate.
>
> **Precisazione.** I valori esatti $100\,[\exp(\beta)-1]$ sono ${{a03_01.eff_fin_esatto|m}}\%$ per le aziende finanziate e ${{a03_01.eff_nofin_esatto|m}}\%$ per le non finanziate: l'approssimazione $100\,\beta$ è quella normalmente usata e non cambia la conclusione.

![Valori attesi di $\log(\text{scarto})$ al crescere delle ore di formazione: la retta delle aziende finanziate è più ripida, con ${{a03_01.eff_fin|m}}\%$ per ora contro ${{a03_01.eff_nofin|m}}\%$.]({{a03_01.fig.effetto}}){width=85%}

## Soluzione della Domanda 2 — Differenza fra due aziende con finanziamento e ore diversi

> [!tip] Richiamo
> La differenza attesa fra due aziende è la differenza delle medie condizionate. Per A ($\text{fin}=1$, $\text{ore}=h_A$) e B ($\text{fin}=0$, $\text{ore}=h_B$) si ha $(\beta_0+\beta_1+\beta_2h_A+\beta_3h_A)-(\beta_0+\beta_2h_B)=\beta_1+(h_A-h_B)\,\beta_2+h_A\,\beta_3$, una combinazione lineare $\sum_i w_i\beta_i$ con pesi $w=(1,\ h_A-h_B,\ h_A)$. Il suo errore standard richiede le covarianze fra gli stimatori, che la tabella non riporta: gli errori standard individuali non bastano. Dove l'esame non le dà, il test si formula ma non si calcola; qui il testo fornisce direttamente l'errore standard della combinazione e si decide con $t=\text{stima}/\widehat{\text{se}}$ confrontato con $1{,}96$.

> [!example] Svolgimento
> **Impostazione.** Qui $h_A={{a03_01.ore_a|m}}$ e $h_B={{a03_01.ore_b|m}}$, quindi $h_A-h_B={{a03_01.dh|m}}$ e i pesi sono $(1,\ {{a03_01.dh|m}},\ {{a03_01.ore_a|m}})$.
>
> **Differenziale.** $\hat\beta_1+({{a03_01.dh|m}})\,\hat\beta_2+{{a03_01.ore_a|m}}\,\hat\beta_3={{a03_01.b1|m}}+({{a03_01.dh|m}})\times({{a03_01.b2|m}})+{{a03_01.ore_a|m}}\times({{a03_01.b3|m}})={{a03_01.diff|m}}$, cioè circa $100\times({{a03_01.diff|m}})={{a03_01.diff_pct|m}}\%$ in termini di scarto (A meno B).
>
> **Test.** $H_0:\beta_1+({{a03_01.dh|m}})\,\beta_2+{{a03_01.ore_a|m}}\,\beta_3=0$ contro $H_1:\beta_1+({{a03_01.dh|m}})\,\beta_2+{{a03_01.ore_a|m}}\,\beta_3\neq 0$, cioè i valori attesi di $\log(\text{scarto})$ delle due aziende coincidono oppure no. La statistica è $t=\dfrac{ {{a03_01.diff|m}} }{ {{a03_01.se_comb|m}} }={{a03_01.t_diff|m}}$, in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\% per la differenza, in percentuale, $[{{a03_01.ic_lo|m}};\,{{a03_01.ic_hi|m}}]$, che contiene lo zero.

> [!warning] Errore tipico
> Confrontare A e B con il solo $\hat\beta_1$, che è l'effetto del finanziamento a zero ore di formazione, trascurando che le ore sono diverse e che c'è l'interazione. Il peso di $\beta_3$ è $h_A$ e non $h_A-h_B$: il prodotto $\text{ore}\times\text{fin}$ vale $h_A$ per A e $0$ per B. Costruire l'errore standard dai soli tre errori standard individuali darebbe ${{a03_01.se_ing|m}}$ invece di ${{a03_01.se_comb|m}}$: mancano le covarianze, che non si ricavano dalla tabella.

> [!success] Risposta
> Il differenziale atteso è $E[\log(\text{scarto})\mid A]-E[\log(\text{scarto})\mid B]=\beta_1+({{a03_01.dh|m}})\,\beta_2+{{a03_01.ore_a|m}}\,\beta_3$, stimato in ${{a03_01.diff|m}}$, cioè circa ${{a03_01.diff_pct|m}}\%$ (A meno B). Con $H_0:\beta_1+({{a03_01.dh|m}})\,\beta_2+{{a03_01.ore_a|m}}\,\beta_3=0$ contro $H_1$: diverso da zero, $t={{a03_01.diff|m}}/{{a03_01.se_comb|m}}={{a03_01.t_diff|m}}$, $|t|<1{,}96$: al 5\% non si rifiuta $H_0$. I dati sono compatibili con valori attesi di $\log(\text{scarto})$ uguali nelle due aziende, ma il mancato rifiuto non prova che coincidano: l'intervallo $[{{a03_01.ic_lo|m}};\,{{a03_01.ic_hi|m}}]\%$ lascia spazio a differenze di entrambi i segni.
>
> **Precisazione.** Il test riguarda i valori attesi di $\log(\text{scarto})$, non quelli del tasso di scarto: la media di un logaritmo non è il logaritmo della media.

![A sinistra i valori attesi di $\log(\text{scarto})$ con le due aziende, A e B, allo stesso livello; a destra l'intervallo di confidenza al 95\% per la loro differenza, in percentuale: lo zero è dentro l'intervallo.]({{a03_01.fig.profili}}){width=85%}

## Soluzione della Domanda 3 — Un'affermazione sull'effetto di più ore di formazione

> [!tip] Richiamo
> Per un'affermazione su un multiplo di un coefficiente, $k\,\beta$ contro una soglia $q$, il rapporto $t$ è $t=(k\,\hat\beta-q)/(k\,\widehat{\text{se}}(\hat\beta))$. Con la dipendente in logaritmo una variazione $\Delta x=k$ del regressore dà $\Delta\%\,y\approx 100\,\beta\,k$, quindi una riduzione di più del $r\%$ equivale a $k\beta<-r/100$. Con «più di», «almeno», «meno di» il test è unilaterale e l'affermazione va in $H_1$: $H_0:k\beta\geq -r/100$ contro $H_1:k\beta<-r/100$, con il valore critico $1{,}645$ dalla parte sinistra. Per un'azienda non finanziata ($\text{fin}=0$) l'effetto delle ore è $\beta_2$.

> [!example] Svolgimento
> **Impostazione.** Con $k={{a03_01.ore3|m}}$ ore l'affermazione è $H_1:{{a03_01.ore3|m}}\,\beta_2<-{{a03_01.riv3|m}}/100$, cioè $\beta_2<{{a03_01.beta2_riv|m}}$, e l'ipotesi nulla è $H_0:{{a03_01.ore3|m}}\,\beta_2\geq -{{a03_01.riv3|m}}/100$. La stima è $100\times{{a03_01.ore3|m}}\times({{a03_01.b2|m}})={{a03_01.stima3|m}}\%$.
>
> **Statistica.** $t=\dfrac{ {{a03_01.ore3|m}}\times({{a03_01.b2|m}})+{{a03_01.riv3|m}}/100 }{ {{a03_01.ore3|m}}\times{{a03_01.s2|m}} }={{a03_01.t3|m}}$.
>
> **Decisione.** $t<-1{,}645$: al 5\% si rifiuta $H_0$.

> [!warning] Errore tipico
> Mettere l'uguaglianza in $H_1$, per esempio $H_0:{{a03_01.ore3|m}}\,\beta_2<-{{a03_01.riv3|m}}/100$ contro $H_1:{{a03_01.ore3|m}}\,\beta_2\geq -{{a03_01.riv3|m}}/100$: l'uguaglianza sta sempre in $H_0$, perché solo fissando il valore di confine si conosce la distribuzione della statistica. Scrivere invece l'affermazione in $H_0$ con l'uguaglianza, $H_0:{{a03_01.ore3|m}}\,\beta_2\leq -{{a03_01.riv3|m}}/100$ contro $H_1:{{a03_01.ore3|m}}\,\beta_2>-{{a03_01.riv3|m}}/100$, non è un errore se la decisione si legge di conseguenza: non rifiutare quella $H_0$ dice soltanto che i dati non contraddicono l'affermazione, non che la sostengono; la forma usata qui, con l'affermazione in $H_1$, è quella standard. Altri errori: fermarsi alla stima puntuale (${{a03_01.stima3|m}}\%$ è sotto $-{{a03_01.riv3|m}}\%$, ma serve il test, che tiene conto dell'incertezza); usare il valore critico bilaterale $1{,}96$ invece di $1{,}645$; dimenticare il fattore ${{a03_01.ore3|m}}$ confrontando $\hat\beta_2$ con $-{{a03_01.riv3|m}}/100$, o confrontare $\hat\beta_2$ con $-{{a03_01.riv3|m}}$ senza dividere per $100$; dimenticare che $k$ moltiplica anche l'errore standard: $\widehat{\text{se}}(k\hat\beta_2)=k\,\widehat{\text{se}}(\hat\beta_2)$.

> [!success] Risposta
> Sì. Si pone $H_0:{{a03_01.ore3|m}}\,\beta_2\geq -{{a03_01.riv3|m}}/100$ contro $H_1:{{a03_01.ore3|m}}\,\beta_2<-{{a03_01.riv3|m}}/100$, con l'affermazione in $H_1$. La statistica è $t={{a03_01.t3|m}}<-1{,}645$: al 5\% si rifiuta $H_0$ e abbiamo evidenza sufficiente per affermare che, in un'azienda non finanziata, ${{a03_01.ore3|m}}$ ore di formazione in più riducono lo scarto di più del ${{a03_01.riv3|m}}\%$, a parità di tutte le altre condizioni: la stima è di circa ${{a03_01.stima3|m}}\%$.
>
> **Precisazione.** Il valore esatto è $100\,[\exp({{a03_01.ore3|m}}\,\hat\beta_2)-1]={{a03_01.stima3_esatto|m}}\%$. Con la via esatta la soglia sul logaritmo è $\ln(1-{{a03_01.riv3|m}}/100)$, logaritmo naturale: $H_0:{{a03_01.ore3|m}}\,\beta_2\geq\ln(1-{{a03_01.riv3|m}}/100)$ contro $H_1:{{a03_01.ore3|m}}\,\beta_2<\ln(1-{{a03_01.riv3|m}}/100)$ dà $t={{a03_01.t3_esatto|m}}<-1{,}645$: la conclusione non cambia.

![Statistica $t={{a03_01.t3|m}}$ contro la regione di rifiuto del test unilaterale sinistro al 5\%, $t<-1{,}645$: cade nella regione di rifiuto.]({{a03_01.fig.affermazione}}){width=85%}

## Soluzione della Domanda 4 — Che cosa dice il grafico dei residui

> [!tip] Richiamo
> L'omoschedasticità richiede $\text{Var}(\epsilon_i\mid X)=\sigma^2$ uguale per ogni osservazione. I residui sono la proxy osservabile degli errori: nel grafico contro i valori predetti l'omoschedasticità si legge in una fascia orizzontale di ampiezza costante attorno allo zero, mentre un'ampiezza che cresce o diminuisce con $\hat y$ è un indizio di eteroschedasticità. Un grafico non è un test: dà un'indicazione, non una prova, e per decidere servirebbe un test (Breusch-Pagan o White). L'eteroschedasticità riguarda la varianza condizionata, non la media: non implica $\text{E}[\epsilon\mid X]\neq 0$, che sarebbe un problema di endogeneità. Con $\text{E}[\epsilon\mid X]=0$ gli stimatori OLS restano non distorti, ma gli errori standard usuali non sono più corretti e i test $t$ che li usano non sono affidabili.

> [!example] Svolgimento
> **Impostazione.** Si guarda l'ampiezza verticale dei residui al variare di $\hat y$, non la loro posizione: la media complessiva dei residui è zero per costruzione (con la costante), mentre un andamento sistematico della posizione segnalerebbe non linearità.
>
> **Che cosa si può concludere dal grafico.** I residui sono poco dispersi per i valori predetti piccoli e sempre più dispersi al crescere di $\hat y$: è una forma a ventaglio. La varianza non sembra costante, quindi il grafico suggerisce eteroschedasticità; da solo però non la dimostra.
>
> **Eteroschedasticità ed $\text{E}[\epsilon\mid X]$.** No: l'eteroschedasticità riguarda $\text{Var}(\epsilon\mid X)$, e nulla nel grafico dice che la media condizionata dell'errore sia diversa da zero.
>
> **Ruolo degli errori standard robusti.** Gli errori standard robusti (HC1), usati nelle tabelle, sono validi sia con varianza costante sia con varianza non costante: si usano sempre, qualunque cosa suggerisca il grafico, e il ventaglio conferma soltanto che quelli usuali, calcolati assumendo l'omoschedasticità, qui sarebbero sbagliati. Cambiano errori standard, rapporti $t$ e p-value; coefficienti stimati e residui restano gli stessi.

> [!warning] Errore tipico
> Leggere nel ventaglio un problema di endogeneità: eteroschedasticità ed $\text{E}[\epsilon\mid X]\neq 0$ sono questioni diverse. Un altro errore è guardare la posizione dei residui invece della loro ampiezza, oppure ritenere il grafico una prova: è una lettura a occhio, che va confermata con un test.

> [!success] Risposta
> I residui sono sempre più dispersi al crescere dei valori predetti (ventaglio): la varianza non sembra costante e il grafico è un indizio di eteroschedasticità, non una prova, perché un grafico non è un test. L'eteroschedasticità non implica $\text{E}[\epsilon\mid X]\neq 0$: riguarda $\text{Var}(\epsilon\mid X)$ e lascia gli OLS non distorti. Gli errori standard robusti (HC1) si usano sempre: valgono con varianza costante o no e rendono affidabili i test $t$, mentre quelli usuali qui non lo sarebbero; i coefficienti non cambiano.

## Soluzione della Domanda 5 — Il Modello 1 omette la dimensione aziendale?

> [!tip] Richiamo
> Se il modello completo ha il regressore omesso $z$ con coefficiente $\beta_z$ e si stima il modello senza di esso, la stima di ogni altro coefficiente cambia di $\tilde\beta_j=\hat\beta_j+\hat\beta_z\,\hat\delta_j$, dove $\hat\delta_j$ è il coefficiente di $x_j$ nella regressione di $z$ sui regressori inclusi: nel campione è un'identità esatta. C'è distorsione da variabile omessa su $\beta_j$ soltanto se valgono **entrambe** le condizioni: $z$ conta ($\beta_z\neq 0$) e $z$ è correlata con $x_j$ ($\delta_j\neq 0$). Il segno della distorsione è quello del prodotto $\beta_z\,\delta_j$.

> [!example] Svolgimento
> **Impostazione.** Si confrontano le stime di $\beta_2$ nei due modelli e si usa la regressione ausiliaria per capire da dove viene la differenza.
>
> **Entità.** $100\,(\tilde\beta_2-\hat\beta_2)=100\times\bigl(({{a03_01.b2_m1|m}})-({{a03_01.b2_m2|m}})\bigr)={{a03_01.cambio|m}}$ punti percentuali per ora.
>
> **La variabile omessa conta.** Nel Modello 2, per $H_0:\beta_4=0$ contro $H_1:\beta_4\neq 0$, il rapporto $t$ vale ${{a03_01.t_lv|m}}$, in valore assoluto maggiore di $1{,}96$: al 5\% si rifiuta $H_0$, la dimensione aziendale conta.
>
> **È correlata con le ore.** Nella regressione ausiliaria $\hat\delta_2={{a03_01.delta|m}}$ con $t={{a03_01.t_delta|m}}$, in valore assoluto maggiore di $1{,}96$: `l_vendite` è correlata con `ore`.
>
> **Segno.** Valgono entrambe le condizioni, quindi la stima di $\beta_2$ nel Modello 1 è distorta. Come verifica, $100\,\hat\beta_4\,\hat\delta_2=100\times({{a03_01.b_lv|m}})\times{{a03_01.delta|m}}={{a03_01.prodotto|m}}$ punti percentuali, uguale alla differenza appena calcolata: il prodotto è negativo perché $\hat\beta_4<0$ e $\hat\delta_2>0$.

> [!warning] Errore tipico
> Concludere per la distorsione solo perché la stima cambia, senza controllare che la variabile omessa sia rilevante nel modello completo e correlata con il regressore in esame. Oppure presentare il Modello 2 come privo di distorsione: potrebbero mancare altre variabili.

> [!success] Risposta
> Sì: il Modello 1 soffre di distorsione da variabile omessa dovuta a `l_vendite`. Con $H_0:\beta_4=0$ contro $H_1:\beta_4\neq 0$ si ha $t={{a03_01.t_lv|m}}$, $|t|>1{,}96$: al 5\% si rifiuta $H_0$, la variabile conta; nell'ausiliaria $\hat\delta_2={{a03_01.delta|m}}$ ($t={{a03_01.t_delta|m}}$) è significativo, quindi `l_vendite` è correlata con `ore`. L'entità è $100\,(\tilde\beta_2-\hat\beta_2)={{a03_01.cambio|m}}$ punti percentuali, pari a $100\,\hat\beta_4\hat\delta_2$, di segno negativo: il Modello 1 attribuisce alle ore un effetto più negativo (${{a03_01.eff_nofin|m}}\%$ per ora) di quello del Modello 2 (${{a03_01.ore_m2|m}}\%$), che in parte è della dimensione aziendale. Il Modello 2 non esclude che manchino altre variabili.

![Coefficiente di `ore`, con intervallo al 95\%: senza vendite (Modello 1) e con vendite (Modello 2).]({{a03_01.fig.confronto}}){width=85%}

## Soluzione della Domanda 6 — Una giornata di formazione in punti di scarto

> [!tip] Richiamo
> Per $\text{fin}=0$ la variazione di $\log(\text{scarto})$ dovuta a $\Delta\text{ore}$ ore è $\beta_2\,\Delta\text{ore}$. Il coefficiente è una variazione relativa per ora; per esprimere l'effetto in punti di scarto (pezzi difettosi su 100) lo si moltiplica per il livello di partenza, $\Delta\text{scarto}\approx\text{scarto}_0\,\beta_2\,\Delta\text{ore}$. Una giornata vale ${{a03_01.giornata|m}}$ ore, quindi $\Delta\text{ore}={{a03_01.giornata|m}}$. «Riduca di $q$ punti» è un'affermazione puntuale, quindi bilaterale con il valore in $H_0$: $H_0:\text{scarto}_0\,\Delta\text{ore}\,\beta_2=-q$ e $t=(\text{stima}+q)/\widehat{\text{se}}$ con la stima e l'errore standard nella stessa unità.

> [!example] Svolgimento
> **Impostazione.** Il coefficiente è per ora e in termini relativi, l'affermazione è per giornata e in punti: bisogna convertire entrambe le unità, con il fattore ${{a03_01.giornata|m}}\times{{a03_01.s0|m}}$.
>
> **Stima.** Nel Modello 2, $\hat\beta_2={{a03_01.b2p|m}}$ e $\Delta\widehat{\text{scarto}}\approx{{a03_01.s0|m}}\times{{a03_01.giornata|m}}\times({{a03_01.b2p|m}})={{a03_01.eff6|m}}$ punti.
>
> **Test.** $H_0:{{a03_01.giornata|m}}\times{{a03_01.s0|m}}\times\beta_2=-{{a03_01.c6|m}}$ (cioè $\beta_2={{a03_01.beta6_riv|m}}$) contro $H_1:{{a03_01.giornata|m}}\times{{a03_01.s0|m}}\times\beta_2\neq -{{a03_01.c6|m}}$. L'errore standard in punti è ${{a03_01.giornata|m}}\times{{a03_01.s0|m}}\times{{a03_01.s2p|m}}={{a03_01.se6|m}}$ e
> $$t=\frac{ {{a03_01.eff6|m}}-(-{{a03_01.c6|m}}) }{ {{a03_01.se6|m}} }={{a03_01.t6|m}},$$
> in valore assoluto minore di $1{,}96$: al 5\% non si rifiuta $H_0$.

> [!warning] Errore tipico
> Trascurare le unità. Tradurre l'affermazione come se fosse per ora anziché per giornata porta a un rapporto $t$ di circa ${{a03_01.t6_ora|m}}$ e a rifiutare a torto $H_0$; confrontare direttamente $\hat\beta_2$ con $-{{a03_01.c6|m}}$ sbaglierebbe ancora di più. Il coefficiente è una variazione relativa per ora, l'affermazione è una variazione in punti per giornata.

> [!success] Risposta
> Con $\Delta\text{scarto}\approx\text{scarto}\times\Delta\log(\text{scarto})$ lo scarto varia di circa ${{a03_01.s0|m}}\times{{a03_01.giornata|m}}\times\hat\beta_2={{a03_01.eff6|m}}$ punti per una giornata di formazione in più, cioè diminuisce, a parità di tutte le altre condizioni. Con $H_0:{{a03_01.s0|m}}\times{{a03_01.giornata|m}}\times\beta_2=-{{a03_01.c6|m}}$ contro $H_1$: diverso da $-{{a03_01.c6|m}}$, $t=({{a03_01.eff6|m}}+{{a03_01.c6|m}})/{{a03_01.se6|m}}={{a03_01.t6|m}}$, $|t|<1{,}96$: al 5\% non si rifiuta $H_0$. Lo stesso dice l'intervallo di confidenza al 95\% per la variazione in punti, ${{a03_01.eff6|m}}\pm1{,}96\times{{a03_01.se6|m}}=[{{a03_01.ic6_lo|m}};\,{{a03_01.ic6_hi|m}}]$, che contiene $-{{a03_01.c6|m}}$: l'affermazione del consulente è compatibile con i dati, ma il mancato rifiuto non prova che la riduzione sia proprio di ${{a03_01.c6|m}}$ punti.
>
> **Precisazione.** Con la formula esatta ${{a03_01.s0|m}}\,[\exp({{a03_01.giornata|m}}\,\hat\beta_2)-1]={{a03_01.eff6_esatto|m}}$ punti e la conclusione non cambia.

![Intervallo di confidenza al 95\% per la variazione attesa dello scarto dovuta a una giornata di formazione, in punti: il valore sostenuto, $-{{a03_01.c6|m}}$, è dentro l'intervallo.]({{a03_01.fig.giornata}}){width=85%}

{{testo:a03_02}}

## Soluzione della Domanda 7 — La regressione di Dickey-Fuller adatta alle due serie

> [!tip] Richiamo
> La componente deterministica del test di Dickey-Fuller si sceglie dal grafico. Per la regola pratica delle slide, se la serie non evidenzia un andamento tendenziale netto basta la costante; se evidenzia un andamento tendenziale lineare si usano costante e trend, perché sotto $H_0$ il trend è il drift del random walk e sotto $H_1$ la serie è stazionaria attorno a una retta. Il trend va messo solo se una retta descrive tutto il campione, cioè se la componente tendenziale è netta e persistente per tutto il periodo: se la serie sale e poi scende non c'è un trend unico e si usa la sola costante, anche se il test con il trend rifiuterebbe. La costante si toglie solo se si pensa che la serie abbia media zero. Se $y_t$ è un AR($p$), $y_t=\varphi_0+\varphi_1y_{t-1}+\dots+\varphi_py_{t-p}+\epsilon_t$, la regressione aumentata ha $p-1$ ritardi della differenza: $\Delta y_t=\mu+\theta\,t+\delta\,y_{t-1}+\sum_{j=1}^{p-1}\psi_j\,\Delta y_{t-j}+\epsilon_t$, con $\delta=(\varphi_1+\dots+\varphi_p)-1$. Il sistema d'ipotesi è $H_0:\delta=0$ (la somma dei coefficienti autoregressivi è $1$: radice unitaria, serie non stazionaria) contro $H_1:\delta<0$ (serie stazionaria). Il test è unilaterale a sinistra e la statistica $t$ non segue né la normale né la $t$ di Student: si usa il valore critico dato dal testo, ${{a03_02.cv_c|m}}$ con la sola costante e ${{a03_02.cv_t|m}}$ con costante e trend.

> [!example] Svolgimento
> **Impostazione.** Si sceglie la componente deterministica dal grafico, si conta il numero di ritardi dall'ordine $p$ e si sceglie il valore critico della regressione scelta.
>
> **Specificazione.** Entrambe le serie salgono in modo netto lungo tutto il campione, con una pendenza media costante: c'è un andamento tendenziale lineare, quindi per la regola pratica delle slide la regressione contiene costante e trend. Con $p={{a03_02.p|m}}$ servono $p-1={{a03_02.ritardi|m}}$ ritardi della differenza, per ciascuna serie $y$ ($\text{pil\_a}$ e $\text{pil\_b}$): $\Delta y_t=\mu+\theta\,t+\delta\,y_{t-1}+\psi_1\,\Delta y_{t-1}+\psi_2\,\Delta y_{t-2}+\epsilon_t$, con $\delta=(\varphi_1+\varphi_2+\varphi_3)-1$. I coefficienti sono la costante, il trend, il livello ritardato e i ${{a03_02.ritardi|m}}$ ritardi: $3+(p-1)=3+({{a03_02.p|m}}-1)={{a03_02.n_coef|m}}$.
>
> **Valore critico.** La regressione include costante e trend, quindi il valore critico è ${{a03_02.crit|m}}$. Il test è unilaterale a sinistra: si rifiuta $H_0$ soltanto se la statistica cade a sinistra di questo valore.

> [!warning] Errore tipico
> Omettere il trend: se la serie è stazionaria attorno a una retta, un test con la sola costante tende a non rifiutare la radice unitaria. Un errore collegato è usare il valore critico ${{a03_02.cv_c|m}}$ della sola costante con una regressione che contiene anche il trend, e contare i ritardi come $p$ invece che $p-1$. Un altro errore è usare $1{,}96$ o confrontare i valori assoluti: sotto $H_0$ non vale il teorema del limite centrale, la statistica $t$ non è gaussiana e il test è unilaterale a sinistra. Infine, il trabocchetto segnalato dal docente: mescolare le parametrizzazioni. Nella regressione in differenze si verifica $H_0:\delta=0$ contro $H_1:\delta<0$; scritta in livelli, $y_t=\mu+\theta\,t+\rho\,y_{t-1}+\dots+\epsilon_t$ con $\rho=\delta+1$, si verifica $H_0:\rho=1$ contro $H_1:\rho<1$. Scrivere $\delta=1$ nella prima o $\rho=0$ nella seconda costa punti.

> [!success] Risposta
> Il grafico mostra un andamento tendenziale lineare netto in entrambe le serie: per la regola pratica delle slide si stima, per ciascuna serie, $\Delta y_t=\mu+\theta\,t+\delta\,y_{t-1}+\psi_1\,\Delta y_{t-1}+\psi_2\,\Delta y_{t-2}+\epsilon_t$, con $p-1={{a03_02.ritardi|m}}$ ritardi della differenza per l'AR(${{a03_02.p|m}}$), $\delta=(\varphi_1+\varphi_2+\varphi_3)-1$ e ${{a03_02.n_coef|m}}$ coefficienti. Si pone $H_0:\delta=0$ (radice unitaria, serie non stazionaria) contro $H_1:\delta<0$ (serie stazionaria attorno al trend). Il test è unilaterale a sinistra e la statistica va confrontata con ${{a03_02.crit|m}}$ (costante e trend), non con ${{a03_02.cv_c|m}}$: si rifiuta $H_0$ se $t<{{a03_02.crit|m}}$.
>
> **Precisazione.** Il trend si mette perché una retta descrive l'andamento di tutto il campione; se le serie salissero e poi scendessero basterebbe la costante. Nel dubbio si fanno entrambi i test: con la sola costante il valore critico sarebbe ${{a03_02.cv_c|m}}$, e la Domanda 8 mostra che la decisione non cambia.

![Le due serie con la retta di trend (tratteggiata) che la regressione di Dickey-Fuller deve contenere.]({{a03_02.fig.trend}}){width=85%}

## Soluzione della Domanda 8 — Le serie sono cointegrate?

> [!tip] Richiamo
> Il test di Dickey-Fuller ha $H_0:\delta=0$ (radice unitaria) e si rifiuta se $t$ è minore del valore critico (qui ${{a03_02.crit|m}}$). Un valore significativamente negativo dà evidenza a favore della stazionarietà; se non si rifiuta, i dati sono compatibili con una radice unitaria, ma il mancato rifiuto non la dimostra. Si parla di cointegrazione se le serie sono non stazionarie e i residui della relazione di lungo periodo $y_t-\hat\alpha-\hat\beta x_t$ sono stazionari: il test di Engle-Granger ha $H_0$ di assenza di cointegrazione (residui con radice unitaria) e si rifiuta se il p-value è minore di $0{,}05$. A rigore l'ordine di integrazione si stabilisce con l'ADF sulle differenze prime; se il testo non la dà, una serie per cui non si rifiuta la radice unitaria si tratta come un random walk, cioè $I(1)$.

> [!example] Svolgimento
> **Impostazione.** Si guardano le due statistiche ADF, poi il p-value di Engle-Granger.
>
> **`pil_a`.** $t={{a03_02.t_a|m}}>{{a03_02.crit|m}}$, dalla parte di $H_0$: al 5\% non si rifiuta $H_0$. I dati sono compatibili con una radice unitaria, ma il mancato rifiuto non la dimostra. Anche con il valore critico ${{a03_02.cv_c|m}}$ della sola costante la conclusione è la stessa.
>
> **`pil_b`.** $t={{a03_02.t_b|m}}>{{a03_02.crit|m}}$: al 5\% non si rifiuta $H_0$, con la stessa lettura e con la stessa riserva.
>
> **Engle-Granger.** $H_0$: assenza di cointegrazione. Il p-value è ${{a03_02.p_eg|m}}<0{,}05$: al 5\% si rifiuta $H_0$, i residui della relazione di lungo periodo sono stazionari.
>
> **Cointegrazione.** Le due serie si trattano come non stazionarie e i residui di lungo periodo sono stazionari: il test fornisce evidenza a favore della cointegrazione.

> [!warning] Errore tipico
> Confrontare le statistiche ADF con $\pm 1{,}96$, che vale per i test sui coefficienti e non per la radice unitaria, perché sotto $H_0$ la statistica $t$ non è gaussiana. Un altro errore è leggere il p-value di Engle-Granger al contrario: qui rifiutare $H_0$ è la conclusione favorevole alla cointegrazione. Infine, concludere per la cointegrazione dal solo p-value di Engle-Granger: servono due ingredienti, le serie singolarmente non stazionarie e una loro combinazione stazionaria, perché anche una combinazione di serie stazionarie è stazionaria.

> [!success] Risposta
> Per `pil_a` e per `pil_b` le statistiche ${{a03_02.t_a|m}}$ e ${{a03_02.t_b|m}}$ sono maggiori di ${{a03_02.crit|m}}$ (e anche di ${{a03_02.cv_c|m}}$): al 5\% non si rifiuta $H_0:\delta=0$. I dati non sono in grado di rifiutare il random walk: le due serie si trattano come non stazionarie e, poiché il testo non dà l'ADF sulle differenze prime, come $I(1)$; il mancato rifiuto, però, non dimostra la radice unitaria. Per Engle-Granger, con $H_0$ di assenza di cointegrazione (residui con radice unitaria), il p-value ${{a03_02.p_eg|m}}$ è minore di $0{,}05$: al 5\% si rifiuta $H_0$, i residui della relazione di lungo periodo sono stazionari. Sì, si può parlare di cointegrazione fra `pil_a` e `pil_b`: ci sono entrambi gli ingredienti, le serie singolarmente non stazionarie e una loro combinazione lineare stazionaria.
>
> **Precisazione.** Il test sui residui stimati richiede valori critici propri di Engle-Granger, diversi da quelli di Dickey-Fuller: qui si decide con il p-value dato dal testo.

![Le due statistiche ADF contro i valori critici (a sinistra) e il p-value di Engle-Granger contro la soglia del 5\% (a destra).]({{a03_02.fig.test}}){width=85%}

## Soluzione della Domanda 9 — I residui dell'ECM chiedono più dinamica di breve periodo

> [!tip] Richiamo
> Un modello a correzione dell'errore è bilanciato se tutte le variabili hanno lo stesso ordine di integrazione: $\Delta y_t$, $\Delta x_t$ ed $\text{ecm}_{t-1}$ sono $I(0)$ quando le serie sono $I(1)$ e cointegrate. Ha un meccanismo di correzione se $\hat\lambda$ è negativo e maggiore di $-1$ (ogni periodo si corregge la quota $|\lambda|$ del disequilibrio rimasto) ed è significativo; con $\hat\lambda>0$ il disequilibrio non si riassorbe e non si tratta più di una relazione di cointegrazione. I residui devono essere incorrelati: se l'autocorrelazione è concentrata nei primi ritardi (ACF e PACF fuori dalle bande $\pm1{,}96/\sqrt{n}$ solo al primo ritardo, poi dentro) manca dinamica di breve periodo e si aggiungono ritardi di $\Delta y$ e di $\Delta x$. La relazione di lungo periodo va rivista soltanto se la cointegrazione non regge o se l'ACF decade lentamente come in una radice unitaria. Il correlogramma è un'indicazione, non un test.

> [!example] Svolgimento
> **Impostazione.** Si controlla la specificazione del modello, poi si legge la figura.
>
> **Bilanciamento.** Per la Domanda 8 le serie si trattano come $I(1)$ e sono cointegrate, quindi $\text{ecm}_{t-1}$ è $I(0)$ come $\Delta\text{pil\_a}$ e $\Delta\text{pil\_b}$: il modello è bilanciato. Il meccanismo di correzione c'è: $\hat\lambda={{a03_02.lam|m}}$ è negativo e maggiore di $-1$, con $t={{a03_02.t_lam|m}}$, in valore assoluto maggiore di $1{,}96$. Con residui autocorrelati, però, quest'ultima significatività va riverificata dopo la ri-specificazione.
>
> **Lettura del correlogramma.** La banda è $\pm1{,}96/\sqrt{n}=\pm1{,}96/\sqrt{ {{a03_02.n_ecm|m}} }=\pm{{a03_02.banda|m}}$. Il primo ritardo dell'ACF vale circa ${{a03_02.rho1|m}}$ ed è fuori dalla banda: i ritardi dell'ACF fuori dalle bande sono ${{a03_02.fuori|m}}$ su $12$.
>
> **Breve periodo.** ACF e PACF hanno il valore più alto al primo ritardo e dal secondo ritardo in poi restano dentro le bande: l'autocorrelazione è di basso ordine. Manca dinamica di breve periodo, e si aggiungono $\Delta\text{pil\_a}_{t-1}$ e $\Delta\text{pil\_b}_{t-1}$.
>
> **Lungo periodo.** Il p-value di Engle-Granger ${{a03_02.p_eg|m}}$ è minore di $0{,}05$ e $\hat\lambda$ è negativo; l'ACF non decade lentamente. La relazione di lungo periodo regge.

> [!warning] Errore tipico
> Dedurre dalla significatività di $\hat\lambda$ che il modello sia ben specificato: i residui autocorrelati chiedono comunque più dinamica di breve periodo. Un altro errore è rispondere che va rivista la relazione di lungo periodo ogni volta che il correlogramma dei residui non è pulito: serve un'ACF che decade lentamente, non una struttura nei primi ritardi.

> [!success] Risposta
> Il modello è bilanciato: le serie si trattano come $I(1)$ e sono cointegrate (Domanda 8), quindi $\text{ecm}_{t-1}$ è $I(0)$ come $\Delta\text{pil\_a}$ e $\Delta\text{pil\_b}$, e $\hat\lambda={{a03_02.lam|m}}$ è negativo, maggiore di $-1$ e significativo ($t={{a03_02.t_lam|m}}$). Nel correlogramma solo il primo ritardo di ACF e PACF esce dalle bande $\pm{{a03_02.banda|m}}$ (circa ${{a03_02.rho1|m}}$) e dal secondo ritardo in poi le barre restano dentro: i residui sono autocorrelati a basso ordine, quindi occorre ri-specificare la dinamica di breve periodo, per esempio aggiungendo ritardi di $\Delta\text{pil\_a}$ e $\Delta\text{pil\_b}$. Non occorre rivedere il lungo periodo: la cointegrazione regge e l'ACF non decade lentamente. Il correlogramma è un'indicazione, non un test.

![Ogni residuo dell'ECM contro il precedente: la pendenza della retta, circa ${{a03_02.rho1|m}}$, è la prima autocorrelazione che esce dalla banda.]({{a03_02.fig.ritardo}}){width=85%}

## Soluzione della Domanda 10 — Dopo un disequilibrio positivo

> [!tip] Richiamo
> Nel modello $\Delta y_t=\gamma_0+\gamma_1\Delta x_t+\lambda\,\text{ecm}_{t-1}+\epsilon_t$ la variazione attesa di $y$ in $t+1$ è $\gamma_0+\gamma_1\Delta x_{t+1}+\lambda\,\text{ecm}_t$: il disequilibrio osservato in $t$ agisce nell'equazione di $t+1$. A parità di $\Delta x_{t+1}$ e con shock nullo, la differenza rispetto al caso $\text{ecm}_t=0$ è $\lambda\,\text{ecm}_t$: con $\lambda<0$ un disequilibrio positivo ($y$ sopra la relazione di lungo periodo) riduce la crescita, uno negativo la aumenta. Con $\Delta x_{t+1}=0$, costante e shock nulli, $\text{ecm}_{t+1}=(1+\lambda)\,\text{ecm}_t$: nel periodo $t+1$ si assorbe la quota $-\lambda$ del disequilibrio.

> [!example] Svolgimento
> **Impostazione.** Si usa il segno di $\hat\lambda\,\text{ecm}_t$.
>
> **Direzione.** $\hat\lambda\,\text{ecm}_t=({{a03_02.lam|m}})\times{{a03_02.d|m}}$ è negativo: la variazione attesa di `pil_a` è inferiore a quella con $\text{ecm}_t=0$, quindi la crescita è più lenta.
>
> **Entità.** $\hat\lambda\,\text{ecm}_t=({{a03_02.lam|m}})\times{{a03_02.d|m}}={{a03_02.delta|m}}$ punti.
>
> **Quota assorbita.** La quota assorbita in $t+1$ è $-100\,\hat\lambda=-100\times({{a03_02.lam|m}})={{a03_02.quota|m}}\%$: resta la frazione $1+\hat\lambda={{a03_02.resto|m}}$ del disequilibrio.

> [!warning] Errore tipico
> Dedurre dal disequilibrio positivo che `pil_a` cresca più in fretta: il segno negativo di $\hat\lambda$ lo inverte, e `pil_a` torna verso la relazione di lungo periodo crescendo più lentamente. Un altro errore è leggere $\hat\lambda$ come variazione in punti percentuali anziché come frazione del disequilibrio assorbita in ogni periodo.

> [!success] Risposta
> Ci si aspetta una crescita di `pil_a` più lenta. Con $\text{ecm}_t={{a03_02.d|m}}>0$ e $\hat\lambda={{a03_02.lam|m}}<0$ il termine $\hat\lambda\,\text{ecm}_t={{a03_02.delta|m}}$ punti si somma alla variazione attesa di `pil_a` in $t+1$, a parità di $\Delta\text{pil\_b}_{t+1}$ e con shock nullo: `pil_a`, sopra la relazione di lungo periodo, torna verso l'equilibrio crescendo meno. Con costante, $\Delta\text{pil\_b}_{t+1}$ e shock posti a zero, il disequilibrio osservato in $t$ viene assorbito in $t+1$ nella quota $-\hat\lambda$, cioè circa il ${{a03_02.quota|m}}\%$.

![Effetto del disequilibrio sulla variazione attesa di `pil_a`: la retta $\hat\lambda\,\text{ecm}_t$ ha pendenza negativa; per $\text{ecm}_t={{a03_02.d|m}}$ vale ${{a03_02.delta|m}}$.]({{a03_02.fig.effetto}}){width=85%}
