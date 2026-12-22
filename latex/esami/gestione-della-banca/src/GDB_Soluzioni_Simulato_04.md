---
title: "Gestione della Banca — appello simulato 04: soluzioni"
subtitle: "Chiave del test, risposte ragionate alle domande aperte"
stats: "7 domande svolte"
disclaimer: "Soluzioni dell'appello simulato 04, preparate a fini di studio. Non sono soluzioni ufficiali della docente."
---

# Domande aperte (20 punti)

::::: {.callout kind="tip" heading="A.1 · Richiamo"}
Nel retail banking la concorrenza si gioca sull'architettura tecnologica. I sistemi legacy, spesso basati su linguaggi obsoleti come il COBOL e stratificati in decenni di fusioni, sono il freno dell'innovazione e il divario di agilità delle banche incumbent non dipende dalla volontà ma è strutturale. Di fronte a questo la banca può creare una banca nuova costruita da zero (greenfield) oppure aggiornare i sistemi esistenti, e ciascuna strada ha vantaggi e rischi propri. Rispetto alle Big Tech la banca ha altre carte: licenza bancaria, regolamentazione, gestione del rischio, fiducia sistemica. *(GDB 03, «I legacy systems»; «Le banche tradizionali e le Big Tech»; «Una banca nuova o l'aggiornamento dei sistemi»)*
:::::

::::: {.callout kind="example" heading="A.1 · Svolgimento"}
*Le due strade a confronto.*

| | Banca nuova (greenfield) | Aggiornamento dei sistemi |
|---|---|---|
| Vantaggi | Architettura cloud-native, flessibile e libera dai vincoli legacy; costi marginali inferiori | Marchio unico; digitale integrato in una banca con presenza fisica; nessuna cannibalizzazione dei clienti |
| Rischi | Costi complessivi, compresi quelli di integrazione con i sistemi della banca madre; frammentazione del marchio e conseguenze sulla fiducia; cannibalizzazione dei clienti della banca madre | Costi molto elevati; elevata complessità tecnica; tempi lunghi |

*(GDB 03, «Una banca nuova o l'aggiornamento dei sistemi»)*

*Il trasferimento d'ufficio.* Il caso Isybank mostra che l'errore di un trasferimento senza autorizzazione preventiva è relazionale più che tecnologico: il cliente lo vive come un'espulsione dalla banca di riferimento e come un declassamento, perché la decisione è unilaterale e la comunicazione poco personalizzata. L'alternativa è un passaggio volontario, graduale e incentivato (canone agevolato o gratuito per un certo numero di anni, cashback, condizioni migliori su alcuni pagamenti e servizi), con una lettera personalizzata firmata dal direttore della filiale, webinar esplicativi e un doppio binario, cioè un periodo di prova con possibilità di tornare indietro. *(GDB 03, «Una banca nuova o l'aggiornamento dei sistemi»)*

*Le Big Tech.* Partono da una struttura tecnologica superiore, ma la banca ha la licenza bancaria, la regolamentazione, la gestione del rischio, la fiducia sistemica e una visione del cliente più completa (conosce anche il motivo delle spese e la capacità di sostenerle nel tempo); è un'istituzione vigilata e fa parte di un sistema di garanzie, il FITD. Il prezzo è un costo di compliance molto elevato. *(GDB 03, «Le banche tradizionali e le Big Tech»)*
:::::

::::: {.callout kind="success" heading="A.1 · Risposta"}
**Nucleo.** La banca nuova ha un'architettura cloud-native, flessibile e libera dai legacy, con costi marginali inferiori; rischia costi complessivi (integrazione con la banca madre compresa), frammentazione del marchio e cannibalizzazione dei clienti della madre. L'aggiornamento dei sistemi conserva un marchio unico, integra il digitale in una banca con presenza fisica ed evita la cannibalizzazione, ma ha costi molto elevati, alta complessità tecnica e tempi lunghi. Il trasferimento d'ufficio con lettera standard ripete l'errore di Isybank, relazionale più che tecnologico: una decisione unilaterale è vissuta come espulsione e declassamento. Meglio un passaggio volontario, graduale e incentivato (canone agevolato, cashback), con lettera personalizzata del direttore di filiale, webinar e periodo di prova con ritorno possibile. Contro le Big Tech contano licenza, regolamentazione, gestione del rischio, fiducia sistemica e visione del cliente più completa.

**Passo oltre.** Le due strade sono difendibili: conta la scelta motivata. Chi sceglie la banca nuova deve definire il posizionamento rispetto alla madre: la nuova per un target giovane e digitale, con costi bassi e servizi self service (giovane e digitale non coincidono), la madre relazionale, con consulenza anche patrimoniale, corporate e private banking per i bisogni più complessi. Chi sceglie l'aggiornamento accetta tempi lunghi mentre le fintech rilasciano ogni settimana, e deve dire come regge il divario di agilità, che è strutturale.
:::::

::::: {.callout kind="warning" heading="A.1 · Errore tipico"}
Scegliere la banca nuova solo perché la tecnologia cloud-native è migliore: restano i costi di integrazione, la frammentazione del marchio e la cannibalizzazione. E giudicare riuscito un trasferimento d'ufficio perché tecnicamente semplice: nel caso Isybank l'errore è stato relazionale, non tecnologico. *(GDB 03, «Una banca nuova o l'aggiornamento dei sistemi»)*
:::::

::::: {.callout kind="tip" heading="A.2 · Richiamo"}
In esito allo SREP il livello di capitale che la banca dovrebbe mantenere ha due componenti: il requisito di secondo pilastro (P2R), giuridicamente vincolante, e l'orientamento di secondo pilastro (P2G), che non è vincolante perché deriva da aspettative di vigilanza e indica il capitale per superare gli stress. Il minimo comunicato dall'autorità è specifico della banca: un coefficiente si giudica rispetto al minimo della banca e non a una soglia unica. La differenza fra coefficiente effettivo e minimo è il capitale libero, il cuscinetto che separa la banca dalla violazione dei requisiti; il TCR è il patrimonio di vigilanza diviso per gli RWA. Se il capitale non basta la banca interviene aumentando il capitale, riducendo i rischi o modificando la strategia, anche in combinazione. *(GDB 06, «Il requisito e l'orientamento di secondo pilastro»; «I coefficienti patrimoniali»; «L'ICAAP»)*
:::::

::::: {.callout kind="example" heading="A.2 · Svolgimento"}
Cifre in milioni di €, con RWA invariati a 4.000. I numeri sono quelli di `calc/appello_04.py`.

| | Prima | Dopo le rettifiche di 60 |
|---|---:|---:|
| Patrimonio di vigilanza | 480 | 420 |
| TCR (patrimonio / RWA) | 12,00% | 10,50% |
| Minimo comunicato | 10,0% | 10,0% |
| Capitale libero, in punti | 2,00 | 0,50 |
| Capitale libero, in milioni | 80 | 20 |
| Livello del P2G (11,5%) | sopra | sotto, mancano 40 milioni |

Il capitale libero prima è di 2,00 punti, cioè 80 milioni: è la perdita massima che la banca assorbe, a RWA invariati, senza scendere sotto il minimo. Dopo le rettifiche il patrimonio è 420, il TCR 10,50% e il capitale libero 0,50 punti, cioè 20 milioni. Il TCR è sopra il minimo del 10,0%, quindi nessun requisito è violato; è sotto l'11,5% del P2G, che però non è giuridicamente vincolante, quindi nessun obbligo giuridico è violato. Rispetto all'8% il cuscinetto sembrerebbe di 100 milioni, ma il cuscinetto vero è di 20. *(GDB 06, «Il requisito e l'orientamento di secondo pilastro»; «I coefficienti patrimoniali»)*

*Ricostituire il capitale libero di 2,00 punti, cioè un TCR del 12,0%.* Solo capitale, a RWA invariati: aumento di 60 milioni (12,0% di 4.000 meno 420). Solo RWA, a patrimonio invariato: RWA a 3.500, cioè una riduzione di 500 milioni, il 12,5% degli RWA. Via mista: 30 milioni di capitale (patrimonio 450) e RWA a 3.750, cioè una riduzione di 250 milioni. *(GDB 06, «L'ICAAP»)*

Il rispetto dei vincoli prudenziali è verificato nel continuo, oltre che almeno annualmente con lo SREP: la banca non può attendere il ciclo successivo per intervenire. *(GDB 06, «Lo SREP»)*
:::::

::::: {.callout kind="success" heading="A.2 · Risposta"}
**Nucleo.** Prima delle rettifiche il TCR è 12,00% (480 su 4.000): il capitale libero rispetto al minimo del 10,0% è 2,00 punti, cioè 80 milioni. Dopo le rettifiche di 60 il patrimonio è 420 e il TCR 10,50%: capitale libero 0,50 punti, cioè 20 milioni. La banca non viola il minimo (10,50% è sopra 10,0%). È sotto l'11,5% del P2G, ma il P2G non è giuridicamente vincolante: nessun obbligo violato. Il direttore sbaglia riferimento: un coefficiente si giudica rispetto al minimo della banca, non a una soglia unica come l'8%; il cuscinetto apparente sull'8% è 100 milioni, quello vero 20, e un'altra perdita di poco superiore farebbe violare il minimo.

**Passo oltre.** Per tornare a un TCR del 12,0% servono 60 milioni di capitale a RWA invariati, oppure RWA da 4.000 a 3.500 (500 in meno, il 12,5%) a patrimonio invariato, oppure una via mista (30 milioni di capitale e 250 di RWA in meno): sono le leve dell'ICAAP, aumentare il capitale o ridurre i rischi, anche combinate. L'aumento ricostituisce subito il cuscinetto senza toccare l'attività, ma richiede capitale nuovo; la riduzione degli RWA non lo richiede, ma comporta rinunciare a una parte dell'attività. Una scelta motivata è valida in entrambi i sensi; i vincoli sono verificati nel continuo, quindi non si può aspettare il prossimo SREP.
:::::

::::: {.callout kind="warning" heading="A.2 · Errore tipico"}
Rassicurarsi perché il TCR è sopra l'8%: il riferimento è il minimo comunicato alla banca, che qui è il 10,0%, e il capitale libero è la distanza da quel minimo. L'altro errore è trattare il P2G come un obbligo: scendere sotto il suo livello non è una violazione giuridica, perché deriva da aspettative di vigilanza. *(GDB 06, «Il requisito e l'orientamento di secondo pilastro»)*
:::::

# Chiave del test

**T.1) C.** Il rialzo dei tassi riduce il valore dei titoli obbligazionari, per la relazione inversa fra tassi e prezzi, e le banche con portafogli titoli più ampi sono più esposte. I tre rischi sono interconnessi: il rialzo può anche provocare la corsa dei depositanti al ritiro, il bank run, e i depositi a vista sono esigibili in ogni momento (la banca raccoglie a breve e impiega a lungo: trasformazione delle scadenze). La A inverte la relazione fra tassi e prezzi; la B nega l'interconnessione dei rischi; la D attribuisce a un problema di credito la crisi della Silicon Valley Bank, che la nota lega invece all'esposizione ai tassi. *(GDB 01, «I rischi della gestione»; «La trasformazione delle scadenze»)*

**T.2) B.** La piramide ha cinque livelli, in dollari: mass market sotto 100.000, affluent da 100.000 a 1 milione, HNWI da 1 a 5 milioni, VHNWI da 5 a 50 milioni, UHNWI oltre 50 milioni. Un patrimonio di 8 milioni è un VHNWI, e la clientela private comprende HNWI, VHNWI e UHNWI. La A indica la fascia inferiore (HNWI, fino a 5 milioni), la C esclude i VHNWI dalla clientela private, la D indica la fascia superiore (oltre 50 milioni). *(GDB 05, «La piramide della ricchezza»)*

**T.3) D.** La propensione al rischio (risk appetite) è il livello di rischio, complessivo e per tipologia, che la banca intende assumere per perseguire i suoi obiettivi strategici, e resta entro la Risk Capacity. La A attribuisce alla Risk Tolerance i limiti patrimoniali e regolamentari, che sono la Risk Capacity (la Risk Tolerance è la capacità di sopportare le perdite); la B attribuisce ai Risk Limits quella capacità, mentre i Risk Limits sono le soglie operative specifiche per attività; la C fa superare alla propensione la Risk Capacity, che invece ne è il limite. *(GDB 07, «Il Risk Appetite Framework»)*

**T.4) A.** Secondo il relatore, per il secondo driver il regolatore determina i coefficienti minimi di liquidità, l'organo amministrativo ha la responsabilità di rispettarli e il business quella di raccogliere la liquidità. La B assegna all'organo amministrativo il compito del regolatore; la C quello del business; la D riguarda la redditività corretta per il rischio, che il relatore tratta come terzo driver e non come compito del secondo. Sono valutazioni del relatore, che descrivono la prassi di una banca e non una regola del sistema. *(GDB 09, «Coefficienti minimi e responsabilità»; «I tre driver fondamentali»)*

**T.5) C.** Secondo lo schema del relatore il primo pilastro distingue tre rischi: per il credito l'approccio standard e quello dei rating interni (Foundation e Advanced); per il rischio operativo il Basic Indicator Approach, lo Standardised Approach (TSA) e gli Advanced Measurement Approaches; per il mercato lo Standardised Measurement Method e l'Internal Models Approach. La A assegna al credito i metodi del rischio operativo; la B assegna al mercato i metodi del credito; la D assegna al mercato gli Advanced Measurement Approaches, che sono del rischio operativo. *(GDB 10, «Le "regole del gioco": Basilea 2»)*
