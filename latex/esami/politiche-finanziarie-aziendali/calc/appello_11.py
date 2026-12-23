"""Numbers of PFA practice paper 11, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, computed
from the mistake the solutions attribute to each of them. Nothing is written to disk.
"""

BUYBACK_SHARES_M = 5.0
BUYBACK_PRICE = 16.0
NEW_DEBT_M = 32.0
NEW_DEBT_RATE = 0.06
EBIT_SCENARIOS_M = (3.0, 8.0, 13.0)
SCENARIO_PROBABILITIES = (0.2, 0.5, 0.3)

TERM_LOAN_M = 30.0
REPAYMENTS_M = (3.0, 6.0, 9.0, 12.0)
TERM_LOAN_RATE = 0.06
COMMISSION_RATE = 0.015

PAYOUT_SHARES_M = 5.0
FIRST_EARNINGS_M = 15.0
SECOND_EARNINGS_M = 10.0
FIRST_DIVIDEND = 1.20

MORTGAGE_M = 8.0
MORTGAGE_YEARS = 5
FLOATING_SPREAD = 0.014
FIXED_MORTGAGE_RATE = 0.048
UPFRONT_FEES_M = 0.2

DISTRESSED_DEBT_M = 60.0
DISTRESSED_ASSETS_M = 55.0
GAMBLE_PAYOFFS_M = (120.0, 5.0)
GAMBLE_PROBABILITIES = (0.3, 0.7)

OLD_SHARES_M = 4.0
NEW_SHARES_M = 4.0
MARKET_PRICE = 30.0
ISSUE_PRICE = 24.0
FAIR_VALUE = 22.0

FUND_INVESTMENT_M = 4.0
TARGET_IRR = 0.35
HORIZON_YEARS = 5
EXIT_EBITDA_M = 8.0
EXIT_MULTIPLE = 9.0

SHARES_HELD = 1500
PURCHASE_PRICE = 28.0
CUM_PRICE = 34.0
DIVIDEND_TAX = 0.30
GAIN_TAX = 0.18

OPERATING_FLOW_USD_M = 24.0
USD_DEBT_M = 150.0
USD_DEBT_RATE = 0.05
EUR_PER_USD_BEFORE = 0.92
EUR_PER_USD_AFTER = 0.80


def expected(outcomes: tuple[float, ...], probabilities: tuple[float, ...]) -> float:
    """Return the probability-weighted mean of the outcomes."""
    return sum(outcome * chance for outcome, chance in zip(outcomes, probabilities))


def expected_eps() -> None:
    """Print the expected earnings per share of the levered firm of T.1."""
    bought_shares = NEW_DEBT_M / BUYBACK_PRICE
    left_shares = BUYBACK_SHARES_M - bought_shares
    interest = NEW_DEBT_M * NEW_DEBT_RATE
    mean_ebit = expected(EBIT_SCENARIOS_M, SCENARIO_PROBABILITIES)
    plain_mean_ebit = sum(EBIT_SCENARIOS_M) / len(EBIT_SCENARIOS_M)
    print(f"T.1 bought={bought_shares:.1f}M left={left_shares:.1f}M interest={interest:.2f}M "
          f"E[EBIT]={mean_ebit:.2f}M net={mean_ebit - interest:.2f}M "
          f"eps={(mean_ebit - interest) / left_shares:.2f}")
    print(f"    plain mean EBIT={plain_mean_ebit:.2f} "
          f"eps={(plain_mean_ebit - interest) / left_shares:.2f}")
    print(f"    interest ignored eps={mean_ebit / left_shares:.2f}")
    print(f"    shares not reduced eps={(mean_ebit - interest) / BUYBACK_SHARES_M:.2f}")


def opening_balances(repayments: tuple[float, ...]) -> list[float]:
    """Return the principal outstanding at the start of each year of the term loan."""
    return [TERM_LOAN_M - sum(repayments[:year]) for year in range(len(repayments))]


def loan_charges(balances: list[float]) -> tuple[float, float]:
    """Return the average balance and the nominal charges, commission included."""
    interest = TERM_LOAN_RATE * sum(balances)
    return sum(balances) / len(balances), interest + COMMISSION_RATE * TERM_LOAN_M


