---
corso: Politiche Finanziarie Aziendali
data: 2026-10-27
fonte: Audio/politiche_finanziarie_aziendali/politiche_finanziarie_aziendali_2026-10-27.txt
tipo: appunti-sintetici
tags: [appunti-sintetici, politiche-finanziarie-aziendali]
revisione: sintesi a punti degli appunti della stessa lezione
---

# IRS, cap e collar sul rischio di tasso

## Dove ci eravamo lasciati: la gestione del rischio

- Il risk management in azienda non è più solo copertura dei rischi principali (tasso, cambio): è diventato più complesso, con figure nuove, governance più ricca e comitati che monitorano le rischiosità.
- Il rischio non ha solo la coda negativa (calo di profitti e flussi, costo delle risorse finanziarie, interessi sui mutui, rischi di sostenibilità) ma anche un potenziale di upside.
- Gestire vuol dire anche capire se strumenti o presidi permettono di beneficiare della coda positiva.
- Il rischio reputazionale è il tipico esempio di rischio difficile da quantificare; per quelli quantificabili ci sono strumenti di copertura, di hedging.

## Gli strumenti derivati

- I derivati, usati in modo opportuno, tengono sotto controllo alcune variabili e limitano gli impatti negativi dei rischi.
- Sono futures e forward, opzioni e derivati che scambiano flussi legati a parametri sottostanti, come gli swap sui tassi di interesse.
- ==attenzione, perché gli strumenti derivati sono per natura complessi, quindi quando li si usa bisogna esserne abbastanza consapevoli, conoscerli==

## Il rischio di tasso e le alternative di copertura

- Un'azienda con un mutuo a tasso variabile, con un aumento dei tassi, può avere flussi di pagamento consistenti e cercare di coprirsi.
- Le alternative, alcune più costose: rifinanziarsi a tasso fisso (rinegoziazioni non sempre possibili), surrogare cambiando istituto (con spese di istruttoria e di apertura delle pratiche), swap, opzioni.
- Si vedono gli IRS, Interest Rate Swap, e il cap.

> [!question] Da verificare: la trascrizione riporta "l'utilizzo dei CAM" e si adotta "cap".

## Come è fatto un IRS

- Il contratto definisce, dalla data di stipula (trade date), il capitale nozionale di riferimento su cui si calcolano gli interessi.
- Un soggetto paga un tasso fisso e riceve dalla controparte un tasso variabile.
- ==Questo capitale non viene mai scambiato.==
- Si scambiano i flussi differenziali tra chi paga fisso e chi paga variabile.
- Si fissano data di inizio, scadenza (maturity), date di pagamento, tasso fisso e variabile, e la data di rilevazione del variabile, le fixing date.
- L'acquirente dello swap paga il fisso e ha una posizione lunga; per esempio l'impresa che incassa il variabile da una banca, che è il venditore.
- Nel plain vanilla il nozionale resta costante; esiste una versione in cui si adegua.
- La gamba fissa è la fixed leg, quella variabile la floating leg; la durata è un numero intero di anni.
- Esempio: un'azienda con mutuo a tasso variabile compra un IRS da una banca, paga il fisso (110) e incassa il variabile, e di periodo in periodo si calcola il differenziale; l'effetto è stabilizzare i pagamenti e, "se vogliamo", trasformare un tasso fisso in un tasso variabile.

> [!question] Da verificare: la trascrizione riporta "un tasso fisso in un tasso variabile", ma più avanti la docente dice "trasformare il tasso variabile in un tasso fisso".

- Se il variabile è sistematicamente più basso si paga di più; c'è una componente di rischiosità e si negozia sulla base di aspettative sui tassi.

## L'IRS amortizing

- Ha struttura analoga, ma il nozionale varia in base al valore residuo delle passività, perché i mutui non sono bullet ma hanno un piano di ammortamento con quota capitale e quota interessi.
- Gli interessi fissi e variabili sono calcolati su un nozionale che di periodo in periodo varia con quanto già ripagato.

## Vantaggi e svantaggi dell'IRS

- Svantaggio: nel periodo contrattualizzato non si beneficia di una riduzione del tasso variabile cui è indicizzata la passività, perché ci si è impegnati a pagare un tasso fisso.

> [!question] Da verificare: la trascrizione riporta "se mi corrono da un rialzo", probabilmente "se mi copro".

- Vantaggio: elimina il rischio di tasso per la durata, trasformando il tasso variabile in fisso.
- Si può negoziare un IRS su una scadenza diversa dalla passività: con un mutuo a vent'anni e un rialzo atteso nei prossimi tre anni si stipula un IRS a tre anni e poi si vede se continuare a coprirsi.

## Il cap

