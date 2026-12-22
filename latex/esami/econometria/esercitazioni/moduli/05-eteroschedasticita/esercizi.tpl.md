<!-- ex e05_01 -->
# Esercizio 1 — Due grafici dei residui *(livello base)*

> [!abstract] Dati
> Per due modelli di regressione lineare semplice, $y=\alpha+\beta_1\,x+\epsilon$, stimati con OLS su $n={{e05_01.n}}$ osservazioni ciascuno, la figura rappresenta i residui $\hat\epsilon$ contro i valori predetti $\hat y$. Il Modello A spiega la spesa per consumi con il reddito, il Modello B la resa di un impianto con l'irraggiamento. I due grafici hanno la stessa scala verticale.

![Residui contro valori predetti: Modello A (a sinistra) e Modello B (a destra).]({{e05_01.fig.residui}}){width=85%}

> [!question] Testo della domanda
> **Domanda 1 *(3 punti)*.** **(a)** Il grafico del Modello A è coerente con l'ipotesi di omoschedasticità? **(b)** Il grafico del Modello B è coerente con l'ipotesi di omoschedasticità? **(c)** Per il Modello A, gli errori standard usuali dell'OLS, calcolati assumendo l'omoschedasticità, sono affidabili per costruire i test $t$? Si motivi la risposta.
<!-- /ex -->

<!-- ex e05_02 -->
# Esercizio 2 — Il test di Breusch-Pagan *(livello base)*

> [!abstract] Dati
> Su $n={{e05_02.n}}$ appartamenti si è stimato il modello
>
> $$\text{prezzo}=\alpha+\beta_1\,\text{sup}+\beta_2\,\text{dist}+\beta_3\,\text{eta}+\epsilon ,$$
>
> dove `prezzo` è in migliaia di euro, `sup` è la superficie in metri quadrati, `dist` la distanza dal centro in chilometri ed `eta` l'età dell'edificio in anni. Le stime OLS sono le seguenti.
>
> {{e05_02.tab.ols}}
>
> Per il test di Breusch-Pagan si è poi stimata la regressione ausiliaria $\hat\epsilon^2=\delta_0+\delta_1\,\text{sup}+\delta_2\,\text{dist}+\delta_3\,\text{eta}+u$, dove la variabile dipendente `res_sq` contiene i quadrati dei residui del modello precedente.
>
> {{e05_02.tab.aus}}
>
> Sotto $H_0:\delta_1=\delta_2=\delta_3=0$ la varianza degli errori non dipende linearmente dai regressori: non c'è eteroschedasticità di questa forma (il programma la chiama «omoschedasticità»). Sotto $H_0$ la statistica $LM=nR^2$, con $R^2$ della regressione ausiliaria, ha distribuzione approssimata $\chi^2_k$, con $k={{e05_02.k}}$ regressori. Il valore critico della $\chi^2_{k}$ al livello del 5\% è ${{e05_02.crit|m}}$.

> [!question] Testo della domanda
> **Domanda 2 *(3 punti)*.** **(a)** Quanto vale la statistica $LM=nR^2$? **(b)** Al livello del 5\%, si decida se rifiutare o non rifiutare $H_0:\delta_1=\delta_2=\delta_3=0$ contro $H_1$: almeno un $\delta_j\neq 0$. **(c)** Per i test $t$ del modello si devono usare gli errori standard robusti? Che cosa aggiunge il risultato del test? Si motivi la risposta.
<!-- /ex -->

<!-- ex e05_03 -->
# Esercizio 3 — Errori standard usuali e robusti *(livello base)*

> [!abstract] Dati
> Su $n={{e05_03.n}}$ case in vendita si è stimato il modello
>
> $$\text{prezzo}=\alpha+\beta_1\,\text{sup}+\beta_2\,\text{giardino}+\beta_3\,\text{camere}+\epsilon ,$$
>
> dove `prezzo` è in migliaia di euro, `sup` è la superficie in metri quadrati, `giardino` l'area del giardino in centinaia di metri quadrati e `camere` il numero di camere. Si riportano le stime OLS con gli errori standard usuali e con gli errori standard robusti all'eteroschedasticità di White (variante HC1).
>
> *Errori standard usuali:*
>
> {{e05_03.tab.ols}}
>
> *Errori standard robusti (HC1):*
>
> {{e05_03.tab.rob}}

