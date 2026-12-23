"""Numbers of PFA practice paper 10, one function per numeric question.

Each function prints the correct value and the value behind every wrong option, so the
solutions copy them from this output. Nothing is written to disk.
"""

from itertools import accumulate

PERCENT = 100

UNLEVERED_VALUE_M = 520.0
EBITDA_M = 80.0
SENIOR_MULTIPLE = 2.5
SENIOR_COST = 0.04
MEZZANINE_M = 60.0
MEZZANINE_COST = 0.09
BUYOUT_TAX = 0.24

OPENING_CASH_K = 30
MONTHLY_RECEIPTS_K = (80, 60, 70, 90, 240, 260)
MONTHLY_PAYMENTS_K = (130, 140, 150, 110, 100, 90)

ASSETS_M = 12.0
DEBT_SHARE = 0.60
DEBT_RATE = 0.06
BAD_EBIT_M = 0.6

PUT_COUNT = 5_000
PUT_STRIKE = 40.0
PUT_PREMIUM = 3.0
PUT_FINAL_PRICE = 34.0

SHARES_OUTSTANDING_M = 8.0
CUM_DIVIDEND_PRICE = 25.0
TOTAL_DIVIDEND_M = 12.0
HOLDER_SHARES = 2_000

UNLEVERED_SHARES_M = 2.5
UNLEVERED_SHARE_PRICE = 20.0
STEADY_EBIT_M = 6.0
STEADY_TAX = 0.25

OLD_SHARES_PER_BLOCK = 5
NEW_SHARES_PER_BLOCK = 2
CUM_RIGHT_PRICE = 9.50
SUBSCRIPTION_PRICE = 6.0
MEMBER_SHARES = 3_500

LOAN_M = 30.0
LOAN_REPAYMENTS_M = (4.0, 4.0, 4.0, 18.0)
LOAN_RATE = 0.06


def levered_value() -> None:
    """Print the levered value of T.1 and the three wrong alternatives."""
    senior = SENIOR_MULTIPLE * EBITDA_M
    debt = senior + MEZZANINE_M
    levered = UNLEVERED_VALUE_M + BUYOUT_TAX * debt
    annual_shield = BUYOUT_TAX * (SENIOR_COST * senior + MEZZANINE_COST * MEZZANINE_M)
    print(f"T.1 senior={senior:.0f} debt={debt:.0f} shield={BUYOUT_TAX * debt:.1f} "
          f"levered={levered:.1f}")
    print(f"    senior only={UNLEVERED_VALUE_M + BUYOUT_TAX * senior:.1f} "
          f"debt added={UNLEVERED_VALUE_M + debt:.1f}")
    print(f"    yearly shield={annual_shield:.3f} not capitalised="
          f"{UNLEVERED_VALUE_M + annual_shield:.1f}")


def peak_cash_need() -> None:
    """Print the largest cumulative cash need of T.3 and the wrong alternatives."""
    net_flows = [receipt - payment
                 for receipt, payment in zip(MONTHLY_RECEIPTS_K, MONTHLY_PAYMENTS_K)]
    cumulative = list(accumulate(net_flows))
    balances = [OPENING_CASH_K + flow_to_date for flow_to_date in cumulative]
    peak_need = max(0, -min(balances))
    print(f"T.3 net={net_flows} cumulative={cumulative}")
    print(f"    balances={balances} need={peak_need} "
          f"{len(MONTHLY_RECEIPTS_K)}-month total={cumulative[-1]}")
    print(f"    worst month={-min(net_flows)} without opening cash={-min(cumulative)} "
          f"opening added={-min(cumulative) + OPENING_CASH_K}")


def downside_return_on_equity() -> None:
    """Print the return on equity of T.4 after the debt-financed buyback."""
    debt = DEBT_SHARE * ASSETS_M
    equity = ASSETS_M - debt
    interest = DEBT_RATE * debt
    return_on_assets = BAD_EBIT_M / ASSETS_M
    return_on_equity = (BAD_EBIT_M - interest) / equity
    debt_to_value_reading = return_on_assets + (return_on_assets - DEBT_RATE) * DEBT_SHARE
    print(f"T.4 debt={debt:.1f} equity={equity:.1f} interest={interest:.3f} "
          f"net={BAD_EBIT_M - interest:.3f} roe={return_on_equity * PERCENT:.1f}%")
    print(f"    D/E={debt / equity:.2f} roa={return_on_assets * PERCENT:.1f}% "
          f"D/V used={debt_to_value_reading * PERCENT:.1f}% "
          f"interest ignored={BAD_EBIT_M / equity * PERCENT:.1f}%")