- È uno strumento opzionale: si esercita solo quando conviene, altrimenti si paga solo il premio.
- A fronte del premio, in percentuale sul valore nominale, l'acquirente riceve, nei periodi in cui il tasso variabile supera il tasso strike, il differenziale tra variabile e strike.
- Si paga fino allo strike, il massimo che si è disposti a pagare; con strike 4 e variabile sopra, la controparte paga tutto il differenziale.
- Sotto lo strike nulla è dovuto e si paga il tasso variabile (per esempio il 2, il 3).
- Il premio è pagato in un'unica soluzione alla sottoscrizione; il premio rateizzato è il cap running.
- Il contratto indica quando è dovuto il premio, come è calcolato, se è spalmato nel tempo o in un'unica soluzione.
- ==sono dei contratti che vanno studiati approfonditamente==

## Esempio di cap

- Mutuo a tasso variabile con interessi che salgono; il premio è pagato in T ed è pari a 5, quindi i flussi in T sono interessi più premio.
- Con soglia a 5% e oggi a 100 il cap è out of the money; in T1 e T2 si è sotto soglia e nessun differenziale è liquidato.
- Oltre la soglia di 115 paga il differenziale tra 116 e 115; complessivamente 1,15, e da 115 in poi il cap fissa il tetto massimo degli interessi.

> [!question] Da verificare: i valori 100, 115, 116, il premio 5, la soglia al 5% e "avremo 1,15" dipendono da una tabella che la trascrizione non riporta.

## Vantaggi e svantaggi del cap

- Svantaggio: premi elevati; più è basso lo strike price, prima il cap è in the money e più alto è il premio (con i tassi al 3% un cap a 3,5 costa di più), ma uno strike troppo alto perde efficacia.
- Lo strike si sceglie con la tolleranza e le simulazioni del risk management: fino a che livello si paga serenamente e oltre quale si vuole essere coperti.
- Vantaggio: protezione dal rialzo oltre lo strike e beneficio illimitato dei ribassi, perché con tassi più bassi si pagano tassi più bassi; ci si copre solo dal rialzo.

## Annullare il premio del cap vendendo un floor

- Il premio del cap si controbilancia vendendo un floor: il cap è il tetto massimo, il floor il tetto minimo, e sotto la soglia floor è chi vende a pagare il differenziale.
- Con un cap in acquisto e un floor in vendita, il premio incassato sul floor neutralizza quello pagato sul cap, con una struttura più complessa.
- Sopra lo strike del cap paga la controparte; sotto il floor prefissato paga chi ha venduto il floor.

> [!question] Da verificare: la trascrizione riporta "Ci sarà un put e un altro e un put in basso" e "se l'OP sta colpito", e non si stabilisce che cosa dicesse la docente.

- Lo si negozia se si prevede un andamento rialzista: ci si aspetta che il floor non sia mai in the money, nell'orizzonte temporale del collar.

> [!question] Da verificare: il passaggio "alternativamente si potrebbe tenere qui sopra e potrebbero essere erosi" non è chiaro.

## Vantaggi e svantaggi della strategia

- Svantaggio: limita il risparmio con una sostenuta riduzione del tasso variabile; è una copertura contro il rialzo meno onerosa di quella del cap, ma si perde tutto il beneficio dei tassi sotto lo strike floor.

> [!question] Da verificare: la trascrizione ha un tratto non udibile (puntini) dopo "una sostenuta riduzione del tasso variabile".

- Vantaggio: compensando premio incassato e premio pagato la strategia può diventare a costo zero e protegge dal rialzo "al di sotto di uno strike cap", il tasso limite.

> [!question] Da verificare: "al di sotto di uno strike cap" (il cap protegge oltre lo strike) e "relativamente al LEAS" non si ricostruiscono.

## Cap o IRS nella pratica

- Non è una regola d'oro: se ci si aspetta un aumento dei tassi si negozia spesso un IRS, se più graduale un cap, accettando la variabilità fino a una soglia.
- Sono strumenti molto comuni, per il rischio tasso a cui l'azienda è più esposta.
- Nel piano di studi c'è un corso dedicato ai derivati; per commodities, energia, petrolio e tasso di cambio servono derivati analoghi.

## Esercizio 1: swap su un BTP

- Dei tre esercizi si fa il primo, con un aspetto che nelle slide non c'è: misurare la convenienza degli strumenti.
- BTP acquistato a inizio anno: valore nominale 100, prezzo alla pari, cedola semestrale il primo maggio e il primo novembre, scadenza tra due anni (primo novembre n più due), tasso netto (tasso cedola) 11% annuo.
- Temendo un rialzo dei tassi si stipula uno swap con tassi fisso 11% e variabile tasso BOT più 0,5%.

> [!question] Da verificare: la trascrizione riporta "tremendo un rialzo" e "variabile tasso BOT 0,5%", e si adottano "temendo" e "tasso BOT più 0,5%" come nella serie «Lezione 15_Esercizi» (a.a. 2025-26, pagina 1).

