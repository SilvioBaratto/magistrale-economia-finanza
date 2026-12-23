"""Numbers of PFA practice paper 14, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Money is in euros for the bond and in millions of
euros elsewhere. Nothing is written to disk.
"""

PERCENT = 100
BASIS_POINTS_PER_UNIT = 10_000

BOND_PRICE = 1160.0
BOND_DURATION_YEARS = 8.4
BOND_YIELD = 0.05
YIELD_RISE_BP = 50

FACE_VALUE_M = 80.0
GOOD_STATE_PROBABILITY = 0.4
PRUDENT_FIRM_VALUES_M = (140.0, 70.0)
RISKY_FIRM_VALUES_M = (200.0, 20.0)

BANK_LOANS_M = 24.0
BONDS_M = 12.0
TRADE_PAYABLES_M = 15.0
BOOK_EQUITY_M = 48.0

FUND_SIZE_M = 240.0
FEE_RATE = 0.015
FUND_LIFE_YEARS = 10
CARRIED_INTEREST_RATE = 0.20

IRES_RATE = 0.24
PERSONAL_TAX_ON_INTEREST = 0.26
LOWER_EQUITY_TAX = 0.20

PRICE_CUM = 15.0
ISSUE_PRICE = 10.5
NEW_SHARES_PER_LOT = 2
OLD_SHARES_PER_LOT = 7

UNLEVERED_VALUE_M = 75.0
BUYOUT_TAX_RATE = 0.24
DEBT_SHARE_OF_UNLEVERED = 0.5

SHARES_UNLEVERED_M = 6.0
SHARES_LEVERED_M = 4.0
NEW_DEBT_M = 30.0
DEBT_COST = 0.06

DISTRIBUTABLE_CASH_M = 150.0
EQUITY_VALUE_M = 240.0
DEBT_VALUE_M = 160.0
RISK_FREE_RATE = 0.03
BETA = 1.3
MARKET_PREMIUM = 0.06
FIRM_DEBT_COST = 0.05
PROJECT_COSTS_AND_IRRS = ((45.0, 0.14), (35.0, 0.11), (25.0, 0.09), (40.0, 0.07))


def bond_price_estimate() -> None:
    """Print the price estimated with modified duration after the yield rise of T.1."""
    yield_rise = YIELD_RISE_BP / BASIS_POINTS_PER_UNIT
    modified_duration = BOND_DURATION_YEARS / (1 + BOND_YIELD)
    relative_price_change = -modified_duration * yield_rise
    estimated_price = BOND_PRICE * (1 + relative_price_change)
    print(f"T.1 modified duration={modified_duration:.2f} "
          f"change={relative_price_change:.2%} price={estimated_price:.2f}")
    print(f"    plain duration: {BOND_PRICE * (1 - BOND_DURATION_YEARS * yield_rise):.2f}")
    inflated_duration = BOND_DURATION_YEARS * (1 + BOND_YIELD)
    print(f"    duration times (1+y)={inflated_duration:.2f}: "
          f"{BOND_PRICE * (1 - inflated_duration * yield_rise):.2f}")
    print(f"    percent read as euros: {BOND_PRICE + relative_price_change * PERCENT:.2f}")


def expected(state_values: tuple[float, ...]) -> float:
    """Return the expectation of a (good state, bad state) pair."""
    good, bad = state_values
    return GOOD_STATE_PROBABILITY * good + (1 - GOOD_STATE_PROBABILITY) * bad


def payoffs(firm_values: tuple[float, float]) -> tuple[tuple[float, ...], tuple[float, ...]]:
    """Return what debt and equity receive in the good and in the bad state."""
    debt_payoffs = tuple(min(value, FACE_VALUE_M) for value in firm_values)
    equity_payoffs = tuple(value - paid for value, paid in zip(firm_values, debt_payoffs))
    return debt_payoffs, equity_payoffs


def claims(firm_values: tuple[float, float]) -> tuple[float, float, float]:
    """Return expected firm, debt and equity values of a project given its two states."""
    debt_payoffs, equity_payoffs = payoffs(firm_values)
    return expected(firm_values), expected(debt_payoffs), expected(equity_payoffs)


