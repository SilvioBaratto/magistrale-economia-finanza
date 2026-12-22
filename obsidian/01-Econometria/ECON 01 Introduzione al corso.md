---
title: "Econometria — Introduzione al corso"
tags:
  - corso/econometria
  - tipo/lezione
corso: "[[Econometria]]"
source: "ECON_Teoria_01_Introduzione-al-corso.pdf"
pages: 32
text_layer: true
verified: true
generated: 2026-07-10
---

## Informazioni generali sul corso

L'impostazione è intuitiva più che tecnica e privilegia l'interpretazione economica: interessa soprattutto ciò che non si deve fare, per riconoscere un modello inadeguato, più che l'esecuzione dei calcoli. La scelta del modello e delle variabili conta più della metodologia con cui si eseguono poi i calcoli.

**Programma**
- Regressione con dati cross section: modello semplice e multiplo, ipotesi e intervalli di confidenza, omoschedasticità ed eteroschedasticità.
- Serie storiche: modelli dinamici, stazionarietà, modelli autoregressivi e a media mobile, regressioni spurie e test di stazionarietà, cointegrazione (approccio di Engle-Granger) e modelli a correzione d'equilibrio.

Le applicazioni con Gretl comprendono anche l'interpretazione: il riscalamento delle variabili con trasformazioni come il logaritmo, gli effetti marginali e la diagnosi della quasi collinearità con il *variance inflation factor* (VIF). La collinearità esatta blocca il software, mentre quella quasi esatta non è facile da riconoscere: se sfugge, si crede che il modello dia risultati corretti.

Testo di riferimento: C. Hill, W. E. Griffiths e G. C. Lim, *Principi di econometria*, Zanichelli, 2013 (regressione nei capitoli 2-8, serie storiche nei capitoli 9, 10 e 12).

## Cos'è l'econometria?

> [!abstract] Definizione
> Non esiste una definizione unica di **econometria**: una formulazione possibile è un insieme di tecniche statistiche che hanno lo scopo di:
> - definire e misurare relazioni causali tra variabili economiche;
> - validare la credibilità di modelli economici teorici;
> - fare previsioni.

Per la sola previsione la relazione logica tra le variabili non conta. Per capire perché una variabile si muove, e decidere come intervenire, bisogna invece individuarne i driver, e la sola associazione statistica non basta: l'attenzione va a questo secondo scopo.

L'econometria è una disciplina ibrida: il confine con l'economia non è netto, quello con la statistica sì. La separa dalla statistica un'ipotesi aggiuntiva con un'importante implicazione economica, l'**ipotesi di esogeneità**: assenza di correlazione tra l'errore del modello, non osservato, e le variabili esplicative. Se il modello non rispetta i principi dell'economia, le stime sono sistematicamente distorte: misurano l'effetto della politica sommato a un disturbo non eliminabile, e più osservazioni rendono solo più precisa la stima sbagliata.

## Causalità: definizione e criteri

> [!abstract] Definizione
> Un legame causale $X \to Y$ specifica che $X$ è una variabile esplicativa che ha impatto su $Y$: la dipendenza non è simmetrica, cioè $Y$ non causa $X$.
>
> Si può parlare di **causalità** se i tre criteri seguenti valgono **contemporaneamente**:
> 1. **Associazione tra le variabili.**
> 2. **Un ordine logico/temporale**: la causa precede l'effetto (prima si implementa una politica, poi se ne misura l'impatto). Variabili come sesso, razza o età non possono essere conseguenza di una decisione, quindi per loro si esclude la causalità inversa. Questo però non basta a dire che causano $Y$: un coefficiente significativo può dipendere da variabili omesse correlate con esse (per un differenziale salariale di genere, per esempio, settore, professione e ore lavorate). In altri casi non è facile distinguere causa ed effetto, e può esserci **causalità inversa**.
> 3. **L'esclusione di spiegazioni alternative.**

