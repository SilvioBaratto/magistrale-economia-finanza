"""Numbers of PFA practice paper 12, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

PERCENT = 100
BASIS_POINTS_PER_UNIT = 10_000

FUND_CAPITAL_M = 160.0
EXIT_PROCEEDS_M = (210.0, 130.0, 0.0)
CARRIED_INTEREST = 0.20

BALLOON_LOAN_M = 30.0
BALLOON_LOAN_RATE = 0.06
BALLOON_LOAN_YEARS = 5
EARLY_REPAYMENT_M = 4.0
PLANT_CASH_FLOW_M = 7.0

TAX_EBITDA_M = 14.0
INTEREST_EXPENSE_M = 6.5
INTEREST_INCOME_M = 0.8
DEDUCTION_LIMIT = 0.30

LOW_STRIKE_CALLS = (400, 30.0, 2.00)
HIGH_STRIKE_CALLS = (500, 36.0, 0.80)
EXPIRY_SHARE_PRICE = 34.0

UNLEVERED_VALUE_M = 640.0
TARGET_SHARES_M = 40.0
ACQUISITION_DEBT_M = 300.0
ACQUISITION_DEBT_COST = 0.05
ACQUISITION_TAX = 0.24

DIVIDEND_FIRM_SHARES_M = 5.0
CASH_FLOW_TODAY_M = 4.0
PERPETUAL_CASH_FLOW_M = 18.0
REQUIRED_RETURN = 0.12

FLOATING_LOAN_M = 30.0
FLOATING_LOAN_YEARS = 5
LOAN_SPREAD = 0.02
REFERENCE_RATE = 0.03
RATE_RISE_BP = 150

MILLER_DEBT_M = 240.0
MILLER_CORPORATE_TAX = 0.30
MILLER_INTEREST_TAX = 0.36
MILLER_EQUITY_TAX = 0.20


def fund_payout() -> None:
    """Print what limited partners collect at the end of the fund's life (T.1)."""
    exit_total = sum(EXIT_PROCEEDS_M)
    profit = exit_total - FUND_CAPITAL_M
    carried = CARRIED_INTEREST * profit
    print(f"T.1 proceeds={exit_total:.0f} profit={profit:.0f} carried={carried:.0f} "
          f"limited partners={exit_total - carried:.0f}")
    print(f"    split on all proceeds={(1 - CARRIED_INTEREST) * exit_total:.0f} "
          f"no carried={exit_total:.0f} profit share only={(1 - CARRIED_INTEREST) * profit:.0f}")


def plant_coverage(debt_service: float) -> float:
    """Return the debt service coverage ratio of the plant for one year's service."""
    return PLANT_CASH_FLOW_M / debt_service


def balloon_coverage() -> None:
    """Print service and coverage of the final year of the balloon loan (T.3)."""
    residual = BALLOON_LOAN_M - EARLY_REPAYMENT_M * (BALLOON_LOAN_YEARS - 1)
    interest = residual * BALLOON_LOAN_RATE
    debt_service = residual + interest
    print(f"T.3 residual={residual:.0f} interest={interest:.2f} service={debt_service:.2f} "
          f"dscr={plant_coverage(debt_service):.2f}")
    initial_loan_service = residual + BALLOON_LOAN_M * BALLOON_LOAN_RATE
    repeated_instalment_service = EARLY_REPAYMENT_M + interest
    print(f"    interest on initial loan: service={initial_loan_service:.2f} "
          f"dscr={plant_coverage(initial_loan_service):.2f}")
    print(f"    interest forgotten: service={residual:.2f} dscr={plant_coverage(residual):.2f}")
    print(f"    instalment as before: service={repeated_instalment_service:.2f} "
          f"dscr={plant_coverage(repeated_instalment_service):.2f}")


def interest_deduction() -> None:
    """Print the net interest that exceeds the deduction ceiling (T.4)."""
    net_interest = INTEREST_EXPENSE_M - INTEREST_INCOME_M
    deduction_ceiling = DEDUCTION_LIMIT * TAX_EBITDA_M
    print(f"T.4 net={net_interest:.1f} ceiling={deduction_ceiling:.1f} "
          f"carried forward={net_interest - deduction_ceiling:.1f}")
    print(f"    income ignored={INTEREST_EXPENSE_M - deduction_ceiling:.1f} "
          f"deductible part={deduction_ceiling:.1f} "
          f"income added={INTEREST_EXPENSE_M + INTEREST_INCOME_M - deduction_ceiling:.1f}")


def call_position(count: int, strike: float, premium: float) -> tuple[float, float, float]:
    """Return net payoff, exercise value and payoff as if exercise were compulsory."""
    exercise_value = max(EXPIRY_SHARE_PRICE - strike, 0.0)
    return (count * (exercise_value - premium),
            count * exercise_value,
            count * (EXPIRY_SHARE_PRICE - strike - premium))


def call_portfolio() -> None:
    """Print the total net payoff of the two groups of calls (T.7)."""
    positions = [call_position(*LOW_STRIKE_CALLS), call_position(*HIGH_STRIKE_CALLS)]
    net_total, exercise_total, compulsory_total = (sum(amounts) for amounts in zip(*positions))
    exercised_only = sum(net for net, exercise_value, _ in positions if exercise_value > 0)
    print(f"T.7 low={positions[0][0]:.0f} high={positions[1][0]:.0f} total={net_total:.0f}")
    print(f"    premiums forgotten={exercise_total:.0f} "
          f"unexercised premium forgotten={exercised_only:.0f} "
          f"both exercised={compulsory_total:.0f}")