def risk_shifting() -> None:
    """Print the creditors' expected loss when shareholders pick the risky project of T.2."""
    prudent_firm, prudent_debt, prudent_equity = claims(PRUDENT_FIRM_VALUES_M)
    risky_firm, risky_debt, risky_equity = claims(RISKY_FIRM_VALUES_M)
    for label, firm_values in (("prudent", PRUDENT_FIRM_VALUES_M), ("risky", RISKY_FIRM_VALUES_M)):
        print(f"T.2 {label} (good, bad) debt, equity={payoffs(firm_values)}")
    print(f"T.2 prudent V={prudent_firm:.0f} D={prudent_debt:.0f} E={prudent_equity:.0f}")
    print(f"    risky V={risky_firm:.0f} D={risky_debt:.0f} E={risky_equity:.0f}")
    print(f"    creditors lose={prudent_debt - risky_debt:.0f}")
    print(f"    firm loses={prudent_firm - risky_firm:.0f} "
          f"shareholders gain={risky_equity - prudent_equity:.0f} "
          f"face minus risky debt={FACE_VALUE_M - risky_debt:.0f}")


def debt_to_equity() -> None:
    """Print the leverage ratio of T.4 and the wrong perimeters of debt."""
    financial_debt = BANK_LOANS_M + BONDS_M
    print(f"T.4 financial debt={financial_debt:.0f} D/E={financial_debt / BOOK_EQUITY_M:.2f} "
          f"D+payables={financial_debt + TRADE_PAYABLES_M:.0f} "
          f"D+E={financial_debt + BOOK_EQUITY_M:.0f}")
    print(f"    with payables={(financial_debt + TRADE_PAYABLES_M) / BOOK_EQUITY_M:.2f} "
          f"D/V={financial_debt / (financial_debt + BOOK_EQUITY_M):.2f} "
          f"bank loans only={BANK_LOANS_M / BOOK_EQUITY_M:.2f}")


def management_fees() -> None:
    """Print the lifetime management fees of T.6 and the wrong alternatives."""
    yearly_fee = FEE_RATE * FUND_SIZE_M
    print(f"T.6 yearly={yearly_fee:.1f} total={yearly_fee * FUND_LIFE_YEARS:.1f}")
    compounded_fee_total = FUND_SIZE_M * ((1 + FEE_RATE) ** FUND_LIFE_YEARS - 1)
    print(f"    one year={yearly_fee:.1f} compounded={compounded_fee_total:.1f} "
          f"carried rate on capital={CARRIED_INTEREST_RATE * FUND_SIZE_M:.1f}")


def debt_advantage(equity_tax: float) -> float:
    """Return the net tax advantage of one unit of debt for an individual investor."""
    kept_by_equity = (1 - IRES_RATE) * (1 - equity_tax)
    return 1 - kept_by_equity / (1 - PERSONAL_TAX_ON_INTEREST)


def italian_debt_advantage() -> None:
    """Print the advantage of T.8 with equal rates and with a lower effective equity rate."""
    print(f"T.8 equal rates={debt_advantage(PERSONAL_TAX_ON_INTEREST):.2%} "
          f"lower equity rate={debt_advantage(LOWER_EQUITY_TAX):.2%}")


def theoretical_ex_price(old_shares: int, new_shares: int) -> float:
    """Return the theoretical ex-rights price for a lot of old and new shares."""
    lot_value = old_shares * PRICE_CUM + new_shares * ISSUE_PRICE
    return lot_value / (old_shares + new_shares)


def quasi_split() -> None:
    """Print the quasi-split effect of T.9 and the wrong alternatives."""
    ex_price = theoretical_ex_price(OLD_SHARES_PER_LOT, NEW_SHARES_PER_LOT)
    swapped_weights_price = theoretical_ex_price(NEW_SHARES_PER_LOT, OLD_SHARES_PER_LOT)
    print(f"T.9 P_TO={ex_price:.2f} QSE={PRICE_CUM / ex_price - 1:.2%}")
    print(f"    price drop={1 - ex_price / PRICE_CUM:.2%}")
    print(f"    swapped weights P={swapped_weights_price:.2f} "
          f"QSE={PRICE_CUM / swapped_weights_price - 1:.2%}")
    print(f"    on issue price={PRICE_CUM / ISSUE_PRICE - 1:.2%}")