Il primo criterio è statistico: per variabili quantitative richiede una correlazione statisticamente significativa. Senza una relazione statistica, una variazione di $x$ non avrebbe alcun impatto su $y$ e il problema non si porrebbe. La correlazione è però simmetrica: segnala un legame, non la sua direzione né che sia logico. Servono un legame logico, con una variabile che precede l'altra nel tempo e nella logica, e una spiegazione del legame statistico, che deve essere unica: una plausibile non basta.

## Esempio: consumo di caffè e probabilità d'infarto

> [!example] Esempio
> Alcuni studi trovano un'associazione positiva tra consumo di caffè ($X$) e probabilità di infarto ($Y$), con un possibile link causale: il caffè alza la pressione, fattore di rischio. Altri studi, controllando per fattori come lavoro e stress, la vedono ridursi a zero. La spiegazione alternativa è che chi ha un lavoro stressante beve più caffè e che a determinare la probabilità di infarto è il lavoro stressante, non il caffè. La variabile omessa $Z$, lo stress, incide su $X$ e $Y$ e rende la loro relazione **spuria** (esempio non supportato da analisi reali).

## Esempio: boy scout e criminalità

> [!example] Esempio
> Ci si aspetta che aver frequentato i boy scout ($S$) riduca la delinquenza giovanile ($D$). I dati non sono reali.
>
> **Tabella 1**: essere boy scout e crimine
>
> | Boy scout | Delinquency: Yes | Delinquency: No | Total |
> |---|---|---|---|
> | Yes | 36 (9%) | 364 (91%) | 400 |
> | No | 60 (15%) | 340 (85%) | 400 |
>
> La relazione è negativa, e ha senso sia $S \to D$ (il boy scout è educato alle regole) sia $D \to S$ (chi è avverso alle regole difficilmente si iscrive a un ambiente che ne impone molte). La correlazione, simmetrica, non sceglie tra le due letture: l'ordine logico non è chiaro e non si può parlare di causalità. La situazione è un caso di *reverse causality*, che rende problematica la stima di causa ed effetto.

## Causalità: l'impossibilità di dimostrarla e il ruolo della confutazione

In generale **non è possibile dimostrare l'esistenza di una relazione causale**, perché quasi mai si riesce a escludere tutte le spiegazioni alternative. Si possono però **confutare** ipotesi di causalità: se si confutano tutte tranne una, il legame può essere definito nesso causale con ragionevole certezza.

L'ordine è sempre lo stesso: prima la teoria definisce i legami logici e individua i potenziali driver, poi li si inserisce nel modello. Inserire tutte le variabili e selezionarle finché si ottengono i segni voluti non basta, perché la storia non si ricava dalla correlazione. Si verifica infine che i coefficienti abbiano il segno atteso: un segno sbagliato può indicare correlazioni stimate male.

## Esempio: fumo e cancro ai polmoni

> [!example] Esempio
> L'associazione tra fumo e tumore è ampiamente documentata, ma da sola non basta. Ci sono anche un legame logico (il cancro si manifesta di solito dopo un consumo intensivo di sigarette) e nessuna alternativa più convincente. Sono quindi soddisfatti tutti e tre i criteri di causalità, a differenza degli esempi del caffè e dei boy scout. Il nesso si è consolidato in decenni, anche con l'individuazione di meccanismi biologici, ma non è definitivo in senso assoluto: un'alternativa più convincente imporrebbe di riconsiderarlo.

## Associazione non implica causalità

L'associazione non basta a interpretare un legame come causale: è facile trovare variabili fortemente associate ma non legate, cioè con un legame spurio. Un programma ha cercato le coppie più correlate tra circa 10.000 variabili, senza considerare quali fossero. Tra queste, le serie degli spettatori di *Big Bang Theory* e delle ricerche su Google che cominciano con «how to make» sono quasi sovrapposte, con un $R^2$ del 96,5%.