- Richieste: le condizioni contrattuali dello swap e la tabella dei flussi netti dell'operazione base e dello swap.
- Tasso BOT atteso: 9,5% al primo maggio dell'anno n, 9,5 il 1 novembre, poi 9,75, 10,25, 10,75, 11%.

> [!question] Da verificare: la trascrizione riporta "costruire queste due porte", probabilmente "queste due parti" (condizioni e tabella).

### Punto a: le condizioni contrattuali

- Si individuano le condizioni tipiche (nozionale, periodicità semestrale e così via); è un long swap, l'acquirente paga fisso e incassa variabile.
- Il rischio è ricevere la cedola fissa del BTP quando i tassi di mercato salgono: si trasferisce il fisso alla controparte e si incassa un variabile, sperando sia più alto.

> [!question] Da verificare: "io vorrei ricevere una cedola più bassa" ha senso incerto (forse "mi ritroverei a ricevere").

### Punto b: la tabella dei flussi

- La tabella ha tempo, tasso dallo swap, flussi out (quelli che paga l'azienda) e flussi netti; i tempi vanno da zero a sei e il sei si scrive due volte perché a scadenza il BTP restituisce il valore nominale.

> [!question] Da verificare: la trascrizione ha tratti non udibili (puntini) mentre la docente costruisce la tabella, e si riporta ciò che è intelligibile.

- Gli anni sono due e "sono sostanzialmente sei periodi".

> [!question] Da verificare: due anni sono quattro semestri; la serie «Lezione 15_Soluzioni» (pagina 1) indica tre anni (sei semestri), e si riporta ciò che dice la docente.

- Il BTP costa 100 e paga cedole di 5,5 in ciascuno dei sei semestri (11% annuo), più il valore nominale alla scadenza.

> [!question] Da verificare: la trascrizione riporta "del 15%" e si adotta "11%", come nella serie «Lezione 15_Esercizi»; restano non chiari "che sono capitalizzato" e "L'azione dollaro".

- Con lo swap si trasferisce il fisso e si incassano 5,5, 5,625, 5,75; i flussi netti sono meno 100 oggi e poi 5, 5, 5,25, 5,375, 5,625, 5,75, eccetera.

> [!question] Da verificare: la serie «Lezione 15_Soluzioni» (pagina 2) riporta per lo swap 5, 5, 5,125, 5,375, 5,625, 5,75; si riporta ciò che dice la docente, e "portafoglio di riferimento" forse è il nozionale.

### Il rendimento con e senza lo swap

- Ci si chiede se la copertura sia stata conveniente: l'azienda si aspettava tassi sistematicamente più alti dell'11% annuo, 10,5%, e invece sono stati un po' più bassi; invece di 5,5 si incassa 5, 5 e 5,25, finché da un certo punto i tassi salgono sopra.
- Lo si misura con il TIR, confrontando il rendimento del BTP tenuto così com'è con quello dei flussi con il variabile incassato.
- Per equazioni di grado superiore al secondo servono strumenti come la funzione IRR di Excel.
- Il TIR è semestrale, e la docente dice "sarà 5,5 per cento su base annua, quindi annualizzato".

> [!question] Da verificare: la serie «Lezione 15_Soluzioni» (pagina 2) riporta 5,50% semestrale e 11,30% annuo; la trascrizione ha tratti non udibili mentre la docente scrive l'equazione ("La prima, ... 5.5, la ... più ... aperta").

- Per la capitalizzazione composta, il rendimento effettivo annuo del BTP tenuto senza swap sarebbe 11,30.
- Con lo swap, sostituendo i valori (7,5, 5,75, 5,75 e poi la scadetta), il risultato è 5,29% su base annua da 5,85%, quindi la copertura non è stata così conveniente: con il BTP tenuto e le cedole al 5,5 semestrale il rendimento sarebbe stato più alto.

> [!question] Da verificare: la serie «Lezione 15_Soluzioni» (pagina 2) riporta per lo swap un TIR del 5,29% semestrale e del 10,85% annuo; "essendo le volatilità, ossia in questo modo" non è chiaro.

- Era voluto: negoziando ==prendiamo a tutti gli effetti una posizione, ma senza avere la certezza==.
- Con un cap i profili sarebbero stati diversi; qui si è negoziato "un euro" e gli scambi vanno mantenuti fino a scadenza, quindi la copertura è efficace solo se i tassi vanno nella direzione prevista, e quando si negozia non lo si sa.

> [!question] Da verificare: la trascrizione riporta "abbiamo negoziato un euro", probabilmente "uno swap".

## Gli esercizi 2 e 3

- Si lasciano da fare: le soluzioni sono dettagliate e gli esercizi sono simili, con un finanziamento al posto del BTP e numeri leggermente diversi.
- Si guardano invece la simulazione e SEB, per evitare brutte sorprese all'esame.

> [!question] Da verificare: la trascrizione riporta "un VTP" e si adotta "BTP".

## Indicazioni per lo scritto con SEB

- Prima dello scritto la docente carica le indicazioni su Moodle; chi non ha accesso a Moodle scriva prima dell'esame.

> [!tip] Esame: prima dello scritto la docente carica su Moodle le indicazioni, comprese le versioni di SEB per sistema operativo (le chiede ad ASIT); chi non ha accesso a Moodle scrive alla docente prima dell'esame.

- Il giorno dell'esame si viene con il dispositivo carico, in aula 7A se la docente non ricorda male, dove dovrebbero esserci le prese.
- L'esame dura 25 minuti, a differenza dell'altro che dura più di un'ora, e si viene con i laptop carichi per non avere cavi.

> [!question] Da verificare: la trascrizione si interrompe tra "perciò se qualcuno..." e "per 25 minuti, perché il nostro esame".

> [!tip] Esame: lo scritto dura 25 minuti; si viene con il laptop carico, con la propria calcolatrice, senza smartphone; la docente distribuisce fogli protocollo.

## Gli orali

- Gli orali cominciano già dal primo pomeriggio dello scritto, in ordine alfabetico, in gruppi di tre e blocchi da mezz'ora: circa dodici persone il primo pomeriggio e tutto il giorno dopo.

> [!tip] Esame: gli orali sono in gruppi di tre, in blocchi da mezz'ora, in ordine alfabetico; subito dopo la prova la docente pubblica su Moodle gli ammessi e i non ammessi e un'indicazione di lista.

- Le indicazioni arrivano nei prossimi giorni, quando ASIT avrà risposto; tra lista non ufficiale e ufficiale gli iscritti sono intorno a una sessantina.

## I giorni disponibili per gli orali

- La docente chiede i giorni: lo scritto è il 2, il 3 ha l'esame con loro, il 4 si può procedere con gli orali, il 5 è il giorno prima di legislazione; tenere il 3 dal pomeriggio, il 4 e il 5 è "meglio di no", e non il sabato mattina.
- Si inizierebbe alle nove e mezza, con un'oretta di pausa pranzo, fino alle sei, sei e mezza; mancano due giorni alla chiusura della lista e col numero definitivo la docente scrive il calendario.
- Vorrebbe chiudere tutto tra il 3 e il 4 prima dell'altro esame, perché poi i corsi ricominciano; si può anche a corsi iniziati, ma è meglio chiudere un capitolo.

> [!question] Da verificare: la trascrizione riporta "il nostro esame è il 2" e poco dopo "il 3 ho l'esame con voi", e non si stabilisce la data dello scritto, né il mese.

## Prova della simulazione con SEB

- Si entra cliccando su Simulazione 3, lezione 15, che chiede una password: si riapre Moodle, ci si riloggha e si è dentro l'esame.
- Chi ha scaricato SEB doveva fare anche il test (due domandine, poi 999 e si esce); qualcuno è a posto, altri segnalano schermate rosse, messaggi strani, schermata nera.

> [!question] Da verificare: dopo "Altri problemi particolari? Sì." la trascrizione ha un tratto frammentario che non si ricostruisce.

### La password di uscita da SEB

- La password di uscita della simulazione è "underscore, mock out. Mock esame"; per fare la simulazione è sempre mock exam, tutto attaccato.

> [!tip] Esame: per uscire da SEB dopo aver inviato la prova serve una password di uscita, che la docente comunicherà il giorno dell'esame; senza, il computer resta bloccato.

> [!question] Da verificare: non si stabilisce la forma esatta della password della simulazione ("mock out", "mock exam").

- Il consiglio è salvare tutti i file e chiudere tutto.
- La docente chiede il livello di difficoltà delle domande, per scremare chi viene solo a vedere; ha scritto che non dovrebbe essere un problema.

> [!question] Da verificare: i tratti attorno ai due punti precedenti sono non udibili o frammentari ("salvate tutti i file, ... vari, chiudete tutto e ..."), e si riporta solo ciò che è intelligibile.

> [!tip] Esame: all'orale la docente non chiede esercizi, si chiacchiera.

## La rete Eduroam

- Per chi non usa Chrome, sul sito ci sono le indicazioni per usare Eduroam, che si usa anche nelle università in giro per l'Europa; ci si logga con le credenziali UniVE.
- La docente vorrebbe che anche il giorno dell'esame si usasse Eduroam, invece degli hotspot dei telefoni.

> [!question] Da verificare: "usate i telefoni e Chrome" e "Invece che i telefoni, gli hotspot dei telefoni" hanno senso non chiaro.
