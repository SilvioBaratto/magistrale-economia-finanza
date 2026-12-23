"""PFA 01, slide 31: cost of equity, R_0, after-tax cost of debt and WACC against D/E, with corporate taxes."""
from modello_costo_capitale import (ASSET_DIR, COLOR_DEBT, COLOR_EQUITY, COLOR_UNLEVERED, COLOR_WACC, COST_DEBT,
                                    COST_UNLEVERED, TAX_RATE, cost_of_equity, de_grid, draw_curve, flat_cost,
                                    mark_unlevered_point, new_cost_plane, style, wacc)

OUT = str(ASSET_DIR / "fig05.png")

de = de_grid()
fig, ax = new_cost_plane()
draw_curve(ax, de, cost_of_equity(de, TAX_RATE), COLOR_EQUITY, "$R_E$")
draw_curve(ax, de, flat_cost(de, COST_UNLEVERED), COLOR_UNLEVERED, "$R_0$")
draw_curve(ax, de, wacc(de, TAX_RATE), COLOR_WACC, "$R_{WACC}$")
draw_curve(ax, de, flat_cost(de, COST_DEBT * (1 - TAX_RATE)), COLOR_DEBT, "$R_D(1-T_C)$")
mark_unlevered_point(ax)
style.save(fig, OUT)
