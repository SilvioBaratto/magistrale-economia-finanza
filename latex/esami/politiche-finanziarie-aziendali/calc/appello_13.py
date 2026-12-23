"""Numbers of PFA practice paper 13, one function per numeric question.

Each function prints the correct value and the value behind every wrong option, so the
solutions copy them from this output. Nothing is written to disk.
"""

from typing import NamedTuple

UNLEVERED_VALUE_M = 600.0
TRADE_OFF_TAX_RATE = 0.25
DISTRESS_COST_M = 200.0
DEBT_LEVELS_M = (100.0, 200.0, 300.0, 400.0)
DISTRESS_PROBABILITIES = (0.05, 0.10, 0.25, 0.45)

FIRM_VALUE_TODAY_M = 400.0
SHORT_DEBT_M = 300.0
EXPANSION_CHANGE = 0.25
RECESSION_CHANGE = -0.35

OPERATING_FLOW_M = 42.0
UNLEVERED_COST = 0.12
BUYOUT_TAX_RATE = 0.30
DEBT_SHARE_OF_UNLEVERED = 0.40
ACQUISITION_PREMIUM = 0.08

SHARES_M = 15.0
SHARE_PRICE = 16.0
BOOK_EQUITY_M = 120.0
BOOK_DEBT_M = 180.0
MARKET_DEBT_M = 160.0
DEBT_COST = 0.06
RISK_FREE = 0.03
MARKET_RETURN = 0.09
BETA = 1.5

FUND_INVESTMENT_M = 2.0
EXIT_HORIZON = 5
TARGET_IRR = 0.40
EXIT_FLOW_M = 2.5
EXIT_MULTIPLE = 12.0

LOAN_SPREAD = 0.016
CAP_STRIKE = 0.03
EURIBOR = 0.044
PREMIUM_PER_HALF = 0.0015
HALVES_PER_YEAR = 2

EBIT_M = 50.0
PERPETUAL_DEBT_M = 200.0
PERPETUAL_DEBT_RATE = 0.05
CORPORATE_TAX = 0.25
EQUITY_COST = 0.125


class Payer(NamedTuple):
    """Yearly figures, in millions of euros, of one dividend-paying company."""

    net_income_m: float
    fcfe_m: float
    dividends_m: float


PAYERS = {
    "Nespola": Payer(net_income_m=150.0, fcfe_m=100.0, dividends_m=80.0),
    "Susina": Payer(net_income_m=90.0, fcfe_m=180.0, dividends_m=150.0),
    "Ribes": Payer(net_income_m=75.0, fcfe_m=40.0, dividends_m=52.0),
}


def optimal_debt() -> None:
    """Print tax shield, expected distress cost and firm value of each debt level in T.3."""
    for debt, probability in zip(DEBT_LEVELS_M, DISTRESS_PROBABILITIES):
        shield = TRADE_OFF_TAX_RATE * debt
        expected_cost = probability * DISTRESS_COST_M
        after_tax_cost = expected_cost * (1 - TRADE_OFF_TAX_RATE)
        print(f"T.3 D={debt:.0f} shield={shield:.1f} cost={expected_cost:.1f} "
              f"V_L={UNLEVERED_VALUE_M + shield - expected_cost:.1f} "
              f"after-tax cost V_L={UNLEVERED_VALUE_M + shield - after_tax_cost:.1f} "
              f"no cost V_L={UNLEVERED_VALUE_M + shield:.1f}")


def short_debt_equity() -> None:
    """Print equity in the two scenarios of T.4 and the values behind the wrong options."""
    for label, change in (("expansion", EXPANSION_CHANGE), ("recession", RECESSION_CHANGE)):
        firm_value = FIRM_VALUE_TODAY_M * (1 + change)
        assets_minus_debt = firm_value - SHORT_DEBT_M
        moving_debt = SHORT_DEBT_M * (1 + change)
        print(f"T.4 {label} V={firm_value:.0f} E={max(assets_minus_debt, 0):.0f} "
              f"V-D={assets_minus_debt:.0f} "
              f"debt moving with V={moving_debt:.0f} -> E={firm_value - moving_debt:.0f}")


def acquisition_npv() -> None:
    """Print the unlevered value, the levered value and the acquirer's NPV of T.6."""
    unlevered_value = OPERATING_FLOW_M / UNLEVERED_COST
    debt = DEBT_SHARE_OF_UNLEVERED * unlevered_value
    shield = BUYOUT_TAX_RATE * debt
    levered_value = unlevered_value + shield
    price = (1 + ACQUISITION_PREMIUM) * unlevered_value
    print(f"T.6 V_U={unlevered_value:.1f} D={debt:.1f} shield={shield:.1f} "
          f"V_L={levered_value:.1f} price={price:.1f} NPV={levered_value - price:.1f}")
    print(f"    shield forgotten={unlevered_value - price:.1f} "
          f"premium forgotten={levered_value - unlevered_value:.1f} "
          f"debt added={unlevered_value + debt - price:.1f}")