def growing_repayments() -> None:
    """Print average principal and nominal charges of the loan of T.2 and its wrong readings."""
    years = len(REPAYMENTS_M)
    opening = opening_balances(REPAYMENTS_M)
    year_end = [balance - paid for balance, paid in zip(opening, REPAYMENTS_M)]
    constant = opening_balances((TERM_LOAN_M / years,) * years)
    initial_only = [TERM_LOAN_M] * years
    print(f"T.2 balances={opening} sum={sum(opening):.0f} "
          f"interest={TERM_LOAN_RATE * sum(opening):.2f} "
          f"commission={COMMISSION_RATE * TERM_LOAN_M:.2f}")
    print(f"    constant quota={TERM_LOAN_M / years:.2f}M")
    for label, balances in (("correct", opening), ("initial capital", initial_only),
                            ("constant repayments", constant), ("year-end balances", year_end)):
        average, charges = loan_charges(balances)
        print(f"    {label}: balances={balances} sum={sum(balances):.1f} "
              f"average={average:.2f}M charges={charges:.2f}M")


def dividend_policies() -> None:
    """Print payout and dividend under the two stable-dividend policies of T.5."""
    first_eps = FIRST_EARNINGS_M / PAYOUT_SHARES_M
    second_eps = SECOND_EARNINGS_M / PAYOUT_SHARES_M
    first_payout = FIRST_DIVIDEND / first_eps
    print(f"T.5 eps1={first_eps:.2f} payout1={first_payout:.0%} eps2={second_eps:.2f}")
    print(f"    constant nominal payout={FIRST_DIVIDEND / second_eps:.0%} "
          f"constant payout dividend={first_payout * second_eps:.2f}")
    print(f"    payout left on year 1={first_payout:.0%} "
          f"dividend on year 1 earnings={first_payout * first_eps:.2f}")


def swap_break_even() -> None:
    """Print the swap fixed rate of T.6 that matches the cost of the fixed-rate mortgage."""
    principal_years = MORTGAGE_M * MORTGAGE_YEARS
    interest = FIXED_MORTGAGE_RATE * principal_years
    refinancing_cost = interest + UPFRONT_FEES_M
    all_in_rate = refinancing_cost / principal_years
    swap_rate = all_in_rate - FLOATING_SPREAD
    print(f"T.6 fixed mortgage interest={interest:.2f}M total={refinancing_cost:.2f}M "
          f"all-in={all_in_rate:.2%} swap={swap_rate:.2%}")
    print(f"    fees ignored={FIXED_MORTGAGE_RATE - FLOATING_SPREAD:.2%} "
          f"spread ignored={all_in_rate:.2%} spread added={all_in_rate + FLOATING_SPREAD:.2%}")


def risk_shifting() -> None:
    """Print what shareholders, creditors and the firm get from the gamble of T.7."""
    equity_before = max(DISTRESSED_ASSETS_M - DISTRESSED_DEBT_M, 0.0)
    debt_before = min(DISTRESSED_ASSETS_M, DISTRESSED_DEBT_M)
    equity_after = expected(
        tuple(max(payoff - DISTRESSED_DEBT_M, 0.0) for payoff in GAMBLE_PAYOFFS_M),
        GAMBLE_PROBABILITIES)
    firm_after = expected(GAMBLE_PAYOFFS_M, GAMBLE_PROBABILITIES)
    debt_after = firm_after - equity_after
    print(f"T.7 firm {DISTRESSED_ASSETS_M:.1f}->{firm_after:.1f} "
          f"equity {equity_before:.1f}->{equity_after:.1f} "
          f"debt {debt_before:.1f}->{debt_after:.1f}")
    print(f"    shareholders gain={equity_after - equity_before:.1f} "
          f"creditors lose={debt_before - debt_after:.1f} "
          f"firm loses={DISTRESSED_ASSETS_M - firm_after:.1f}")


def value_per_share_after_issue(old_value: float) -> float:
    """Return the value per share once the new shares of T.8 are paid in."""
    total = OLD_SHARES_M * old_value + NEW_SHARES_M * ISSUE_PRICE
    return total / (OLD_SHARES_M + NEW_SHARES_M)


def issue_without_rights() -> None:
    """Print market price and fair value per share after the issue of T.8."""
    price_after = value_per_share_after_issue(MARKET_PRICE)
    fair_value_after = value_per_share_after_issue(FAIR_VALUE)
    print(f"T.8 price after={price_after:.2f} market loss={MARKET_PRICE - price_after:.2f} "
          f"fair before={FAIR_VALUE:.2f} fair after={fair_value_after:.2f} "
          f"issue above fair={ISSUE_PRICE - FAIR_VALUE:.2f}")