def put_result() -> None:
    """Print break-even price and net result of the puts of T.7 and the wrong alternatives."""
    exercise_value = max(PUT_STRIKE - PUT_FINAL_PRICE, 0)
    call_value = max(PUT_FINAL_PRICE - PUT_STRIKE, 0)
    print(f"T.7 breakeven={PUT_STRIKE - PUT_PREMIUM:.0f} "
          f"net={PUT_COUNT * (exercise_value - PUT_PREMIUM):.0f}")
    print(f"    call reading: breakeven={PUT_STRIKE + PUT_PREMIUM:.0f} "
          f"net={PUT_COUNT * (call_value - PUT_PREMIUM):.0f}")
    print(f"    premium ignored={PUT_COUNT * exercise_value:.0f}")


def ex_dividend() -> None:
    """Print market value and holder wealth around the ex date of T.10."""
    dividend = TOTAL_DIVIDEND_M / SHARES_OUTSTANDING_M
    ex_price = CUM_DIVIDEND_PRICE - dividend
    shares_value = HOLDER_SHARES * ex_price
    dividend_cash = HOLDER_SHARES * dividend
    print(f"T.10 dps={dividend:.2f} ex price={ex_price:.2f} "
          f"cap {SHARES_OUTSTANDING_M * CUM_DIVIDEND_PRICE:.0f}M -> "
          f"{SHARES_OUTSTANDING_M * ex_price:.0f}M")
    print(f"     wealth before={HOLDER_SHARES * CUM_DIVIDEND_PRICE:.0f} "
          f"after={shares_value:.0f}+{dividend_cash:.0f}={shares_value + dividend_cash:.0f}")
    print(f"     dividend left out={shares_value:.0f} "
          f"price unchanged={HOLDER_SHARES * CUM_DIVIDEND_PRICE + dividend_cash:.0f}")


def implied_unlevered_cost() -> None:
    """Print the unlevered cost of capital implied by the market value of T.12."""
    market_value = UNLEVERED_SHARES_M * UNLEVERED_SHARE_PRICE
    free_cash_flow = STEADY_EBIT_M * (1 - STEADY_TAX)
    print(f"T.12 V_U={market_value:.1f}M fcfo={free_cash_flow:.2f}M "
          f"R0={free_cash_flow / market_value * PERCENT:.1f}%")
    print(f"     no tax={STEADY_EBIT_M / market_value * PERCENT:.1f}% "
          f"grossed up={STEADY_EBIT_M / (1 - STEADY_TAX) / market_value * PERCENT:.1f}% "
          f"tax only={STEADY_TAX * STEADY_EBIT_M / market_value * PERCENT:.1f}%")


def rights_value() -> None:
    """Print the total value of one member's rights in T.13 and the wrong alternatives."""
    shares_after_block = OLD_SHARES_PER_BLOCK + NEW_SHARES_PER_BLOCK
    ex_right_price = (OLD_SHARES_PER_BLOCK * CUM_RIGHT_PRICE
                      + NEW_SHARES_PER_BLOCK * SUBSCRIPTION_PRICE) / shares_after_block
    right = CUM_RIGHT_PRICE - ex_right_price
    issue_ratio = NEW_SHARES_PER_BLOCK / OLD_SHARES_PER_BLOCK
    issue_discount = CUM_RIGHT_PRICE - SUBSCRIPTION_PRICE
    new_shares = MEMBER_SHARES * issue_ratio
    print(f"T.13 ex right={ex_right_price:.2f} right={right:.2f} "
          f"total={right * MEMBER_SHARES:.0f} new shares={new_shares:.0f}")
    print(f"     discount times m/n={issue_discount * issue_ratio:.2f} -> "
          f"{issue_discount * issue_ratio * MEMBER_SHARES:.0f} "
          f"whole discount={issue_discount * MEMBER_SHARES:.0f}")
    print(f"     one right per new share={right * new_shares:.0f}")


def debt_service() -> list[float]:
    """Return the yearly service of the T.15 loan, interest on the opening balance."""
    balance = LOAN_M
    service = []
    for repayment in LOAN_REPAYMENTS_M:
        service.append(repayment + LOAN_RATE * balance)
        balance -= repayment
    return service


def minimum_available_flow() -> None:
    """Print the smallest yearly flow keeping the DSCR of T.15 at one or above."""
    service = debt_service()
    largest_repayment = max(LOAN_REPAYMENTS_M)
    print("T.15 service=" + " ".join(f"{amount:.2f}" for amount in service)
          + f" minimum flow={max(service):.2f}")
    print(f"     first year={service[0]:.2f} principal only={largest_repayment:.2f} "
          f"interest on initial loan={largest_repayment + LOAN_RATE * LOAN_M:.2f}")


if __name__ == "__main__":
    levered_value()
    peak_cash_need()
    downside_return_on_equity()
    put_result()
    ex_dividend()
    implied_unlevered_cost()
    rights_value()
    minimum_available_flow()