> [!question] Testo della domanda
> **Domanda 3 *(3 punti)*.** Si consideri il coefficiente $\beta_2$ di `giardino`. **(a)** Quanto vale il rapporto fra l'errore standard robusto e quello usuale? **(b)** Al livello del 5\%, con gli errori standard usuali, si decida se rifiutare o non rifiutare $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$. **(c)** Al livello del 5\%, con gli errori standard robusti, si decida se rifiutare o non rifiutare $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$. **(d)** I coefficienti stimati cambiano passando dagli errori standard usuali a quelli robusti? Si motivi la risposta. **(e)** Se si eseguisse il test di Breusch-Pagan dopo aver stimato il modello con gli errori standard robusti, il risultato cambierebbe rispetto a quello ottenuto con gli errori standard usuali? Si risponda sì o no.
<!-- /ex -->

<!-- ex e05_04 -->
# Esercizio 4 — Residui al quadrato e valori predetti *(livello intermedio)*

> [!abstract] Dati
> Su $n={{e05_04.n}}$ studenti si è stimato il modello
>
> $$\text{punteggio}=\alpha+\beta_1\,\text{ore}+\beta_2\,\text{media}+\epsilon ,$$
>
> dove `punteggio` è il risultato di una prova, `ore` le ore di studio e `media` la media dei voti precedenti. Le stime OLS sono le seguenti.
>
> {{e05_04.tab.ols}}
>
> La figura qui sotto rappresenta i residui del modello contro i valori predetti. Si è poi stimata la regressione ausiliaria $\hat\epsilon^2=a+b\,\hat y+u$ dei residui al quadrato (`res_sq`) sui valori predetti (`y_pred`).
>
> {{e05_04.tab.aus}}

![Residui contro valori predetti.]({{e05_04.fig.residui}}){width=85%}

> [!question] Testo della domanda
> **Domanda 4 *(3 punti)*.** **(a)** La dispersione dei residui aumenta al crescere dei valori predetti? Si motivi la risposta. **(b)** Al livello del 5\%, si decida se rifiutare o non rifiutare $H_0:b=0$ contro $H_1:b\neq 0$. **(c)** Si interpreti il valore stimato di $\hat\epsilon^2$ come varianza dei residui: qual è la deviazione standard stimata dei residui per un valore predetto $\hat y={{e05_04.y0}}$? **(d)** Per i test $t$ del modello si devono usare gli errori standard robusti? Che cosa aggiunge il test su $b$? Si motivi la risposta.
<!-- /ex -->

<!-- ex e05_05 -->
# Esercizio 5 — Breusch-Pagan e White: due test, due esiti *(livello intermedio)*

> [!abstract] Dati
> Su $n={{e05_05.n}}$ lavoratori si è stimato il modello
>
> $$\text{salario}=\alpha+\beta_1\,\text{istr}+\beta_2\,\text{esper}+\beta_3\,\text{ore}+\beta_4\,\text{anz}+\epsilon ,$$
>
> dove `salario` è il salario orario, `istr` ed `esper` sono gli anni di istruzione e di esperienza, `ore` le ore lavorate a settimana e `anz` l'anzianità aziendale in anni. Si sono eseguiti due test di eteroschedasticità sui residui; nell'output del programma l'ipotesi nulla è scritta «eteroschedasticità non presente». Il test di Breusch-Pagan usa come regressori ausiliari i regressori del modello; il test di White usa anche i loro quadrati e i loro prodotti.
>
> {{e05_05.tab.bp}}
>
> {{e05_05.tab.white}}

> [!question] Testo della domanda
> **Domanda 5 *(3 punti)*.** Al livello del 5\%: **(a)** si decida se rifiutare o non rifiutare l'ipotesi nulla del test di Breusch-Pagan; **(b)** si decida lo stesso con il test di White; **(c)** il fatto che il test di White non rifiuti permette di concludere che il modello è omoschedastico? Si motivi la risposta. **(d)** Alla luce dei due test, si può concludere che nel modello c'è eteroschedasticità? Si motivi la risposta. **(e)** I due test servono a decidere se usare gli errori standard robusti? Si risponda sì o no e si dica a che cosa servono.
<!-- /ex -->

<!-- ex e05_06 -->
# Esercizio 6 — Che cosa resta valido con errori eteroschedastici *(livello intermedio)*

