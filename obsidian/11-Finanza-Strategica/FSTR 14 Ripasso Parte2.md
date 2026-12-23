---
title: "Riepilogo II: DCF, integrazioni e due diligence"
tags:
  - corso/finanza-strategica
  - tipo/lezione
corso: "[[Finanza Strategica]]"
source: "FSTR_Slide_14_Ripasso-Parte2.pdf"
text_layer: true
verified: true
generated: 2026-08-30
---

## Inquadramento

Il capitolo riepiloga la seconda parte del corso: scudo fiscale, modelli DCF e terminal value, multipli di mercato e loro comparabilità, operazioni di integrazione e due diligence. Richiama l'essenziale; formule ed esempi completi sono nei capitoli collegati. La prima parte del riepilogo, su flussi di cassa, criteri di investimento, costo del capitale e multipli di borsa, è in [[FSTR 13 Ripasso Parte1|il riepilogo della prima parte]].

## Lo scudo fiscale e l'effetto sui flussi di cassa

Lo **scudo fiscale** (*tax shield*, t.s.) è il risparmio d'imposta che deriva dalla deducibilità degli oneri finanziari dal reddito imponibile:

$$t.s. = \text{Oneri finanziari} \times t_c$$

> [!example] Esempio
> Un'azienda ha un EBIT di 83.000, oneri finanziari di 22.000 e un carico fiscale del 27,9%. Le imposte calcolate sull'EBIT sono $83.000 \times 27{,}9\% = 23.157$; le imposte d'esercizio, calcolate sull'EBT di 61.000, sono $61.000 \times 27{,}9\% = 17.019$. La differenza, 6.138, è lo scudo fiscale: $22.000 \times 27{,}9\% = 6.138$.

Il flusso della gestione operativa (FCFF) è calcolato con le imposte sull'EBIT, cioè come se l'impresa non avesse debito, e non include lo scudo. Il passaggio al FCFE sottrae gli oneri finanziari e somma lo scudo. L'onere effettivo del debito è quindi $\text{Oneri finanziari} \times (1-t_c)$, e il flusso disponibile per gli azionisti è maggiore di quello che si avrebbe senza deducibilità. In steady state il FCFF coincide con il NOPAT e il FCFE con il reddito di bilancio, per cui $NOPAT - \text{Oneri finanziari} + \text{scudo} = \text{reddito netto}$ ([[FSTR 03 Modelli Valutazione Finanziaria Parte1|la verifica sull'azienda Alfa]]).

Nel WACC il costo del debito compare al netto delle imposte, $r_D(1-t_c)$. Nel modello del valore attuale modificato il valore dell'impresa indebitata è la somma del valore unlevered e del valore attuale dello scudo. Per un debito $D$ costante e perpetuo, con oneri finanziari $D \cdot r_D$ scontati al tasso $r_D$, il valore dello scudo è

$$V_{TS} = \frac{D \cdot r_D \cdot t_c}{r_D} = D \cdot t_c \qquad\qquad V = V_U + V_{TS}$$

Lo sviluppo del modello, anche in crescita costante, è in [[FSTR 04-full Modelli Valutazione Finanziaria Parte2|il modello del valore attuale modificato]].

## Il fondamento della valutazione assoluta

La valutazione assoluta è focalizzata sull'impresa considerata in sé e non sul confronto con altre. Si fonda sull'analisi delle sue caratteristiche (modello di business, strategie, management, patrimonio), sulla previsione dei suoi flussi futuri e sulla misura del rischio operativo e finanziario, che determina il tasso di attualizzazione ([[FSTR 03 Modelli Valutazione Finanziaria Parte1|la valutazione assoluta]]).

Il significato economico dei risultati poggia sul principio di convenienza economica dell'investimento in capitale di rischio aziendale. Il valore intrinseco è il valore attuale dei flussi che l'impresa è attesa produrre.

## I metodi DCF: modelli sintetici e analitici

I metodi DCF si applicano in due modi, che valgono sia nell'ottica assets sia nell'ottica equity.

| Modello sintetico | Modello analitico |
|---|---|
| Formule compatte, che ipotizzano flussi costanti (steady state) o crescenti a un tasso costante $g$ (steady growth). | Valore di un piano esplicito di 3-5 anni più un terminal value attualizzato, calcolato con un metodo sintetico. |

