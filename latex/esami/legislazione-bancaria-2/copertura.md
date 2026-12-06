# Copertura del volume d'orale LEGB-2 rispetto alle note della dispensa

Audit di presenza (non di verità): per ogni argomento delle 12 note `obsidian/04-Legislazione-Bancaria-2/` dice
se una risposta del volume lo contiene. Stati: `coperta` (la risposta dice la cosa), `parziale` (il volume ne
parla ma omette la parte indicata dopo «manca»), `esclusa: <motivo>` (non è materia d'orale per il criterio di
Silvio: niente storia, contorno, atti minori, manuale, FinTech, esempi). Nessuna lacuna aperta.
Ogni sezione porta lo SHA-256 della nota al momento dell'audit: `verifica_orale.py` avvisa se la nota è cambiata.

## Nota 01 — Accordi di Basilea · sha256 d39f7db4c4f1ca0e5cb6841d40f4b5888a357bc1e6b39059fa75d73528241e92

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | Home country control come principio di vigilanza | 01-D8 | coperta |
| 16 | Art. 5 TUB: finalità della vigilanza (manca efficienza e competitività del sistema (art. 5, c.1)) | 01-D1 | parziale |
| 22 | Vigilanza più ampia del controllo ex post | 01-D1 | coperta |
| 24 | «Supervisione»: termine non legislativo | — | esclusa: contorno |
| 30 | Prevenzione e disciplina della crisi | — | esclusa: manuale |
| 32 | Vigilanza informativa: dati alle autorità | 02-D1 | coperta |
| 33 | Vigilanza regolamentare, art. 53 TUB | 02-D3 | coperta |
| 34 | Vigilanza ispettiva | 02-D4 | coperta |
| 38 | Vigilanza strutturale della vecchia legge | 01-D1 | coperta |
| 40 | TUB: parametri oggettivi, autonomia imprenditoriale | 01-D1 | coperta |
| 40 | Requisiti preventivi degli esponenti (idoneità) | 12-D3, 06-D5 | coperta |
| 40 | Parametri prudenziali come rapporti patrimoniali | 01-D3 | coperta |
| 40 | Dal patrimonio di vigilanza ai fondi propri | 07-D1 | coperta |
| 42 | Modello regolamentare in crisi | — | esclusa: manuale |
| 46 | Comitato di Basilea nel 1974 | 01-D2 | esclusa: storia |
| 48 | Concordato 1975: gentleman's agreement | 01-D2 | esclusa: storia |
| 50 | Concordato 1983: home e host country control | 01-D8 | coperta |
| 50 | Concordato 1983: succursali e controllate (manca il riparto: succursali all'origine, controllate a entrambe (L84)) | 01-D8 | parziale |
| 50 | Fondi propri come «torta» per rischi | 11-D2 | coperta |
| 50 | Coefficiente 8% di Basilea I (manca l'attribuzione a Basilea I 1988) | 07-D5 | parziale |
| 52 | Concordato 1983 rivisto nel 1992 | 01-D8 | esclusa: storia |
| 52 | Vincolatività tramite regolamenti e direttive | 01-D2 | coperta |
| 56 | Basilea I: convergenza su capitale e coefficienti | 01-D3 | coperta |
| 58 | Vigilanza su parametri tecnici, non discrezionali | 01-D1 | coperta |
| 62 | Adeguatezza patrimoniale: definizione | 07-D1 | coperta |
| 62 | Emendamento 1996: rischi di mercato | 01-D3 | coperta |
| 64 | Critiche a Basilea I | 01-D3 | coperta |
| 68 | Basilea II: date 1999, 2004, 2007 | 01-D4 | esclusa: storia |
| 70 | Fonti attuative di Basilea II | 01-D4 | esclusa: atto minore |
| 74 | Primo pilastro: metodo standard o rating interni | 01-D4 | coperta |
| 75 | Secondo pilastro: controllo prudenziale | 01-D4 | coperta |
| 76 | Terzo pilastro: disciplina di mercato | 01-D4 | coperta |
| 80 | Convinzione degli anni Novanta sulla maturità | — | esclusa: storia |
| 82 | Vigilanza post-prudenziale: modelli vagliati dall'autorità | 01-D5 | coperta |
| 82 | Eliminazione dei vincoli su titoli poco liquidabili (manca il tema dei titoli) | 09-D7 | parziale |
| 82 | Derivati non regolati adeguatamente | 01-D5 | coperta |
| 84 | Prociclicità della regolazione | 01-D5 | coperta |
| 84 | Previsioni solo microeconomiche | 01-D5 | coperta |
| 86 | Limiti dei modelli interni delle banche (manca window dressing («window», «Lehman» assenti)) | 07-D8 | parziale |
| 90 | Critiche a Basilea II | 01-D5 | coperta |
| 94 | Date di Basilea III e applicazione UE | 01-D6 | esclusa: storia |
| 94 | Strumenti macro e micro-prudenziali (manca micro-prudenziale («micro-prudenziale» assente)) | 01-D6 | parziale |
| 96 | Da criteri quantitativi ad aspetti qualitativi | 01-D4 | coperta |
| 96 | Governance come presidio prudenziale | 06-D1 | coperta |
| 96 | Meccanismi unici europei da Basilea III | — | esclusa: manuale |
| 98 | Modello «post-post-prudenziale» | 01-D6 | coperta |
| 98 | Rischi di legalità tra i fattori | 01-D6 | coperta |
| 98 | Fit and proper: idoneità degli esponenti | 12-D3, 06-D5 | coperta |
| 98 | Digitalizzazione, EBA, intelligenza artificiale | — | esclusa: FinTech |
| 102 | Requisito complessivo 8% e lacune colmate | 01-D6 | coperta |
| 104 | Capitale: strumenti di migliore qualità | 01-D6 | coperta |
| 104 | Metodo più severo per il rischio di mercato | 08-D5, 08-D6 | coperta |
| 104 | Output floor: minimo con modelli interni | 01-D7 | coperta |
| 104 | Limiti alla variabilità delle RWA (manca il limite alla variabilità delle RWA) | 08-D1 | parziale |
| 105 | Riserve di conservazione, anticiclica, sistemiche | 07-D7 | coperta |
| 105 | Riserva per rischio sistemico, senza fonte Basilea | 01-D6 | coperta |
| 106 | Leverage ratio: non ponderato, supplementare | 01-D6, 07-D8 | coperta |
| 107 | Liquidity coverage ratio (LCR) | 09-D5, 01-D6 | coperta |
| 107 | Net stable funding ratio (NSFR) | 09-D5, 01-D6 | coperta |
| 107 | Date di LCR, NSFR e osservazione | — | esclusa: storia |
| 111 | Misure di II pilastro: fondi propri aggiuntivi | 11-D4, 01-D6 | coperta |
| 111 | Accantonamento, riduzione del rischio, restrizioni (manca accantonamento utili) | 01-D6, 11-D6 | parziale |
| 111 | Prove di stress nel secondo pilastro (manca il rinvio alla circ. 285 nel secondo pilastro) | 11-D3, 02-D6 | parziale |
| 111 | Aspettative di vigilanza non vincolanti | 11-D3, 11-D7 | coperta |
| 111 | Aspettativa disattesa: P2R | 11-D3 | coperta |
| 115 | Basilea IV: denominazione del pacchetto 2017 | 01-D7 | coperta |
| 115 | Rinvio al 2023, output floor al 2028 | 01-D7 | coperta |
| 115 | Semplificazione e comparabilità delle banche | 01-D7 | coperta |
| 117 | CRR III applicabile dal 2025 | 01-D7 | coperta |
| 117 | CRD VI e d.lgs. 208/2025 in vigore | 01-D7 | coperta |
| 117 | CRR II e CRD V: anticipazioni | 01-D7 | coperta |
| 119 | Profili ESG nell'ordinamento bancario | 11-D7 | coperta |
| 119 | Inasprimento fit and proper per esponenti (manca l'inasprimento CRD VI) | 12-D3 | parziale |
| 119 | Fit and proper dei partecipanti al capitale (manca il contenuto) | 17-D4, 17-D5, 13b-D1 | parziale |
| 119 | Modifiche alle fusioni (d.lgs. 208/2025) | 15-D3 | coperta |
| 119 | Criptoattività come nuovo rischio | — | esclusa: FinTech |
| 121 | Succursale di banche di paesi terzi | — | esclusa: atto minore |
| 125 | Standard non vincolanti: soft law | 01-D2 | coperta |
| 125 | Destinatari: autorità, non cittadini | 01-D2 | coperta |
| 127 | Recepimento: il vincolo nasce nell'Unione | 01-D2 | coperta |
| 129 | Pacchetti regolamento-direttiva, armonizzazione | — | esclusa: manuale |
| 129 | Elenco di CRR e CRD I–VI | — | esclusa: manuale |

## Nota 02 — Vigilanza Informativa · sha256 6da76b5802075c7e05a2fb58886830244c230ff008e69db6f953c287b2add89f

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | TUB non usa l'aggettivo «prudenziale» | 02-D1, 01-D1 | coperta |
| 16 | Bozza, convegno di Bari, traduzione inglese | — | esclusa: storia |
| 19 | Vigilanza ex post: o prudenziale o non vigilanza | 02-D1 | coperta |
| 21 | Tre forme di vigilanza: informativa, regolamentare, ispettiva | 01-D1 | coperta |
| 27 | Ordine alternativo delle tre forme | — | esclusa: contorno |
| 29 | Autorità creditizie contro autorità di vigilanza | — | esclusa: manuale |
| 33 | Art. 51: commi 1-bis e seguenti, origine | 02-D2 | coperta |
| 34 | Duplice disciplina: trasparenza e vigilanza informativa | 02-D2 | coperta |
| 38 | Ragioni per segnalare bene: sanzioni, reato, ritorno | 02-D1 | coperta |
| 40 | Sanzione art. 144 per artt. 51, 52, 52-bis (mancano art. 52 e 52-bis) | 14-D2 | parziale |
| 44 | Art. 51 c.1: segnalazioni, altri dati, bilancio | 02-D2 | coperta |
| 46 | Delegificazione: legge fissa l'obbligo, circolari il contenuto | 02-D2 | coperta |
| 48 | Richieste solo per le finalità dell'art. 5 | 02-D2 | coperta |
| 48 | Esempio: cellulare della dipendente in ispezione | — | esclusa: esempio |
| 50 | Commi 1-quater e 1-quinquies: personale ed esternalizzati | 02-D2, 12-D4 | coperta |
| 52 | Dati alla BCE (art. 10 reg. 1024/2013) | 02-D2 | coperta |
| 56 | Premessa Circ. 285: flusso informativo di ritorno | 02-D1 | coperta |
| 60 | Segnalazioni CRR parte terza e BCE fuori ambito | — | esclusa: manuale |
| 62 | Finalità: verificare l'osservanza dei coefficienti | 04-D2 | coperta |
| 64 | Finalità: evoluzione degli aggregati nel tempo | 04-D1 | parziale |
| 64 | Confronto della banca con il sistema | 04-D1, 02-D1 | coperta |
| 66 | Vigilanza e politica monetaria nel SEBC (manca il SEBC e il nesso con la politica monetaria) | 04-D2 | parziale |
| 66 | Vigilanza su base individuale e consolidata | 18-D1, 04-D1 | coperta |
| 68 | Bilancio con principi IAS/IFRS (d.lgs. 38/2005) | 04-D5 | coperta |
| 70 | Filtri e deduzioni: CET1 diverso dal patrimonio netto | 07-D4 | coperta |
| 72 | Poteri di BI sulle forme tecniche (Circ. 262) | 04-D5 | coperta |
| 72 | Abrogazione del d.lgs. 87/1992 (d.lgs. 136/2015) | — | esclusa: atto minore |
| 72 | Un solo insieme di dati per due destinatari | 04-D5 | coperta |
| 76 | Matrice dei conti: Circ. 272, invio entro 25 | 04-D2 | coperta |
| 76 | Trasmissione su rete interbancaria protetta | — | esclusa: contorno |
| 78 | Vigilanza cartolare: origine cartacea | — | esclusa: storia |
| 80 | Circuito di segnalazione e verifica automatica | 04-D1 | coperta |
| 86 | Analisi su due prospettive e flusso di ritorno | 04-D1 | coperta |
| 88 | Plausibilità del dato e verifiche formali | 04-D1 | coperta |
| 88 | Richieste di chiarimento «puffi» | — | esclusa: contorno |
| 90 | Riservatezza dei modelli BI, window dressing | — | esclusa: storia |
| 94 | Assunzione di personale BI da parte delle banche | — | esclusa: contorno |
| 96 | IA nelle banche e nella vigilanza | — | esclusa: FinTech |
| 98 | Contenuto della matrice prima della 2013/36 | — | esclusa: storia |
| 100 | COREP e FINREP armonizzati, ITS | 04-D1 | coperta |
| 100 | Segnalazioni non armonizzate, margini degli Stati | 04-D1 | coperta |
| 102 | Matrice non armonizzata, approccio sequenziale BCE | — | esclusa: manuale |
| 110 | Lettera di attestazione: responsabilità della banca | 04-D3 | coperta |
| 112 | Firmatari: quattro esponenti aziendali | 04-D3 | coperta |
| 119 | Rinnovo della lettera al cambio di firmatario | 04-D3 | coperta |
| 119 | Firma del rappresentante delle banche comunitarie | — | esclusa: contorno |
| 121 | Responsabilità degli organi per dati e procedure | 04-D3 | coperta |
| 123 | Elenco dei flussi della Circ. 285 cap. 7 (manca l'elenco) | 04-D3 | parziale |
| 125 | Voci e modalità della matrice (Circ. 272, 154) | 04-D2 | coperta |
| 126 | Tassi praticati alla clientela e tasso soglia | — | esclusa: atto minore |
| 127 | Segnalazioni statistiche su base consolidata | — | esclusa: atto minore |
| 128 | Centrale dei rischi come flusso segnaletico | 10-D3 | coperta |
| 129 | Segnalazione delle perdite | — | esclusa: atto minore |
| 130 | Segnalazione delle posizioni in default | — | esclusa: atto minore |
| 131 | Segnalazione degli organi sociali (Or.So.) | 04-D3 | parziale |
| 132 | Segnalazione dei sistemi di remunerazione | — | esclusa: atto minore |
| 133 | Archivio elettronico delle partecipazioni (APE) | 04-D3 | parziale |
| 135 | Analisi a distanza, detta cartolare | 04-D4 | coperta |
| 135 | Relazioni periodiche e relazione annuale guidata | — | esclusa: atto minore |
| 137 | Punteggi 1-5 su cinque profili e commissariamento | 04-D4 | coperta |
| 147 | Sei aree di rischio dell'analisi (manca il rischio di tasso d'interesse e l'elenco delle sei aree) | 11-D2, 04-D4 | parziale |
| 147 | Tre profili trasversali: patrimonio, redditività, governance | 04-D4 | coperta |
| 149 | Governance valutata anche qualitativamente | 04-D4 | coperta |
| 151 | Banche non uguali: art. 3 Cost., BCC, territorio (manca art. 3 Cost. e criterio territoriale (BCC, Nord-Sud)) | 04-D4 | parziale |
| 153 | Scala 1-4 e significato dei punteggi | 11-D5 | coperta |
| 160 | Punteggio finale come media aritmetica | 04-D4 | parziale |
| 162 | Analista può modificare il punteggio complessivo (manca il ruolo dell'analista e la sua responsabilità) | 04-D4 | parziale |
| 164 | ICAAP e ILAAP: autovalutazione della banca | 11-D1 | coperta |
| 166 | Processo di controllo in Circ. 285 Parte I | — | esclusa: manuale |
| 172 | Modelli standard BI/BCE o modelli propri validati (manca la scelta fra modelli standard e modelli propri validati) | 11-D1 | parziale |
| 176 | ICAAP e ILAAP presuppongono governo e controlli | 11-D1 | coperta |
| 178 | Governance misurabile; RegTech e SupTech | — | esclusa: FinTech |
| 180 | IA predittiva sulle società quotate | — | esclusa: FinTech |
| 182 | Responsabilità degli organi per ICAAP e ILAAP | 11-D1 | coperta |
| 186 | Nessuna corresponsabilità dell'autorità | 11-D1 | coperta |
| 186 | Capacità predittiva richiesta alla banca | — | esclusa: FinTech |
| 190 | SREP: BCE per significative, BI per le altre | 04-D4 | coperta |
| 192 | Elementi dello SREP: modello, governance, capitale, liquidità | 11-D1 | coperta |
| 194 | Confronto con la banca nello SREP | 04-D4, 11-D6 | coperta |
| 194 | Incontro annuale e resoconto ICAAP/ILAAP | 11-D1 | parziale |
| 196 | JST: gruppi di vigilanza congiunti, uno per banca | 11-D1 | coperta |
| 198 | Misure correttive: dialogo prima, poi interventi | 11-D6 | coperta |
| 200 | Controlli a distanza e ispettivi integrati | 04-D4 | coperta |
| 200 | Vigilanza informativa, regolamentare e ispettiva in sintonia | 02-D4 | coperta |
| 206 | Origine: solo sofferenze e incagli | 10-D1 | esclusa: storia |
| 206 | Reversibilità della difficoltà e recupero atteso | — | esclusa: contorno |
| 208 | Definizione di sofferenza (Circ. 272) | 10-D1 | coperta |
| 210 | Insolvenza diversa da inadempimento | 10-D1 | coperta |
| 210 | Liquidazione giudiziale come sofferenza (art. 121) (manca art. 121 d.lgs. 14/2019 e il nesso con la sofferenza) | 10-D7 | parziale |
| 210 | Classificazione indipendente dal recupero | 10-D1 | coperta |
| 212 | Sofferenza anche senza accertamento giudiziale: ragioni (manca la ragione prudenziale e il sovraindebitamento (l. 3/2012)) | 10-D1 | parziale |
| 214 | Incagli: difficoltà temporanee | 10-D1 | coperta |
| 214 | Sofferenze ispettive | 10-D8 | coperta |
| 216 | Tre categorie dal 2015 | 10-D1 | coperta |
| 222 | Inadempienza probabile: definizione | 10-D1 | coperta |
| 224 | Scadute e sconfinanti oltre 90 giorni (manca la soglia dei 90 giorni per la categoria) | 10-D1 | parziale |
| 226 | Deteriorate come macro-gruppo (NPL) | 10-D1 | coperta |
| 228 | Dubbio esito sostituito da perdite su crediti | 04-D5 | coperta |
| 232 | Segnalazione per intero, senza stima di recupero (manca la regola di matrice: importo intero, stima sulle perdite su crediti) | 10-D6 | parziale |
| 234 | Posizione singola in CR contro voce di matrice (manca che la voce di matrice somma le segnalazioni in Centrale) | 10-D3 | parziale |
| 238 | Default vicino all'insolvenza ma non coincide (manca che il default non coincide con insolvenza né sofferenza) | 10-D1 | parziale |
| 240 | Default: oltre 90 giorni dal 2019 | 10-D1, 04-D5 | coperta |
| 242 | Linee guida BCE 2017 e Addendum 2018 | 10-D2 | coperta |
| 244 | Accantonamento 100% dopo due anni (non garantiti) | 10-D2 | coperta |
| 245 | Garantiti: accantonamento graduale 40%-100% (manca la scaletta 40-86%) | 10-D2 | parziale |
| 247 | Linee guida non vincolanti: discostarsi motivando | 10-D2 | coperta |
| 249 | Reg. 2019/630: deduzione dal CET1 | 10-D2 | coperta |
| 253 | Art. 52: organo interno referente della vigilanza | 05-D5, 05-D6 | coperta |
| 253 | Art. 52 c. 4-bis: trasmissione alla BCE | — | esclusa: atto minore |
| 257 | Vecchia formulazione: verbali e dieci giorni | 05-D6 | esclusa: storia |
| 262 | Tre difetti della vecchia formulazione | 05-D6 | esclusa: storia |
| 268 | Conflitto con antiriciclaggio (d.lgs. 231/2007) | — | esclusa: storia |
| 272 | Riscrittura dell'art. 52 nel 1998 e nuovi 52-bis/ter | 05-D6, 05-D7 | esclusa: storia |
| 276 | Comma 1 vigente: informa senza indugio | 05-D6 | coperta |
| 278 | Prerogativa del singolo sindaco di informare BI (manca la prerogativa attuale) | 05-D6 | parziale |
| 278 | Statuto assegna i compiti all'organo di controllo | 05-D5 | coperta |
| 280 | Soglia di rilevanza: cosa segnalare, nel dubbio (manca: non ogni errore va segnalato) | 05-D6 | parziale |
| 282 | Comma 2 revisore: gravi violazioni | 05-D6 | coperta |
| 282 | Comma 2-ter: altri dati del revisore su richiesta | — | esclusa: atto minore |
| 286 | Comma 3-bis: rimozione del revisore | 05-D6 | coperta |
| 288 | Organo di controllo come fonte informativa | 05-D5 | coperta |
| 290 | Raccordo organo-vigilanza dal 1936 | 05-D5 | esclusa: storia |
| 292 | Coppia violazioni/irregolarità ricorre nel TUB | — | esclusa: contorno |
| 294 | Violazione: mancato rispetto di una norma | 05-D6 | coperta |
| 296 | Irregolarità: anomalia più ampia della violazione | 05-D6 | coperta |
| 296 | Esempio del consiglio che discute a lungo | — | esclusa: esempio |
| 300 | Esempio: lentezza decisionale segnalata alla vigilanza | — | esclusa: esempio |
| 304 | Canale interno esteso al personale (52-bis) | 05-D7 | coperta |
| 306 | 52-bis c.1: procedure interne obbligatorie per la banca | 05-D7 | coperta |
| 308 | Whistleblowing: facoltà del personale | 05-D7 | coperta |
| 310 | Personale: solo violazioni, non irregolarità | 05-D7 | coperta |
| 310 | Dirigente e DG sono esecutivi, non segnalano irregolarità | — | esclusa: atto minore |
| 312 | Comma 2: riservatezza, tutela, canale autonomo | 05-D7 | coperta |
| 313 | Due casi di ritorsione (esempi) | — | esclusa: esempio |
| 315 | Riservatezza come nell'antiriciclaggio | — | esclusa: contorno |
| 319 | Responsabile dei sistemi interni e canali alternativi | 05-D7 | coperta |
| 321 | Comma 3: segnalazione non viola il rapporto di lavoro | 05-D7 | coperta |
| 327 | 52-ter c.1: BI riceve segnalazioni dal personale | 05-D7 | coperta |
| 331 | 52-ter c.2: tutela e condizioni di ricezione (manca: BI può fissare condizioni, limiti e procedure) | 05-D7 | parziale |
| 335 | 52-ter c.3: informazioni solo per la vigilanza | 05-D7 | coperta |
| 337 | Modulo BI: dati del segnalante e documento | — | esclusa: atto minore |
| 339 | 52-ter c.4-bis: inoltro alla BCE | 05-D7 | coperta |
| 341 | Canale esterno non subordinato all'interno | 05-D7 | coperta |
| 343 | Caso Banca Popolare di Vicenza e Veneto Banca | — | esclusa: storia |
| 347 | Definizione di analisi macroprudenziale | 02-D6 | coperta |
| 349 | Focus sistemico e prove di stress | 02-D6 | coperta |
| 351 | Competenza nazionale e notifica alla BCE | 02-D6 | coperta |
| 351 | Riserva di rischio sistemico (1%, 2024) | 02-D6 | coperta |

## Nota 03 — Vigilanza Regolamentare Adeguatezza e Rischi · sha256 64fc36a31af51afb8aaf9ee7925200df23bb903042d173e33dda787c94d7ca4d

| riga | argomento | id | stato |
|---|---|---|---|
| 14 | Art. 53: potere regolamentare autonomo della BI | 02-D3 | coperta |
| 16 | Testo previgente: CICR e comma 3 | — | esclusa: storia |
| 20 | Elenco materie dell'art. 53, comma 1 | 02-D3, 06-D1 | coperta |
| 22 | Lettera c) partecipazioni detenibili abrogata | 02-D3 | coperta |
| 28 | Evoluzione storica delle lettere dell'elenco | — | esclusa: storia |
| 30 | Lettere a) e b): patrimonio e tipi di rischio | — | esclusa: contorno |
| 32 | CRD e CRR come trasposizione di Basilea 3 | 01-D2, 01-D7 | coperta |
| 32 | Atti quasi regolamentari non vincolanti (mancano linee guida e Q&A dell'ABE) | 10-D2, 11-D7 | parziale |
| 34 | Art. 53 c.2-bis: modelli interni autorizzati | 08-D3, 08-D1 | coperta |
| 34 | Competenza tecnica e indipendenza delle ECAI | 08-D2 | coperta |
| 36 | Dati agenzie di rating: deroga alla privacy | — | esclusa: atto minore |
| 40 | Patrimonio come indice della capacità di rischio | 07-D1 | coperta |
| 40 | Approccio per blocchi e prime direttive | — | esclusa: storia |
| 42 | Patrimonio di vigilanza diverso dal netto | 07-D1, 07-D4 | coperta |
| 44 | Patrimonio di base e supplementare | 07-D1 | coperta |
| 47 | Azioni proprie scomputate dal capitale | 07-D1, 07-D4 | coperta |
| 49 | Prestiti subordinati nel limite del base (manca il tetto al patrimonio di base e la perdita dell'eccedenza) | 07-D1 | parziale |
| 51 | Soglia minima: capitale iniziale (art. 93) (manca la conseguenza: perdita dell'autorizzazione e uscita dal mercato) | 07-D3 | parziale |
| 53 | Da patrimonio di vigilanza a fondi propri | 07-D1 | coperta |
| 59 | Venuto meno il vincolo classe 2 ≤ classe 1 | 07-D1 | coperta |
| 61 | Classi di capitale: CRR, non TUB né circolare | — | esclusa: manuale |
| 63 | Cripto-attività nei fondi propri | — | esclusa: FinTech |
| 67 | Fondi propri: CET1, AT1, classe 2 | 07-D1, 07-D2 | coperta |
| 69 | CET1: azioni ordinarie e riserve di utili | 07-D2, 07-D4 | coperta |
| 70 | AT1: strumenti assimilabili alle azioni | 07-D2 | coperta |
| 71 | Classe 2: ibridi e subordinati | 07-D2 | coperta |
| 75 | Coefficiente di solvibilità: definizione | 07-D5 | coperta |
| 79 | Soglia 8% e deroga al 7% (manca la deroga al 7% per le banche di gruppo) | 07-D5 | parziale |
| 81 | Coefficiente: più capitale o meno rischio | 07-D5 | coperta |
| 83 | Ponderazione per categoria; cinque classi di Basilea I | 01-D3, 07-D5 | coperta |
| 83 | Allegato A circ. 229 (partecipazioni al 200%) | — | esclusa: atto minore |
| 85 | Nessuna distinzione dentro la categoria | 07-D5 | coperta |
| 87 | Coefficiente sostituito dai requisiti di fondi propri | 07-D5 | coperta |
| 87 | Rischio riferito all'intero rischio della banca | 07-D5 | coperta |
| 89 | Primo e secondo pilastro dei rischi | 07-D5, 11-D2 | coperta |
| 89 | Ruolo del CRR sui requisiti patrimoniali | — | esclusa: manuale |
| 91 | Requisito 8%, più della metà in CET1 | 07-D5 | coperta |
| 95 | Riserve per rischi esogeni alla banca (manca la ragione dei rischi esogeni alla banca (ciclo, crisi di mercato)) | 07-D7, 01-D5 | parziale |
| 97 | Buffer di CET1 che si sommano ai minimi | 07-D7 | coperta |
| 99 | Riserva di conservazione 2,5% | 07-D7 | coperta |
| 100 | Riserva anticiclica | 07-D7 | coperta |
| 101 | Dotazione per G-SII e O-SII | 07-D7 | coperta |
| 102 | Riserva di rischio sistemico (SyRB) | 02-D6, 07-D7, 01-D6 | coperta |
| 104 | Requisito combinato: limiti alle distribuzioni | 07-D7 | coperta |
| 106 | Stress test di capitale (manca lo scopo di monitoraggio sulle significative e l'uso per le meno significative) | 02-D6 | parziale |
| 108 | Leverage ratio 3% | 07-D8 | coperta |
| 110 | MREL: passività svalutabili o convertibili | 22-D1 | coperta |
| 110 | TLAC per le G-SIB | 22-D1 | coperta |
| 114 | Art. 53 c.1 lett. b): delegificazione del rischio | 02-D3 | coperta |
| 116 | Building block approach | 11-D2 | coperta |
| 120 | Rischio di credito, blocco principale | 11-D2 | coperta |
| 120 | Rischio di controparte (art. 272 CRR) | 08-D4 | coperta |
| 121 | Trasformazione delle scadenze e liquidità | 09-D7 | coperta |
| 122 | Investimenti immobiliari poco liquidabili | 09-D7 | coperta |
| 123 | Partecipazioni poco liquidabili | 13-D1 | coperta |
| 124 | Rischi di mercato: titoli, merci, cambi | 08-D5 | coperta |
| 125 | Rischio operativo, incluso informatico | 08-D7 | coperta |
| 126 | Rischio legale nel rischio operativo | 08-D7 | coperta |
| 127 | Governance come componente di rischio | 01-D6 | coperta |
| 128 | Rischio reputazionale | 05-D3, 11-D2 | coperta |
| 129 | Rischio sistemico: riserva di capitale | 11-D2 | coperta |
| 131 | Emersione storica dei rischi di governance e legali | — | esclusa: storia |
| 135 | Rischio di credito: definizione | 08-D1 | coperta |
| 137 | Limite agli impieghi: vigilanza strutturale | 08-D1 | coperta |
| 137 | Regola pratica sull'aumento degli impieghi | — | esclusa: contorno |
| 139 | Concentrazione e frazionamento del credito | 09-D1 | coperta |
| 141 | Misurazione: art. 107 CRR, due metodi | 08-D1 | coperta |
| 143 | IRB solo se autorizzato (art. 143) | 08-D1 | coperta |
| 145 | Classi di esposizione per controparte (art. 112) | 08-D2 | coperta |
| 147 | Ponderazioni da valutazioni ECAI | 08-D2 | coperta |
| 147 | Riconoscimento ECAI (artt. 135 ss.) | — | esclusa: atto minore |
| 149 | Coefficiente di capitale totale come erede | 07-D5 | coperta |
| 151 | Valore dell'esposizione e default | — | esclusa: contorno |
| 153 | IRB: variante base e avanzata | 08-D1 | coperta |
| 153 | Parità concorrenziale con l'IRB | 08-D1 | coperta |
| 155 | Validazione del modello IRB | 08-D3 | coperta |
| 157 | Istanza IRB e obblighi successivi (manca l'istanza, il monitoraggio del credito, l'obbligo di rispettare la metodologia approvata) | 08-D3 | parziale |
| 159 | Basilea 3 (2017): output floor 72,5% | 08-D1 | coperta |
| 159 | SME supporting factor | — | esclusa: atto minore |
| 161 | Centrale dei rischi per rischi emergenti | 10-D3 | coperta |
| 165 | Frazionamento come regola di buon senso | — | esclusa: contorno |
| 167 | Grandi esposizioni regolate dal CRR | 09-D1 | coperta |
| 167 | Limiti su tutti i rischi verso il cliente (manca che i limiti valgono per tutti i rischi, non solo il credito) | 09-D1 | parziale |
| 169 | Art. 392 CRR: soglia del 10% | 09-D1 | coperta |
| 171 | Parametro: capitale di classe 1 | 09-D1 | coperta |
| 173 | Cliente: società di capitali e di persone (manca il lato delle società di capitali (responsabilità limitata al conferimento)) | 09-D2 | parziale |
| 175 | Esempio dei soci di snc e srl | — | esclusa: esempio |
| 177 | Connessioni giuridiche ed economiche | 09-D2 | coperta |
| 179 | Connessione economica: lavoro per conto terzi | 09-D2 | coperta |
| 181 | Art. 395 CRR: limite del 25% | 09-D1 | coperta |
| 183 | Limite individuale 40% poi 25% | — | esclusa: storia |
| 183 | Limite globale abolito | 09-D1 | coperta |
| 185 | Calcolo del 10% senza ponderazione (manca il calcolo del 10% senza ponderazione) | 09-D1 | parziale |
| 187 | Regole di comportamento (art. 393) (manca la natura di regole di comportamento e la responsabilità dei vertici) | 09-D1 | parziale |
| 189 | Violazione anche con limiti rispettati | 14-D2 | parziale |
| 191 | Centrale dei rischi e centrale dei bilanci | 09-D2 | coperta |
| 191 | Conoscenza del mercato del cliente | — | esclusa: esempio |
| 193 | Monitoraggio per tutta la durata | 09-D1 | coperta |
| 193 | Competenze dell'ufficio fidi | — | esclusa: contorno |
| 195 | Limite da rispettare per tutta la durata (manca l'obbligo di rispettare il limite per tutta la durata del finanziamento) | 09-D1 | parziale |
| 195 | Sanzione amministrativa art. 144 | 14-D2 | coperta |
| 197 | Conseguenze civilistiche del superamento | — | esclusa: contorno |
| 199 | Art. 53 c.4: soggetti collegati | 13-D7 | coperta |
| 201 | Art. 2391 c.c. e obbligo di notizia (manca l'art. 2391 c.c. (primo comma, obbligo di notizia)) | 13-D7 | parziale |
| 201 | Procedure: parere degli indipendenti | 13-D7 | coperta |
| 201 | Separatezza banca-industria | 13-D2 | coperta |
| 203 | Sospensione dei diritti amministrativi (c. 4) | — | esclusa: atto minore |
| 203 | Comma 4-quater: conflitti in altri rapporti | — | esclusa: atto minore |
| 203 | Remunerazioni rimesse all'assemblea (c. 4-quinquies) | 06-D7 | coperta |
| 203 | Nullità del patto non conforme (c. 4-sexies) | 06-D7 | coperta |
| 205 | Art. 136 TUB: procedura e ratio | 06b-D1 | coperta |
| 211 | Art. 136 come reato con pena | 14-D1 | parziale |
| 211 | Norme penali del TUB (artt. 130-140-bis) | 14-D1 | coperta |
| 211 | Art. 88 dir. 2013/36/UE sui prestiti agli esponenti | — | esclusa: atto minore |
| 213 | Centrale dei rischi: banca dati BI, origine 1962 | 10-D3 | coperta |
| 217 | Consultazione contro il multi-affidamento | 10-D3 | coperta |
| 219 | Storia: soglia 75.000 euro e centralina ABI | 10-D4 | coperta |
| 221 | Soglia 30.000 euro e sofferenza da 250 euro | 10-D4 | coperta |
| 223 | Banche dati private (CRIF), semaforo sotto 30.000 (manca: CRIF, semaforo e posizioni sotto 30.000 euro) | 10-D4 | parziale |
| 225 | Obbligo di segnalare sopra soglia | 10-D4 | coperta |
| 225 | Codice CR e ramo di attività economica | — | esclusa: contorno |
| 227 | Concentrazione per settore e area geografica (manca: concentrazione per settore o area, non solo per singolo cliente) | 09-D1 | parziale |
| 229 | Garanzie: chirografario contro ipoteca nel rischio (manca: garanzie come criterio di valutazione del credito) | 08-D2 | parziale |
| 231 | Flusso di ritorno gratuito; prima informazione a pagamento | 10-D3 | coperta |
| 233 | Segnalazione immediata del peggioramento a sofferenza (manca: segnalazione immediata del peggioramento, senza attendere la mensile) | 10-D3 | parziale |
| 235 | Esempio: mutuo e monitoraggio del cliente | — | esclusa: esempio |
| 237 | Reazione della banca alla segnalazione altrui: garanzie, rientro | 10b-D1 | coperta |
| 239 | Prima informazione: pagamento e documentazione (manca: obbligo di conservare la documentazione che giustifica la richiesta) | 10-D3 | parziale |
| 241 | Contenuto della prima informazione (manca: numero di banche, tipo di linea, qualità del credito (vivo, anomalo, sofferenza)) | 10-D3 | parziale |
| 241 | Accesso identificato e monitorato; uso dei dati (manca: accesso identificato e monitorato) | 10-D3 | parziale |
| 243 | Dato inserito dalla banca: l'omissione altera il dato | 10-D8 | coperta |
| 245 | Sofferenze ispettive | 10-D8 | coperta |
| 247 | Sofferenze rettificate: confronto con altri operatori | 10-D8 | coperta |
| 249 | Esempio Alpha SRL (banche 1, 2, 3) | — | esclusa: esempio |
| 251 | Scarto tra sofferenze come segnale d'allarme | 10-D8 | coperta |
| 253 | Tipi di segnalazione erronea (manca: tipi di errore (cliente mai affidato, importo errato, pagamento regolare)) | 10-D5 | parziale |
| 255 | Scenario: mutuo rifiutato per segnalazione altrui | — | esclusa: esempio |
| 257 | BI non risponde della segnalazione (manca: non responsabilità di BI per giurisprudenza) | 10-D5 | parziale |
| 259 | Responsabilità contrattuale, extracontrattuale, precontrattuale (manca: responsabilità extracontrattuale verso non cliente e precontrattuale) | 10-D6 | parziale |
| 261 | Sanzioni per sofferenze errate; reato di ostacolo (art. 2638) | 04-D3, 14-D1 | coperta |
| 263 | Danno tra banche: art. 2043, danno ingiusto | 10b-D2 | coperta |
| 265 | Diritto di accesso dell'interessato alla propria posizione | 10-D5 | coperta |
| 267 | Tutela dati personali: Garante, dati sensibili, CRIF (manca: ruolo del Garante, dati bancari come sensibili, consenso alla trasmissione a CRIF) | 10-D5 | parziale |
| 271 | Despecializzazione: regole sul MLT e limiti abrogati | 09-D7 | coperta |
| 275 | Limiti a immobili e partecipazioni; lettera c) art. 53 | 09-D7 | coperta |
| 277 | Vecchie istruzioni: tre capitoli e approccio a blocchi | — | esclusa: storia |
| 279 | Liquidità algoritmica (art. 411) e circolare 285 P.III cap. 10 | 09-D7 | coperta |
| 281 | Premessa: tipicità e divieto della speculazione immobiliare | 09-D7 | coperta |
| 283 | Immobili strumentali e art. 10 TUB | 09-D7 | coperta |
| 285 | Vendita di strumentale con plusvalenza (manca: vendita di immobile strumentale con plusvalenza) | 09-D7 | parziale |
| 287 | Plusvalenza non può derivare da attività immobiliare | — | esclusa: esempio |
| 289 | Caso del terreno acquistato in vista di variazione urbanistica | — | esclusa: esempio |
| 291 | RAF e quota eccessiva di immobili (manca: collocazione nel RAF e limite alla quota di immobili per illiquidità) | 09-D7 | parziale |
| 293 | Immobili e partecipazioni entro i fondi propri | 09-D7, 13-D3 | coperta |
| 295 | Tutela delle ragioni creditorie; gestione delle garanzie (manca: tutela delle ragioni creditorie e gestione delle garanzie) | 13-D7 | parziale |
| 297 | Immobili da recupero crediti: smobilizzo in crisi (manca: rischio di smobilizzo e perdite quando molti immobili arrivano sul mercato) | 09-D7 | parziale |
| 299 | Immobili strumentali: definizione (Sez. II, par. 1) | 09-D7 | coperta |
| 301 | Strumentalità più ampia dell'art. 10 c.3 (manca: la strumentalità è più ampia dell'art. 10 c.3) | 09-D7 | parziale |
| 303 | Immobili per l'alloggio dei dipendenti | 09-D7 | coperta |
| 305 | Immobili di servizio per la dirigenza (manca: la categoria degli immobili di servizio per la dirigenza) | 09-D7 | parziale |
| 307 | Delibera motivata del CdA per l'acquisto (manca: la delibera motivata del CdA come condizione dell'acquisto) | 09-D7 | parziale |
| 309 | Presidi organizzativi e politica di gestione delle garanzie (par. 2) | — | esclusa: atto minore |
| 313 | Superamento del limite per recupero crediti; rientro in quattro anni | 09-D7 | coperta |
| 315 | Limite aggregato a immobili e partecipazioni | 13-D3 | coperta |
| 317 | Superamento sanzionabile; niente vendita immediata (manca: sanzionabilità del superamento e perdite del 60-70% con vendita immediata) | 09-D7 | parziale |
| 319 | Garanzie alternative; immobili imposti dal curatore (manca: garanzie alternative (pegno su titoli) e dazione in pagamento imposta dal curatore) | 09-D7 | parziale |
| 321 | Rischio di raccolta e rischio di liquidità | 09-D4 | coperta |
| 328 | Riserva obbligatoria: calcolo al 15 del mese, 27,5% (manca: calcolo sui depositi a vista al 15 del mese e conto di riserva) | 09-D4 | parziale |
| 330 | Riserva come politica monetaria; non tutela i depositanti | 09-D4 | coperta |
| 332 | Storia: divorzio Tesoro-BI, leggi 1992-1993 | — | esclusa: storia |
| 334 | Aliquota BCE all'1% | 09-D4 | coperta |
| 336 | Rischio di liquidità: funding e market liquidity | 09-D6 | coperta |
| 340 | Governo del rischio di liquidità e piani di emergenza | 09-D6 | coperta |
| 343 | Copertura della liquidità (LCR), trenta giorni | 09-D5 | coperta |
| 344 | Finanziamento stabile (NSFR), un anno | 09-D5 | coperta |
| 346 | Introduzione graduale dei requisiti | 09-D5 | coperta |
| 348 | Circolare 285, Parte prima, Titolo IV, cap. 6 | 09-D6 | coperta |
| 350 | Rischio di mercato: definizione | 08-D5 | coperta |
| 352 | Rischi di mercato con il TUB: servizi di investimento | 08-D5 | coperta |
| 354 | Portafoglio immobilizzato e non immobilizzato | 08-D5 | coperta |
| 361 | Divieto di trasferimento tra portafogli (manca: il trasferimento è subordinato ad autorizzazione preventiva della vigilanza) | 08-D5 | parziale |
| 363 | IFRS 9 e portafoglio di negoziazione | 08-D5 | coperta |
| 365 | Disciplina nel CRR, armonizzazione piena | 08-D5 | coperta |
| 367 | Rischio di posizione: mercato ed emittente (manca: definizione (andamento del mercato e situazione dell'emittente)) | 08-D6 | parziale |
| 369 | Rischio di posizione e concentrazione (manca: legame con il rischio di concentrazione e il frazionamento) | 08-D6 | parziale |
| 371 | Rischio di regolamento: definizione, art. 378 CRR | 08-D4 | coperta |
| 377 | Esempio del riporto | — | esclusa: esempio |
| 379 | Requisito che cresce con il ritardo | 08-D4 | coperta |
| 381 | Revocatoria: banche molto esposte | 10-D7 | coperta |
| 383 | Par condicio e azione revocatoria del curatore | 10-D7 | coperta |
| 387 | Ruolo generale del curatore | — | esclusa: contorno |
| 389 | Operazioni anomale del creditore avvantaggiato | 10-D7 | coperta |
| 391 | Esempio della villa venduta a 200.000 euro | 10-D7 | esclusa: esempio |
| 395 | Rischio per chi compra immobili a prezzo basso | — | esclusa: esempio |
| 397 | Effetti della revoca: il bene torna nell'attivo | 10-D7 | coperta |
| 401 | Apertura di credito e rimesse in conto corrente | 10-D7 | coperta |
| 407 | Non segnalare a sofferenza per tenere la situazione | 10-D7 | coperta |
| 411 | Periodo sospetto della revocatoria | 10-D7 | coperta |
| 413 | Vigilanza: evitare la segnalazione tardiva | 10-D7 | coperta |
| 415 | Tre professionalità nella gestione del credito | — | esclusa: manuale |
| 419 | Aspettative di vigilanza: non vincolanti | 11-D7 | coperta |
| 421 | Fonti: BCE 2020 e Banca d'Italia 2022 | 11-D7 | coperta |
| 423 | Orientamenti EBA/GL/2020/06 | — | esclusa: atto minore |
| 425 | Mancato rispetto: nessuna sanzione certa | 11-D7 | coperta |
| 429 | Penalizzazione nel punteggio, non sanzione | 11-D7 | coperta |
| 431 | Documento BI 2022 sui rischi climatici: indicazioni non vincolanti | 11-D7 | coperta |
| 435 | Esempi assicurativo (grandine) e fotovoltaico | — | esclusa: esempio |
| 439 | Impatti su rischi di mercato, operativi, reputazionali (manca: indicazione degli impatti su rischi di mercato, operativi e reputazionali) | 11-D7 | parziale |
| 441 | Aspettativa n. 8: rischi climatici in tutto il processo del credito | 11-D7 | coperta |
| 445 | Mutuo: dove si trova la casa (argine, alluvione) | 11-D7 | coperta |
| 447 | Prime aspettative e interlocuzione con gli intermediari | — | esclusa: contorno |

## Nota 04 — Vigilanza Regolamentare Partecipazioni · sha256 20363b6f4cf51ddfeac9d49888c470ff4000b30c2116866cabba821a79b9c0b5

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | Rischio di mercato: definizione e fonti | 08-D5 | coperta |
| 18 | Rischio su merci e pegno a copertura | 08-D5 | coperta |
| 20 | Cambiale tratta con cessione della provvista | — | esclusa: contorno |
| 22 | Rischio di posizione su merci | 08-D5, 08-D6 | coperta |
| 24 | Rischio di cambio, trasversale ai titoli | 08-D5, 08-D6 | coperta |
| 28 | Definizione nella circolare 263, abrogata | 08-D7 | coperta |
| 30 | Definizione di rischio operativo e sue esclusioni | 08-D7 | coperta |
| 34 | Cause eterogenee: persone, sistemi, eventi esterni | 08-D7 | coperta |
| 35 | Rischio giuridico: contenzioso e interpretazione | 08-D7 | coperta |
| 37 | Rischio informatico e TIC nel rischio operativo | 08-D7 | coperta |
| 37 | Esempi: caduta dei collegamenti; millennium bug (anche righe 39) | — | esclusa: esempio |
| 41 | Rischio giuridico da mutamento di norme o interpretazione (manca: rischio da mutamento sopravvenuto su prassi conforme) | 08-D7 | parziale |
| 41 | Esempi: anatocismo; usura sopravvenuta | — | esclusa: esempio |
| 43 | Metodo standardizzato unico (Basilea 2017) | 08-D7 | coperta |
| 43 | Componente storica delle perdite, banche medie (manca: per banche di medie dimensioni, la storia delle perdite) | 08-D7 | parziale |
| 47 | Abrogazione lett. c) e regime transitorio | 13b-D1, 02-D3 | coperta |
| 49 | Separatezza: divieto assoluto eliminato | 13-D2 | coperta |
| 51 | Despecializzazione: banche non più uguali | 13-D2 | esclusa: manuale |
| 55 | Categorie storiche di banche e vincoli | 13-D2 | esclusa: storia |
| 61 | Direttiva 2007/44/CE e d.lgs. 21/2010 | 13-D2 | esclusa: storia |
| 63 | CRD VI: controllo preventivo sulle acquisizioni | 13-D2, 13b-D1 | coperta |
| 63 | Tre strumenti di controllo prima del 2024 | — | esclusa: storia |
| 65 | Art. 57-bis e art. 61-bis | 13b-D1 | coperta |
| 65 | Delegificazione come tecnica legislativa | 02-D3 | esclusa: manuale |
| 67 | Ragione della modifica: armonizzazione UE | 13b-D1 | coperta |
| 69 | Art. 57-bis co. 1: autorizzazione preventiva | 13b-D1 | coperta |
| 69 | Primo criterio: rispetto delle regole post-acquisizione | 13b-D1 | coperta |
| 69 | Esempio: banca acquisita con parametri deboli | — | esclusa: esempio |
| 71 | Criterio antiriciclaggio e rischio dell'operazione (manca: operazione che possa aumentarne il rischio) | 13b-D1 | parziale |
| 71 | Diniego per sana e prudente gestione | 13b-D1 | coperta |
| 71 | Co. 6: comunicazione preventiva della cessione | — | esclusa: atto minore |
| 73 | Co. 7: divieto di voto senza autorizzazione | 13b-D1 | coperta |
| 73 | Co. 8: impugnabilità delle delibere | 13b-D1 | coperta |
| 78 | Finalità: immobilizzo e conflitti | 13-D1 | coperta |
| 78 | Limite inderogabile; vale anche per investimenti indiretti | 13-D1 | coperta |
| 78 | Discrezionalità del CRR | — | esclusa: manuale |
| 78 | Cautele per temporanea difficoltà e recupero | 13-D5 | coperta |
| 78 | Autorizzazione solo per imprese finanziarie rilevanti | 13-D6 | coperta |
| 78 | Principi organizzativi e proporzionalità | 13-D8 | coperta |
| 80 | Immobilizzo anche in imprese non finanziarie | 13-D1 | coperta |
| 82 | Fine della separatezza; soglie art. 89 | 13-D2, 13-D4 | coperta |
| 84 | Impresa finanziaria in senso lato | 13-D4 | esclusa: contorno |
| 90 | Nozione: legame durevole | 13-D8 | coperta |
| 92 | Pegno disgiunto dal voto: non è partecipazione | 13-D8 | coperta |
| 92 | Acquisti per servizi di investimento alla clientela (manca: acquisti per servizi d'investimento non costituiscono partecipazione) | 13-D8 | parziale |
| 94 | Portafoglio immobilizzato e non immobilizzato (manca: la distinzione come scelta a monte, con riflessi sull'autorizzazione) | 08-D5 | parziale |
| 100 | Limite: margine disponibile e riallineamento | 13-D3 | coperta |
| 104 | Formula immobili più partecipazioni ≤ fondi propri | 13-D3, 09-D7 | coperta |
| 108 | Perimetro di "immobili" ai fini del limite (manca: definizione di immobili (proprietà, leasing, esclusioni) e differenza dal Cap. 10) | 09-D7, 13-D3 | parziale |
| 114 | Superamento: opzione art. 89 par. 3 lett. a) | 13-D4 | coperta |
| 118 | Soglie 15% e 60% del capitale ammissibile | 13-D4 | coperta |
| 120 | Imprese non finanziarie dopo reg. 2024/1623 | 13-D4 | coperta |
| 124 | Ponderazione dell'eccedenza al 1250% | 13-D4 | coperta |
| 126 | Esclusioni della versione previgente | — | esclusa: storia |
| 128 | Esclusioni art. 91: collocamento e temporanea difficoltà | 13-D4 | coperta |
| 128 | Recupero crediti: restano i limiti | 13-D5 | coperta |
| 134 | Esclusione dal limite fino a 5 giorni lavorativi | 13b-D2, 13-D3 | coperta |
| 136 | Collocamento per operazioni di grandi società | 13b-D2 | coperta |
| 136 | Esempi: Trenitalia; aumento Enel da un miliardo (anche righe 140) | — | esclusa: esempio |
| 138 | Consorzio di collocamento con banca capofila | 13b-D2 | coperta |
| 140 | Collocamento semplice e con garanzia | 13b-D2 | coperta |
| 142 | Garanzia: rivendita progressiva e limiti | 13b-D2 | coperta |
| 148 | Crisi temporanea, finanziaria, non di mercato | 13-D5 | coperta |
| 150 | Piano di risanamento ≤5 anni | 13-D5 | coperta |
| 152 | Solo azioni di nuova emissione | 13-D5 | coperta |
| 152 | Operazione in pool con banca capofila | 13-D5 | coperta |
| 154 | Verifica ex post e sanzioni sul carattere temporaneo (manca: verifica successiva e sanzioni se la difficoltà non era temporanea) | 13-D5 | parziale |
| 156 | Ragioni dell'ingresso nel capitale (manca: accordi di ristrutturazione, sfiducia nel management, Centrale dei rischi) | 13-D5 | parziale |
| 162 | Recupero: smobilizzo e delibera di convenienza | 13-D5 | coperta |
| 164 | Esempio Enel: titoli del debitore oltre il limite | — | esclusa: esempio |
| 166 | Cautele di sorveglianza nelle due operazioni | 13-D5 | coperta |
| 172 | Soglia 10% dei fondi propri consolidati | 13-D6 | coperta |
| 172 | Controllo in impresa extra-UE | 13-D6 | coperta |
| 172 | Imprese strumentali: solo la seconda ipotesi | 13-D6 | coperta |
| 174 | Diniego se viene meno il requisito patrimoniale | 13-D6 | coperta |
| 176 | Acquisto di controllo: valutazione rafforzata | 13-D6 | coperta |
| 178 | Chi presenta la richiesta di autorizzazione (manca: la banca fuori dal gruppo come richiedente) | 24-D1, 13-D6 | parziale |
| 178 | Comunicazione a posteriori oltre l'1% | — | esclusa: atto minore |
| 180 | Soglia 10% sui fondi dell'acquirente | 13-D6 | coperta |
| 186 | Politiche interne: proposta e approvazione | 13-D8 | coperta |
| 186 | Assetti e controlli per i conflitti di interesse | 13-D8 | coperta |
| 186 | Proporzionalità e autonomia degli intermediari | 13-D8 | coperta |
| 188 | Sezione VII recente; regime precedente | — | esclusa: storia |
| 190 | Limiti quantitativi e procedure per soggetti collegati | 13-D7 | coperta |
| 190 | Controlli sulla misurazione dei rischi partecipativi (manca: processi di controllo per misurare e gestire i rischi degli investimenti) | 13-D8 | parziale |
| 192 | Vigenza fino alle disposizioni attuative 57-bis | 13b-D1 | coperta |
| 192 | Consultazione BdI luglio 2026 (CRD VI) | — | esclusa: atto minore |

## Nota 05 — Vigilanza Regolamentare Governo Societario · sha256 83652ef06cc9070e12c4cc5d2cc3bbb33369cccc20728f4698bfc51b3b136225

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | Redditività al netto del rischio (partecipazioni) | — | esclusa: contorno |
| 16 | Massimo immobilizzo dei fondi propri accettabile | 13-D8, 13-D1 | coperta |
| 18 | Politiche interne su attività in conflitto | 13-D8 | coperta |
| 20 | Abrogazione art. 53 lett. c; regime transitorio | 13b-D1 | coperta |
| 20 | Testo della Circolare 285 al 52° aggiornamento | — | esclusa: atto minore |
| 22 | Conflitto fra partecipazione e credito | 13-D1 | coperta |
| 22 | Caso Cirio: rischio scaricato sui risparmiatori (manca il meccanismo del credito scaricato sui risparmiatori) | 13b-D2 | parziale |
| 26 | Cautele organizzative: separare le competenze | 13b-D2 | coperta |
| 32 | Testo attuale dell'art. 53 lett. d) | 06-D1 | coperta |
| 36 | Lettera d) del 1993: testo sintetico | — | esclusa: storia |
| 38 | Evoluzione storica: questionario, 1998, 2008 | — | esclusa: storia |
| 55 | Fonti attuali: CRD IV-VI, reg. 575/2013 | 06-D1 | esclusa: manuale |
| 57 | Tre fronti: controlli, governance, remunerazioni | 06-D1 | coperta |
| 59 | Nessuna disciplina differenziata per modello | 06-D3 | coperta |
| 63 | Esempio: moratorie covid | — | esclusa: esempio |
| 69 | Assetti organizzativi essenziali per la banca | 06-D1 | coperta |
| 73 | Principi generali; soluzioni lasciate alla banca | 06-D4 | coperta |
| 73 | Struttura: principi generali e linee applicative | — | esclusa: manuale |
| 75 | Principi: chiarezza dei ruoli e bilanciamento | 06-D3 | coperta |
| 75 | Obiettivi come metro della valutazione di vigilanza | — | esclusa: manuale |
| 81 | Definizione dell'organo di supervisione strategica | 06-D3 | coperta |
| 87 | Definizioni per funzione, non per sistema | 06-D3 | coperta |
| 93 | Scelta del modello motivata da autovalutazione | 06-D2 | coperta |
| 93 | Fattori della scelta: proprietà, dimensioni, obiettivi (mancano assetto proprietario, dimensioni e obiettivi strategici) | 06-D2 | parziale |
| 95 | Dualistico diffuso dopo la riforma del 2003 | — | esclusa: storia |
| 101 | Contenuto del progetto: ragioni e struttura | 06-D2 | coperta |
| 101 | Progetto: raccordo fra capogruppo e componenti (manca il raccordo tra capogruppo e componenti) | 06-D2 | parziale |
| 103 | Esonero delle BCC con statuto tipo | 06-D2 | coperta |
| 105 | Controllo oltre autorizzazione e modifiche statutarie | 06-D2 | coperta |
| 113 | Compiti e poteri ripartiti con equilibrio | 06-D3 | coperta |
| 115 | Divieto di comitati inter-organici con poteri propri (manca il divieto dei comitati inter-organici) | 06-D5 | parziale |
| 117 | Organi distinti nel dualistico | 06-D3 | coperta |
| 125 | Governo dei rischi in capo agli organi | 05-D1 | coperta |
| 125 | Supervisione: assetto, reporting, informativa (manca l'approvazione dell'assetto organizzativo, dei sistemi contabili e la supervisione dell'informativa al p) | 06-D3 | parziale |
| 125 | Deleghe analitiche con limiti di valore | 06-D3 | coperta |
| 127 | Schema piramidale di deleghe per soglie di credito | — | esclusa: esempio |
| 129 | Attribuzioni non delegabili del consiglio | 06-D3 | coperta |
| 129 | Codice etico e regole di condotta | — | esclusa: atto minore |
| 133 | Dialettica interna come finalità | 06-D3 | coperta |
| 135 | Principio dei quattro occhi | 06-D3 | coperta |
| 139 | Presidente non amministratore delegato (art. 88) | 06-D3, 06-D6 | coperta |
| 140 | Comitato nomine: decisioni non dominate da uno | 06-D5 | coperta |
| 142 | Presidente neutrale tra esecutivi e non | 06-D6 | coperta |
| 144 | Potere di proposta dei consiglieri | 06-D3 | coperta |
| 144 | Nessuna ingerenza del consiglio di sorveglianza | 06-D3 | coperta |
| 146 | Funzioni di gestione: contabilità e alta dirigenza | — | esclusa: atto minore |
| 150 | Flussi informativi all'organo di controllo | 05-D5 | coperta |
| 150 | Cariche di gruppo incompatibili; revoca motivata | 05-D5 | coperta |
| 150 | Poteri ispettivi del consiglio di sorveglianza | — | esclusa: atto minore |
| 152 | Organo di controllo referente della Banca d'Italia | 05-D5 | coperta |
| 158 | Professionalità di tutti i componenti (manca per tutti i componenti) | 06-D4, 06-D6 | parziale |
| 162 | Competenze diffuse e diversificate nell'organo | 06-D4 | parziale |
| 163 | Tempo adeguato e limiti al cumulo (manca il limite al cumulo degli incarichi) | 06-D4, 12-D3 | parziale |
| 164 | Interesse complessivo, indipendente dalla lista (manca il richiamo all'indipendenza dalla lista che ha votato il consigliere) | 06-D4 | parziale |
| 166 | Non esecutivi come contrappeso agli esecutivi | 06-D4 | coperta |
| 166 | Numero adeguato dei componenti, non pletorico (anche 218) | 06-D4 | parziale |
| 176 | Comitati obbligatori per dimensione | 06-D5 | coperta |
| 176 | Responsabilità del consiglio anche sui comitati | 06-D5 | coperta |
| 182 | Comitato nomine: vaglio preventivo dei candidati | 06-D5 | coperta |
| 182 | Comitato nomine: idoneità ex art. 26 TUB | 06-D5 | coperta |
| 186 | Comitato rischi: programmi di audit | 06-D5 | coperta |
| 186 | Comitato rischi: responsabili dei controlli | 06-D5 | coperta |
| 192 | Comitato remunerazioni: rinvio | 06-D5 | coperta |
| 200 | Prassi operative: convocazione, periodicità, durata (manca convocazione, periodicità e durata delle riunioni) | 06-D6 | parziale |
| 208 | Presidente: dibattito adeguato e deliberazioni consapevoli | 06-D6 | coperta |
| 210 | Astensione di chi non ha informazioni | 06-D6 | coperta |
| 210 | Disposizioni come norme, con rilievo penale (manca il carattere di norma vincolante) | 23-D5 | parziale |
| 212 | Presidente convoca con informazioni adeguate | 06-D6 | coperta |
| 216 | Best practice OCSE e Basilea rese vincolanti | — | esclusa: manuale |
| 219 | Piani di successione per le banche maggiori | 06-D5 | coperta |
| 220 | Limite al cumulo degli incarichi (art. 91) | 06-D4 | parziale |
| 221 | Tre comitati nelle banche maggiori | 06-D5 | coperta |
| 222 | Autovalutazione periodica degli organi | 06-D5 | coperta |
| 224 | Regolamenti interni sulla documentazione | 06-D6 | coperta |
| 230 | Definizione del SCI | 05-D1 | coperta |
| 232 | Proporzionalità nei controlli interni | 05-D1 | coperta |
| 236 | Cornice generale integrata da discipline di settore | 05-D1 | coperta |
| 238 | Presidi per ogni rischio; responsabilità degli organi | 05-D1 | coperta |
| 246 | Finalità del SCI: strategie, RAF, conformità | 05-D1 | coperta |
| 246 | Sistemi informatici conformi al DORA | — | esclusa: FinTech |
| 252 | SCI come elemento di conoscenza per gli organi | 05-D1 | coperta |
| 256 | Requisiti generali: anomalie agli organi (manca l'obbligo di portare le anomalie agli organi e le procedure sui limiti violati) | 05-D1 | parziale |
| 262 | Controlli di linea incorporati nelle procedure | 05-D2 | coperta |
| 266 | Controlli di linea sul rispetto delle deleghe (manca il controllo che impedisce di deliberare oltre il limite di delega) | 05-D2 | parziale |
| 272 | Secondo livello separato dai controlli di linea | 05-D2 | coperta |
| 276 | Revisione interna come terzo livello | 05-D2 | coperta |
| 284 | Processi decisionali formalizzati; separatezza | 05-D2 | coperta |
| 284 | Competenze e politiche di risorse umane | — | esclusa: atto minore |
| 284 | Integrazione del rischio: linguaggio comune, reportistica | — | esclusa: atto minore |
| 284 | Prevenzione di conflitti e frodi (manca ogni cenno a frodi e infedeltà dei dipendenti) | 05-D3 | parziale |
| 290 | RAF formalizzato e politiche di governo dei rischi | 05-D4 | coperta |
| 294 | Obiettivi di rischio e limiti operativi del RAF | 05-D4 | coperta |
| 296 | RAF contro la crescita incontrollata dei rischi | 05-D4 | coperta |
| 300 | Supervisione: obiettivi di rischio, soglia, politiche | 05-D4 | coperta |
| 300 | Supervisione: modello di business e indirizzi (manca che l'organo approvi il modello di business e il riesame degli indirizzi) | 05-D4 | parziale |
| 300 | Supervisione: processo di gestione del rischio, strutture (manca l'approvazione del processo di gestione del rischio e il divieto di strutture complesse) | 05-D4 | parziale |
| 306 | Gestione: comprensione di tutti i rischi (manca il dovere della gestione di comprendere tutti i rischi, incluso quello di modello) | 08-D7 | parziale |
| 310 | Controllo: vigilanza su SCI e RAF | 05-D4 | coperta |
| 314 | Coordinamento di organi, comitati, revisore, funzioni | 05-D2 | coperta |
| 316 | Organismo di vigilanza ex d.lgs. 231/2001 | 05-D2 | coperta |
| 322 | Istituzione obbligatoria delle tre funzioni | 05-D3 | coperta |
| 326 | Indipendenza: risorse, autorità, accesso agli organi | 05-D3 | coperta |
| 326 | Rotazione e formazione del personale di controllo | — | esclusa: atto minore |
| 328 | Requisiti di professionalità dei responsabili | — | esclusa: atto minore |
| 330 | Compliance e risk management nella stessa struttura | — | esclusa: atto minore |
| 332 | Esternalizzazione dei compiti operativi | 05-D3 | coperta |
| 334 | Vantaggi e svantaggi dell'esternalizzazione | — | esclusa: contorno |
| 337 | BCC: terzo livello affidato alla capogruppo | 05-D3 | coperta |
| 345 | Rischio di non conformità: sanzioni e perdite | 05-D3 | coperta |
| 349 | Adempimenti della compliance (manca l'elenco dei compiti: identificazione continua delle norme e verifica delle procedure) | 05-D3 | parziale |
| 356 | Compliance: valutazione ex ante dei nuovi prodotti | 05-D3 | coperta |
| 358 | Rischio operativo e giuridico: definizione | 08-D7 | coperta |
| 358 | Rischio di reputazione: definizione | — | esclusa: contorno |
| 362 | Risk management: contributo al RAF | 05-D3 | coperta |
| 364 | Compliance giuridica e risk management quantitativo | 05-D3 | coperta |
| 368 | Internal audit: ispezioni casuali e non preannunciate | 05-D3 | coperta |
| 376 | Fonti della disciplina remunerazione | 06-D7 | esclusa: manuale |
| 382 | Incentivi coerenti con strategie di lungo periodo e RAF | 06-D7 | coperta |
| 382 | Remunerazione coerente con obiettivi ESG | — | esclusa: atto minore |
| 384 | Incentivi: costo del capitale e liquidità (manca il costo del capitale e della liquidità come vincolo degli incentivi) | 06-D7 | parziale |
| 386 | Divieto di aggiramento e coperture personali | — | esclusa: atto minore |
| 390 | Piccole banche: regole meno rigorose | — | esclusa: atto minore |
| 392 | Incentivi di breve periodo causa della crisi | 06-D7 | coperta |
| 394 | Nullità delle clausole non conformi | 06-D7 | coperta |
| 394 | Pubblicazione dei compensi sul sito | — | esclusa: atto minore |
| 398 | Personale più rilevante: organi, alta dirigenza | 06-D7 | coperta |
| 400 | Ruolo dell'assemblea: politiche e stock option (mancano i piani di stock option) | 06-D7 | parziale |
| 407 | Comitato remunerazioni e controlli senza incentivi | — | esclusa: atto minore |
| 413 | Rapporto variabile su fisso non superiore al 100% | 06-D7 | coperta |
| 414 | Performance misurata al netto dei rischi | 06-D7 | coperta |
| 416 | Differimento e periodo pluriennale | 06-D7 | parziale |
| 417 | Malus e claw back | 06-D7 | coperta |
| 419 | Golden parachutes legati a performance e rischi (manca il collegamento dei compensi di fine rapporto a performance e rischi) | 06-D7 | parziale |
| 419 | Politiche gender neutral | — | esclusa: atto minore |
| 423 | Finalità: vicinanza ai centri decisionali | 13-D7 | coperta |
| 427 | Parti correlate: esponenti, azionisti, controllate | 13-D7 | coperta |
| 427 | Soggetti collegati: legami societari o familiari | 13-D7 | coperta |
| 429 | Partecipazione consentita; socio parte correlata | 13-D7, 13-D2 | coperta |
| 433 | Tre presidi: limiti, procedure, controlli | 13-D7 | coperta |
| 435 | Limiti per tipo di parte correlata (5-20%) (manca la forchetta 5-20% per categoria) | 13-D7 | parziale |
| 435 | Limiti più stringenti per imprese non finanziarie | 13-D7 | coperta |
| 437 | Ponderazione per controparte e garanzie | — | esclusa: atto minore |
| 437 | Piano di rientro dopo il superamento | 13-D7 | coperta |
| 437 | Regime speciale delle BCC sui soci | — | esclusa: atto minore |
| 439 | Procedure deliberative art. 136 TUB (mancano le due fasi deliberative e l'assemblea) | 13-D7 | parziale |
| 439 | Regole Consob per le banche quotate | 13-D7 | coperta |
| 441 | Difficoltà di individuare i collegati (esempio sindaco) | — | esclusa: esempio |
| 443 | Presidi organizzativi: censimento dei collegati | 13-D7 | coperta |
| 443 | Controllo dell'andamento delle esposizioni (manca il controllo periodico dell'andamento delle esposizioni verso i collegati) | 13-D7 | parziale |
| 443 | Esempio dell'addetto ai fidi | — | esclusa: esempio |

## Nota 06 — Vigilanza Regolamentare Poteri di Intervento · sha256 e531b424aaa03a99525d63fa980e649cb4789373a19d029927cc7aa048ab0f9c

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | Remunerazione: divieto di coperture personali | — | esclusa: atto minore |
| 18 | Sistema informativo e rischio informatico (DORA) | — | esclusa: FinTech |
| 20 | Continuità operativa delle TIC (DORA art. 11) | — | esclusa: FinTech |
| 22 | Circolare 285 come recepimento CRD e rinvio CRR | — | esclusa: manuale |
| 24 | Origine dell'art. 53-bis (CRD IV) | 12-D1 | esclusa: storia |
| 26 | Finalità: art. 5 TUB, Circolare 269 | 12-D1 | coperta |
| 35 | Principio di proporzionalità: criterio oggettivo e soggettivo | 11-D5 | coperta |
| 37 | Punteggio 1-4 per le banche meno significative | 11-D5, 04-D4 | coperta |
| 39 | Punteggio 1-2: vigilanza leggera, moral suasion | 11-D5 | coperta |
| 40 | Punteggio 3: strumenti dell'art. 53-bis | 11-D5, 23-D3 | coperta |
| 41 | Punteggio 4: intervento precoce | 11-D5, 19-D6 | coperta |
| 43 | Nota 25: «invitare» obbliga, «pregare» no | — | esclusa: contorno |
| 45 | Nessun automatismo tra punteggio e azione | 11-D5 | coperta |
| 47 | Esempio: banca con punteggio 3 sul credito | — | esclusa: esempio |
| 51 | Comma 1: elenco come scala di gravità | 12-D1 | coperta |
| 53 | Lett. a): convocazione di amministratori, sindaci, personale | 12-D2 | coperta |
| 54 | Deroga all'art. 2381 c.c. sul consiglio | 12-D2 | coperta |
| 54 | Da «dirigenti» a «personale» (CRD IV) | — | esclusa: storia |
| 56 | Lett. b): ordinare convocazione degli organi collegiali | 12-D2 | coperta |
| 57 | Lettera letta ai soci dal presidente dell'assemblea (Manca la lettera letta dal presidente dell'assemblea ai soci (cercato: «legga», «leggere», «presidente dell'as) | 12-D2 | parziale |
| 57 | Esempio: convocazione del CdA su fusione | 12-D2 | esclusa: esempio |
| 59 | Lett. c): convocazione diretta se inottemperanza | 12-D2 | coperta |
| 59 | Azione sociale di responsabilità (extrema ratio) (Manca l'azione sociale di responsabilità (cercato: «azione sociale», «2393»)) | 12-D2, 20-D4 | parziale |
| 62 | Lett. d): provvedimenti specifici, banche o sistema | 12-D5 | coperta |
| 64 | d): requisito di fondi propri aggiuntivi | 11-D4, 12-D5 | coperta |
| 65 | d): restrizione di attività, depositi, struttura territoriale (manca) | 18-D4, 01-D6 | parziale |
| 66 | d): divieto di operazioni e di distribuire utili (Manca per la singola banca) | 18-D4, 12-D1 | parziale |
| 67 | d): divieto di pagare interessi | — | esclusa: atto minore |
| 68 | d): limite alla parte variabile delle remunerazioni (manca il potere di BI) | 06-D7 | parziale |
| 69 | d): limiti remunerazione esponenti con sostegno pubblico | — | esclusa: atto minore |
| 70 | d): riduzione dei rischi ESG | 11-D7 | coperta |
| 71 | d): stress test su cripto-attività | — | esclusa: FinTech |
| 73 | «Anche»: elenco d) non tassativo (Manca che l'elenco non è tassativo (cercato «tassativ»: nessun riferimento all'art. 53-bis)) | 12-D5 | parziale |
| 73 | Motivazione obbligatoria; solo misure restrittive | 12-D5 | coperta |
| 75 | Storia della lettera d) e delle modifiche | — | esclusa: storia |
| 77 | Lett. e): rimozione di uno o più esponenti | 12-D3 | coperta |
| 78 | Removal discrezionale anche con requisiti posseduti | 12-D3 | coperta |
| 78 | Rimozione di singoli esponenti, non dell'organo | 19-D6, 12-D3 | coperta |
| 78 | Sostituzione dell'esponente rimosso | — | esclusa: atto minore |
| 85 | Analisi cartolare: BCE o BI per competenza | 04-D4, 11-D1 | coperta |
| 85 | Adattamento della metodologia SREP dal 2018 | — | esclusa: storia |
| 87 | Circ. 285, Sez. V par. 5: interventi correttivi (Mancano informazioni aggiuntive, piani di riallineamento, limiti a remunerazioni e utili) | 11-D6 | parziale |
| 87 | Vecchie istruzioni: capitolo sugli interventi | — | esclusa: storia |
| 89 | Art. 104 CRD e art. 16 reg. 1024/2013 | 11-D1, 11-D5 | coperta |
| 91 | Confine con l'intervento precoce non netto | 11-D6, 23-D3 | coperta |
| 93 | Poteri ordinari anche lontano dal dissesto | 11-D6 | coperta |
| 95 | Art. 104-bis CRD V: no uso generalizzato | 11-D4 | coperta |
| 97 | Secondo pilastro discrezionale, primo uguale per tutti | 11-D3, 01-D4 | coperta |
| 99 | Dialogo con la banca prima delle misure | 11-D6 | coperta |
| 99 | BCE: documenti e audizioni (art. 11 reg. 1024/2013) | 11-D6 | coperta |
| 99 | BI: convocazione degli organi come potere ulteriore | 11-D6, 12-D2 | coperta |
| 103 | Comma 2: convocazione degli esternalizzatari | 12-D4 | coperta |
| 103 | Soppressione di «essenziali o importanti» | 12-D4 | coperta |

