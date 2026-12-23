"""PFA 09, slide 15: net payoff at expiry of a held call, strike 100 and premium 1."""
from modello_payoff import ASSET_DIR, call_payoff, draw_payoff, style

OUT = str(ASSET_DIR / "fig01.png")

fig, ax = draw_payoff(call_payoff)
style.save(fig, OUT)
