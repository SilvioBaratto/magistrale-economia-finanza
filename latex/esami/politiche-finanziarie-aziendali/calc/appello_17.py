"""Numbers of PFA practice paper 17, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

PERCENT = 100

RECESSION_PROBABILITY = 0.7
EQUAL_PROBABILITY = 0.5
SAFE_FIRM_VALUES_M = (90.0, 130.0)
RISKY_FIRM_VALUES_M = (40.0, 200.0)
NOMINAL_DEBT_M = 80.0

STRIKE = 50.0
CALL_PREMIUM = 3.2
PUT_PREMIUM = 2.4
FINAL_PRICE = 41.0
UNDERLYING_UNITS = 2_000

SURPLUS_CASH = 200_000.0
FIRM_RETURN_TAX = 0.24
DIVIDEND_TAX = 0.26
SHAREHOLDER_RETURN_TAX = 0.43
RISK_FREE_RATE = 0.06
REINVESTMENT_YEARS = 8

NEW_SHARES_M = 4.0
OFFER_PRICE = 20.0
UNDERWRITER_PRICE = 18.6
OTHER_ISSUE_COSTS_M = 1.2
FIRST_DAY_CLOSE = 25.0

OPERATING_INCOME_M = 7.5
CORPORATE_TAX = 0.24
UNLEVERED_COST = 0.095
DEBT_COST = 0.05
TARGET_LEVERED_VALUE_M = 66.0

DOLLAR_FLOW_M = 25.0
EUROS_PER_DOLLAR_BEFORE = 0.96
EUROS_PER_DOLLAR_AFTER = 0.84
EURO_DEBT_M = 50.0
EURO_DEBT_RATE = 0.06

FUND_INVESTMENT_M = 16.0
FUND_STAKE = 0.20
TARGET_IRR = 0.25
EXIT_YEARS = 3
EXIT_NET_DEBT_M = 18.75

PERPETUAL_DEBT_M = 40.0
COMMON_PERSONAL_TAX = 0.40


def expected_value(recession_probability: float, outcomes: tuple[float, float]) -> float:
    """Return the expected value of a (recession, expansion) pair of outcomes."""
    return recession_probability * outcomes[0] + (1 - recession_probability) * outcomes[1]


def equity_outcomes(
    firm_values: tuple[float, float], limited_liability: bool = True
) -> tuple[float, float]:
    """Return equity per state; without limited liability shareholders bear the shortfall."""
    recession, expansion = (value - NOMINAL_DEBT_M for value in firm_values)
    if limited_liability:
        return max(recession, 0.0), max(expansion, 0.0)
    return recession, expansion


def risk_shifting() -> None:
    """Print equity, debt and firm value of the two projects of T.2."""
    for label, firm in (("safe", SAFE_FIRM_VALUES_M), ("risky", RISKY_FIRM_VALUES_M)):
        equity = expected_value(RECESSION_PROBABILITY, equity_outcomes(firm))
        firm_value = expected_value(RECESSION_PROBABILITY, firm)
        print(f"T.2 {label}: equity by state={equity_outcomes(firm)} E={equity:.1f} "
              f"V={firm_value:.1f} D={firm_value - equity:.1f}")
        equal_odds = expected_value(EQUAL_PROBABILITY, equity_outcomes(firm))
        unlimited = expected_value(RECESSION_PROBABILITY, equity_outcomes(firm, False))
        print(f"    equal probabilities E={equal_odds:.1f} unlimited liability E={unlimited:.1f}")


def call_and_put() -> None:
    """Print the net result of buying a call and a put with the same strike in T.3."""
    call_value = max(FINAL_PRICE - STRIKE, 0.0)
    put_value = max(STRIKE - FINAL_PRICE, 0.0)
    exercise_value = call_value + put_value
    premiums = CALL_PREMIUM + PUT_PREMIUM
    net_per_unit = exercise_value - premiums
    print(f"T.3 call={call_value:.2f} put={put_value:.2f} premiums={premiums:.2f} "
          f"unit={net_per_unit:.2f} total={net_per_unit * UNDERLYING_UNITS:.0f}")
    print(f"    no premiums={exercise_value * UNDERLYING_UNITS:.0f} "
          f"put premium only={(exercise_value - PUT_PREMIUM) * UNDERLYING_UNITS:.0f} "
          f"nothing exercised={-premiums * UNDERLYING_UNITS:.0f}")


def compounded(principal: float, net_rate: float) -> float:
    """Return `principal` compounded at `net_rate` over the reinvestment horizon."""
    return principal * (1 + net_rate) ** REINVESTMENT_YEARS


def excess_cash() -> None:
    """Print what shareholders hold after the horizon under the two policies of T.5."""
    net_dividend = SURPLUS_CASH * (1 - DIVIDEND_TAX)
    shareholder_net_rate = RISK_FREE_RATE * (1 - SHAREHOLDER_RETURN_TAX)
    firm_net_rate = RISK_FREE_RATE * (1 - FIRM_RETURN_TAX)
    paid_now = compounded(net_dividend, shareholder_net_rate)
    held_in_firm = compounded(SURPLUS_CASH, firm_net_rate)
    print(f"T.5 net dividend={net_dividend:.0f} rates={shareholder_net_rate * PERCENT:.2f}% "
          f"{firm_net_rate * PERCENT:.2f}%")
    print(f"    paid now={paid_now:.0f} held in firm={held_in_firm:.0f} "
          f"paid later={held_in_firm * (1 - DIVIDEND_TAX):.0f}")
    dividend_taxed_rate = RISK_FREE_RATE * (1 - DIVIDEND_TAX)
    print(f"    {DIVIDEND_TAX:.0%} on reinvested returns: paid now="
          f"{compounded(net_dividend, dividend_taxed_rate):.0f}; "
          f"no final dividend tax: paid later={held_in_firm:.0f}")


def ipo_cost() -> None:
    """Print direct cost, underpricing and their weight on the amount placed in T.7."""
    spread = (OFFER_PRICE - UNDERWRITER_PRICE) * NEW_SHARES_M
    direct = spread + OTHER_ISSUE_COSTS_M
    underpricing = (FIRST_DAY_CLOSE - OFFER_PRICE) * NEW_SHARES_M
    placed = OFFER_PRICE * NEW_SHARES_M
    total_cost = direct + underpricing
    print(f"T.7 spread={spread:.1f} direct={direct:.1f} underpricing={underpricing:.1f} "
          f"total={total_cost:.1f} placed={placed:.1f} share={total_cost / placed * PERCENT:.1f}%")
    close_value = FIRST_DAY_CLOSE * NEW_SHARES_M
    spread_twice = direct + (FIRST_DAY_CLOSE - UNDERWRITER_PRICE) * NEW_SHARES_M
    print(f"    direct only={direct / placed * PERCENT:.1f}% "
          f"on first-day value={total_cost / close_value * PERCENT:.1f}% "
          f"spread counted twice={spread_twice / placed * PERCENT:.1f}%")


def target_debt() -> None:
    """Print the perpetual debt that brings the levered value to the target in T.9."""
    after_tax_income = OPERATING_INCOME_M * (1 - CORPORATE_TAX)
    unlevered_value = after_tax_income / UNLEVERED_COST
    required_shield = TARGET_LEVERED_VALUE_M - unlevered_value
    print(f"T.9 EBIT(1-T)={after_tax_income:.2f} VU={unlevered_value:.1f} "
          f"shield={required_shield:.1f} D={required_shield / CORPORATE_TAX:.1f}")
    discounted_at_r0 = required_shield * UNLEVERED_COST / (CORPORATE_TAX * DEBT_COST)
    print(f"    shield taken as debt={required_shield:.1f} "
          f"divided by 1-T={required_shield / (1 - CORPORATE_TAX):.1f} "
          f"shield discounted at R0={discounted_at_r0:.1f}")


def interest_coverage() -> None:
    """Print interest coverage before and after the currency move of T.11."""
    interest = EURO_DEBT_M * EURO_DEBT_RATE
    flow_before = DOLLAR_FLOW_M * EUROS_PER_DOLLAR_BEFORE
    flow_after = DOLLAR_FLOW_M * EUROS_PER_DOLLAR_AFTER
    print(f"T.11 interest={interest:.2f} flows={flow_before:.2f} {flow_after:.2f} "
          f"coverage={flow_before / interest:.1f} -> {flow_after / interest:.1f}")
    print(f"     net of interest={(flow_before - interest) / interest:.1f} -> "
          f"{(flow_after - interest) / interest:.1f}")
    converted_interest = interest * EUROS_PER_DOLLAR_AFTER / EUROS_PER_DOLLAR_BEFORE
    print(f"     interest wrongly converted={converted_interest:.3f} "
          f"coverage={flow_before / converted_interest:.1f}")


def exit_enterprise_value(holding_years: int) -> float:
    """Return the enterprise value at exit that gives the fund its target IRR."""
    stake_value = FUND_INVESTMENT_M * (1 + TARGET_IRR) ** holding_years
    return stake_value / FUND_STAKE + EXIT_NET_DEBT_M


def min_enterprise_value() -> None:
    """Print stake value, equity value and minimum enterprise value of T.14."""
    stake_value = FUND_INVESTMENT_M * (1 + TARGET_IRR) ** EXIT_YEARS
    equity = stake_value / FUND_STAKE
    print(f"T.14 stake={stake_value:.2f} equity={equity:.2f} "
          f"EV={exit_enterprise_value(EXIT_YEARS):.2f}")
    print(f"     net debt subtracted={equity - EXIT_NET_DEBT_M:.2f} "
          f"net debt omitted={equity:.2f} "
          f"one extra year={exit_enterprise_value(EXIT_YEARS + 1):.2f}")


def equal_rates_gain() -> None:
    """Print the value added by perpetual debt when personal rates are equal in T.15."""
    kept_by_equity = (1 - CORPORATE_TAX) * (1 - COMMON_PERSONAL_TAX)
    advantage = 1 - kept_by_equity / (1 - COMMON_PERSONAL_TAX)
    gain = advantage * PERPETUAL_DEBT_M
    print(f"T.15 advantage={advantage * PERCENT:.1f}% gain={gain:.1f}")
    print(f"     shield taxed again={gain * (1 - COMMON_PERSONAL_TAX):.2f} "
          f"personal rate used={COMMON_PERSONAL_TAX * PERPETUAL_DEBT_M:.1f} "
          f"denominator dropped={(1 - kept_by_equity) * PERPETUAL_DEBT_M:.2f}")


if __name__ == "__main__":
    risk_shifting()
    call_and_put()
    excess_cash()
    ipo_cost()
    target_debt()
    interest_coverage()
    min_enterprise_value()
    equal_rates_gain()