Di norma si utilizza il modello analitico, che mostra il suo vantaggio nei periodi di discontinuità, per esempio grandi investimenti pluriennali o riduzione del debito, in cui i flussi non sono né costanti né crescenti a tasso costante. Quando la società fornisce un piano industriale si procede con questo modello. Il piano viene anzitutto rivisto e se ne analizza la sostenibilità, attività che rientra nella [[FSTR 08 Financial Due Diligence|financial due diligence]]. I flussi dell'orizzonte esplicito, FCFF nell'ottica assets e FCFE nell'ottica equity, si attualizzano al WACC o al costo dell'equity. A questi si aggiunge il valore attuale del terminal value, che rappresenta i flussi successivi all'ultimo anno del piano:

$$V = \sum_{t=1}^{N} \frac{FCFF_t}{(1+WACC)^t} + \frac{TV}{(1+WACC)^N} \qquad E = \sum_{t=1}^{N} \frac{FCFE_t}{(1+r_E)^t} + \frac{TV}{(1+r_E)^N}$$

Il terminal value si calcola in ottica assets come rendita perpetua del risultato dell'ultimo anno, eventualmente normalizzato: $TV = NOPAT/WACC$ in steady state e

$$TV = \frac{NOPAT(1+g) - CINO \cdot g}{WACC - g}$$

con flussi crescenti al tasso $g < WACC$. In ottica equity si usano il reddito netto e il costo dell'equity, con il capitale proprio al posto del $CINO$. Se la valutazione parte dall'EV, l'equity value si ottiene sottraendo la PFN. Un peso del terminal value superiore all'85-90% del valore complessivo segnala possibili errori nei flussi espliciti, un orizzonte esplicito troppo breve o l'inutilità della stima analitica. Calcolo e verifica del peso sono in [[FSTR 05 Annotazioni sul Terminal Value|il terminal value e il suo peso sul valore]] e in [[FSTR 04-full Modelli Valutazione Finanziaria Parte2|i modelli DCF analitici]].

### La durata limitata dell'azienda

La prassi valutativa assume una durata illimitata e assimila l'impresa a una rendita perpetua. Una durata limitata si ipotizza quando l'operatività ha limiti oggettivi, di natura normativa, ambientale o giuridica, e talora anche per ragioni economiche. È allora più corretto inserire nella valutazione il valore di liquidazione dell'azienda al termine del periodo previsto. Il valore terminale assume uno di due significati. È contabile se dipende dai valori contabili di attività e passività a quella data. È di liquidazione se è funzione dei valori di cessione delle attività e di estinzione delle passività ([[FSTR 04-full Modelli Valutazione Finanziaria Parte2|il terminal value con vita utile limitata]]).

### I modelli multi-step

Una crescita del business superiore a quella dell'economia, come una crescita dell'impresa superiore a quella del proprio business, è difficile da mantenere a lungo. I **modelli multi-step** sostituiscono la crescita perpetua a un unico tasso con una crescita che cambia per fasi.

Nel modello a due stadi una fase di crescita superiore alla normalità, al tasso $g^h$, è seguita da una fase al tasso normale sostenibile nel lungo periodo, $g^{lt}$. Si adatta a imprese con vantaggi peculiari destinati a svanire dopo un periodo limitato. Il modello a tre stadi aggiunge tra le due una fase di transizione ([[FSTR 04-full Modelli Valutazione Finanziaria Parte2|i modelli a due e tre stadi]]).

## Il multiplo P/E e la comparabilità

Il **P/E** (*Price/Earnings*) è il rapporto tra il prezzo di mercato di un'azione e l'utile per azione, o tra la capitalizzazione di borsa e gli utili. Un P/E elevato segnala che il mercato è disposto a pagare molto per il livello attuale degli utili, perché ne attende la crescita. Se gli utili restano costanti, il P/E è anche il numero di anni di utili necessari per recuperare il prezzo pagato. Per esempio, con un P/E pari a 5 e un utile di 100.000 l'equity value è 500.000, e servono cinque anni ([[FSTR 06 Multipli di Borsa lez01|il rapporto P/E]]).

La comparabilità tra l'impresa da valutare e il campione presenta criticità che si leggono nella relazione, ricavata dal modello di Gordon, tra il P/E e le sue determinanti ([[FSTR 07 Multipli di Borsa lez02|i determinanti del multiplo P/E]]):

$$\frac{P}{EPS} = \frac{1-b}{r_0 + (r_0 - r_D)(1-t_c)\dfrac{D}{E} - ROE \cdot b}$$

Ogni termine di quella relazione corrisponde a una fonte di difformità tra le imprese.