def capm_cost(market_premium: float) -> float:
    """Return the CAPM cost of equity of T.7 for a given market risk premium."""
    return RISK_FREE + BETA * market_premium


def weighted_cost(debt_weight: float, equity_cost: float) -> float:
    """Return the tax-free weighted average cost of capital of T.7."""
    return debt_weight * DEBT_COST + (1 - debt_weight) * equity_cost


def market_wacc() -> None:
    """Print cost of equity, weights and WACC of T.7 with the values behind the wrong options."""
    market_equity = SHARES_M * SHARE_PRICE
    debt_weight = MARKET_DEBT_M / (MARKET_DEBT_M + market_equity)
    book_weight = BOOK_DEBT_M / (BOOK_DEBT_M + BOOK_EQUITY_M)
    debt_to_equity = MARKET_DEBT_M / market_equity
    equity_cost = capm_cost(MARKET_RETURN - RISK_FREE)
    return_as_premium_cost = capm_cost(MARKET_RETURN)
    print(f"T.7 E={market_equity:.0f} D/V={debt_weight:.1%} R_E={equity_cost:.1%} "
          f"WACC={weighted_cost(debt_weight, equity_cost):.1%}")
    print(f"    book D/V={book_weight:.1%} -> {weighted_cost(book_weight, equity_cost):.1%} "
          f"R_M as premium R_E={return_as_premium_cost:.1%} -> "
          f"{weighted_cost(debt_weight, return_as_premium_cost):.1%}")
    print(f"    D/E={debt_to_equity:.3f} as weight -> "
          f"{weighted_cost(debt_to_equity, equity_cost):.1%}")


def dividend_coverage() -> None:
    """Print dividends over FCFE, its inverse and the payout on net income for T.9."""
    for name, payer in PAYERS.items():
        print(f"T.9 {name} div/FCFE={payer.dividends_m / payer.fcfe_m:.2f} "
              f"FCFE/div={payer.fcfe_m / payer.dividends_m:.2f} "
              f"payout={payer.dividends_m / payer.net_income_m:.2f} "
              f"excess over FCFE={payer.dividends_m - payer.fcfe_m:.0f}")


def pre_money() -> None:
    """Print the pre-money value of T.11 and the values behind the wrong options."""
    terminal = EXIT_FLOW_M * EXIT_MULTIPLE
    discount_factor = (1 + TARGET_IRR) ** EXIT_HORIZON
    post_money = terminal / discount_factor
    early_subtraction = (terminal - FUND_INVESTMENT_M) / discount_factor
    print(f"T.11 V_T={terminal:.1f} discount factor={discount_factor:.5f} "
          f"post={post_money:.2f} pre={post_money - FUND_INVESTMENT_M:.2f}")
    print(f"     post+investment={post_money + FUND_INVESTMENT_M:.2f} "
          f"investment before discounting={early_subtraction:.2f}")


def capped_rate() -> None:
    """Print the yearly effective rate of the capped loan of T.12 and the wrong variants."""
    compensation = max(EURIBOR - CAP_STRIKE, 0)
    yearly_premium = PREMIUM_PER_HALF * HALVES_PER_YEAR
    loan_rate = EURIBOR + LOAN_SPREAD
    effective_rate = loan_rate - compensation + yearly_premium
    print(f"T.12 compensation={compensation:.2%} premium a year={yearly_premium:.2%} "
          f"effective={effective_rate:.2%}")
    print(f"     premium once={effective_rate - PREMIUM_PER_HALF:.2%} "
          f"no compensation={loan_rate + yearly_premium:.2%} "
          f"no premium={effective_rate - yearly_premium:.2%}")


def shareholder_value() -> None:
    """Print the equity value of T.14 and the values behind the wrong options."""
    interest = PERPETUAL_DEBT_RATE * PERPETUAL_DEBT_M
    pre_tax_profit = EBIT_M - interest
    equity_flow = pre_tax_profit * (1 - CORPORATE_TAX)
    operating_flow = EBIT_M * (1 - CORPORATE_TAX)
    print(f"T.14 interest={interest:.1f} CF_E={equity_flow:.1f} "
          f"E={equity_flow / EQUITY_COST:.1f}")
    print(f"     tax forgotten={pre_tax_profit / EQUITY_COST:.1f} "
          f"interest forgotten={operating_flow / EQUITY_COST:.1f} "
          f"interest not deductible={(operating_flow - interest) / EQUITY_COST:.1f}")


if __name__ == "__main__":
    optimal_debt()
    short_debt_equity()
    acquisition_npv()
    market_wacc()
    dividend_coverage()
    pre_money()
    capped_rate()
    shareholder_value()
