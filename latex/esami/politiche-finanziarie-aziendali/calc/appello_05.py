"""Numbers of PFA practice paper 05, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

CORPORATE_TAX = 0.24
INTEREST_TAX = 0.43

EXISTING_REPAYMENTS_M = (14.0, 4.0, 4.0, 4.0, 4.0)
BULLET_M = 18.0
BULLET_YEAR = 3

FLOOR_STRIKE = 0.032
EURIBOR_6M = 0.020
FLOOR_NOTIONAL = 7_000_000
SEMESTER = 0.5

CUM_PRICE = 18.00
DIVIDEND = 1.20
EX_PRICE = 16.40
BLOCK_SHARES = 15_000

SWAP_LOAN = 12_000_000
SWAP_LOAN_YEARS = 4
SWAP_FIXED_RATE = 0.035
SWAP_EURIBOR_IN_QUERIED_YEAR = 0.043
SWAP_QUERIED_YEAR = 3

LOAN_SPREAD = 0.017
FIXED_LOAN_RATE = 0.051
REFERENCE_RATE_TODAY = 0.025

EBIT_M = 9.0
VALUATION_TAX = 0.24
UNLEVERED_COST_OF_CAPITAL = 0.09
PERPETUAL_DEBT_M = 20.0
PERPETUAL_DEBT_RATE = 0.05

SHARES_M = 5.0
UNLEVERED_PRICE = 16.0
BUYBACK_DEBT_M = 24.0


def indifference_equity_tax() -> None:
    """Print the equity tax rate that makes debt and equity equivalent in T.1."""
    kept_on_interest = 1 - INTEREST_TAX
    kept_by_firm = 1 - CORPORATE_TAX
    equity_tax = 1 - kept_on_interest / kept_by_firm
    advantage = 1 - kept_by_firm * (1 - equity_tax) / kept_on_interest
    swapped = 1 - kept_by_firm * kept_on_interest
    print(f"T.1 Tpe={equity_tax:.1%} residual advantage={advantage:.6f}")
    print(f"    difference of rates={INTEREST_TAX - CORPORATE_TAX:.1%} "
          f"Tp put in place of Tpe={swapped:.1%} "
          f"stopping at 1-Tpe={kept_on_interest / kept_by_firm:.1%}")


def calendar_with(new_loan: dict[int, float]) -> list[float]:
    """Return the yearly repayments of the old debt plus the new loan's, keyed by year."""
    return [
        old + new_loan.get(year, 0.0)
        for year, old in enumerate(EXISTING_REPAYMENTS_M, start=1)
    ]


def peak_of(repayments: list[float]) -> str:
    """Return the peak year of a repayment calendar with its share of the total."""
    peak = max(repayments)
    total = sum(repayments)
    return (f"year {repayments.index(peak) + 1}: {peak:.0f}/{total:.0f} "
            f"= {peak / total:.1%}")


def repayment_calendar() -> None:
    """Print the peak of the calendar once the bullet of T.2 is added to the old debt."""
    with_bullet = calendar_with({BULLET_YEAR: BULLET_M})
    equal_parts = {year: BULLET_M / BULLET_YEAR for year in range(1, BULLET_YEAR + 1)}
    amortising = calendar_with(equal_parts)
    print("T.2 calendar=" + " ".join(f"{amount:.0f}" for amount in with_bullet))
    print(f"    peak {peak_of(with_bullet)}")
    print(f"    new loan ignored: {peak_of(list(EXISTING_REPAYMENTS_M))}")
    print("    loan repaid in equal parts: "
          + " ".join(f"{amount:.0f}" for amount in amortising)
          + f" -> {peak_of(amortising)}")
    print(f"    bullet alone in year {BULLET_YEAR}: {BULLET_M / sum(with_bullet):.1%}")


def floor_payoff() -> None:
    """Print the half-year amount received under the floor of T.5."""
    rate_shortfall = max(FLOOR_STRIKE - EURIBOR_6M, 0)
    received = rate_shortfall * FLOOR_NOTIONAL * SEMESTER
    as_cap = max(EURIBOR_6M - FLOOR_STRIKE, 0) * FLOOR_NOTIONAL * SEMESTER
    print(f"T.5 shortfall={rate_shortfall:.1%} received={received:,.0f}")
    print(f"    full year={rate_shortfall * FLOOR_NOTIONAL:,.0f} "
          f"Euribor instead of shortfall={EURIBOR_6M * FLOOR_NOTIONAL * SEMESTER:,.0f} "
          f"read as cap={as_cap:,.0f}")


