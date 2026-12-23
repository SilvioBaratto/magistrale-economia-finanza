"""Numbers of PFA practice paper 18, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

GROSS_DEBT_M = 30.0
CASH_M = 11.0
NEW_LOAN_M = 25.0
CASH_USED_M = 7.0
NEW_LOAN_RATE = 0.06
CURRENT_INTEREST_M = 1.8
EBITDA_M = 20.0

CUM_PRICE = 18.0
ISSUE_PRICE = 11.0
RIGHTS_PER_BUNDLE = 5
NEW_SHARES_PER_BUNDLE = 2
MISREAD_NEW_SHARES = 1

DIVIDEND_TODAY = 1.20
DIVIDEND_YEAR_ONE = 1.50
DIVIDEND_YEAR_TWO = 1.80
SALE_PRICE_YEAR_TWO = 24.0
REQUIRED_RETURN = 0.10

RISK_FREE = 0.03
MARKET_PREMIUM = 0.06
BETA = 1.5
OPERATING_FLOWS_M = (2.0, 4.0, 6.0, 9.0)
FLOW_TO_SALES = 0.12
PRICE_TO_SALES = 2.0
FUND_CAPITAL_M = 15.0

SCENARIO_CORPORATE_TAX = 0.25
FIRST_SCENARIO_RATES = (0.35, 0.20)
SECOND_SCENARIO_RATES = (0.40, 0.08)

PLANT_FLOW_M = 4.5
BULLET_LOAN_M = 18.0
BULLET_RATE = 0.07
BULLET_YEARS = 4

LOW_SEASON_M = (7.0, 9.0, 5.0)
PEAK_SEASON_M = (13.0, 14.0, 9.0)

EBIT_M = 5.0
DEBT_M = 20.0
DEBT_COST = 0.06
IRES = 0.24


def new_loan_ratios() -> None:
    """Print net debt, leverage and interest coverage after the new loan of T.2."""
    debt_after = GROSS_DEBT_M + NEW_LOAN_M
    net_debt = debt_after - (CASH_M - CASH_USED_M)
    net_debt_cash_unspent = debt_after - CASH_M
    interest = CURRENT_INTEREST_M + NEW_LOAN_RATE * NEW_LOAN_M
    print(f"T.2 net debt={net_debt:.0f} leverage={net_debt / EBITDA_M:.2f} "
          f"interest={interest:.2f} coverage={EBITDA_M / interest:.2f}")
    print(f"    cash not reduced: net debt={net_debt_cash_unspent:.0f} "
          f"leverage={net_debt_cash_unspent / EBITDA_M:.2f}")
    print(f"    old interest only: coverage={EBITDA_M / CURRENT_INTEREST_M:.2f}")


def ex_rights_price(old_shares: float, new_shares: float) -> float:
    """Return the theoretical ex-rights price for the given mix of old and new shares."""
    total_value = old_shares * CUM_PRICE + new_shares * ISSUE_PRICE
    return total_value / (old_shares + new_shares)


def rights_issue() -> None:
    """Print the theoretical ex-rights price of T.5 and the wrong alternatives."""
    price = ex_rights_price(RIGHTS_PER_BUNDLE, NEW_SHARES_PER_BUNDLE)
    inverted = ex_rights_price(NEW_SHARES_PER_BUNDLE, RIGHTS_PER_BUNDLE)
    misread = ex_rights_price(RIGHTS_PER_BUNDLE, MISREAD_NEW_SHARES)
    print(f"T.5 terp={price:.2f} right value={CUM_PRICE - price:.2f}")
    print(f"    simple mean={(CUM_PRICE + ISSUE_PRICE) / 2:.2f} inverted={inverted:.2f} "
          f"{MISREAD_NEW_SHARES} new share={misread:.2f}")


def present_value(flows: list[float], rate: float) -> float:
    """Return the value today of yearly flows, the first one due in a year."""
    return sum(flow / (1 + rate) ** year for year, flow in enumerate(flows, start=1))


def dividend_share_price() -> None:
    """Print the cum-dividend price of T.7 and the wrong alternatives."""
    later_flows = [DIVIDEND_YEAR_ONE, DIVIDEND_YEAR_TWO + SALE_PRICE_YEAR_TWO]
    later_value = present_value(later_flows, REQUIRED_RETURN)
    all_discounted = present_value([DIVIDEND_TODAY] + later_flows, REQUIRED_RETURN)
    print(f"T.7 price={DIVIDEND_TODAY + later_value:.2f} later flows={later_value:.3f}")
    print(f"    today discounted={all_discounted:.2f} today omitted={later_value:.2f} "
          f"undiscounted={DIVIDEND_TODAY + sum(later_flows):.2f}")


def value_with_terminal(rate: float, terminal_value: float) -> float:
    """Return the value today of the operating flows plus a terminal value in the last year."""
    flows = list(OPERATING_FLOWS_M)
    flows[-1] += terminal_value
    return present_value(flows, rate)


def fund_pre_money() -> None:
    """Print the pre-money value of T.8 and the wrong alternatives."""
    cost_of_capital = RISK_FREE + BETA * MARKET_PREMIUM
    final_sales = OPERATING_FLOWS_M[-1] / FLOW_TO_SALES
    terminal_value = PRICE_TO_SALES * final_sales
    pre_money = value_with_terminal(cost_of_capital, terminal_value)
    premium_as_return = RISK_FREE + BETA * (MARKET_PREMIUM - RISK_FREE)
    on_last_flow = PRICE_TO_SALES * OPERATING_FLOWS_M[-1]
    print(f"T.8 r={cost_of_capital:.1%} sales={final_sales:.1f} terminal={terminal_value:.1f} "
          f"pre-money={pre_money:.2f}")
    print(f"    post-money={pre_money + FUND_CAPITAL_M:.2f}")
    print(f"    premium read as market return: r={premium_as_return:.1%} -> "
          f"{value_with_terminal(premium_as_return, terminal_value):.2f}")
    print(f"    multiple on the flow: terminal={on_last_flow:.1f} -> "
          f"{value_with_terminal(cost_of_capital, on_last_flow):.2f}")


def relative_debt_advantage(interest_tax: float, equity_tax: float) -> float:
    """Return the RTAD of debt for one pair of personal tax rates."""
    return (1 - interest_tax) / ((1 - SCENARIO_CORPORATE_TAX) * (1 - equity_tax))


def two_tax_scenarios() -> None:
    """Print the two RTAD values of T.10 and their inverted versions."""
    for name, (interest_tax, equity_tax) in (("first", FIRST_SCENARIO_RATES),
                                             ("second", SECOND_SCENARIO_RATES)):
        advantage = relative_debt_advantage(interest_tax, equity_tax)
        print(f"T.10 {name}: 1-Tp={1 - interest_tax:.2f} "
              f"other={(1 - SCENARIO_CORPORATE_TAX) * (1 - equity_tax):.2f} "
              f"rtad={advantage:.2f} inverted={1 / advantage:.2f}")


def bullet_refinancing() -> None:
    """Print the amount to refinance at maturity in T.12 and the wrong alternatives."""
    interest = BULLET_RATE * BULLET_LOAN_M
    margin = PLANT_FLOW_M - interest
    set_aside = margin * (BULLET_YEARS - 1)
    final_service = BULLET_LOAN_M + interest
    shortfall = final_service - set_aside - PLANT_FLOW_M
    print(f"T.12 interest={interest:.2f} margin={margin:.2f} set aside={set_aside:.2f} "
          f"resources={set_aside + PLANT_FLOW_M:.2f} service={final_service:.2f} "
          f"refinance={shortfall:.2f}")
    print(f"     final interest omitted={BULLET_LOAN_M - set_aside - PLANT_FLOW_M:.2f} "
          f"final flow omitted={final_service - set_aside:.2f} "
          f"nothing set aside={final_service - PLANT_FLOW_M:.2f}")


def working_capital_parts() -> None:
    """Print the permanent and seasonal parts of operating working capital of T.14."""
    low_stock, low_receivables, low_payables = LOW_SEASON_M
    peak_stock, peak_receivables, peak_payables = PEAK_SEASON_M
    low = low_stock + low_receivables - low_payables
    peak = peak_stock + peak_receivables - peak_payables
    low_no_payables = low_stock + low_receivables
    peak_no_payables = peak_stock + peak_receivables
    print(f"T.14 low={low:.0f} peak={peak:.0f} permanent={low:.0f} seasonal={peak - low:.0f}")
    print(f"     payables ignored: permanent={low_no_payables:.0f} "
          f"peak={peak_no_payables:.0f} seasonal={peak_no_payables - low_no_payables:.0f}")


def levered_total_flow() -> None:
    """Print the yearly flow to shareholders and creditors of T.15."""
    interest = DEBT_COST * DEBT_M
    taxable = EBIT_M - interest
    tax = IRES * taxable
    net_income = taxable - tax
    unlevered_flow = EBIT_M * (1 - IRES)
    print(f"T.15 interest={interest:.2f} taxable={taxable:.2f} tax={tax:.3f} "
          f"net income={net_income:.3f} total={net_income + interest:.3f}")
    print(f"     unlevered={unlevered_flow:.2f} shield={IRES * interest:.3f} "
          f"shareholders only={net_income:.2f} "
          f"unlevered plus interest={unlevered_flow + interest:.2f}")


if __name__ == "__main__":
    new_loan_ratios()
    rights_issue()
    dividend_share_price()
    fund_pre_money()
    two_tax_scenarios()
    bullet_refinancing()
    working_capital_parts()
    levered_total_flow()