def required_stake() -> None:
    """Print the stake the fund of T.11 must obtain and the wrong alternatives."""
    terminal_value = EXIT_EBITDA_M * EXIT_MULTIPLE
    compound_factor = (1 + TARGET_IRR) ** HORIZON_YEARS
    target_wealth = FUND_INVESTMENT_M * compound_factor
    post_money = terminal_value / compound_factor
    simple_wealth = FUND_INVESTMENT_M * (1 + TARGET_IRR * HORIZON_YEARS)
    print(f"T.11 terminal={terminal_value:.0f}M factor={compound_factor:.4f} "
          f"wealth={target_wealth:.2f}M post={post_money:.2f}M "
          f"stake={target_wealth / terminal_value:.1%}")
    inflated_post_money = post_money + FUND_INVESTMENT_M
    print(f"     simple interest: wealth={simple_wealth:.2f}M "
          f"stake={simple_wealth / terminal_value:.1%}")
    print(f"     post read as pre: post={inflated_post_money:.2f}M "
          f"stake={FUND_INVESTMENT_M / inflated_post_money:.1%}")
    print(f"     no discounting stake={FUND_INVESTMENT_M / terminal_value:.1%}")


def dividend_or_sale() -> None:
    """Print the net amounts from dividend and from sale compared in T.13."""
    total_gain = SHARES_HELD * (CUM_PRICE - PURCHASE_PRICE)
    from_dividend = total_gain * (1 - DIVIDEND_TAX)
    from_sale = total_gain * (1 - GAIN_TAX)
    print(f"T.13 gain per share={CUM_PRICE - PURCHASE_PRICE:.2f} gross={total_gain:.0f} "
          f"dividend net={from_dividend:.0f} sale net={from_sale:.0f} "
          f"difference={from_sale - from_dividend:.0f}")
    print(f"     rates swapped: dividend={total_gain * (1 - GAIN_TAX):.0f} "
          f"sale={total_gain * (1 - DIVIDEND_TAX):.0f}")
    print(f"     no taxes={total_gain:.0f} sale untaxed: dividend={from_dividend:.0f} "
          f"sale={total_gain:.0f}")


def net_flow_eur(eur_per_usd: float, interest_eur: float) -> float:
    """Return operating flow minus interest in euros at the given exchange rate."""
    return OPERATING_FLOW_USD_M * eur_per_usd - interest_eur


def currency_fall() -> None:
    """Print the fall of the net euro flow of T.15 with dollar debt and with euro debt."""
    interest_usd = USD_DEBT_M * USD_DEBT_RATE
    euro_debt_interest = interest_usd * EUR_PER_USD_BEFORE
    net_before = net_flow_eur(EUR_PER_USD_BEFORE, euro_debt_interest)
    with_dollar_debt = net_flow_eur(EUR_PER_USD_AFTER, interest_usd * EUR_PER_USD_AFTER)
    with_euro_debt = net_flow_eur(EUR_PER_USD_AFTER, euro_debt_interest)
    print(f"T.15 interest USD={interest_usd:.2f}M EUR debt interest={euro_debt_interest:.2f}M "
          f"flow {OPERATING_FLOW_USD_M * EUR_PER_USD_BEFORE:.2f}->"
          f"{OPERATING_FLOW_USD_M * EUR_PER_USD_AFTER:.2f} dollar fall="
          f"{1 - EUR_PER_USD_AFTER / EUR_PER_USD_BEFORE:.1%}")
    print(f"     dollar debt interest after={interest_usd * EUR_PER_USD_AFTER:.2f}M "
          f"net before={net_before:.2f} dollar debt={with_dollar_debt:.2f} "
          f"euro debt={with_euro_debt:.2f}")
    for label, net_after in (("dollar debt", with_dollar_debt), ("euro debt", with_euro_debt)):
        print(f"     {label}: fall={1 - net_after / net_before:.1%} "
              f"over final flow={net_before / net_after - 1:.1%}")


if __name__ == "__main__":
    expected_eps()
    growing_repayments()
    dividend_policies()
    swap_break_even()
    risk_shifting()
    issue_without_rights()
    required_stake()
    dividend_or_sale()
    currency_fall()