Per la sola previsione si potrebbe usare una serie per prevedere l'altra, ma la correlazione non spiega perché una si muova: con variabili economiche correlate ma senza rapporto, un'analisi di scenario darebbe risultati casuali e non replicabili. Un legame statistico va spiegato dalla teoria e deve essere credibile sul piano logico.

L'$R^2$ non è un buon criterio per valutare un modello, né per dire che è migliore di un altro. Indica che i dati sono ben approssimati, cioè che le variabili si muovono insieme, non che il modello è logicamente corretto, che è ciò che si cerca. I modelli buoni non hanno tipicamente un $R^2$ molto grande, e un $R^2$ molto elevato può nascere anche da un legame spurio.

L'intelligenza artificiale produce sempre una spiegazione di una correlazione, che abbia senso o no. La verifica della coerenza logica resta a chi costruisce il modello.

## Tipi di dato

> [!abstract] Definizione
> - **Cross Section**: osservazioni raccolte in un unico istante temporale su molti soggetti (individui, Paesi, imprese).
> - **Serie storiche**: sequenze di osservazioni misurate sequenzialmente, spesso a intervalli regolari; il tempo definisce un ordine.
> - **Dati Panel** (o longitudinali): cross section sui medesimi individui osservate nel tempo, per cui ogni osservazione ha una doppia dimensione, tempo e soggetto.

## Esempio Cross Section: dimensione della classe e punteggio ai test

> [!example] Esempio
> L'intuizione è che in classi più piccole (basso rapporto studenti/insegnanti, *class size*) l'insegnante dedichi più tempo a ogni bambino e i risultati ai test di fine anno migliorino. In California, verso la fine degli anni '90, tutte le classi K-3 furono ridotte a un rapporto di 20 (*Class Size Reduction Act*), con un costo iniziale di 1.8 miliardi di dollari annui. La spesa ha senso se la dimensione della classe è in relazione causale, logica e non solo statistica, con la performance. Occorre anche quantificare l'effetto della riduzione e capire se esistano altri fattori rilevanti.
>
> I dati riguardano circa 420 distretti scolastici californiani, con il punteggio medio di un test standardizzato (matematica, logica e lingua).
>
> ![](assets/econ-01/fig01.png)
>
> **Figura 1** — *Average Score* ($avg\_score$) contro *Average Class Size* ($str$): la retta interpolante ha pendenza negativa (Fonte: *California Standardized Testing and Reporting Survey*, year 1999).
>
> La correlazione è $-0.2264$, statisticamente significativa, e la pendenza della retta è $-2.28$: il primo criterio di causalità, l'associazione, è soddisfatto. Anche l'ordine logico e temporale vale in generale. La maggiore attenzione a ogni bambino offre una spiegazione plausibile, anche se non necessariamente corretta. Il terzo criterio richiede di escludere spiegazioni alternative più convincenti. Non si possono costruire infiniti modelli: si provano alternative ragionevoli, anche con altre variabili, per vedere se la teoria resta la strategia migliore.
>
> Il reddito medio del distretto ($avginc$) è correlato positivamente con $avg\_score$ e negativamente con $str$: i distretti ricchi tendono ad avere voti migliori e classi più piccole.
>
> |            | avg_score | str     | avginc  |
> |------------|-----------|---------|---------|
> | avg_score  | 1.0000    |         |         |
> | str        | -0.2264   | 1.0000  |         |
> | avginc     | 0.7124    | -0.2322 | 1.0000  |
>
> ![](assets/econ-01/fig02.png)
>
> **Figura 2** — Scatterplot a coppie di $avg\_score$, $str$ e $avginc$: conferma le correlazioni.
>
> Ci si chiede allora se la variabile rilevante sia il reddito e non la dimensione della classe: i distretti ricchi potrebbero avere risultati migliori per due vie. Le famiglie ricche possono comprare più libri ai figli, con riflessi sul rendimento. Le scuole dei distretti ricchi potrebbero inoltre essere migliori e avere già classi più piccole, magari perché hanno più insegnanti. Se il reddito è legato positivamente alla performance e negativamente alla dimensione della classe, la relazione negativa tra queste due potrebbe passare per il suo effetto.
>
> ![](assets/econ-01/fig03.png)
>
> **Figura 3** — Schema causale con le correlazioni. Nello schema il reddito influisce su $class\ size$ e $average\ score$, la cui correlazione potrebbe quindi essere spuria.
>
> Per verificarlo si controlla per il reddito: si dividono i distretti in due gruppi, sotto e sopra la mediana del reddito, e in ciascuno si misura il legame tra *class size* e *test score*. Ogni gruppo è più omogeneo per reddito, quindi al suo interno il reddito pesa meno, senza annullarsi: la correlazione tra reddito e punteggio resta $0.503$ nel gruppo a basso reddito e $0.688$ in quello ad alto reddito. La divisione è infatti grossolana. Il confronto con il campione complessivo si fa sulle pendenze della regressione, perché in un sottocampione la varianza del punteggio si riduce e la correlazione può cambiare anche se il reddito non conta. Se le pendenze differiscono da quella complessiva, il reddito ha potere esplicativo e si adotta il modello esteso. Se restano uguali, aggiungere il reddito non serve e si usa il modello senza. Il procedimento si formalizza con il modello di regressione (ECON 03).
>
> Dividendo alla mediana (13.73), la correlazione è $-0.130$ ($t=-1.89$, debolmente significativa) nei distretti a basso reddito e $-0.336$ ($t=-5.14$, significativa) in quelli ad alto reddito. Le pendenze nei due gruppi sono $-1.01$ e $-3.18$, contro $-2.28$ sul campione intero: differiscono, quindi il reddito ha potere esplicativo. Anche dividendo alla media del reddito, la correlazione nei distretti ad alto reddito resta significativa. Controllare per il reddito non azzera quindi la correlazione: i dati non confermano che il reddito la spieghi da solo. L'esempio resta valido come illustrazione del controllo per una terza variabile.