> [!abstract] Dati
> Si simula il modello $y=1+\beta_1\,x+\epsilon$ con $\beta_1={{e05_06.beta|m}}$ (il valore vero), $x\sim N(0,\,1)$ ed errori $\epsilon\mid x\sim N(0,x^2)$: hanno media condizionale nulla, $E[\epsilon\mid x]=0$, ma varianza che dipende da $x$, quindi sono eteroschedastici. Per ciascuna delle numerosità $n$ della tabella si generano ${{e05_06.R}}$ campioni; in ognuno si stima $\beta_1$ con OLS, con l'errore standard usuale e con quello robusto (HC1), e si verifica $H_0:\beta_1={{e05_06.beta|m}}$ (vera) rifiutandola se $|t|>1{,}96$. L'errore di simulazione della media è la deviazione standard delle stime divisa per $\sqrt{ {{e05_06.R}} }$.
>
> {{e05_06.tab.mc}}

> [!question] Testo della domanda
> **Domanda 6 *(3 punti)*.** **(a)** Lo stimatore OLS di $\beta_1$ risulta distorto? Si consideri distorta una media delle stime che dista dal valore vero più di due volte il suo errore di simulazione, per almeno una delle tre numerosità; si motivi la risposta. **(b)** Per $n={{e05_06.n3}}$, quanto vale il rapporto fra la deviazione standard delle stime e la media dell'errore standard usuale? **(c)** Per $n={{e05_06.n3}}$, la frequenza di rifiuto della $H_0$ vera con il $t$ usuale è entro ${{e05_06.tol|m}}$ punti percentuali dal 5\%? Si motivi la risposta. **(d)** Per $n={{e05_06.n3}}$, la frequenza di rifiuto della $H_0$ vera con il $t$ robusto è entro ${{e05_06.tol|m}}$ punti percentuali dal 5\%? Si motivi la risposta.
<!-- /ex -->

<!-- ex e05_07 -->
# Esercizio 7 — Quando gli errori standard robusti sono più piccoli *(livello intermedio)*

> [!abstract] Dati
> Su $n={{e05_07.n}}$ appezzamenti si è stimato il modello
>
> $$\text{resa}=\alpha+\beta_1\,\text{azoto}+\beta_2\,\text{scarto}+\beta_3\,\text{irrig}+\epsilon ,$$
>
> dove `resa` è il raccolto in quintali per ettaro, `azoto` l'azoto distribuito in chilogrammi per ettaro, `scarto` lo scarto della temperatura stagionale dalla sua media in gradi e `irrig` vale 1 se il terreno è irrigato. Si riportano le stime con gli errori standard usuali e con quelli robusti all'eteroschedasticità di White (variante HC1).
>
> *Errori standard usuali:*
>
> {{e05_07.tab.ols}}
>
> *Errori standard robusti (HC1):*
>
> {{e05_07.tab.rob}}

> [!question] Testo della domanda
> **Domanda 7 *(3 punti)*.** Si consideri il coefficiente $\beta_2$ di `scarto`. **(a)** Quanto vale il rapporto fra l'errore standard robusto e quello usuale? **(b)** Al livello del 5\%, con gli errori standard usuali, si decida se rifiutare o non rifiutare $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$. **(c)** Al livello del 5\%, con gli errori standard robusti, si decida se rifiutare o non rifiutare $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$. **(d)** Qual è l'estremo inferiore dell'intervallo di confidenza $\hat\beta_2\pm 1{,}96\,\widehat{\text{se}}$, costruito con l'errore standard robusto?
<!-- /ex -->

<!-- ex e05_08 -->
# Esercizio 8 — Un grafico pulito non basta *(livello appello)*

> [!abstract] Dati
> Su $n={{e05_08.n}}$ imprese si è stimato il modello
>
> $$\text{prod}=\alpha+\beta_1\,\text{capitale}+\beta_2\,\text{formazione}+\beta_3\,\text{anzianita}+\epsilon ,$$
>
> dove `prod` è la produttività del lavoro, `capitale` il capitale per addetto, `formazione` le ore annue di formazione per addetto e `anzianita` l'anzianità media degli addetti in anni. L'output della regressione, con gli errori standard usuali, è riportato di seguito.
>
> {{e05_08.tab.ols}}
>
> Errori standard robusti rispetto all'eteroschedasticità, variante HC1:
>
> {{e05_08.tab.rob}}
>
> Il test di Breusch-Pagan per l'eteroschedasticità ha dato il risultato seguente. La figura qui sotto rappresenta i residui del modello contro i valori predetti.
>
> {{e05_08.tab.bp}}
>
> Salvo diversa indicazione i test sono al livello del 5\%.

