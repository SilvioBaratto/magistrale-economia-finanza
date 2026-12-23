"""Appunti Gestione della Banca 2026-02-27: customer channel use before and after Covid.

Rebuilt from the audio, not the slide. The lecturer reads the figures off a 2020 report:
before Covid 49% of customers used internet banking, 47% mobile apps, 15% the chatbot; after
Covid 57% prefer internet banking, 55% mobile apps, 21% automated assistance. The two series
measure different things (use before, preference after) and the lecturer stresses exactly that
shift, so the legend keeps the two verbs. The transcription of the third category after Covid
is garbled ("una va sulla assistenza automatizzata"); it is read as the same row as the chatbot.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/appunti/figure/2026-02-27-fig01.png")

CHANNELS = ["Internet banking", "App mobili", "Chatbot /\nassistenza automatizzata"]
BEFORE_PERCENT = [49, 47, 15]
AFTER_PERCENT = [57, 55, 21]
BAR_WIDTH = 0.36
Y_AXIS_TOP_PERCENT = 70
LABEL_OFFSET_PERCENT = 1.0

positions = list(range(len(CHANNELS)))
before_x = [p - BAR_WIDTH / 2 for p in positions]
after_x = [p + BAR_WIDTH / 2 for p in positions]

fig, ax = style.figure()
before_bars = ax.bar(before_x, BEFORE_PERCENT, BAR_WIDTH, color=style.GREY,
                     label="Prima del Covid (usano)")
after_bars = ax.bar(after_x, AFTER_PERCENT, BAR_WIDTH, color=style.BLUE,
                    label="Dopo il Covid (preferiscono)")

for bars in (before_bars, after_bars):
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + LABEL_OFFSET_PERCENT,
                f"{bar.get_height():.0f}%", ha="center", va="bottom", color=style.DARK)

ax.set_xticks(positions)
ax.set_xticklabels(CHANNELS)
ax.set_ylabel("Clienti (%)")
ax.set_ylim(0, Y_AXIS_TOP_PERCENT)
ax.legend(loc="upper right")

style.save(fig, OUT)