| Termine | Fonte di difformità |
|---|---|
| $EPS$ | regole contabili, che determinano l'utile |
| $r_0$ e $r_0 - r_D$ | rischio operativo (leva operativa) |
| $(1-t_c)$ | profili fiscali |
| $D/E$ | rischio finanziario (leva finanziaria) |
| $ROE \cdot b$ | crescita e redditività ($b$ è la quota di utili reinvestita) |

Le criticità di comparabilità sono quindi cinque. Si aggiungono quelle del singolo multiplo: proventi e oneri straordinari, investimenti extra, crediti fiscali, perdite e bilanci consolidati. I rimedi, che comprendono la scelta di comparable dello stesso paese e le *value maps*, sono in [[FSTR 07 Multipli di Borsa lez02|le criticità dei multipli e i rimedi]].

## Il valore delle operazioni di integrazione

### Tipi di integrazione

Sotto il profilo industriale l'integrazione è **orizzontale** (imprese della stessa linea di business), **verticale** (controllo a monte, verso le materie prime, o a valle, verso il consumatore finale) o **conglomerale** (settori non correlati). Sotto il profilo giuridico si distinguono la fusione per unione, che dà vita a una società nuova, la fusione per incorporazione, in cui sopravvive la sola incorporante, e l'acquisto di azioni, che mantiene distinte le due società. Definizioni e casi reali sono in [[FSTR 11 Le Sinergie|i tipi di integrazione]] e in [[FSTR 10 Esempi di Sinergie|gli esempi di integrazione industriale e giuridica]].

### Il valore di acquisizione

Il **valore di acquisizione** è il valore che l'impresa target ha per l'acquirente. È la somma del valore *stand alone*, cioè dei flussi che l'impresa genera da sola scontati al tasso di rendimento, e del valore delle sinergie, i flussi differenziali resi ottenibili dall'acquisizione:

$$W_{acq} = W_S + W_D$$

Il modello di stratificazione del valore quantifica le sinergie sommando tre strati: il valore dei flussi incrementali (sinergie operative), quello del debito incrementale, cioè del maggiore scudo fiscale (sinergie fiscali), e quello della modifica del costo del capitale (sinergie finanziarie). Se si acquista una quota di controllo $\alpha$ e non l'intero capitale, al valore si aggiungono i benefici privati, che spettano solo a chi controlla:

$$W_\alpha = (W_S + W_{DIV})\,\alpha + W_{IND}$$

dove $W_{DIV}$ è il valore delle sinergie divisibili, ripartite in proporzione alla quota, e $W_{IND}$ quello dei benefici indivisibili, che vanno per intero a chi controlla. La valutazione si completa confrontando il valore con il prezzo: $NPV = W_{acq} - P_{pagato}$. La creazione di valore dipende da questo confronto e non dall'utile contabile dopo l'integrazione. Sinergie e stratificazione sono sviluppate in [[FSTR 11 Le Sinergie|le sinergie e i benefici privati]] e in [[FSTR 12 Valutazione Operazioni di Integrazione|la valutazione delle operazioni di integrazione]].

Negli esercizi d'esame con $\alpha < 1$ e senza benefici privati si pesano con $\alpha$ solo il valore *stand alone* (attivi meno PFN) e il flusso di B nella modifica del costo del capitale. I flussi incrementali, lo scudo fiscale e il VAN dell'investimento finanziato col nuovo debito entrano per intero ([[FSTR 12 Valutazione Operazioni di Integrazione|il metodo degli esercizi]]).

### I benefici privati

I **benefici privati** sono flussi di cui godono gli azionisti-manager di controllo, con o senza effetto sui flussi *stand alone*: i primi ($W_{PB}$) li riducono, per esempio con remunerazioni più elevate degli standard di mercato. I secondi ($W_{PB^*}$) no, per esempio quando le risorse intangibili della società sono usate per sviluppare altri business non legati a essa. Con questa distinzione il valore di una quota di controllo si scrive anche

$$W_\alpha = (W_S + W_D)\,\alpha + W_{PB^*} + (1-\alpha)\,W_{PB}$$

Il valore dei benefici privati con effetto sui flussi è sottratto dal valore ripartibile tra tutti gli azionisti e assegnato per intero a chi controlla ([[FSTR 11 Le Sinergie|esempi e derivazione]]).

### Il premio di controllo

