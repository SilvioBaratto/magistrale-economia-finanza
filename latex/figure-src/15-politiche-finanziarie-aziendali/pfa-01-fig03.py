"""PFA 01, slide 23: cost of equity, cost of debt and WACC against D/E, without taxes (M&M proposition II)."""
from modello_costo_capitale import (ASSET_DIR, COLOR_DEBT, COLOR_EQUITY, COLOR_UNLEVERED, COST_DEBT,
                                    COST_UNLEVERED, cost_of_equity, de_grid, draw_curve, draw_double_arrow,
                                    flat_cost, mark_unlevered_point, new_cost_plane, style)

OUT = str(ASSET_DIR / "fig03.png")

# D/E at which the two arrows stand: R_E - R_0 is (R_0 - R_D) D/E, so the first arrow grows with D/E and
# the second one is constant.
ARROW_DE = 1.0
ARROW_NAME_EQUITY_GAP = "$(R_0-R_D)\\,D/E$"
ARROW_NAME_DEBT_GAP = "$R_0-R_D$"
WACC_NAME = "$R_{WACC}=R_0$"

de = de_grid()
fig, ax = new_cost_plane()
draw_curve(ax, de, cost_of_equity(de), COLOR_EQUITY, "$R_E$")
# Without taxes the WACC coincides with R_0 at every D/E.
draw_curve(ax, de, flat_cost(de, COST_UNLEVERED), COLOR_UNLEVERED, WACC_NAME)
draw_curve(ax, de, flat_cost(de, COST_DEBT), COLOR_DEBT, "$R_D$")
mark_unlevered_point(ax)
draw_double_arrow(ax, ARROW_DE, COST_UNLEVERED, float(cost_of_equity(ARROW_DE)), ARROW_NAME_EQUITY_GAP)
draw_double_arrow(ax, ARROW_DE, COST_DEBT, COST_UNLEVERED, ARROW_NAME_DEBT_GAP)
style.save(fig, OUT)
