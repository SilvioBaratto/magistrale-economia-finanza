"""PFA 09, slide 41: Euribor 6M and the rate with a collar, min(max(Euribor, 2%), 4%), before the premiums."""
from modello_euribor import (ASSET_DIR, BELOW_EURIBOR_Z_ORDER, CAP_STRIKE, FLOOR_STRIKE, HEDGED_RATE_COLOR,
                             LEGEND_LOCATION, RATE_LINE_WIDTH, draw_euribor, draw_level_label, euribor_6m,
                             new_rate_plane, rate_label, rate_with_collar, style, time_grid)

OUT = str(ASSET_DIR / "fig06.png")

# Years at which the two labels sit: the cap under the flat stretch at the top, the floor over the flat
# stretch at the bottom, both where the Euribor is on the other side of the line.
CAP_LABEL_YEAR = 2007.9
FLOOR_LABEL_YEAR = 2010.3

fig, ax = new_rate_plane()
draw_euribor(ax, dashed=True)
years = time_grid()
# Under the dashed Euribor, so that the two curves show together wherever they coincide.
ax.plot(years, rate_with_collar(euribor_6m(years)), color=HEDGED_RATE_COLOR, lw=RATE_LINE_WIDTH,
        label="Euribor con collar", zorder=BELOW_EURIBOR_Z_ORDER)
draw_level_label(ax, CAP_LABEL_YEAR, CAP_STRIKE, rate_label(CAP_STRIKE, "cap"), above=False)
draw_level_label(ax, FLOOR_LABEL_YEAR, FLOOR_STRIKE, rate_label(FLOOR_STRIKE, "floor"), above=True)
ax.legend(loc=LEGEND_LOCATION)
style.save(fig, OUT)
