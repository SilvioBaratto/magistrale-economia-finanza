---
title: "Gestione della Banca — appello simulato 01: soluzioni"
subtitle: "Chiave del test, risposte ragionate alle domande aperte"
stats: "7 domande svolte"
disclaimer: "Soluzioni dell'appello simulato 01, preparate a fini di studio. Non sono soluzioni ufficiali della docente."
---

# Domande aperte (20 punti)

::::: {.callout kind="tip" heading="A.1 · Richiamo"}
Il ROE è il prodotto del ROA per la leva bancaria (attivo / patrimonio netto): più capitale riduce la leva e, a parità di ROA, il ROE, ma riduce anche il rischio sopportato dagli azionisti e il rendimento che chiedono. Il requisito dell'8% è commisurato agli RWA, e i prestiti più rischiosi pesano di più. Il capitale è il fattore scarso: costa più del debito e limita la crescita dell'attivo. *(GDB 01, «Le specificità rispetto all'impresa industriale»; «La sfida della creazione di valore»; «Capitale di vigilanza (CET1)»; «Perché il capitale proprio è limitato»)*
:::::

::::: {.callout kind="example" heading="A.1 · Svolgimento"}
Cifre in milioni di €, con ROA 0,8% costante. Le prime tre colonne sono lo stato attuale e le due proposte; l'ultima è un livello intermedio, che serve alla risposta.

| | Oggi | Piano con debito | Aumento di 75 | Aumento di 45 |
|---|---:|---:|---:|---:|
| Attivo | 1.500 | 1.800 | 1.800 | 1.800 |
| Patrimonio netto | 75 | 75 | 150 | 120 |
| RWA | 900 | 1.200 | 1.200 | 1.200 |
| Leva (attivo / PN) | 20 | 24 | 12 | 15 |
| ROE (0,8% × leva) | 16% | 19,2% | 9,6% | 12% |
| Capitale minimo (8% × RWA) | 72 | 96 | 96 | 96 |
| TCR (PN / RWA) | 8,33% | 6,25% | 12,5% | 10% |
| Margine sul minimo | +3 | -21 | +54 | +24 |
| Perdita che azzera il PN (% dell'attivo) | 5% | 4,17% | 8,33% | 6,67% |

Con il debito il ROE è 2 volte quello dell'aumento di 75, ma il patrimonio di 75 è inferiore al minimo di 96: mancano 21 milioni. Il piano, così com'è, non rispetta il requisito.
:::::

::::: {.callout kind="success" heading="A.1 · Risposta"}
**Nucleo.** ROE = ROA × leva. Con il debito la leva è 1.800/75 = 24 e il ROE 19,2%; con l'aumento di 75 la leva è 12 e il ROE 9,6%. Ma il piano porta gli RWA a 1.200: l'8% vale 96 milioni, più dei 75 di patrimonio, quindi con il solo debito il TCR è 6,25% e la proposta dell'amministratore delegato non è realizzabile (la banca non cresce nell'attivo senza capitale che copra i rischi). Con l'aumento di 75 il TCR è 12,5% e il margine sul minimo è 54 milioni. Più capitale è più cuscinetto (la perdita che azzera il patrimonio sale dal 4,17% all'8,33% dell'attivo) ma meno ROE.

**Passo oltre.** La scelta non è fra le due proposte, ma sul livello di patrimonio, da un minimo di 96 a 150 milioni. L'8% è un minimo teorico: le riserve di capitale (Buffer) si sommano e il minimo fissato dall'autorità per la singola banca è più alto, quindi arrivare al limite espone la banca. D'altra parte più capitale dimezza il ROE, ma riduce il rischio degli azionisti e il rendimento che chiedono. Una risposta ottima sceglie un livello e lo difende: per esempio un aumento di 45 (PN 120, leva 15, ROE 12%, TCR 10%, margine 24) come compromesso; oppure 75 se la priorità è la stabilità (UniCredit 2017: senza capitale adeguato la banca non opera); oppure riduce il piano o gli RWA.
:::::

::::: {.callout kind="warning" heading="A.1 · Errore tipico"}
Scegliere guardando solo il ROE (19,2% contro 9,6%) porta al debito, ma quel ROE si ottiene con un capitale sotto il minimo: il vincolo regolamentare viene prima della redditività. *(GDB 06, «Basilea 1: il requisito dell'8%»; «Basilea 3»; «Il requisito e l'orientamento di secondo pilastro»)*
:::::

::::: {.callout kind="tip" heading="A.2 · Richiamo"}
L'IFRS 9 classifica le attività finanziarie in base al modello di business e al superamento dell'SPPI test: Held to Collect (HTC) dà il costo ammortizzato, Held to Collect and Sell (HTCS) il fair value con impatto sulla redditività complessiva (variazioni in una riserva da valutazione del patrimonio netto), Held for Trading il fair value a conto economico. Lo stadio determina l'orizzonte della perdita attesa: 12 mesi per lo stadio 1, la vita residua per gli stadi 2 e 3; oltre 30 giorni di scaduto vale una presunzione relativa di aumento significativo del rischio. *(GDB 08, «La classificazione delle attività finanziarie»; «I tre stadi di qualità del credito»)*
:::::

::::: {.callout kind="example" heading="A.2 · Svolgimento"}
*Classificazione.* Portafoglio 1: l'obiettivo è incassare i flussi fino a scadenza e l'SPPI è superato, quindi HTC, costo ammortizzato (voce 40 dell'attivo). Portafoglio 2: l'obiettivo si raggiunge sia incassando le cedole sia vendendo prima della scadenza, quindi HTCS, fair value con impatto sulla redditività complessiva (voce 30), con le variazioni nelle riserve da valutazione (voce 110 del patrimonio netto). Portafoglio 3: compravendita continua, quindi Held for Trading, fair value con impatto a conto economico (voce 20). *(GDB 08, «Lo stato patrimoniale»)*

*Stadio e perdita attesa.* Lo scaduto di 45 giorni supera i 30 giorni: presunzione di aumento significativo del rischio di credito, quindi stadio 2. Con ECL $=\sum_t PD(t)\,LGD(t)\,EAD(t)/(1+EIR)^t$ e gli stessi PD, LGD, EAD ed EIR, i termini annui attualizzati sono 19.047,62, 18.140,59 e 17.276,75. In stadio 1 conta solo il primo anno: 19.047,62 €. In stadio 2 contano tutti e tre: 54.464,96 €. L'accantonamento aumenta di 35.417,34 €, cioè 2,86 volte, ed è una rettifica di valore nella voce 130 del conto economico. *(GDB 08, «Il calcolo di accantonamenti e svalutazioni»; «Il conto economico»)*
:::::

::::: {.callout kind="success" heading="A.2 · Risposta"}
**Nucleo.** Portafoglio 1: Held to Collect, costo ammortizzato. Portafoglio 2: Held to Collect and Sell, perché flussi e vendite fanno parte dell'obiettivo: fair value con impatto sulla redditività complessiva, con le variazioni nelle riserve da valutazione del patrimonio netto. Portafoglio 3: Held for Trading, fair value a conto economico. Il finanziamento è scaduto da 45 giorni, oltre i 30 che fanno presumere un aumento significativo del rischio di credito: passa dallo stadio 1 allo stadio 2 e la perdita attesa si calcola sulla vita residua, 54.465 € invece dei 19.048 € a 12 mesi. L'accantonamento aumenta di 35.417 € (2,86 volte), nella voce 130.

**Passo oltre.** La proposta non regge: il modello dipende dall'obiettivo con cui la banca possiede gli strumenti, non dall'effetto che vuole ottenere sul bilancio. Il portafoglio 3 non può essere HTC perché è compravenduto di continuo. Il 2 sarebbe HTC solo se le vendite smettessero di essere ordinarie (il modello ammette qualche vendita, per esempio per un aumento del rischio di credito), perdendo flessibilità sulla liquidità. Con l'HTCS le variazioni di prezzo non realizzate passano dalle riserve da valutazione del patrimonio netto e non dall'utile: solo il portafoglio 3 le porta a conto economico a ogni variazione. Il salto dell'accantonamento dipende solo dall'orizzonte, a parità di PD, LGD, EAD ed EIR; la presunzione è relativa, ma il caso non dà elementi per superarla: lo stadio resta il 2.
:::::

::::: {.callout kind="warning" heading="A.2 · Errore tipico"}
Lo stadio 2 non è il credito deteriorato: il deterioramento è lo stadio 3. Nello stadio 2 il credito è ancora in bonis, con un peggioramento della qualità che fa passare l'orizzonte dai 12 mesi alla vita residua. *(GDB 08, «I tre stadi di qualità del credito»)*
:::::

# Chiave del test

**T.1) C.** Il conto corrente è una risorsa acquisita con obbligo di rimborso: raccolta diretta, passività nel passivo. Le quote del fondo sono strumenti di proprietà della cliente che la banca amministra prestandole servizi di investimento: raccolta indiretta, non passività, con le masse in nota integrativa. La A confonde le quote con i debiti verso la clientela; la B attribuisce al conto corrente la natura di raccolta indiretta; la D inverte le due classificazioni. *(GDB 02, «Raccolta diretta e raccolta indiretta»)*

**T.2) A.** I POE sono artigiani, commercianti, professionisti e ditte individuali con fatturato non superiore a 1 milione di €: l'artigiano con ditta individuale e 350.000 € di fatturato lo è. La B è un privato affluent (patrimonio finanziario fra 100.000 € e 1 milione di €), la D è mass market (meno di 100.000 €), la C è una piccola impresa che non è ditta individuale: small business, con la stessa soglia di fatturato. *(GDB 03, «I quattro segmenti del retail banking»)*