![Residui contro valori predetti.]({{e05_08.fig.residui}}){width=85%}

> [!question] Testo della domanda
> **Domanda 8 *(4 punti)*.** Si commentino criticamente il grafico dei residui e il risultato del test di Breusch-Pagan: possiamo escludere la necessità di errori standard robusti? Si motivi la risposta. Con gli errori standard robusti, la variabile `formazione` risulta significativa? Si definisca un opportuno sistema di ipotesi.
> <!-- (a) Il grafico dei residui contro i valori predetti è coerente con l'ipotesi di omoschedasticità? Si risponda sì o no. -->
> <!-- (b) Al livello del 5%, si decida se rifiutare o non rifiutare l'ipotesi nulla del test di Breusch-Pagan. -->
> <!-- (c) Dal grafico si può escludere la necessità di errori standard robusti? Si risponda sì o no. -->
> <!-- (d) Quanto vale il rapporto $t$ robusto del coefficiente $\beta_2$ di formazione? -->
> <!-- (e) Al livello del 5%, con gli errori standard robusti, si decida se rifiutare o non rifiutare $H_0:\beta_2=0$ contro $H_1:\beta_2\neq 0$. -->
<!-- /ex -->

<!-- ex e05_09 -->
# Esercizio 9 — Il test $F$ con errori standard usuali e robusti *(livello appello)*

> [!abstract] Dati
> Su $n={{e05_09.n}}$ imprese si è stimato il modello
>
> $$\text{prod}=\alpha+\beta_1\,\text{capitale}+\beta_2\,\text{formazione}+\beta_3\,\text{ricerca}+\epsilon ,$$
>
> dove `prod` è la produttività del lavoro, `capitale` il capitale per addetto, `formazione` le ore annue di formazione per addetto e `ricerca` la spesa in ricerca e sviluppo per addetto. L'output della regressione, con gli errori standard usuali, è riportato di seguito.
>
> {{e05_09.tab.ols}}
>
> Il test di White per l'eteroschedasticità ha dato il risultato seguente.
>
> {{e05_09.tab.white}}
>
> Per verificare se `formazione` e `ricerca` siano congiuntamente rilevanti si sono eseguiti due test $F$, uno con gli errori standard usuali e uno con gli errori standard robusti (HC1).
>
> {{e05_09.tab.f}}
>
> Salvo diversa indicazione i test sono al livello del 5\%.

> [!question] Testo della domanda
> **Domanda 9 *(4 punti)*.** Si definisca un opportuno sistema di ipotesi per verificare se `formazione` e `ricerca` siano congiuntamente rilevanti per la produttività e si dica a quale dei due test $F$ dare credito e che cosa aggiunge il test di White, motivandone la risposta.
> <!-- (a) Al livello del 5%, si decida se rifiutare o non rifiutare l'ipotesi nulla del test di White. -->
> <!-- (b) Al livello del 5%, si decida se rifiutare o non rifiutare $H_0:\beta_2=\beta_3=0$ con la statistica $F$ usuale. -->
> <!-- (c) Al livello del 5%, si decida se rifiutare o non rifiutare $H_0:\beta_2=\beta_3=0$ con la statistica $F$ robusta. -->
> <!-- (d) La conclusione sul vincolo congiunto cambia usando gli errori standard robusti? Si risponda sì o no. -->
<!-- /ex -->

<!-- ex e05_10 -->
# Esercizio 10 — Eteroschedasticità non è endogeneità *(livello appello)*

> [!abstract] Dati
> Su $n={{e05_10.n}}$ famiglie si è stimato il modello
>
> $$\text{consumo}=\alpha+\beta_1\,\text{reddito}+\beta_2\,\text{ricchezza}+\epsilon ,$$
>
> dove `consumo` è la spesa annua per consumi, `reddito` il reddito annuo e `ricchezza` la ricchezza finanziaria, tutte in migliaia di euro. L'output della regressione, con gli errori standard usuali, è riportato di seguito.
>
> {{e05_10.tab.ols}}
>
> I test di Breusch-Pagan e di White per l'eteroschedasticità hanno dato i risultati seguenti.
>
> {{e05_10.tab.bp}}
>
> {{e05_10.tab.white}}
>
> Salvo diversa indicazione i test sono al livello del 5\%.