Il **premio di controllo** è l'aggiustamento del valore di acquisizione che riflette i benefici del controllo, quando l'acquisizione di una partecipazione consente di controllare la società. Nel modello della quota di controllo i benefici privati confluiscono in $W_{IND}$, e per questo il valore unitario delle azioni cresce al diminuire della quota acquisita ([[FSTR 11 Le Sinergie|l'esempio numerico]]). Per le quote di minoranza vale invece lo **sconto di minoranza**, dovuto all'impossibilità di decidere gli indirizzi strategici e alla minore liquidità della partecipazione.

### Valide ragioni e criticità di una fusione

Sono ragioni economicamente valide le economie di scala, le economie di integrazione verticale, la combinazione di risorse complementari e l'eccesso di fondi nelle imprese mature con pochi progetti a VAN positivo. La diversificazione è invece una motivazione dubbia, perché è più facile da ottenere per l'azionista, che può diversificare da solo il proprio portafoglio ([[FSTR 12 Valutazione Operazioni di Integrazione|validi motivi e ragioni dubbie]]).

Le criticità di un'operazione di fusione riguardano il prezzo, la tenuta delle sinergie, il concambio e le motivazioni. Il premio pagato sopra il valore *stand alone* del target non dovrebbe superare il valore complessivo delle sinergie attese, fiscali, operative e finanziarie. Oltre quel limite l'acquisizione ha NPV negativo e distrugge valore per gli azionisti dell'acquirente.

Le sinergie si stimano con difficoltà crescente, passando dai flussi incrementali al debito incrementale e alla modifica del costo del capitale, e possono ridursi dopo l'operazione ([[FSTR 11 Le Sinergie|un caso di riduzione]]). Nella fusione per incorporazione il rapporto di concambio è un prezzo negoziato tra le parti. Deve collocarsi tra un valore minimo, che tutela gli azionisti dell'incorporata, e un valore massimo, che tutela quelli dell'incorporante ([[FSTR 12 Valutazione Operazioni di Integrazione|il rapporto di concambio massimo e minimo]]). Dalla due diligence possono infine emergere elementi critici, in particolare i *deal breakers*, che fanno fallire l'operazione ([[FSTR 08 Financial Due Diligence|il report di financial due diligence]]).

## La due diligence e la normalizzazione di EBITDA e PFN

### Perché si normalizzano

Con il metodo dei multipli l'enterprise value è dato da $EBITDA \times \text{multiplo}$ e l'equity value, cioè il prezzo, da $EV - PFN$. La due diligence si concentra perciò su queste due grandezze: un EBITDA sovrastimato fa salire l'enterprise value, e una PFN sottostimata fa salire il prezzo ([[FSTR 08 Financial Due Diligence|la normalizzazione di EBITDA e PFN nella financial due diligence]]).

### La normalizzazione dell'EBITDA

**Normalizzare** l'EBITDA significa eliminare dalla redditività d'esercizio gli elementi eccezionali per loro natura o estranei al core business (non inerenti), positivi o negativi. Si ottiene così un livello di redditività sostenibile nel tempo e utilizzabile nei modelli di valutazione. Gli elementi interessati sono quelli non ricorrenti o straordinari, le politiche di bilancio come le capitalizzazioni e i costi e ricavi collocati in modo non corretto, come le spese bancarie ([[FSTR 08 Financial Due Diligence|l'esempio completo di rettifiche]]). Le tre lenti della financial due diligence sono: non ricorrente, non inerente e depurazione della stagionalità.

### La normalizzazione della PFN

La PFN è la differenza tra i debiti finanziari, non solo bancari, e le disponibilità liquide. **Normalizzarla** significa fare in modo che rappresenti il reale indebitamento dell'azienda. Ai debiti finanziari contabili si aggiungono i *debt-like items*, cioè le passività di natura finanziaria che il bilancio non classifica come debiti finanziari. Dalle disponibilità liquide si escludono le voci che non sono liquidità. Queste due rettifiche aumentano la PFN, e a parità di enterprise value riducono l'equity value dello stesso importo: ne è un esempio lo scaduto verso i fornitori che supera la dilazione fisiologica ([[FSTR 08 Financial Due Diligence|l'elenco delle voci e l'esempio completo]]). Le rettifiche della PFN, come quelle dell'EBITDA, possono però essere positive o negative.

### Le fasi di un deal

Un processo di acquisizione si articola in nove fasi: targeting, contatti preliminari, offerta non vincolante (NBO), lettera di intenti (LOI), due diligence, negoziazione, signing, financing e closing. La **due diligence** è l'investigazione e analisi delle peculiarità e delle criticità della target, e procede a sua volta in cinque passaggi, dal ricevimento dell'incarico alla redazione del report. Contenuto delle fasi e dei passaggi è in [[FSTR 09 La Due Diligence|le fasi del processo di acquisizione]].