def price_line(route: str, firm_value_m: float) -> str:
    """Return price per share and premium over the unlevered value implied by a firm value."""
    price = firm_value_m / TARGET_SHARES_M
    premium = firm_value_m / UNLEVERED_VALUE_M - 1
    return f"    {route}: value={firm_value_m:.1f} price={price:.2f} premium={premium:.2%}"


def maximum_price() -> None:
    """Print the highest price per share of the acquisition and the wrong routes (T.9)."""
    tax_shield = ACQUISITION_TAX * ACQUISITION_DEBT_M
    one_year_shield = tax_shield * ACQUISITION_DEBT_COST
    after_tax_debt_amount = (1 - ACQUISITION_TAX) * ACQUISITION_DEBT_M
    print(f"T.9 shield={tax_shield:.1f} "
          f"unlevered per share={UNLEVERED_VALUE_M / TARGET_SHARES_M:.2f}")
    print(price_line("correct", UNLEVERED_VALUE_M + tax_shield))
    print(price_line("debt added", UNLEVERED_VALUE_M + ACQUISITION_DEBT_M))
    print(price_line("one-year shield", UNLEVERED_VALUE_M + one_year_shield))
    print(price_line("debt net of tax", UNLEVERED_VALUE_M + after_tax_debt_amount))


def alternative_dividend() -> None:
    """Print today's ex-dividend price when the whole perpetual flow is paid today (T.10)."""
    future_flows_value = PERPETUAL_CASH_FLOW_M / REQUIRED_RETURN
    cum_price = (CASH_FLOW_TODAY_M + future_flows_value) / DIVIDEND_FIRM_SHARES_M
    new_shares = (PERPETUAL_CASH_FLOW_M - CASH_FLOW_TODAY_M) / cum_price
    total_shares = DIVIDEND_FIRM_SHARES_M + new_shares
    dividend_per_share = PERPETUAL_CASH_FLOW_M / total_shares
    print(f"T.10 future={future_flows_value:.0f} cum={cum_price:.2f} "
          f"new shares={new_shares:.4f}M total={total_shares:.4f}M")
    print(f"     dividend={dividend_per_share:.2f} ex={cum_price - dividend_per_share:.2f} "
          f"check={future_flows_value / total_shares:.2f}")
    print(f"     new shares ignored="
          f"{cum_price - PERPETUAL_CASH_FLOW_M / DIVIDEND_FIRM_SHARES_M:.2f} "
          f"current policy={cum_price - CASH_FLOW_TODAY_M / DIVIDEND_FIRM_SHARES_M:.2f} "
          f"cum price={cum_price:.2f}")


def floating_rate_cost() -> None:
    """Print the extra interest of the amortising floating loan after the rate rise (T.12)."""
    instalment = FLOATING_LOAN_M / FLOATING_LOAN_YEARS
    opening_balances = [FLOATING_LOAN_M - instalment * paid
                        for paid in range(FLOATING_LOAN_YEARS)]
    closing_balances = [balance - instalment for balance in opening_balances]
    rate_rise = RATE_RISE_BP / BASIS_POINTS_PER_UNIT
    starting_rate = REFERENCE_RATE + LOAN_SPREAD
    print("T.12 opening=" + " ".join(f"{balance:.0f}" for balance in opening_balances)
          + f" sum={sum(opening_balances):.0f}")
    print(f"     interest before={starting_rate * sum(opening_balances):.2f} "
          f"after={(starting_rate + rate_rise) * sum(opening_balances):.2f} "
          f"extra={rate_rise * sum(opening_balances):.2f}")
    print(f"     initial amount every year="
          f"{rate_rise * FLOATING_LOAN_M * FLOATING_LOAN_YEARS:.2f} "
          f"closing balances={rate_rise * sum(closing_balances):.2f} "
          f"first year={rate_rise * FLOATING_LOAN_M:.2f}")


def debt_gain(equity_tax: float) -> float:
    """Return Miller's gain from debt, in millions, for a given tax rate on equity income."""
    kept_by_equity = (1 - MILLER_CORPORATE_TAX) * (1 - equity_tax)
    return (1 - kept_by_equity / (1 - MILLER_INTEREST_TAX)) * MILLER_DEBT_M


def miller_gain_lost() -> None:
    """Print how much debt gain disappears once personal taxes are counted (T.15)."""
    corporate_only_gain = MILLER_CORPORATE_TAX * MILLER_DEBT_M
    miller_gain = debt_gain(MILLER_EQUITY_TAX)
    print(f"T.15 factor={miller_gain / MILLER_DEBT_M * PERCENT:.1f}% "
          f"corporate only={corporate_only_gain:.1f} miller={miller_gain:.1f} "
          f"lost={corporate_only_gain - miller_gain:.1f}")
    untaxed_equity_gain = debt_gain(0.0)
    print(f"     equity tax omitted: miller={untaxed_equity_gain:.1f} "
          f"lost={corporate_only_gain - untaxed_equity_gain:.1f}")


if __name__ == "__main__":
    fund_payout()
    balloon_coverage()
    interest_deduction()
    call_portfolio()
    maximum_price()
    alternative_dividend()
    floating_rate_cost()
    miller_gain_lost()
