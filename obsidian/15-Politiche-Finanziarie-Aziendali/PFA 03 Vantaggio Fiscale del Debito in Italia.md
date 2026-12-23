---
title: "Il vantaggio fiscale del debito in Italia: modello di Miller, investitore marginale e limite di deducibilità degli interessi"
tags:
  - corso/politiche-finanziarie-aziendali
  - tipo/lezione
corso: "[[Politiche Finanziarie Aziendali]]"
source: "Lezione_3_approfondimento.pdf"
text_layer: true
verified: true
generated: 2026-12-23
---

## Oggetto del capitolo

Il capitolo applica al caso italiano il modello di Miller (1977), introdotto nel [[PFA 02 Limiti di Modigliani-Miller e Teorie della Struttura Finanziaria|capitolo sui limiti del teorema]], e verifica se il vantaggio fiscale del debito coincide con l'aliquota dell'imposta sul reddito delle società (IRES) del 24%. Nel [[PFA 01 Struttura Finanziaria e Modigliani-Miller|capitolo su M&M]] il debito accresce il valore dell'impresa di $T_C D$ con la sola imposta societaria. Le imposte personali che gravano sugli interessi e sui redditi del capitale proprio possono ridurre quel vantaggio, e di quanto dipende dall'investitore marginale, che può essere una persona fisica o una società.

Il capitolo calcola il vantaggio per i due tipi di investitore, introduce il limite alla deducibilità degli interessi (articolo 96 del testo unico delle imposte sui redditi, TUIR), che riduce o rinvia lo scudo fiscale utilizzabile dall'impresa, e raccoglie gli elementi in una lettura per l'Italia. Il [[PFA 04 Scelta del Mix di Risorse Finanziarie|capitolo seguente]] passa alla scelta del mix di risorse finanziarie.

## La formula con le imposte personali

Con le imposte personali il vantaggio fiscale del debito non coincide automaticamente con l'aliquota IRES. Nel calcolo entrano tre aliquote: $T_C$, l'aliquota IRES; $T_p$, l'aliquota personale sugli interessi, cioè sul reddito da debito; $T_{pe}$, l'aliquota personale effettiva sul capitale proprio, che riguarda dividendi e plusvalenze, cioè i guadagni realizzati vendendo il titolo. Come nel [[PFA 02 Limiti di Modigliani-Miller e Teorie della Struttura Finanziaria|capitolo sui limiti del teorema]], il vantaggio fiscale relativo del debito, RTAD, è

$$\mathrm{RTAD} = \frac{1-T_p}{(1-T_C)(1-T_{pe})}$$

> [!abstract] Definizione
> Il **vantaggio fiscale del debito** è l'effetto netto di un'unità di debito sul valore dell'impresa dopo le imposte personali, $1-1/\mathrm{RTAD}$. Poiché $1/\mathrm{RTAD} = (1-T_C)(1-T_{pe})/(1-T_p)$,
>
> $$1 - \frac{1}{\mathrm{RTAD}} = 1 - \frac{(1-T_C)(1-T_{pe})}{1-T_p}$$
>
> e il valore dell'impresa indebitata, con debito perpetuo $D$, è
>
> $$V_L = V_U + \left(1 - \frac{1}{\mathrm{RTAD}}\right) D$$

> [!tip] Teorema
> Se interessi e redditi del capitale proprio hanno la stessa aliquota personale, $T_p = T_{pe}$, il vantaggio fiscale del debito è $T_C$, qualunque sia il valore comune delle due aliquote.

> [!note] Dimostrazione
> Con $T_p = T_{pe}$ il rapporto $(1-T_{pe})/(1-T_p)$ vale 1, e quindi
>
> $$1 - \frac{1}{\mathrm{RTAD}} = 1 - (1-T_C) = T_C$$

Il caso $T_p = T_{pe} = 0$ è quello del [[PFA 01 Struttura Finanziaria e Modigliani-Miller|capitolo su M&M]]: il vantaggio è $T_C$ e $V_L = V_U + T_C D$. L'RTAD vale allora $1/(1-T_C)$, cioè $1/0{,}76 \approx 1{,}3158$ con $T_C = 24\%$. Il caso con aliquota comune del 26% è quello della persona fisica, nella sezione seguente.

Il vantaggio si annulla quando $(1-T_p) = (1-T_C)(1-T_{pe})$. Un euro di reddito operativo prima delle imposte lascia all'investitore $1-T_p$ se gli arriva come interesse, perché gli interessi sono deducibili e non pagano IRES. Gli lascia $(1-T_C)(1-T_{pe})$ se gli arriva come utile dell'impresa, tassato prima presso la società e poi presso l'investitore. L'RTAD è il rapporto fra il primo importo e il secondo: supera 1 quando il debito lascia all'investitore più del capitale proprio. La condizione di neutralità, $\mathrm{RTAD} = 1$, dice che i due importi sono uguali e che debito e capitale proprio sono equivalenti.