Per chi decide la politica scolastica la questione è se la spesa per ridurre le classi migliori la performance. Se la correlazione negativa fosse un semplice effetto collaterale del reddito, assumere nuovi insegnanti probabilmente non servirebbe, perché si interverrebbe su una variabile solo apparentemente legata alla performance. Sarebbe forse più opportuno dare sussidi alle famiglie meno ricche.

La scelta del modello procede per passi: lo si estende, si verifica se migliora il precedente, si fanno valutazioni logiche e si traggono le conclusioni, senza fissarsi sull'idea iniziale. Ogni variabile inserita richiede una storia che la giustifichi: non si aggiungono informazioni solo perché risultano correlate.

## Serie storiche: il modello CAPM

> [!tip] Teorema
> Si ipotizza che gli investitori chiedano un incentivo per assumere più rischio: il rendimento atteso $R$ di un investimento rischioso dovrebbe superare quello non rischioso (*risk-free*, $R_f$), e gli extra rendimenti $R - R_f \geq 0$ essere positivi.
>
> Il **CAPM** (*Capital Asset Pricing Model*) descrive la relazione tra i rendimenti di un portafoglio generico e il *portafoglio di mercato*. Deriva algebricamente da molte ipotesi, tra cui l'equilibrio dei mercati dei capitali e dei tassi di interesse e portafogli costruiti con l'algoritmo di Markowitz. In equilibrio, per gli extra rendimenti, vale
> $$E[R_t]-R_f=\beta\,(E[R_{mt}]-R_f)$$
>
> Se il modello fosse vero, un investimento non garantirebbe in media alcun premio oltre quello proporzionale al rischio di mercato: la regressione non potrebbe avere intercetta. La credibilità empirica si verifica stimando una regressione con intercetta e controllando se è zero, perché un modello incoerente con i dati ha poca utilità:
> $$R_t = \alpha + \beta R_{mt} + \epsilon_t$$
>
> dove $R_t$ e $R_{mt}$, rendimenti di un asset e del mercato all'istante $t$, vanno letti al netto di $R_f$, e:
> - $\beta = \dfrac{\text{Cov}(R_t, R_{mt})}{\text{Var}(R_{mt})}$;
> - $\epsilon_t$ è uno shock finanziario non prevedibile (le notizie improvvise), con media $0$ e varianza $\sigma^2$;
> - $\alpha$ è l'intercetta.

