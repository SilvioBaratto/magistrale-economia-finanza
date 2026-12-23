"""PFA 09, slide 39: Euribor 6M and the rate with a cap at 4%, min(Euribor, 4%), before the premium."""
from modello_euribor import (ASSET_DIR, BELOW_EURIBOR_Z_ORDER, CAP_STRIKE, HEDGED_RATE_COLOR, LEGEND_LOCATION,
                             RATE_LINE_WIDTH, draw_euribor, draw_level_label, euribor_6m, new_rate_plane, rate_label,
                             rate_with_cap, style, time_grid)

OUT = str(ASSET_DIR / "fig05.png")

# Year at which the label of the cap sits, under the flat stretch where the Euribor is above the strike.
CAP_LABEL_YEAR = 2007.9

fig, ax = new_rate_plane()
draw_euribor(ax, dashed=True)
years = time_grid()
# Under the dashed Euribor, so that the two curves show together wherever they coincide.
ax.plot(years, rate_with_cap(euribor_6m(years)), color=HEDGED_RATE_COLOR, lw=RATE_LINE_WIDTH, label="Euribor con cap",
        zorder=BELOW_EURIBOR_Z_ORDER)
draw_level_label(ax, CAP_LABEL_YEAR, CAP_STRIKE, rate_label(CAP_STRIKE, "cap"), above=False)
ax.legend(loc=LEGEND_LOCATION)
style.save(fig, OUT)