def dividend_arbitrage() -> None:
    """Print the riskless gain on the block of shares of T.7 and the wrong amounts."""
    fair_ex_price = CUM_PRICE - DIVIDEND
    gain_per_share = CUM_PRICE - EX_PRICE - DIVIDEND
    price_drop = CUM_PRICE - EX_PRICE
    print(f"T.7 fair ex={fair_ex_price:.2f} gain per share={gain_per_share:.2f} "
          f"gain={gain_per_share * BLOCK_SHARES:,.0f}")
    print(f"    buy before, sell after={-gain_per_share * BLOCK_SHARES:,.0f}")
    print(f"    price drop, dividend forgotten={price_drop * BLOCK_SHARES:,.0f}")
    print(f"    dividend alone={DIVIDEND * BLOCK_SHARES:,.0f} "
          f"dividend added={(price_drop + DIVIDEND) * BLOCK_SHARES:,.0f}")


def amortising_swap() -> None:
    """Print the net amount of the amortising swap of T.8 in the queried year."""
    instalment = SWAP_LOAN / SWAP_LOAN_YEARS
    rate_gap = SWAP_EURIBOR_IN_QUERIED_YEAR - SWAP_FIXED_RATE
    outstanding = SWAP_LOAN - instalment * (SWAP_QUERIED_YEAR - 1)
    print(f"T.8 notional={outstanding:,.0f} net={rate_gap * outstanding:,.0f}")
    print(f"    constant notional={rate_gap * SWAP_LOAN:,.0f} "
          f"one instalment repaid={rate_gap * (SWAP_LOAN - instalment):,.0f} "
          f"notional after year {SWAP_QUERIED_YEAR}="
          f"{rate_gap * (outstanding - instalment):,.0f}")


def breakeven_reference_rate() -> None:
    """Print the reference rate at which the floating loan of T.10 matches the fixed one."""
    breakeven = FIXED_LOAN_RATE - LOAN_SPREAD
    print(f"T.10 breakeven reference rate={breakeven:.1%}")
    print(f"     increase needed={breakeven - REFERENCE_RATE_TODAY:.1%} "
          f"floating rate today={REFERENCE_RATE_TODAY + LOAN_SPREAD:.1%} "
          f"spread added={FIXED_LOAN_RATE + LOAN_SPREAD:.1%}")


def levered_value() -> None:
    """Print the value of the levered firm of T.11 and the wrong alternatives."""
    unlevered = EBIT_M * (1 - VALUATION_TAX) / UNLEVERED_COST_OF_CAPITAL
    yearly_shield = VALUATION_TAX * PERPETUAL_DEBT_RATE * PERPETUAL_DEBT_M
    shield_value = yearly_shield / PERPETUAL_DEBT_RATE
    untaxed_value = EBIT_M / UNLEVERED_COST_OF_CAPITAL
    print(f"T.11 VU={unlevered:.1f} shield={shield_value:.1f} "
          f"VL={unlevered + shield_value:.1f}")
    print(f"     no shield={unlevered:.1f} debt added={unlevered + PERPETUAL_DEBT_M:.1f} "
          f"EBIT untaxed={untaxed_value + shield_value:.1f}")


def equity_after_recapitalisation() -> None:
    """Print the equity left after the debt-financed buyback of T.14."""
    firm_value = SHARES_M * UNLEVERED_PRICE
    bought = BUYBACK_DEBT_M / UNLEVERED_PRICE
    equity = (SHARES_M - bought) * UNLEVERED_PRICE
    print(f"T.14 VU={firm_value:.0f} bought={bought:.1f}M left={SHARES_M - bought:.1f}M "
          f"equity={equity:.0f}")
    debt_counted_twice = firm_value - BUYBACK_DEBT_M - BUYBACK_DEBT_M
    print(f"     equity unchanged={firm_value:.0f} "
          f"debt added={firm_value + BUYBACK_DEBT_M:.0f} "
          f"debt subtracted twice={debt_counted_twice:.0f}")


if __name__ == "__main__":
    indifference_equity_tax()
    repayment_calendar()
    floor_payoff()
    dividend_arbitrage()
    amortising_swap()
    breakeven_reference_rate()
    levered_value()
    equity_after_recapitalisation()
