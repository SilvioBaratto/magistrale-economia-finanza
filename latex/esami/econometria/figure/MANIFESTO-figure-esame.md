---
title: "Figure originali dei temi d'esame"
tags: [corso/econometria, tipo/nota]
---

# Le figure del professore, ritagliate dai PDF d'esame

Diciassette figure, estratte dai temi originali (sedici vettoriali, una raster): nessun
ri-rendering, nessuna ricostruzione. Per le tredici dei primi sette appelli il riquadro
non e' stato scelto a occhio ma calcolato dai
tracciati della pagina con `pdfplumber`, ancorando il bordo inferiore alla riga
della didascalia e raggruppando i tracciati in blocchi verticali per escludere le
righe di «Nome:» e «Matricola:» (misurato: gli stacchi dentro una figura a due
pannelli arrivano a 37 pt, quello che la separa dal testo e' di 105 pt).
Il ritaglio e' fatto con `standalone` in modo `preview`.

Script: `../../../../private/tmp/.../estrai_figure.py` (copia in `_teoria/`).

| Appello | Fig. | File | Pagina d'esame | Didascalia originale |
|---|---|---|---|---|
| 2022-12-22 | 1 | `figure/2022-12-22/esame/esame-fig1.pdf` | p. 6 di `ECON_Esame_2022-12-22.pdf` | ACF e PACF dei residui della potenziale relazione di lungo periodo |
| 2022-12-22 | 2 | `figure/2022-12-22/esame/esame-fig2.pdf` | p. 8 di `ECON_Esame_2022-12-22.pdf` | ACF e PACF del modello ECM |
| 2023-01-17 | 1 | `figure/2023-01-17/esame/esame-fig1.pdf` | p. 1 di `ECON_Esame_2023-01-17.pdf` | Serie storiche del GDP di stati uniti ed Australia |
| 2023-01-17 | 2 | `figure/2023-01-17/esame/esame-fig2.pdf` | p. 3 di `ECON_Esame_2023-01-17.pdf` | ACF e PACF dei residui del modello ECM |
| 2023-01-17 | 3 | `figure/2023-01-17/esame/esame-fig3.pdf` | p. 4 di `ECON_Esame_2023-01-17.pdf` | ACF e PACF di ∆ log(usat ) |
| 2023-01-17 | 4 | `figure/2023-01-17/esame/esame-fig4.pdf` | p. 6 di `ECON_Esame_2023-01-17.pdf` | Valori predetti vs. residui |
| 2023-06-15 | 1 | `figure/2023-06-15/esame/esame-fig1.pdf` | p. 4 di `ECON_Esame_2023-06-15_Testo.pdf` | Tassi di interesse a 10 anni per Germania ed Irlanda (2001/3-2007/11). |
| 2023-12-21 | 1 | `figure/2023-12-21/esame/esame-fig1.pdf` | p. 3 di `ECON_Esame_2023-12-21.pdf` | Residui ˆ vs. valori predetti ŷ |
| 2023-12-21 | 2 | `figure/2023-12-21/esame/esame-fig2.pdf` | p. 5 di `ECON_Esame_2023-12-21.pdf` | Prezzi di oro e argento, osservati dall 1 Aprile 1968 al 7 Aprile 2021 |
| 2024-01-16 | 1 | `figure/2024-01-16/esame/esame-fig1.pdf` | p. 5 di `Sol_Esame_16_01_2024.pdf` (Moodle 2026-27) | Grafico delle due serie storiche |
| 2024-01-16 | 2 | `figure/2024-01-16/esame/esame-fig2.pdf` | p. 7 di `Sol_Esame_16_01_2024.pdf` (Moodle 2026-27) | ACF e PACF della serie Deltagfr |
| 2024-06-13 | 1 | `figure/2024-06-13/esame/esame-fig1.pdf` | p. 1 di `ECON_Esame_2024-06-13_Es2.pdf` | Grafico delle due serie storiche |
| 2024-06-13 | 2 | `figure/2024-06-13/esame/esame-fig2.pdf` | p. 3 di `ECON_Esame_2024-06-13_Es2.pdf` | ACF e PACF della serie Deltagf r |
| 2025-01-21 | 1 | `figure/2025-01-21/esame/esame-fig1.pdf` | p. 4 di `ECON_Esame_2025-01-21.pdf` | Residui vs. valori predetti |
| 2025-01-21 | 2 | `figure/2025-01-21/esame/esame-fig2.pdf` | p. 7 di `ECON_Esame_2025-01-21.pdf` | ACF e PACF della serie ∆price |
| 2026-01-23 | 1 | `figure/2026-01-23/esame/esame-fig1.pdf` | p. 1 di `Exam23_1_2026ex2.pdf` (Moodle 2026-27) | Grafico delle due serie storiche |
| 2026-01-23 | 2 | `figure/2026-01-23/esame/esame-fig2.pdf` | p. 4 di `Exam23_1_2026ex2.pdf` (Moodle 2026-27) | ACF e PACF della serie spread |

I quattro ritagli del 2024-01-16 e del 2026-01-23 vengono dai PDF del Moodle 2026-27, di cui
`estrai-figure-esame.py` ha le voci, ma sono stati fatti con PyMuPDF (`show_pdf_page` con
riquadro fisso) e non con lo script: nel PDF del 2026 le etichette degli assi sono contorni senza
strato di testo, che `allarga_al_testo` non includerebbe. Il PDF del 16/01/2024 è il manoscritto
del tutor: della sua pagina 5 (Figura 1) è stato tolto lo strato di scrittura a mano, e la Figura 2
(pagina 7) è un PNG gnuplot 640×480 incorporato nel PDF, non un grafico vettoriale.

## Come si inseriscono

Vanno messe **dove la domanda le richiama**, prima della lettura del grafico, con una
didascalia che dica che sono il materiale originale della prova. La figura d'esame
precede quella costruita nello svolgimento: prima si mostra al lettore cio' che il
professore gli ha messo davanti, poi lo si rilegge con il grafico dell'inferenza.

`2023-08-29` non compare: quel tema non contiene figure.