def buyout_leverage() -> None:
    """Print the debt to equity ratio at closing of T.12 and the wrong alternatives."""
    debt = DEBT_SHARE_OF_UNLEVERED * UNLEVERED_VALUE_M
    levered_value = UNLEVERED_VALUE_M + BUYOUT_TAX_RATE * debt
    equity = levered_value - debt
    print(f"T.12 D={debt:.1f} V_L={levered_value:.1f} E={equity:.1f} D/E={debt / equity:.2f}")
    print(f"     no tax shield={debt / (UNLEVERED_VALUE_M - debt):.2f} "
          f"D/V_L={debt / levered_value:.2f}")
    misshielded_value = UNLEVERED_VALUE_M + (1 - BUYOUT_TAX_RATE) * debt
    print(f"     shield (1-Tc)D: V_L={misshielded_value:.1f} E={misshielded_value - debt:.1f} "
          f"D/E={debt / (misshielded_value - debt):.2f}")


def earnings_per_share(ebit: float, interest: float, shares: float) -> float:
    """Return earnings per share without taxes."""
    return (ebit - interest) / shares


def breakeven_ebit() -> None:
    """Print the EBIT of T.13 that gives equal earnings per share in the two structures."""
    interest = DEBT_COST * NEW_DEBT_M
    shares_bought = SHARES_UNLEVERED_M - SHARES_LEVERED_M
    ebit = interest * SHARES_UNLEVERED_M / shares_bought
    unlevered_eps = earnings_per_share(ebit, 0.0, SHARES_UNLEVERED_M)
    levered_eps = earnings_per_share(ebit, interest, SHARES_LEVERED_M)
    print(f"T.13 interest={interest:.1f} EBIT={ebit:.1f} "
          f"EPS={unlevered_eps:.2f}/{levered_eps:.2f} price={NEW_DEBT_M / shares_bought:.2f}")
    print(f"     interest only={interest:.1f} "
          f"levered shares on top={interest * SHARES_LEVERED_M / shares_bought:.1f} "
          f"not divided={interest * SHARES_UNLEVERED_M:.1f}")


def invested_amount(hurdle_rate: float) -> float:
    """Return the total cost of the projects whose IRR exceeds the hurdle rate."""
    return sum(cost for cost, irr in PROJECT_COSTS_AND_IRRS if irr > hurdle_rate)


def weighted_cost(equity_weight: float, equity_cost: float) -> float:
    """Return the after-tax weighted average cost of capital for the given equity weight."""
    after_tax_debt_cost = FIRM_DEBT_COST * (1 - IRES_RATE)
    return equity_weight * equity_cost + (1 - equity_weight) * after_tax_debt_cost


def residual_dividend() -> None:
    """Print the residual dividend of T.15 and the amounts behind the wrong options."""
    equity_cost = RISK_FREE_RATE + BETA * MARKET_PREMIUM
    equity_weight = EQUITY_VALUE_M / (EQUITY_VALUE_M + DEBT_VALUE_M)
    wacc = weighted_cost(equity_weight, equity_cost)
    swapped_weights_wacc = weighted_cost(1 - equity_weight, equity_cost)
    print(f"T.15 R_E={equity_cost:.1%} E/V={equity_weight:.0%} WACC={wacc:.2%} "
          f"invested={invested_amount(wacc):.0f} "
          f"dividend={DISTRIBUTABLE_CASH_M - invested_amount(wacc):.0f}")
    print(f"     hurdle R_E: dividend={DISTRIBUTABLE_CASH_M - invested_amount(equity_cost):.0f}")
    print(f"     swapped weights WACC={swapped_weights_wacc:.1%}: "
          f"dividend={DISTRIBUTABLE_CASH_M - invested_amount(swapped_weights_wacc):.0f}")


if __name__ == "__main__":
    bond_price_estimate()
    risk_shifting()
    debt_to_equity()
    management_fees()
    italian_debt_advantage()
    quasi_split()
    buyout_leverage()
    breakeven_ebit()
    residual_dividend()