## L'investitore persona fisica

Per calcolare il vantaggio occorre sapere di quale investitore si usano $T_p$ e $T_{pe}$: quello marginale, cioè l'investitore le cui aliquote determinano il prezzo dei titoli all'equilibrio.

### Il calcolo con aliquote uguali

Le ipotesi sono le seguenti. L'aliquota societaria è $T_C = 24\%$ (IRES ordinaria). Dividendi e plusvalenze percepiti fuori d'impresa sono tassati al 26%, e lo stesso vale per gli interessi su obbligazioni corporate ordinarie. L'aliquota del 12,5% riguarda i titoli di Stato e non il debito corporate. Con $T_p = T_{pe} = 26\%$:

$$1 - \frac{1}{\mathrm{RTAD}} = 1 - \frac{(1-0{,}24)(1-0{,}26)}{1-0{,}26} = 1 - 0{,}76 = 24\%$$

Interessi e redditi del capitale proprio hanno la stessa aliquota, i fattori $1-T_{pe}$ e $1-T_p$ si semplificano, e il risultato di M&M con le sole imposte societarie non cambia.

> [!example] Esempio
> Un'impresa ha 10 milioni di euro di debito perpetuo. Il maggior valore dovuto al debito è $\Delta V = V_L - V_U = 0{,}24 \cdot 10 = 2{,}4$ milioni di euro. Resta un vantaggio fiscale teorico pari al 24% del debito.

### Perché il 24% è probabilmente una sovrastima

L'uguaglianza fra le due aliquote vale per le aliquote nominali. Quella che entra nella formula come $T_{pe}$ è però l'aliquota effettiva sul capitale proprio, e può essere più bassa. I dividendi sono tassati quando vengono distribuiti, e un'impresa, per la politica dei dividendi che adotta, può non distribuirne. Le plusvalenze sono tassate solo quando sono realizzate. L'azionista può quindi rinviare la vendita e godere del differimento d'imposta: pagare la stessa imposta più tardi ne riduce il valore attuale. Può compensare, entro i limiti previsti, plusvalenze e minusvalenze, cioè i guadagni e le perdite realizzati con la vendita di titoli. Può ricevere il rendimento come apprezzamento del titolo invece che come dividendo. Gli interessi di un'obbligazione corporate, pagati con regolarità e tassati, non offrono margini di questo tipo.

Anche con aliquota nominale del 26%, l'aliquota effettiva sul capitale proprio può dunque risultare inferiore. Come valore ipotetico, scelto per l'esempio e non ricavato da una regola, si assume $T_{pe} = 20\%$ con $T_p = 26\%$:

$$1 - \frac{1}{\mathrm{RTAD}} = 1 - \frac{0{,}76 \cdot 0{,}80}{0{,}74} = 1 - \frac{0{,}608}{0{,}74} \approx 1 - 0{,}8216 = 17{,}84\%$$

Il capitale proprio è tassato meno del debito: $T_{pe}$ scende da 26% a 20%, $1-T_{pe}$ sale e con esso il rapporto $(1-T_C)(1-T_{pe})/(1-T_p)$, quindi il vantaggio del debito diminuisce. Per i 10 milioni di euro dell'esempio, $\Delta V$ passa da 2,4 a circa 1,78 milioni di euro.

Il vantaggio fiscale teorico del debito scende così dal 24% a circa il 17,8%. È l'intuizione di Miller: la tassazione personale sugli interessi può ridurre il vantaggio fiscale del debito ottenuto con la sola imposta societaria.

## L'investitore societario

Quando l'investitore marginale è un'altra società, il trattamento fiscale è diverso. Gli interessi ricevuti concorrono ordinariamente al reddito imponibile della società creditrice, quindi si assume $T_p = 24\%$. I dividendi percepiti sono generalmente esclusi dalla base imponibile IRES per il 95% (articolo 89, comma 2, del TUIR), e il restante 5% è imponibile. Anche le plusvalenze possono beneficiare dell'esenzione al 95% (*participation exemption*). Il calcolo che segue adotta la regola generale, senza considerare le condizioni particolari di applicazione dell'esenzione.

La quota di dividendo non esclusa, il 5%, è tassata con l'aliquota IRES del 24%. L'aliquota personale effettiva sul capitale proprio è quindi

$$T_{pe} = 5\% \cdot 24\% = 1{,}2\%$$

e il vantaggio fiscale del debito è

$$1 - \frac{1}{\mathrm{RTAD}} = 1 - \frac{(1-0{,}24)(1-0{,}012)}{1-0{,}24} = 1 - 0{,}988 = 1{,}2\%$$

Poiché $T_p = T_C$, il rapporto $(1-T_C)/(1-T_p)$ vale 1 e il vantaggio coincide con $T_{pe}$. Su 10 milioni di euro di debito, $\Delta V = 0{,}012 \cdot 10 = 0{,}12$ milioni di euro. Il vantaggio fiscale complessivo del debito diventa quasi nullo.

