"""PFA 09, slide 33: traditional and multiphase IRS rates against the Euribor 6M, January 2006 to October 2011."""
from modello_euribor import (ABOVE_EURIBOR_Z_ORDER, ASSET_DIR, HEDGED_RATE_COLOR, IRS_RATE, MULTIPHASE_COLOR,
                             MULTIPHASE_RATES, RATE_LINE_WIDTH, START_YEAR, TIME_AXIS_END, draw_euribor,
                             draw_level_label, multiphase_path, new_rate_plane, rate_label, style)

OUT = str(ASSET_DIR / "fig04.png")

# Years at which the three rate labels are centred; each sits in a stretch of the plane that the Euribor
# does not cross.
FIRST_LABEL_YEAR = 2006.9
SECOND_LABEL_YEAR = 2011.2
THIRD_LABEL_YEAR = 2011.35
# The multiphase line is drawn thinner than the traditional one so that, where the two rates coincide, the
# red of the traditional swap still shows on both sides of the blue.
MULTIPHASE_LINE_WIDTH = 1.1
# The 4.66% plateau of the multiphase line runs under the upper right corner; the upper left stays empty.
LEGEND_LOCATION_LEFT = "upper left"

fig, ax = new_rate_plane()
ax.plot([START_YEAR, TIME_AXIS_END], [IRS_RATE, IRS_RATE], color=HEDGED_RATE_COLOR, lw=RATE_LINE_WIDTH,
        label="IRS tradizionale")
draw_euribor(ax)
years, rates = multiphase_path()
ax.plot(years, rates, color=MULTIPHASE_COLOR, lw=MULTIPHASE_LINE_WIDTH, label="IRS multifase",
        zorder=ABOVE_EURIBOR_Z_ORDER)
first_rate, second_rate, third_rate = MULTIPHASE_RATES
draw_level_label(ax, FIRST_LABEL_YEAR, first_rate, rate_label(first_rate), above=False)
draw_level_label(ax, SECOND_LABEL_YEAR, second_rate, rate_label(second_rate), above=False)
draw_level_label(ax, THIRD_LABEL_YEAR, third_rate, rate_label(third_rate), above=False)
ax.legend(loc=LEGEND_LOCATION_LEFT)
style.save(fig, OUT)