> [!question] Testo della domanda
> **Domanda 10 *(4 punti)*.** Si commentino criticamente i risultati dei due test e si dica se possiamo affermare che $E[\epsilon\mid X]\neq 0$, dove $X$ indica tutti i regressori. Gli errori standard robusti all'eteroschedasticità rimedierebbero a un'eventuale distorsione dello stimatore OLS? Si motivi la risposta.
> <!-- (a) Al livello del 5%, si decida se rifiutare o non rifiutare l'ipotesi nulla con il test di White. -->
> <!-- (b) Al livello del 5%, si decida lo stesso con il test di Breusch-Pagan. -->
> <!-- (c) Dal rifiuto dei due test si può concludere che $E[\epsilon\mid X]\neq 0$? Si risponda sì o no. -->
> <!-- (d) Gli errori standard robusti rimediano a un'eventuale distorsione dello stimatore OLS? Si risponda sì o no. -->
<!-- /ex -->

<!-- ex e05_11 -->
# Esercizio 11 — Viaggi, reddito e figli: la regressione dei residui al quadrato *(livello appello)*

> [!abstract] Dati
> Su $n={{e05_11.n}}$ famiglie si è stimato il modello
>
> $$\text{viaggi}=\alpha+\beta_1\,\log(\text{red})+\beta_2\,\text{eta}+\beta_3\,\text{figli}+\beta_4\,\text{citta}+\beta_5\,\bigl(\text{figli}\times\log(\text{red})\bigr)+\epsilon ,$$
>
> dove `viaggi` è la spesa annua per viaggi in centinaia di euro, `red` il reddito annuo in migliaia di euro (nella tabella `l_red` è il suo logaritmo), `eta` l'età del capofamiglia, `figli` vale 1 se in famiglia ci sono figli minorenni e 0 altrimenti, `citta` vale 1 se la famiglia vive in un capoluogo e 0 altrimenti, e `figli_lred` è il prodotto `figli`$\times$`l_red`. Le stime OLS, con errori standard robusti all'eteroschedasticità (variante HC1), sono le seguenti.
>
> {{e05_11.tab.ols}}
>
> Si consideri la regressione
>
> $$\hat\epsilon_i^2=a+b_1\,\log(\text{red}_i)+b_2\,\text{eta}_i+b_3\,\text{figli}_i+b_4\,\text{citta}_i+b_5\,\bigl(\text{figli}_i\times\log(\text{red}_i)\bigr)+u_i ,$$
>
> dove la variabile dipendente `e_sq` contiene i quadrati dei residui del modello precedente, il cui output è riportato di seguito.
>
> {{e05_11.tab.aus}}
>
> Salvo diversa indicazione i test sono al livello del 5\%.

> [!question] Testo della domanda
> **Domanda 11 *(4 punti)*.** Si dica se questo output è coerente con l'ipotesi di omoschedasticità oppure no, motivando la risposta. Il modello è stato stimato con errori standard robusti: con gli errori standard usuali la regressione dei residui al quadrato sarebbe cambiata? Se gli errori standard robusti si usano comunque, a che cosa serve questa analisi, e si potrebbe rinunciare a quegli errori standard se l'output fosse coerente con l'omoschedasticità? Si motivi la risposta.
> <!-- (a) Quanti coefficienti della regressione dei residui al quadrato, costante esclusa, risultano significativamente diversi da zero al livello del 5%? -->
> <!-- (b) Quanto vale il rapporto $t$ di quel coefficiente? -->
> <!-- (c) Al livello del 5%, per quel coefficiente si decida se rifiutare o non rifiutare l'ipotesi che sia nullo, contro l'alternativa bilaterale. -->
> <!-- (d) Con i dati forniti si può calcolare il test congiunto dell'ipotesi che i cinque coefficienti siano tutti nulli (statistica $LM$ o $F$)? Si risponda sì o no. -->
> <!-- (e) L'output è coerente con l'omoschedasticità? Si risponda sì o no. -->
> <!-- (f) Con gli errori standard usuali i residui del modello, e quindi la regressione dei residui al quadrato, cambierebbero? Si risponda sì o no. -->
> <!-- (g) Se nessun coefficiente risultasse significativo, si potrebbe rinunciare agli errori standard robusti? Si risponda sì o no. -->
<!-- /ex -->