Se il test non supporta il modello, non si può semplicemente aggiungere un'intercetta: cambierebbero tutte le equazioni e le ipotesi della derivazione. Occorre rispecificare il modello economico in modo che il modello statistico accetti quelle variazioni.

## Serie storiche: verifica empirica del CAPM

> [!example] Esempio
>
> ![](assets/econ-01/fig04.png)
>
> **Figura 4** — Rendimenti di portafoglio (*Portfolio*) e mercato (*Market*), 1960-2004 circa: forte comovimento.
>
> ![](assets/econ-01/fig05.png)
>
> **Figura 5** — Scatterplot dei due rendimenti: retta con pendenza superiore a 1.
>
> Se il CAPM è coerente con i dati, $\alpha$ deve essere $0$: lo si stima e si testa l'ipotesi che sia nullo. La stima di $\beta$ è 1.083759, con errore standard .0404768 e intervallo di confidenza al 95% [1.004; 1.163]. L'intervallo sta sopra 1 e suggerisce che l'investimento sia più rischioso del mercato.
>
> La stima di $\alpha$ è .2942161, con intervallo di confidenza al 95% [-.063; .651]: non si può escludere che $0$ sia il vero valore dell'intercetta.

## Panel data: l'impatto di un inceneritore sul prezzo delle case

> [!example] Esempio
> Kiel e McClain (1995) hanno studiato l'effetto di un nuovo inceneritore a North Andover (Massachusetts) sul valore delle case. Una versione semplificata della loro analisi confronta le vendite del 1978, prima delle voci, e del 1981: due campioni di case diverse, cioè cross section ripetute e non un panel in senso stretto. L'ipotesi è che il prezzo delle case vicine diminuisca più di quello delle case lontane. Nel 1981 le case vicine all'inceneritore costavano circa 30mila dollari in meno delle altre: è l'effetto vicinanza, colonna "Near". Il dato non basta per affermare che l'inceneritore abbia causato la perdita: non si sa se ci fossero differenze già prima del 1981, e ci si aspetta che un inceneritore non sorga in una zona di pregio. Servono i prezzi di prima delle voci. Per entrambi gli anni si tratta di prezzi reali, in dollari del 1978.
>
> | year | Base price | "Near" effect |
> |---|---|---|
> | 1978 | 82,517.7 | -18,824.4 |
> | 1981 | 101,308.0 | -30,688.3 |
>
> Lo stimatore **differenza-nelle-differenze** misura come è cambiato l'effetto vicinanza:
> $$\hat{\delta} = \Big(\overline{price}_{81,near} - \overline{price}_{81,far}\Big) - \Big(\overline{price}_{78,near} - \overline{price}_{78,far}\Big)$$
> Il primo termine tra parentesi è l'effetto vicinanza del 1981, il secondo quello del 1978.
> $$\hat{\delta} = -30{,}688.3 - (-18{,}824.4) = -11{,}863.9$$
>
> Per stabilire se $\hat{\delta}$ è diverso da 0 si stima con OLS, sulle due cross section riunite, una regressione con l'anno 1981, la vicinanza e la loro interazione, il cui coefficiente è $\hat{\delta}$ e ne dà l'errore standard.

## Tre cause di problemi nella stima

Un modello può non funzionare per tre cause tipiche, che occorre saper riconoscere: troppo poche informazioni nel modello, causalità non chiara ed errori di misura nei dati.

