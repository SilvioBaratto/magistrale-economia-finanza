"""PFA 09, slide 32: fixed rate of a traditional IRS against the Euribor 6M, January 2006 to October 2011."""
from modello_euribor import (ASSET_DIR, HEDGED_RATE_COLOR, IRS_RATE, LEGEND_LOCATION, RATE_LINE_WIDTH, START_YEAR,
                             TIME_AXIS_END, draw_euribor, new_rate_plane, style)

OUT = str(ASSET_DIR / "fig03.png")

fig, ax = new_rate_plane()
ax.plot([START_YEAR, TIME_AXIS_END], [IRS_RATE, IRS_RATE], color=HEDGED_RATE_COLOR, lw=RATE_LINE_WIDTH,
        label="IRS")
draw_euribor(ax)
ax.legend(loc=LEGEND_LOCATION)
style.save(fig, OUT)