La deduzione presso il debitore è compensata dalla tassazione presso il creditore, mentre il capitale proprio beneficia dell'attenuazione della doppia imposizione. Non esiste dunque un unico vantaggio fiscale italiano del debito: dipende dall'identità dell'investitore marginale.

## Il limite alla deducibilità degli interessi: l'articolo 96 del TUIR

Nel modello di M&M con imposte societarie tutti gli interessi $R_D D$ sono deducibili e lo scudo fiscale vale $T_C R_D D$ all'anno. In Italia l'articolo 96 del TUIR pone un limite: gli interessi passivi netti sono deducibili entro il 30% del risultato operativo lordo (ROL) fiscale, con regole di riporto delle eccedenze e discipline specifiche per determinati soggetti.

> [!abstract] Definizione
> Il **ROL fiscale** è la differenza tra il valore e i costi della produzione, cioè le voci A e B del conto economico (articolo 2425 del codice civile), escluse le voci relative agli ammortamenti e i canoni di locazione finanziaria di beni strumentali. Il limite del 30% si applica al ROL della gestione caratteristica del periodo d'imposta (articolo 96 del TUIR, commi 2 e 4).

Lo scudo fiscale che l'impresa utilizza davvero è

$$\text{scudo fiscale effettivo} = \text{interessi effettivamente deducibili} \cdot T_C$$

Se tutti gli interessi sono deducibili si ritrova $T_C R_D D$. Se una parte non lo è, lo scudo di quel periodo è minore.

Ne derivano due conseguenze. Un'impresa con perdite fiscali, con ROL insufficiente o con interessi eccedenti il limite non può usare subito lo scudo fiscale. Il valore attuale dello scudo è allora inferiore a quello implicito nel modello statico di M&M, in cui gli interessi sono interamente deducibili e lo scudo $T_C D$ si calcola con flussi e debito perpetui. Un risparmio d'imposta rinviato è scontato più a lungo e vale meno oggi.

Per le imprese industriali lo scudo fiscale riguarda essenzialmente l'IRES: gli interessi non producono un analogo beneficio ai fini dell'imposta regionale sulle attività produttive (IRAP), perché la base imponibile IRAP delle società di capitali si calcola sulle voci A e B dell'articolo 2425 del codice civile, da cui gli oneri finanziari sono esclusi. Per banche, assicurazioni e intermediari valgono regole differenti.

## La lettura economica per l'Italia

| Elemento | Effetto sul vantaggio del debito |
|---|---|
| IRES al 24% | Aumenta il beneficio della deduzione degli interessi |
| Tassazione degli interessi al 26% per le persone fisiche | Rende il debito meno conveniente per l'investitore |
| Differimento della tassazione delle plusvalenze | Favorisce il capitale proprio rispetto al debito |
| Limite del 30% del ROL | Riduce o rinvia lo scudo fiscale effettivamente utilizzabile |

Le prime tre righe si leggono nella formula $1 - (1-T_C)(1-T_{pe})/(1-T_p)$. Un'aliquota $T_C$ più alta riduce $1-T_C$, quindi il rapporto sottratto da 1, e aumenta il vantaggio. Un'aliquota $T_p$ più alta riduce il denominatore $1-T_p$, aumenta quel rapporto e riduce il vantaggio. Il differimento abbassa l'aliquota effettiva $T_{pe}$ e riduce il vantaggio, come nel caso con $T_{pe} = 20\%$. La quarta riga agisce sullo scudo effettivamente utilizzabile e non su queste aliquote.

Con 10 milioni di euro di debito perpetuo e $T_C = 24\%$, i casi esaminati danno i risultati seguenti.

| Caso | $T_p$ | $T_{pe}$ | Vantaggio fiscale del debito | $\Delta V$ (milioni di euro) |
|---|---:|---:|---:|---:|
| Nessuna imposta personale | 0% | 0% | 24% | 2,4 |
| Persona fisica, aliquote nominali | 26% | 26% | 24% | 2,4 |
| Persona fisica, $T_{pe}$ effettivo ipotetico | 26% | 20% | 17,84% | 1,78 |
| Società | 24% | 1,2% | 1,2% | 0,12 |

In Italia il debito conserva generalmente un vantaggio fiscale a livello societario, ma non è automaticamente pari al 24% del debito. Dipende dalla capacità dell'impresa di dedurre gli interessi, dal momento in cui può utilizzare la deduzione e dal regime fiscale dell'investitore marginale.

Lo scudo fiscale va confrontato con i costi di dissesto, i costi di agenzia e la perdita di flessibilità finanziaria. Il confronto è la teoria del trade-off, trattata nel [[PFA 02 Limiti di Modigliani-Miller e Teorie della Struttura Finanziaria|capitolo sui limiti del teorema]].