Il primo problema riguarda le **variabili omesse**. Il termine d'errore $\varepsilon$, statisticamente una variabile casuale a media zero, raccoglie tutte le informazioni che non sono nel modello. Se sono rilevanti e hanno un effetto su $x$, una variazione di $x$ si associa a variazioni di $y$ e di $\varepsilon$: di quella di $y$ si misura solo il totale, senza sapere quanto conti ciascuna componente. Poiché $\varepsilon$ non è osservabile, non si può più valutare che cosa faccia il modello. È il primo caso di **endogeneità**: la soluzione è portare nel modello le variabili omesse, scelte con ragionamenti logici e non con una procedura puramente statistica.

Il secondo problema è la causalità non chiara. Se non si sa se sia $x$ a influenzare $y$ o il contrario, si introduce di fatto un riferimento circolare. Il legame circolare crea una correlazione tra $x$ e l'errore, e la stima dei coefficienti diventa problematica.

Il terzo problema sono gli **errori di misura**. Anche con un modello perfetto, dati approssimativi su un regressore distorcono la stima dei parametri, tanto più quanto più grande è l'errore; se l'errore è sulla variabile dipendente, ne riducono soltanto la precisione. In un'indagine, per esempio, chi ha speso al supermercato 190 o 205 euro tende a riportare 200: l'errore non è sistematico e la spesa media può risultare corretta, ma il rumore, se la spesa è un regressore, distorce la stima. Nell'evasione fiscale, dove tutti tenderebbero a sottostimare o a sovrastimare, la distorsione è invece sistematica e si controlla più facilmente.

## Dati dinamici e stabilità

Con dati cross section si assume di solito che le osservazioni siano pescate in modo indipendente dalla popolazione. Nei sistemi dinamici le variabili hanno invece un'inerzia: se il tasso di interesse oggi è il 5%, domani sarà intorno al 5% e non allo 0% o al 10%. Ne nasce un problema di stabilità, perché la statistica funziona bene se i dati sono stabili nel tempo.

**Il limite della media.** Un software calcola senza difficoltà la media di prezzi con trend, come quelli dello Standard & Poor's. Una media che mescola prezzi recenti e di trent'anni fa, però, non descrive né l'oggi né il passato, perché i dati vengono da popolazioni con medie diverse. Se i dati non sono sufficientemente regolari, statistiche e parametri stimati non hanno significato logico. Con le serie storiche si assume perciò che la serie sia stabile nel tempo, almeno con una media comune (la stazionarietà debole è in ECON 06).

**Trasformazioni che stabilizzano.** Esistono trasformazioni che, noto il valore iniziale, sono invertibili (non perdono informazione) e tendono a stabilizzare le serie: al posto dei prezzi si usano le variazioni, cioè i rendimenti, con media di solito stabile, tipicamente zero. La variabilità invece cambia nel tempo, e i modelli ARCH e GARCH studiano perché e come cambia la varianza, indicatore di rischio.

**Dipendenza, regressione spuria e cointegrazione.** I dati osservati nel tempo non sono indipendenti, e la dipendenza va tenuta sotto controllo. Se genera un trend, la statistica descrittiva standard non funziona più: si può dimostrare che il teorema del limite centrale e la legge dei grandi numeri non valgono. Ne deriva la **regressione spuria**: tra due serie indipendenti per costruzione, il coefficiente che le lega risulta quasi sempre significativamente diverso da zero, con p-value estremamente piccolo. Il test di significatività si basa sulla distribuzione normale, che con questi dati non è quella degli stimatori: il software restituisce un numero privo di senso (ECON 06).

Con dati non stabili la regressione non si usa facilmente, a meno di stabilizzarli prima. Fa eccezione la **cointegrazione**, molto importante soprattutto in finanza: anche se le singole serie non sono stabili, una loro combinazione lineare può esserlo, e allora la relazione è stabile e il parametro che le lega è identificabile (ECON 07).