**T.3) D.** La business unit è una divisione della banca, non una società separata, con governance e conto economico propri; il suo responsabile è valutato su indicatori come ROE, ROA e cost/income. L'unità private (A) non ha un conto economico dedicato; l'entità giuridica autonoma (B) è una società distinta con bilancio proprio; il wealth management (C) è un modello di offerta, non un modello organizzativo: le due classificazioni sono diverse. *(GDB 05, «La business unit»; «Il confronto tra i modelli»)*

**T.4) B.** La grande esposizione si misura sul Tier 1 (400 milioni di €): la soglia del 10% è 40 e il limite del 25% è 100. L'esposizione di 46 milioni di € è l'11,5% del Tier 1, quindi è una grande esposizione ed è ammessa. La A usa il patrimonio di vigilanza (Tier 1 più Tier 2, 480 milioni di €): su quella base 46 è il 9,58%, ma la base è sbagliata. La C scambia il limite massimo del 25% con la soglia d'ingresso; la D scambia la soglia del 10% con il limite. *(GDB 06, «La vigilanza strutturale»; «Il patrimonio di vigilanza»)*

**T.5) C.** Indipendenza e non esecutività sono caratteristiche distinte, valutate con criteri diversi: un amministratore esecutivo ha funzioni di gestione e quindi non può essere indipendente, mentre un non esecutivo può esserlo o no. La A trascura che un non esecutivo può non essere indipendente; la B le fa coincidere; la D ammette un esecutivo indipendente. *(GDB 07, «La struttura della corporate governance»)*
