"""PFA 09, slide 16: net payoff at expiry of a held put, strike 100 and premium 1."""
from modello_payoff import ASSET_DIR, draw_payoff, put_payoff, style

OUT = str(ASSET_DIR / "fig02.png")

fig, ax = draw_payoff(put_payoff)
style.save(fig, OUT)