## Nota 07 — Vigilanza Ispettiva · sha256 0b5907a9239a8fbd90e28aff61e6e0211905f788bdabc7956bf842425725694d

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | Vigilanza ispettiva: forma più autoritativa, integrata con le altre | 02-D4 | coperta |
| 18 | Continuità del TUB rispetto alla legge bancaria 1936 | — | esclusa: storia |
| 20 | Ispezione: organizzazione, prassi e esattezza dei dati | 02-D4 | coperta |
| 22 | Scambio di informazioni tra vigilanza informativa e ispettiva | 02-D4 | coperta |
| 26 | Art. 54 c.1: destinatari e soppressione di «essenziali o importanti» | 02-D5 | coperta |
| 32 | «Può effettuare» contro «disporre»: ispezione non delegabile | 02-D5 | coperta |
| 32 | Collaborazione con la Guardia di Finanza (art. 22 l. 262/2005) (manca: la collaborazione della GdF per alcuni accertamenti) | 02-D5 | parziale |
| 34 | Funzionari sostituiti da dipendenti; gruppi senza requisiti di grado | 02-D5 | coperta |
| 36 | «Può» non rende l'ispezione facoltativa; discrezionalità tecnica | 02-D5, 02-D3 | coperta |
| 38 | Guida per l'attività ispettiva: da riservata a pubblica | — | esclusa: atto minore |
| 40 | Libertà di metodo nel rispetto dell'azione amministrativa | 02-D5 | coperta |
| 40 | Percorsi di analisi (Pda) e scelte del capo gruppo | — | esclusa: contorno |
| 46 | Ispezioni periodiche e straordinarie: cadenze tradizionali | 03-D1 | coperta |
| 48 | Ispezioni generali e settoriali; follow-up | 03-D1 | coperta |
| 52 | Preavviso: BI non avvisa, BCE notifica; effetto sorpresa | 03-D2, 03-D5 | coperta |
| 52 | Art. 4 c.3 TUB e legge 241/1990 applicabili | 02-D5 | coperta |
| 56 | Art. 54 c.2: richiesta di accertamenti alle autorità UE | 03-D4 | coperta |
| 60 | Art. 54 c.3: autorità UE ispezionano succursali in Italia | 03-D4 | coperta |
| 64 | Art. 54 c.4: reciprocità e accordi con Stati terzi (protocolli) | 03-D4 | coperta |
| 72 | Cinque tipologie: spettro esteso, mirate, tematiche, follow-up, compliance | 03-D1 | coperta |
| 80 | Ispezioni su soggetti del gruppo (vigilanza consolidata) | 02-D5 | coperta |
| 82 | Classificazione della Guida per materia, senza «compliance» (manca: la classificazione per materia della Guida) | 03-D1 | parziale |
| 88 | Ispezioni da dipendenti con accesso all'intero patrimonio informativo | 03-D2 | coperta |
| 88 | Accertamenti in direzione generale; visite alle dipendenze (manca: le dipendenze in Italia e all'estero) | 03-D2 | parziale |
| 90 | Norme poco dettagliate; prassi scandita per fasi | 03-D2 | coperta |
| 92 | Pianificazione: piano ispettivo con intermediari e tipo | 03-D2 | coperta |
| 94 | Conferimento dell'incarico: banca accentrata o decentrata (manca: chi conferisce in banca accentrata (direttorio) o decentrata (filiale provinciale)) | 03-D2 | parziale |
| 96 | Designazione del gruppo: no pregiudizi, competenze eterogenee | 03-D2 | coperta |
| 101 | Fase di pre-ispezione: SREP e rapporti precedenti | 03-D2 | coperta |
| 103 | Criteri modulari: prima i documenti generali | 03-D2 | coperta |
| 103 | Lettura diagnostica dei verbali, dei reclami e del tipo di banca | — | esclusa: esempio |
| 105 | Campionamento delle pratiche di fido per fasce di importo (manca: fasce d'importo con percentuali crescenti e campione più ampio per banche al consumo) | 10-D8 | parziale |
| 105 | Esame più intenso delle grandi esposizioni e delle posizioni problematiche | 10-D8 | coperta |
| 105 | Società di persone: l'esame risale ai soci | 09-D2 | coperta |
| 107 | Redazione del rapporto dopo confronto con il capo centrale | 03-D2 | coperta |
| 113 | Parte aperta e parte chiusa; schema tradizionale e attuale | 03-D3 | coperta |
| 121 | Consegna del rapporto agli organi in riunione | 03-D3 | coperta |
| 121 | Lettera di intervento e provvedimenti particolari | 11-D5, 11-D6, 12-D1 | coperta |
| 123 | Parte aperta: fatti sanzionabili e contraddittorio | 03-D3 | coperta |
| 123 | Art. 7 TUB: riferire esclusivamente al Direttorio | 03-D3 | coperta |
| 125 | Prima pagina: dati identificativi della banca | — | esclusa: contorno |
| 139 | N.1 contesto: non indipendenza dai soci di riferimento (manca: la non indipendenza dai soci e il contesto esterno) | 03-D6 | parziale |
| 140 | Recidiva: rilievo già emerso nell'ispezione precedente | 03-D6 | coperta |
| 141 | «Grave»: rinvio ad amministrazione straordinaria o LCA | 03-D6 | coperta |
| 142 | Esclusione dal sistema di garanzia dei depositi: revoca dell'autorizzazione | 22-D6 | coperta |
| 143 | N.1: insufficienze degli organi amministrativi, direzionali e di controllo (manca il rilievo sugli organi del N.1) | 03-D6 | parziale |
| 149 | Frazionamento e concentrazione del portafoglio prestiti | 09-D1 | coperta |
| 155 | Indirizzi strategici di breve periodo, non adeguati al nuovo quadro (manca il rilievo di strategie di breve periodo) | 06-D3 | parziale |
| 161 | Assetto organizzativo frammentato e controlli interni deboli (manca il rilievo su assetto frammentato e presidio debole) | 05-D1, 05-D2 | parziale |
| 167 | Sfaldamento della base patrimoniale: dato netto ispettivo (manca il dato netto ricalcolato dalle rettifiche su crediti) | 07-D4 | parziale |
| 171 | Coefficiente di solvibilità e soglia imposta con provvedimento | 07-D5, 11-D6, 12-D1 | coperta |
| 177 | Redditività e perdite sistematiche | — | esclusa: contorno |
| 183 | Interessi fittizi: competenze meramente scritturali | 03-D6 | coperta |
| 185 | Esempio numerico della catena di società A, B, C | — | esclusa: esempio |
| 192 | Fidi istruiti sul valore commerciale, non di realizzo | 03-D6 | coperta |
| 194 | Connessione con i gruppi come criterio di merito creditizio (manca la connessione come criterio di merito) | 09-D2 | parziale |
| 196 | Forma tecnica del finanziamento: mutuo o stati di avanzamento | — | esclusa: esempio |
| 202 | Ispezione non equiparabile a revisione contabile | 03-D3 | coperta |
| 208 | Consegna del rapporto al commissario e al comitato di sorveglianza (manca la consegna del rapporto a commissario e comitato) | 03-D6, 20-D2 | parziale |
| 212 | Parte chiusa N.1: riclassificazioni e giudizi sugli esponenti | 03-D3 | coperta |
| 214 | Tabella sofferenze: valutazione della banca contro quella ispettiva | 10-D8 | coperta |
| 216 | Cause del dissesto, esogene ed endogene, e diagnosi finale | — | esclusa: esempio |
| 216 | Strumenti ampi e non preclusivi, fino alla LCA (manca lo spettro non preclusivo fino alla LCA) | 11-D5, 11-D6 | parziale |
| 224 | Giudizio complessivo sfavorevole; scala dei giudizi (manca la scala 1-6 indicata dalla nota (numeri diversi, non giudicati)) | 04-D4 | parziale |
| 226 | Governance: socio forte come AD, presidente e DG | 03-D6 | coperta |
| 232 | Azione di concerto e acquisti tramite familiare (art. 22-bis) | — | esclusa: esempio |
| 232 | Autorizzazione per partecipazione qualificata (art. 19) (manca la regola sull'autorizzazione dei soci) | 13-D1, 13-D6 | parziale |
| 234 | Controlli riportano all'AD; separazione 2° e 3° livello | 05-D3, 05-D2 | coperta |
| 236 | Acquisto e rivendita di immobile con plusvalenza, senza comunicazione (manca l'obbligo di comunicazione alla BI (0 hit «comunic» su immobili)) | 09-D7 | parziale |
| 236 | Limite individuale di concentrazione del 25% | 09-D3 | coperta |
| 236 | Conflitti di interesse | 13-D7 | coperta |
| 236 | Trasparenza e antiriciclaggio: ispezioni di compliance e verifiche UIF (manca il ruolo della UIF (0 hit «UIF»)) | 03-D1 | parziale |
| 236 | Esposizione non segnalata: ricadute su Centrale dei rischi e matrice | 04-D3, 10-D3 | coperta |
| 238 | Risanamento con rimozione degli esponenti; prima del 2015 solo commissariamento | 03-D6, 12-D1 | coperta |
| 242 | MVU: riparto BCE per banche significative, BI per le altre | 03-D5 | coperta |
| 243 | Poteri BCE (art. 12 reg. 1024/2013): accesso senza preavviso | 03-D5 | coperta |
| 244 | Pianificazione: divisione Ispettorato BCE e gruppo congiunto | 03-D5 | coperta |
| 245 | Composizione del gruppo: capo missione, membri Jst, esperti esterni | 03-D5 | coperta |
| 246 | Relazione finale, raccomandazioni del Jst, riunione con esponenti | 03-D5 | parziale |

## Nota 08 — Disciplina Sanzionatoria · sha256 c79aeb785476fb1c763ba3323c0ea562e705bf61e429263c10413c0e1401ac65

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | Sanzione o misure dopo il rapporto ispettivo | 23-D6, 14-D1 | coperta |
| 18 | Collocazione delle sanzioni negli articoli finali del TUB | — | esclusa: manuale |
| 22 | Sanzione diretta dalla vigilanza informativa, con contraddittorio | 14-D1 | coperta |
| 27 | Reati penali del TUB: artt. 130-140-bis | 14-D1, 14b-D1 | coperta |
| 27 | Falsità penale e omissione amministrativa (artt. 139-140) (Manca: pene (arresto fino a tre anni) e importi di 139-140 c.1) | 14-D1 | parziale |
| 27 | Mendacio bancario e falso interno (Manca: condotte (false informazioni per il credito) | 14-D1 | parziale |
| 27 | Altre violazioni in massima parte amministrative | 14-D1 | coperta |
| 27 | Origine nella legge bancaria del 1936 | — | esclusa: storia |
| 29 | Tipicità e procedura speciale delle sanzioni amministrative | 14-D1 | coperta |
| 29 | Dolo o colpa; nessuna responsabilità oggettiva | 14-D1 | coperta |
| 29 | Tipi di sanzione: pecuniarie, alternative, accessorie | 14-D1 | coperta |
| 33 | Destinatari dell'art. 144, comma 1 | 14-D2 | coperta |
| 33 | Importi da 30.000 euro al 10% del fatturato | 14-D2 | coperta |
| 35 | Tecnica del richiamo degli articoli violati | 14-D2 | coperta |
| 42 | Art. 53: sanzione per la disciplina prudenziale (Manca: quali parti dell'art. 53 sono sanzionabili (capitale, rischi, organizzazione, remunerazione)) | 14-D2 | parziale |
| 42 | Regolamenti UE direttamente applicabili (art. 144-quinquies) (Manca: art. 144-quinquies e la sanzione BI fuori dal MVU) | 14-D8, 23-D1 | parziale |
| 44 | Sanzione solo per infrazioni rilevanti (c.8) | 14-D2 | coperta |
| 46 | Vantaggio: sanzione fino al doppio | 14-D2 | coperta |
| 50 | Ordine di eliminare le infrazioni (cease and desist) | 14-D5 | coperta |
| 50 | Alternativa per scarsa offensività o pericolosità | 14-D5 | coperta |
| 54 | Inosservanza dell'ordine: sanzione aumentata di un terzo | 14-D5 | coperta |
| 58 | Sanzione da 5.000 euro a 5 milioni | 14-D4 | coperta |
| 58 | Trasparenza: risponde solo l'ente | 14-D4 | coperta |
| 60 | Cifre alte come deterrente | 14-D4 | coperta |
| 60 | Dal 2015 il primo destinatario è la banca | 14-D3 | coperta |
| 60 | Importi del vecchio art. 144 (2.580-129.110 euro) | — | esclusa: storia |
| 62 | Niente solidarietà né regresso della banca | 14-D3 | coperta |
| 62 | Azione surrogatoria del regime previgente | — | esclusa: storia |
| 64 | MVU: solo persone giuridiche; Italia sanziona persone fisiche | 14-D3 | coperta |
| 66 | Interdizione accessoria da sei mesi a tre anni | 14-D4 | coperta |
| 70 | Criteri: ogni circostanza rilevante | 14-D6 | coperta |
| 71 | Gravità e durata della violazione | 14-D6 | coperta |
| 72 | Grado di responsabilità di ciascun soggetto | 14-D6 | coperta |
| 73 | Capacità finanziaria del responsabile | 14-D6 | coperta |
| 74 | Vantaggio conseguito o perdite evitate | 14-D6 | coperta |
| 75 | Pregiudizio alla funzione di vigilanza (d-bis) | 14-D6 | coperta |
| 78 | Criteri applicati anche alle penalità di mora | 14b-D2, 14-D6 | coperta |
| 82 | Cooperazione del sindaco, anche se tardiva | 14-D6 | coperta |
| 84 | Applicazione residua della l. 689/1981 (Manca: che per il resto si applica la l. 689/1981 come diritto comune) | 14-D7 | parziale |
| 84 | Criteri propri del TUB, non solo l. 689/1981 | 14-D6 | coperta |
| 86 | Pregiudizi a terzi, precedenti violazioni, conseguenze sistemiche | 14-D6 | coperta |
| 86 | Sanzioni già irrogate per lo stesso fatto | 14-D6, 14b-D1 | coperta |
| 90 | Ambito MVU: soggetti significativi, soci, esponenti, personale (Manca: l'ambito di c.1 (soci, esponenti, personale per materie BCE)) | 14-D8 | parziale |
| 92 | BI sanziona le significative solo su richiesta BCE | 14-D8 | coperta |
| 94 | Tre casi per la sanzione su richiesta BCE | 14-D8 | coperta |
| 94 | Procedura: art. 145 e comunicazione alla BCE | 14-D8 | coperta |
| 96 | Distinzione significative e meno significative | 23-D1, 14-D8 | coperta |
| 98 | BCE per atti UE: sanzioni solo pecuniarie | 14-D8 | coperta |
| 98 | BCE: regole proprie anche per le meno significative | 14-D8 | coperta |
| 99 | BI sanziona le meno significative di propria iniziativa | 14-D8 | coperta |
| 99 | Base UE mancante: BCE chiede l'avvio alla BI | 14-D8 | coperta |
| 100 | Piena potestà BI: correttezza, trasparenza, antiriciclaggio | 14-D8 | coperta |
| 104 | Deduzioni entro 30 giorni e audizione personale | 14-D7 | coperta |
| 106 | Contestazione: violazione e norme sanzionatorie | 14-D7 | coperta |
| 108 | Sanzione da BI, non più dal MEF | 14-D7 | coperta |
| 110 | Decreto del MEF su proposta di BI | — | esclusa: storia |
| 112 | Contestazione notificata nella riunione di consegna (Manca: la notifica delle contestazioni in quella riunione) | 03-D3, 23-D6 | parziale |
| 112 | Controdeduzioni: negare violazione o imputabilità (Manca: le due linee di difesa (negare la violazione) | 14-D7 | parziale |
| 114 | Istruttoria separata dalla decisione del Direttorio | 14-D7 | coperta |
| 116 | Pubblicazione del provvedimento per estratto | 14b-D3 | coperta |
| 118 | Ricorso alla corte d'appello di Roma | 14-D7, 23-D6 | coperta |
| 118 | Termini: 30 giorni, 60 per l'estero, decadenza (Manca: 60 giorni per residenti all'estero, decadenza, deposito in cancelleria) | 14-D7 | parziale |
| 120 | Tre deroghe al diritto comune | 14-D7 | coperta |
| 126 | Ragioni: BI come primo grado, sede unica | 14-D7 | coperta |
| 131 | Deroga alla competenza del TAR Lazio | 14-D7 | coperta |
| 131 | Conferma della sede nel 2014 | — | esclusa: storia |
| 131 | Altri provvedimenti BI: TAR, poi Consiglio di Stato | 14-D7 | parziale |
| 131 | Sanzioni BCE: Tribunale UE, poi Corte di giustizia | 14-D8 | coperta |
| 135 | Cumulo ammesso se necessario e proporzionato | 14b-D1 | coperta |
| 137 | Bis in idem e caso Consob sull'insider trading | 14b-D1 | coperta |
| 139 | Onere di giustificazione su autorità e giudice penale | 14b-D1 | coperta |
| 143 | Penalità come misura di enforcement | 14b-D2 | coperta |
| 143 | Penalità BCE fino al 5% del fatturato giornaliero | 14b-D2 | coperta |
| 143 | BCE per violazione protratta di regolamenti | 14b-D2 | coperta |
| 143 | CRD VI: fino a 50.000 euro per la persona fisica | 14b-D2 | coperta |
| 143 | Base normativa: reg. 1024/2013 e 468/2014 | — | esclusa: atto minore |

## Nota 09 — Altre Forme di Vigilanza · sha256 bdb55d7133aaef7ad64026af7b610817da9f511f20d26d6d2ce923c054b8432e

| riga | argomento | id | stato |
|---|---|---|---|
| 14 | Introduzione: poteri su operazioni straordinarie | 15-D1 | coperta |
| 18 | Deroga antitrust bancaria: art. 20 c.2 l. 287/1990 | 16-D1 | coperta |
| 20 | Art. 56: accertamento senza contrasto con sana gestione | 15-D2 | coperta |
| 24 | Accertamento invece di autorizzazione: verbo formale | 15-D2 | coperta |
| 24 | Esempio: CdA da sette a trentatré membri | — | esclusa: esempio |
| 26 | Art. 56 c.2: nessuna iscrizione senza accertamento | 15-D2 | coperta |
| 28 | Analogia con l'art. 14 TUB | 15-D2 | coperta |
| 30 | Circolare 229: fonti secondarie ancora vigenti | — | esclusa: manuale |
| 32 | Procedura statutaria prima del 2007 | — | esclusa: storia |
| 37 | Provvedimento 21 marzo 2007: comunicazione prima dell'assemblea | 15-D2 | coperta |
| 37 | Controllo di conformità: notaio, Filiale BI, irregolarità (Manca: notaio e Filiale BI come controllori) | 15-D2 | parziale |
| 37 | BCC con statuto tipo: attestazione successiva (Manca: attestazione successiva) | 15-D2, 06-D2 | parziale |
| 39 | Documento a due colonne per la richiesta | — | esclusa: contorno |
| 41 | Competenza BCE su banca significativa | 15-D2 | coperta |
| 45 | Aumento di capitale: BCE e informativa 60 giorni | 15-D2 | parziale |
| 47 | Statuti BCC: art. 35 c.2 e poteri capogruppo | — | esclusa: atto minore |
| 49 | Ripasso: modificazioni statutarie di diritto societario | — | esclusa: contorno |
| 57 | Art. 2436 c.c.: verbale notarile e iscrizione | — | esclusa: contorno |
| 59 | Art. 57: fusioni e scissioni soggette ad autorizzazione | 15-D3 | coperta |
| 61 | Favor per le aggregazioni; fusione coatta abolita | 15-D1, 12-D2 | coperta |
| 65 | Autorizzazione non serve se decide la BCE | 15-D3 | coperta |
| 65 | Salvezza del d.lgs. 356/1990 | — | esclusa: atto minore |
| 67 | d.lgs. 208/2025: criteri del comma 1-bis (Manca: i cinque criteri e il diniego (c.1-ter)) | 15-D3, 16-D2 | parziale |
| 69 | Art. 57 c.2: autorizzazione condizione per l'iscrizione | 15-D3 | coperta |
| 73 | Art. 57 c.3: opposizione creditori a 15 giorni | 15-D3, 15-D5 | coperta |
| 77 | Art. 57 c.4: privilegi e garanzie all'incorporante | 15-D3 | parziale |
| 81 | Ripasso: opposizione dei creditori alla fusione | 15-D5 | coperta |
| 83 | Termine di 60 giorni e dimezzamento a 30 (Manca: dimezzamento a 30 giorni (2505-quater) se nessuna società è per azioni) | 15-D5 | parziale |
| 85 | Opposizione al Tribunale e garanzie | 15-D5 | coperta |
| 87 | Socio illimitato e art. 2500-quinquies c.c. | — | esclusa: contorno |
| 89 | Superamento dell'attesa: consenso, pagamento, deposito | 15-D5 | coperta |
| 94 | Revisore che asseveri assenza di garanzie | 15-D5 | coperta |
| 96 | Approfondimenti: accertamento e autorizzazione nelle fusioni | 15-D4 | coperta |
| 100 | Competenza BCE su autorizzazioni e assetti | 15-D4 | coperta |
| 102 | Fusioni con non banche: incorporazione da non banca (Manca: incorporazione di banca da parte di non banca: estinzione e altri controlli) | 15-D4 | parziale |
| 104 | Progetto industriale: moral suasion | 15-D3 | coperta |
| 106 | Oggetto e limiti: nessun giudizio di convenienza | 15-D3 | coperta |
| 108 | Procedimento: autorizzazione prima della pubblicazione | 15-D5, 16-D2 | coperta |
| 110 | Esempio SPA-BCC 2004: fusione mista e art. 36 | 15-D4 | coperta |
| 112 | Art. 58: cessione di rapporti giuridici | 15-D6 | coperta |
| 114 | Veneto Banca e d.l. 99/2017 | 15-D7 | coperta |
| 114 | Art. 58 nella vecchia legge bancaria | — | esclusa: storia |
| 116 | Art. 58 c.1: istruzioni BI, autorizzazione possibile | 15-D6 | coperta |
| 118 | Cessione a banche, non necessariamente tra banche | 15-D6 | coperta |
| 120 | Tre ipotesi: aziende, rami d'azienda, rapporti in blocco | 15-D6 | coperta |
| 124 | Blocco: complesso con rilevanza funzionale | 15-D6 | coperta |
| 126 | Soglia del 10% sul patrimonio di vigilanza | 15-D6 | coperta |
| 128 | Regime superato: d.lgs. 208/2025 e provvedimento 2026 | 15-D6 | coperta |
| 130 | Art. 58 c.2: pubblicità a cura della cessionaria | 15-D6 | coperta |
| 132 | Cessione senza autorizzazione: inefficacia | 15-D6 | coperta |
| 136 | Art. 58 c.3: privilegi e garanzie al cessionario | 15-D6 | coperta |
| 140 | Pubblicità ed effetti: nessun rinvio al c.c. | 15-D7 | coperta |
| 142 | Norme civilistiche sulla cessione d'azienda | 15-D7 | coperta |
| 144 | Tutela della concorrenza: evoluzione storica | 16-D1 | coperta |
| 148 | Legge 287/1990: intese, abuso, concentrazioni | 16-D1 | coperta |
| 150 | Definizioni di intesa, abuso, concentrazione | — | esclusa: contorno |
| 154 | Concentrazioni: vaglio dell'AGCM | 16-D2 | coperta |
| 156 | AGCM come autorità indipendente | 16-D1 | coperta |
| 158 | Deroga: BI competente, AGCM parere non vincolante | 16-D1 | coperta |
| 158 | Imprese assicurative: parere ISVAP/IVASS | — | esclusa: atto minore |
| 164 | Riparto BI-AGCM e prodotto assicurativo | 16-D1 | coperta |
| 165 | Caso Banca Popolare di Sassari | 16-D1, 16-D2 | coperta |
| 167 | Prevenzione di intese: ispezione e nullità | — | esclusa: storia |
| 169 | NUB: circolari ABI e antitrust di BI | — | esclusa: storia |
| 175 | Riforma 2005: abrogazione dell'art. 20 c.2 | 16-D1 | coperta |
| 177 | Art. 19 c.12-13 l. 262/2005 abrogati | 16-D2 | coperta |
| 181 | Atto unico sostituito da due provvedimenti | 16-D2 | coperta |
| 181 | Impugnazione dei due provvedimenti al TAR (Manca: impugnabilità davanti al TAR di ciascun provvedimento, positivo o negativo) | 16-D2 | parziale |
| 183 | Art. 5 c.1 TUB: competitività e funzione pro-concorrenziale | 02-D2 | parziale |

## Nota 10 — Vigilanza Consolidata e Gruppi Bancari · sha256 499ade5123f58a01a9af410b80d87a64a2f4efaa5b8ffbb98014bea98e6f7d1e

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | TUB: singola banca prima, gruppi e consolidata dopo | 17-D1 | coperta |
| 18 | Consolidata più ampia della vigilanza sui gruppi (riprova art. 65) | 17-D2 | coperta |
| 20 | Sezioni I, II e III del Capo | 17-D2 | coperta |
| 26 | Gruppo: società distinte, controllo, struttura piramidale | 17-D1 | coperta |
| 27 | Separazione dei patrimoni e trasmissione dei rischi | 17-D1 | coperta |
| 33 | Controllo (lett. a): rinvio all'art. 23 | 17-D3 | coperta |
| 34 | Società finanziarie (lett. b): rinvio al CRR | 17-D3 | coperta |
| 36 | Definizione previgente di società finanziarie | — | esclusa: storia |
| 38 | Controllo art. 23 diverso dall'art. 2359 c.c. | 17-D3 | coperta |
| 42 | Gruppo: capogruppo e società bancarie e finanziarie controllate | 17-D4 | coperta |
| 46 | Capogruppo lett. a: banca italiana | 17-D4 | coperta |
| 47 | Capogruppo lett. b: SPF con tre condizioni alternative | 17-D4 | coperta |
| 48 | Capogruppo lett. c: holding italiana in gruppo UE | 17-D4 | coperta |
| 50 | Società strumentali nel perimetro del gruppo | 17-D4 | coperta |
| 52 | Origine del gruppo nella legge Amato 1990 | — | esclusa: storia |
| 52 | Il codice civile non conosce il gruppo | 17-D6 | coperta |
| 56 | Lett. a: banca capogruppo, gruppo necessariamente bancario | 17-D4 | coperta |
| 57 | Formulazione previgente della lett. b | — | esclusa: storia |
| 59 | Controllo «in via esclusiva o principale» (manca: la soglia del 50% sugli indicatori (attivo, patrimonio netto, ricavi, personale)) | 17-D4 | parziale |
| 59 | Criterio previgente «rilevanza determinante» (40%) | — | esclusa: storia |
| 63 | Capogruppo: banca, SPF o SPF mista | 17-D4 | coperta |
| 64 | Definizioni di SPF e SPF mista (manca: definizione (oggetto finanziario prevalente) | 17-D4 | parziale |
| 65 | Holding UE: quando il gruppo è italiano (manca: il criterio per holding con sede UE («componente importante» delle banche italiane)) | 18-D2 | parziale |
| 66 | Holding autorizzata: requisiti di esponenti e partecipanti | 17-D4 | coperta |
| 66 | Approvazione holding: dispositivi interni e coordinamento (manca: negazione se dispositivi interni e riparto dei compiti non coordinano le filiazioni (dir. 2019/878)) | 17-D4 | parziale |
| 67 | Gruppo iscritto nell'albo (manca: che l'albo è tenuto dalla Banca d'Italia) | 17-D2 | parziale |
| 67 | Vigilanza consolidata alla BCE per gruppi significativi | 18-D2 | coperta |
| 71 | Capogruppo: direzione e coordinamento (c. 1) | 17-D5 | coperta |
| 73 | Rubrica «Ruolo della capogruppo» | — | esclusa: storia |
| 75 | Capogruppo soggetta ai controlli del Capo (c. 3) | 17-D5 | coperta |
| 77 | Secondo periodo abrogato (statuto della capogruppo) | — | esclusa: atto minore |
| 79 | Disposizioni alle componenti; dati dagli amministratori (c. 4) | 17-D5 | coperta |
| 81 | Formulazione previgente del comma 4 | — | esclusa: storia |
| 83 | Capogruppo anello di congiunzione, risponde degli inadempimenti | 17-D5 | coperta |
| 87 | Capogruppo referente della vigilanza consolidata | 17-D5 | coperta |
| 87 | Holding capogruppo: regime equivalente a quello delle banche | 18-D2 | coperta |
| 88 | Direzione obbligatoria: gruppo necessariamente accentrato | 17-D6 | coperta |
| 89 | Natura d'impresa della direzione e coordinamento | 17-D6 | coperta |
| 89 | Nessuna prevalenza dell'interesse di gruppo | 17-D6 | coperta |
| 89 | Responsabilità ex art. 2497 c.c. e vantaggi compensativi | 17-D6 | coperta |
| 93 | Art. 65: soggetti su cui si esercitano i poteri | 18-D1 | coperta |
| 95 | Lett. a: società del gruppo | 18-D1 | coperta |
| 96 | Lett. b: società partecipate almeno al 20% | 18-D1 | coperta |
| 97 | Lett. c: società controllate dal vertice fuori dal gruppo | 18-D1 | coperta |
| 99 | Testo previgente dell'art. 65 | — | esclusa: storia |
| 101 | Vigilanza consolidata oltre il gruppo (riprova art. 65) | 17-D2 | coperta |
| 101 | Tre forme di vigilanza riprese nella Sezione II | 17-D2 | coperta |
| 105 | Soggetti lett. h)–i-ter): controllanti, controllate, holding esentate | 18-D1 | coperta |
| 105 | Perimetro di consolidamento CRR come norma di chiusura | 18-D1 | coperta |
| 106 | Dati periodici o su richiesta; ispezioni sui non bancari | 18-D1 | coperta |
| 107 | Vigilanza sul gruppo tramite disposizioni alla capogruppo | 18-D3 | coperta |
| 107 | Capogruppo non banca: stessi poteri delle banche | 18-D3 | coperta |
| 107 | Misure di secondo pilastro su base consolidata (manca: le misure aggiuntive di liquidità (la nota le cita accanto al capitale)) | 18-D3 | parziale |
| 111 | Consolidating supervisor: criteri dell'art. 111 dir. 2013/36/UE | 18-D2 | coperta |
| 111 | Capogruppo banca: autorità che l'ha autorizzata | 18-D2 | coperta |
| 111 | Holding con più banche in Stati diversi | 18-D2 | coperta |
| 112 | MVU: BCE per gruppi significativi, nazionali per gli altri | 18-D2 | coperta |
| 113 | Impresa madre intermedia UE sopra 40 miliardi | 18-D2 | coperta |

## Nota 11 — Disciplina della Crisi · sha256 ef10ee574b18da979e43242c0d3fa290c28404850e1461ab57a1139e9274182b

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | Banca fuori dal diritto comune: regime speciale | 19-D1 | coperta |
| 18 | Vecchia legge: AS e LCA, due sole procedure | 19-D2 | coperta |
| 23 | TUB riprende istituti; tensione con art. 5 | — | esclusa: storia |
| 25 | BRRD: cambia la logica della crisi | 19-D2 | coperta |
| 27 | Altri strumenti di fatto oltre i due istituti | — | esclusa: contorno |
| 29 | Decreto Sindona: finanziamento agevolato BI | 21-D7, 19-D2 | coperta |
| 31 | Sindona non è ELA; art. 123 TFUE | 21-D7 | coperta |
| 33 | Crisi del Banco di Napoli e sue misure | — | esclusa: storia |
| 44 | Salvataggio 1996 e SGA come bad bank | — | esclusa: storia |
| 46 | Prima della BRRD: cessione e scatola vuota | 19-D2 | coperta |
| 46 | Scopo della crisi: evitare esternalità | 19-D1 | coperta |
| 46 | AS per crisi reversibili; LCA per irreversibili | 19-D1 | coperta |
| 48 | Regola speciale dal 1936; dir. 2001/24 | — | esclusa: storia |
| 54 | Crisi 2008: art. 12 d.l. 185/2008 | 21-D2 | coperta |
| 56 | Bail-in: rischio ai creditori, non allo Stato | 19-D2 | coperta |
| 58 | Recepimento BRRD: d.lgs. 181 e 180 | 19-D2 | coperta |
| 63 | AS come modello della disciplina UE | 19-D2 | coperta |
| 63 | Panorama UE: carenze per crisi meno gravi | — | esclusa: storia |
| 65 | Misure preventive ex ante: piano di risanamento | 19-D4 | coperta |
| 67 | BRRD II (dir. 2019/879, d.lgs. 193/2021) | — | esclusa: manuale |
| 69 | Titolo IV: rubrica e numerazione 69-bis | — | esclusa: manuale |
| 73 | Corpus 2014: MRU e Fondo unico | 21-D6 | coperta |
| 75 | Procedure amministrative, non giudiziarie | 19-D1 | coperta |
| 77 | Aiuti pubblici solo come ultima risorsa | 21-D2 | coperta |
| 78 | Bail-in e passività escluse (depositi 100.000) | 22-D1, 22-D2 | coperta |
| 79 | Commissione come autorità della concorrenza (Manca: la minore discrezionalità delle autorità) | 22-D5, 19-D3 | parziale |
| 83 | TUB non definisce la crisi | 19-D3 | coperta |
| 83 | Dissesto più ampio dell'insolvenza | 19-D3 | coperta |
| 83 | Prevenzione: significativo deterioramento | 19-D3 | coperta |
| 85 | Quattro indici di dissesto | 19-D3, 21-D3 | coperta |
| 90 | Misure alternative prospettabili | 19-D3 | coperta |
| 90 | Definizione di crisi sistemica (art. 2) | — | esclusa: contorno |
| 94 | Risanamento e intervento precoce: vigilanza competente | 19-D3 | coperta |
| 94 | BCE accerta il dissesto delle significative | 19-D3 | coperta |
| 96 | BI: vigilanza, risoluzione e liquidazione | 21-D6 | coperta |
| 96 | MEF: avvio risoluzione e decreto LCA | 19-D3 | coperta |
| 100 | Piani di risanamento: banche sane (Capo 01-I) | 19-D4 | coperta |
| 104 | Art. 69-quater c.1: piano individuale | 19-D4 | coperta |
| 104 | Piano esteso a società consolidate (Manca: il piano individuale copre anche società consolidate di interesse non trascurabile) | 24-D5 | parziale |
| 106 | Banche di gruppo: piano della capogruppo | 19-D4 | coperta |
| 108 | Art. 69-quater c.5: approvazione e riesame | 19-D4 | coperta |
| 114 | Art. 69-sexies c.1: verifica BI in sei mesi | 19-D4 | coperta |
| 118 | Art. 69-sexies c.2: trasmissione a risoluzione | 19-D4 | coperta |
| 120 | Autorità di risoluzione: unità separata | 21-D6 | coperta |
| 124 | Art. 69-octies: comunicazione a BI delle decisioni | — | esclusa: atto minore |
| 128 | Piani di risoluzione predisposti dalla BI | 21-D5 | coperta |
| 134 | Sostegno di gruppo: Capo 02-I | 19-D5 | coperta |
| 138 | Art. 69-duodecies: accordo di sostegno (Manca: natura contrattuale, informazione delle parti che sostengono, criteri del corrispettivo) | 19-D5 | parziale |
| 144 | Art. 69-terdecies: autorizzazione BI | 19-D5 | coperta |
| 148 | Art. 69-quaterdecies: assemblea straordinaria | 19-D5 | coperta |
| 154 | Art. 69-quinquiesdecies: condizioni (Manca: lett. a) (sostanziale rimedio) e la natura cumulativa delle condizioni) | 19-D5 | parziale |
| 160 | Art. 69-sexiesdecies: BI può vietare il sostegno | 19-D5 | coperta |
| 164 | Intervento precoce: limite all'autonomia gestionale | 19-D6 | coperta |
| 164 | Misure correttive: divieto utili, convocazione (Manca: divieto di distribuire utili e convocazione degli organi come misure di intervento precoce) | 19-D6 | parziale |
| 166 | Rimozione dell'alta dirigenza: extrema ratio | 19-D6 | coperta |
| 166 | Rimozione del singolo esponente (53-bis) | 19-D6, 12-D3 | coperta |
| 166 | Definizione di alta dirigenza | — | esclusa: contorno |
| 168 | Art. 69-octiesdecies: due presupposti | 19-D6 | coperta |
| 170 | Art. 69-octiesdecies: destinatari | — | esclusa: atto minore |
| 175 | Versioni del testo vigente (2021, 2025) | — | esclusa: storia |
| 181 | Art. 69-vicies-semel: rimozione collettiva | 19-D6 | coperta |
| 185 | Rimozione di alta dirigenza (c.3) | 19-D6 | coperta |
| 189 | BI approva nomina dei nuovi componenti (c.4) | 19-D6 | coperta |
| 195 | AS vecchia: scioglimento per decreto ministeriale | 20-D1 | coperta |
| 197 | Lett. a): gravi irregolarità, rinvio a 69-octiesdecies | 24-D3, 20-D1 | coperta |
| 198 | Lett. b): gravi perdite «previste» | 20-D1 | coperta |
| 199 | Lett. c): istanza motivata | 20-D1 | coperta |
| 205 | Dubbio su istanza degli organi per altri motivi | — | esclusa: contorno |
| 207 | AS vecchia: sospensione di assemblea e organi | 20-D2 | coperta |
| 211 | AS vecchia: durata e proroga | 20-D1 | coperta |
| 215 | Vecchio c.6: proroghe di chiusura | — | esclusa: atto minore |
| 223 | Art. 71: nomina commissari e comitato | 20-D2 | coperta |
| 225 | Commissari nominati da BI o BCE | 20-D2 | coperta |
| 229 | Art. 72 c.1: poteri dei commissari | 20-D2 | coperta |
| 231 | Compiti dei commissari | 20-D2 | coperta |
| 233 | Comitato di sorveglianza: controllo e pareri | 20-D2 | coperta |
| 235 | Art. 72: formula originaria (1993) | — | esclusa: storia |
| 237 | Commissari non dipendenti di BI; provvisorio | — | esclusa: contorno |
| 239 | Esiti AS: risanamento o LCA/risoluzione | 20-D2 | coperta |
| 246 | Art. 76: gestione provvisoria abrogata | 20-D1 | coperta |
| 254 | Art. 80 vecchio: revoca e LCA | 20-D3 | coperta |
| 256 | Eccezionale gravità mai definita | 20-D3 | coperta |
| 256 | Art. 80 vigente: dissesto senza interesse pubblico | 20-D3 | coperta |
| 258 | Revoca: ora disposta dalla BCE | 20-D3 | coperta |
| 258 | LCA con o senza revoca; casi storici (Manca: se LCA o revoca possano esistere separatamente) | 20-D3 | parziale |
| 265 | Art. 81: commissari liquidatori e comitato | 20-D4 | coperta |
| 267 | Liquidatori, non straordinari (nomenclatura) | — | esclusa: contorno |
| 271 | Art. 86: comunicazione dei crediti entro un mese | 20-D4 | coperta |
| 275 | Art. 87: opposizione allo stato passivo | 20-D4 | coperta |
| 279 | Art. 90 c.2: cessione in blocco | 20-D4 | coperta |
| 281 | Rinvio all'art. 58: tempi brevissimi | 20-D4 | coperta |
| 283 | Sportelli come costo: meno acquirenti | 20-D4 | coperta |
| 287 | LCA: procedura d'insolvenza, alternativa alla risoluzione | 20-D3 | coperta |
| 287 | LCA resta nel TUB (struttura della legge) | — | esclusa: manuale |
| 289 | Cessazione delle funzioni degli organi | 20-D3 | coperta |
| 289 | Sospensione pagamenti e azioni (art. 83) | 20-D4 | coperta |
| 289 | Commissari: rappresentanza legale | 20-D4 | coperta |
| 291 | Accertamento passivo e opposizioni (Manca: rinvio alla legge fallimentare, appello e Cassazione (nessun riscontro nel volume)) | 20-D4 | parziale |
| 291 | Liquidazione attivo: riparto o concordato | 20-D6 | coperta |
| 291 | Residuo attivo ai soci | 20-D6 | coperta |
| 291 | BI: direttive e autorizzazioni | 20-D4 | coperta |
| 297 | AS nuova: BI dispone lo scioglimento | 20-D1 | coperta |
| 299 | AS nuova: presupposti e rinvio | 20-D1 | coperta |
| 301 | AS nuova c.5: un anno, proroghe ripetute | 20-D1 | coperta |
| 303 | Più proroghe e eccezionale gravità (Manca: l'interrogativo se più proroghe equivalgano a eccezionale gravità) | 20-D1 | parziale |
| 305 | Vecchio c.6 abrogato | — | esclusa: atto minore |
| 307 | Nota 47: banca ancora impresa? | — | esclusa: contorno |
| 311 | Quadro UE e posizione dell'AS | — | esclusa: manuale |
| 313 | AS: scioglimento organi, assemblea sospesa | 20-D2 | coperta |
| 315 | Poteri BI sui commissari: limiti e revoca | 20-D2 | coperta |
| 315 | Azione di responsabilità in AS (Manca per AS: azione contro DG e revisore) | 20-D4 | parziale |
| 315 | Sospensione pagamenti in via eccezionale | 20-D2 | coperta |
| 319 | Commissariamento leggero: nomina | 20-D2 | coperta |
| 321 | Commissariamento leggero: ratio | 20-D2 | coperta |
| 323 | Commissariamento leggero: durata e azionisti (Manca: durata massima di un anno e tutela dei diritti degli azionisti) | 20-D2 | parziale |
| 327 | Artt. 78-79: collocazione sistematica | 20-D5 | coperta |
| 331 | Art. 78 c.1: divieto operazioni, chiusura succursali | 20-D5 | coperta |
| 333 | Art. 78: divieto senza termine | 20-D5 | coperta |
| 337 | Art. 79 c.1: misure provvisorie per urgenza | 20-D5 | coperta |
| 339 | Home country control; host per urgenza | 01-D8, 20-D5 | coperta |
| 341 | Art. 79 c.2: deroga per liquidità | 20-D5 | coperta |
| 345 | Art. 79 c.3: ricorso all'ABE | 20-D5 | coperta |
| 349 | Art. 79 c.4: succursali sotto controllo BI | 20-D5 | coperta |

## Nota 12 — Dlgs 180 2015 Risoluzione · sha256 e3321e42e6a47a31025a2fd52f2c4df577f69efcbd19e05952cb28d5a6404567

| riga | argomento | id | stato |
|---|---|---|---|
| 16 | Piani di risoluzione diversi dai piani di risanamento | 21-D5, 19-D4 | coperta |
| 16 | Titolo «misure preparatorie» e intervento precoce | — | esclusa: manuale |
| 20 | Piano predisposto da Banca d'Italia (c.1) | 21-D5 | coperta |
| 22 | Contenuto del piano: misure e poteri (c.2) | 21-D5 | coperta |
| 24 | Ostacoli alla risoluzione e modalità per affrontarli (c.3) | 21-D5 | coperta |
| 26 | Riesame del piano (c.4) (manca: riesame per mutamenti di struttura, attività o situazione) | 21-D5 | parziale |
| 28 | Commi 4-bis e 4-ter (riesame dopo risoluzione) | — | esclusa: atto minore |
| 32 | Piani necessari anche per banche sane | 21-D5 | coperta |
| 32 | Piani di risoluzione per i gruppi | — | esclusa: atto minore |
| 36 | Chi valuta la risolvibilità (BI, sentita autorità) (manca: chi valuta (BI)) | 21-D5 | parziale |
| 38 | Definizione di banca risolvibile (c.2) | 21-D5 | coperta |
| 40 | Elementi di valutazione: art. 104 e regolamenti UE (manca: elementi dell'art. 104 e dei regolamenti UE) | 21-D5 | parziale |
| 40 | Misure escluse dalla valutazione (sostegno, Ela) | 21-D5, 21-D7 | coperta |
| 45 | Non risolvibile: comunicazione ABE, sospensione del piano (c.4) (manca: ABE e sospensione) | 21-D5 | parziale |
| 47 | Terminologia «risolvibile» (traduzione dall'inglese) | — | esclusa: contorno |
| 49 | Impedimenti alla risoluzione: iniziativa della banca | 21-D5 | coperta |
| 53 | Ela: credito di ultima istanza, definizione | 21-D7 | coperta |
| 55 | Ela erogata dalle BCN, limite del Consiglio BCE | 21-D7 | coperta |
| 55 | Ela non prova il dissesto; banca in risoluzione | 21-D7 | coperta |
| 55 | Credito garantito dallo Stato: aiuto, non Ela | 21-D7 | coperta |
| 61 | Presupposti congiunti per le misure (c.1) | 21-D3 | coperta |
| 63 | Assenza di misure alternative ragionevoli (c.1 b) | 21-D3, 19-D3 | coperta |
| 65 | Dissesto: una o più situazioni alternative (c.2 a-d) | 21-D3 | coperta |
| 70 | Dissesto prospettico per elementi oggettivi (c.2 e) | 21-D3 | coperta |
| 72 | Sostegno pubblico straordinario come dissesto (c.2 f) | 22-D5, 21-D3 | coperta |
| 78 | Sostegno pubblico che non determina dissesto (art. 18 c.1 a) | 22-D5 | coperta |
| 83 | Condizioni del sostegno: aiuti di Stato, temporaneità (c.1 b) (manca: misura cautelativa e temporanea) | 22-D5 | parziale |
| 85 | Definizione di sostegno pubblico straordinario | 21-D7 | coperta |
| 85 | Strumenti di stabilizzazione: soglia dell'8% | 21-D2 | coperta |
| 87 | Ricapitalizzazione precauzionale | 22-D5 | coperta |
| 91 | Obbligo dell'organo di informare BI o BCE del dissesto (c.1) (manca: obbligo dell'organo amministrativo o di controllo) | 21-D3 | parziale |
| 93 | Accertamento dei presupposti (c.2) | 24-D4 | coperta |
| 95 | Dichiarazione di dissesto; CRU se la BCE non provvede | 24-D4 | coperta |
| 95 | Verifica degli altri presupposti | 24-D4 | coperta |
| 101 | Write-down risolutivo come prima opzione (art. 20 c.1 a) | 21-D4 | coperta |
| 107 | Interesse pubblico per la risoluzione (art. 20 c.2) | 21-D4 | coperta |
| 109 | Banche piccole: interesse pubblico di regola assente | 21-D4 | coperta |
| 111 | Sequenza: write-down, moratoria, cavaliere, interesse pubblico | 21-D4 | coperta |
| 113 | Public interest test e carattere residuale | 21-D4 | coperta |
| 115 | Caso BPVI e Veneto Banca (2017) | 21-D4 | coperta |
| 115 | Riforma Cmdi (2024) e interesse pubblico | — | esclusa: contorno |
| 119 | Obiettivi della risoluzione (art. 21 c.1) | 21-D1 | coperta |
| 127 | Art. 21 come equivalente dell'art. 5 TUB | 21-D1 | coperta |
| 129 | Risoluzione non liquida: continuità, cessione | 21-D1 | coperta |
| 129 | Ordine di priorità degli strumenti | 21-D1 | coperta |
| 134 | Perdite a carico di azionisti e creditori (art. 22 c.1 a) | 21-D2 | coperta |
| 135 | Par condicio creditorum (art. 22 c.1 b) | 21-D1 | coperta |
| 136 | No creditor worse off (art. 22 c.1 c) | 21-D1 | coperta |
| 137 | Depositi protetti esenti da perdite (art. 22 c.1 d) | 21-D1 | coperta |
| 142 | Indennizzo accertato da esperto indipendente | 22-D4 | coperta |
| 148 | Valutazione equa, prudente e realistica (art. 23) | 22-D4 | coperta |
| 152 | Valutazione provvisoria in urgenza (art. 25) | 22-D4 | coperta |
| 156 | Valutazione parte integrante della decisione (art. 26 c.1) | 22-D4 | coperta |
| 158 | Nessuna tutela autonoma contro la valutazione (art. 26 c.2) | 22-D4 | coperta |
| 162 | Esperto indipendente per la valutazione; correzione ex post | 22-D4 | coperta |
| 166 | Strumenti soggetti a riduzione o conversione (art. 28 c.1) (manca: riserve, citazione dell'art. 28) | 21-D4 | parziale |
| 168 | Riduzione o conversione a livello di gruppo (art. 28 c.2) | — | esclusa: atto minore |
| 172 | Ordine di riduzione dell'art. 52 (art. 28 c.3) | 22-D1 | coperta |
| 178 | Avvio della risoluzione: BI con approvazione MEF (art. 32) | 22-D7 | coperta |
| 178 | Richiamo all'art. 7 par. 3 lett. e) reg. 806/2014 | — | esclusa: atto minore |
| 182 | Attuazione con commissari o atti sostitutivi (art. 34) | 22-D7 | coperta |
| 191 | Effetti: sospensione del voto, decadenza degli organi (art. 35) | 22-D7 | coperta |
| 197 | Chiusura della risoluzione (art. 38) | 21-D6 | coperta |
| 201 | Entrata in vigore del programma del Comitato in 24 ore | 21-D6 | coperta |
| 201 | Aiuti di Stato e modifica del programma in 8 ore (manca: aiuti di Stato sospendono l'adozione) | 21-D6 | parziale |
| 203 | Banca meno significativa: commissari e comitato di sorveglianza | 22-D7 | coperta |
| 209 | Quattro misure di risoluzione (art. 39 c.1) | 22-D3 | coperta |
| 215 | Misure non esclusive e combinabili | 22-D3 | coperta |
| 217 | Sospensione di obblighi di pagamento o consegna (modifiche 2019) | — | esclusa: atto minore |
| 221 | Cessione a terzo di azioni o di attività in blocco (art. 40 c.1) | 22-D3 | coperta |
| 225 | Cessione a terzo equivalente all'art. 58 TUB | 22-D3 | coperta |
| 227 | Cessione a condizioni di mercato, senza consenso degli azionisti | 22-D3 | coperta |
| 233 | Ente-ponte: continuità delle funzioni essenziali (art. 42 c.1) | 22-D3 | coperta |
| 235 | Capitale dell'ente-ponte di fondo o autorità (art. 42 c.2) | 22-D3 | coperta |
| 239 | Ente-ponte temporaneo, poi liquidazione coatta | 22-D3 | coperta |
| 239 | Governo dell'ente-ponte: atto costitutivo, organo | — | esclusa: atto minore |
| 243 | Società veicolo per la gestione delle attività (art. 45 c.1) | 22-D3 | coperta |
| 245 | Forma SPA; atto costitutivo approvato da BI | — | esclusa: atto minore |
| 247 | Società veicolo solo insieme a un altro strumento | 22-D3 | coperta |
| 253 | Finalità del bail-in (a): ripristino del patrimonio | 22-D1 | coperta |
| 255 | Finalità del bail-in (b): riduzione o conversione in cessione | 22-D1 | coperta |
| 257 | Bail-in come salvataggio interno, alternativo al bail-out | 21-D2 | coperta |
| 259 | Meccanica del bail-in e tasso di conversione | 22-D1 | coperta |
| 259 | Piano di riorganizzazione dei commissari speciali (manca: piano di riorganizzazione redatto dai commissari) | 22-D1 | parziale |
| 263 | Regola: tutte le passività soggette al bail-in (art. 49 c.1) | 22-D2 | coperta |
| 264 | Esclusione dei depositi protetti (lett. a) | 22-D2 | coperta |
| 265 | Passività garantite nel limite della garanzia (lett. b) | 22-D2 | coperta |
| 266 | Disponibilità della clientela (lett. c) | 22-D2 | coperta |
| 267 | Obblighi fiduciari (lett. d) | 22-D2 | coperta |
| 268 | Passività sotto sette giorni verso banche e SIM (lett. e) | 22-D2 | coperta |
| 269 | Passività sotto sette giorni verso sistemi di pagamento (lett. f) | 22-D2 | coperta |
| 272 | Depositi non protetti colpiti dopo i chirografari (c.1-bis TUB) | 22-D2 | coperta |
| 274 | Garanzia per singolo depositante | 22-D2 | coperta |
| 276 | Passività verso dipendenti e fisco privilegiato | 22-D2 | coperta |
| 276 | Depositor preference oltre 100.000 euro | 20-D6 | coperta |
| 276 | Autorità possono escludere altre passività | 22-D2 | coperta |
| 280 | Art. 50 abrogato; requisito minimo MREL | 22-D1 | coperta |
| 284 | Tlac per le banche G-SIB | 22-D1 | coperta |
| 288 | Importo del bail-in (art. 51) (manca: contributo del Fondo e società veicolo (c.1 b, c)) | 22-D1 | parziale |
| 293 | Trattamento di azionisti e creditori (art. 52) | 22-D1 | coperta |
| 299 | Presunzione: sospensione contraria all'interesse pubblico (art. 95 c.2) | 22-D4 | coperta |
| 299 | Esclusione degli artt. 19 e 63 c.4 CPA | — | esclusa: atto minore |
| 301 | Annullamento: atti dei terzi in buona fede, risarcimento (art. 95 c.3) | 22-D4 | coperta |
| 307 | Fondo di risoluzione unico, reg. 806/2014 | 21-D6 | coperta |
| 307 | Contributo proporzionale; intervento solo se previsto | 21-D6 | coperta |
| 309 | Nessun backstop pubblico; linea Mes e ratifica | 21-D6 | coperta |
| 313 | Ruolo dei sistemi di garanzia: fiducia, non crisi sistemiche | 22-D6 | coperta |
| 313 | Adesione obbligatoria UE (dir. 94/19/CE) (manca: obbligo UE di adesione) | 22-D6 | parziale |
| 313 | Copertura 100.000 euro e rimborso in sette giorni lavorativi | 22-D6 | coperta |
| 313 | Finanziamento ex ante dello 0,8% | 22-D6 | coperta |
| 313 | Risposta del SGD fino alle perdite di liquidazione | 22-D6 | coperta |
| 315 | Interventi obbligatori: paybox e contributo alla risoluzione | 22-D6 | coperta |
| 315 | Interventi volontari: minor costo | 22-D6 | coperta |
| 315 | Super-preference: SGD subentrato ai depositanti | 22-D6 | coperta |
| 315 | Interventi diversi dal rimborso come aiuti di Stato (manca: la regola generale (interventi diversi dal rimborso sono aiuti)) | 22-D5 | parziale |
| 315 | Caso Tercas | 22-D5 | coperta |
| 317 | Fitd e Fondo del credito cooperativo; riconoscimento BI | 22-D6 | coperta |
