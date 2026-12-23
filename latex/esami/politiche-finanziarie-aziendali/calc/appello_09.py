"""Numbers of PFA practice paper 09, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

BOND_M = 60.0
COUPON_RATE = 0.054
SWAP_FIXED_RATE = 0.040
EURIBOR_BY_YEAR = (0.025, 0.046)
PAY_FLOATING = 1
PAY_FIXED = -1

LOAN_M = 24.0
LOAN_YEARS = 4
LOAN_RATE = 0.07
PROJECT_CASH_FLOW_M = 7.2
ON_OPENING_BALANCE = 0
ON_CLOSING_BALANCE = 1

SHARES_M = 3.5
FCF_TODAY_M = 6.0
FCF_PERPETUAL_M = 24.0
COST_OF_CAPITAL = 0.20
SHARES_PER_MILLION = 1_000_000

DEBT_FACE_M = 72.0
RECESSION_PROBABILITY = 0.4
RECESSION_FLOW_M = 60.0
EXPANSION_FLOW_M = 150.0
PROJECT_COST_M = 16.0
PROJECT_EXTRA_M = 20.0

UNLEVERED_COST = 0.11
DEBT_COST = 0.05
DEBT_TO_EQUITY = 1.5
IRES = 0.24

UNLEVERED_VALUE_M = 320.0
PERPETUAL_DEBT_M = 120.0
MILLER_CORPORATE_TAX = 0.25
MILLER_INTEREST_TAX = 0.40
MILLER_EQUITY_TAX = 0.10
NO_TAX = 0.0

ITALY_INTEREST_TAX = 0.26
ITALY_EQUITY_TAX = 0.15
ITALY_DEBT_M = 40.0

OLD_SHARES = 6_000_000
CUM_PRICE = 15.0
ISSUE_PRICE = 9.0
OLD_PER_NEW = 2
HOLDER_SHARES = 540_000


def swap_costs(swap_side: int) -> list[float]:
    """Return the yearly net debt cost in millions for one side of the swap of T.1.

    Args:
        swap_side: PAY_FLOATING if the issuer receives fixed, PAY_FIXED for the reverse.
    """
    return [BOND_M * (COUPON_RATE - swap_side * (SWAP_FIXED_RATE - euribor))
            for euribor in EURIBOR_BY_YEAR]


def swapped_bond() -> None:
    """Print the two-year net cost of the swapped bond of T.1 and the wrong alternatives."""
    seller_costs, buyer_costs = swap_costs(PAY_FLOATING), swap_costs(PAY_FIXED)
    print(f"T.1 net rates={' '.join(f'{cost / BOND_M:.1%}' for cost in seller_costs)} "
          f"costs={' '.join(f'{cost:.2f}' for cost in seller_costs)} "
          f"total={sum(seller_costs):.2f}")
    print(f"    reversed position: {' '.join(f'{cost:.2f}' for cost in buyer_costs)} "
          f"total={sum(buyer_costs):.2f}")
    coupons_only = BOND_M * COUPON_RATE * len(EURIBOR_BY_YEAR)
    floating_only = BOND_M * sum(EURIBOR_BY_YEAR)
    print(f"    swap ignored={coupons_only:.2f} floating only={floating_only:.2f}")


def debt_service(loan_year: int, balance_basis: int) -> float:
    """Return the debt service in one year of the straight-line loan of T.2.

    Args:
        loan_year: year of the loan, from 1 to LOAN_YEARS.
        balance_basis: ON_OPENING_BALANCE or ON_CLOSING_BALANCE, the base of the interest.
    """
    principal = LOAN_M / LOAN_YEARS
    interest = LOAN_RATE * (LOAN_M - principal * (loan_year - 1 + balance_basis))
    return principal + interest


def coverage_ratios() -> None:
    """Print the first and last year DSCR of T.2 and the wrong alternatives."""
    first_and_last = (1, LOAN_YEARS)
    for label, basis in (("opening", ON_OPENING_BALANCE), ("closing", ON_CLOSING_BALANCE)):
        services = [debt_service(year, basis) for year in first_and_last]
        ratios = [PROJECT_CASH_FLOW_M / service for service in services]
        print(f"T.2 {label} balance: service={services[0]:.2f} {services[1]:.2f} "
              f"DSCR={ratios[0]:.2f} {ratios[1]:.2f}")
    inverted = [debt_service(year, ON_OPENING_BALANCE) / PROJECT_CASH_FLOW_M
                for year in first_and_last]
    without_interest = PROJECT_CASH_FLOW_M / (LOAN_M / LOAN_YEARS)
    print(f"    inverted ratio={inverted[0]:.2f} {inverted[1]:.2f} "
          f"interest omitted={without_interest:.2f}")


def share_issue(issue_price: float, raised_m: float) -> tuple[float, float]:
    """Return new shares in millions and the later dividend per share of an issue of T.4."""
    new_shares_m = raised_m / issue_price
    return new_shares_m, FCF_PERPETUAL_M / (SHARES_M + new_shares_m)


def dividend_policy() -> None:
    """Print the new shares and later dividend per share of T.4 and the wrong alternatives."""
    firm_value = FCF_TODAY_M + FCF_PERPETUAL_M / COST_OF_CAPITAL
    cum_price = firm_value / SHARES_M
    shortfall = FCF_PERPETUAL_M - FCF_TODAY_M
    _, policy_dividend = share_issue(cum_price, shortfall)
    ex_price = cum_price - policy_dividend
    print(f"T.4 value={firm_value:.0f} cum price={cum_price:.2f} shortfall={shortfall:.0f}")
    issues = (("correct", cum_price, shortfall), ("ex price", ex_price, shortfall),
              ("whole dividend raised", cum_price, FCF_PERPETUAL_M))
    for label, price, raised in issues:
        new_shares_m, dividend = share_issue(price, raised)
        print(f"    {label}: price={price:.2f} shares={new_shares_m * SHARES_PER_MILLION:,.0f} "
              f"DPS={dividend:.2f}")
    print(f"    old shares only: DPS={FCF_PERPETUAL_M / SHARES_M:.2f}")
    print(f"    check P0={policy_dividend + policy_dividend / COST_OF_CAPITAL:.2f}")


def creditor_gain(flow_m: float) -> float:
    """Return what creditors gain in one state of T.5 when the project is added."""
    return min(flow_m + PROJECT_EXTRA_M, DEBT_FACE_M) - min(flow_m, DEBT_FACE_M)


def underinvestment() -> None:
    """Print the creditors' share of the added value of T.5 and the wrong alternatives."""
    recession_gain = creditor_gain(RECESSION_FLOW_M)
    expansion_gain = creditor_gain(EXPANSION_FLOW_M)
    expected_gain = (RECESSION_PROBABILITY * recession_gain
                     + (1 - RECESSION_PROBABILITY) * expansion_gain)
    shareholders_net = PROJECT_EXTRA_M - expected_gain - PROJECT_COST_M
    print(f"T.5 gain recession={recession_gain:.0f} expansion={expansion_gain:.0f} "
          f"expected={expected_gain:.1f} share={expected_gain / PROJECT_EXTRA_M:.0%}")
    print(f"    shareholders net of cost={shareholders_net:.1f}")
    print(f"    probability omitted={recession_gain / PROJECT_EXTRA_M:.0%} "
          f"debt cap omitted={RECESSION_PROBABILITY:.0%} "
          f"over cost={expected_gain / PROJECT_COST_M:.0%}")


def levered_equity_cost() -> None:
    """Print the levered cost of equity of T.7 and the wrong alternatives."""
    spread = UNLEVERED_COST - DEBT_COST
    correct = UNLEVERED_COST + DEBT_TO_EQUITY * (1 - IRES) * spread
    without_tax = UNLEVERED_COST + DEBT_TO_EQUITY * spread
    after_tax_debt_cost = DEBT_COST * (1 - IRES)
    tax_on_debt_only = UNLEVERED_COST + DEBT_TO_EQUITY * (UNLEVERED_COST - after_tax_debt_cost)
    tax_on_everything = (1 - IRES) * without_tax
    print(f"T.7 R_E={correct:.2%} no tax={without_tax:.2%} "
          f"tax on R_D only={tax_on_debt_only:.2%} tax on all={tax_on_everything:.2%}")


def miller_advantage(corporate_tax: float, interest_tax: float, equity_tax: float) -> float:
    """Return the net tax advantage of one unit of debt in Miller's model."""
    return 1 - (1 - corporate_tax) * (1 - equity_tax) / (1 - interest_tax)


def miller_value() -> None:
    """Print the levered firm value of T.9 and the wrong alternatives."""
    advantage = miller_advantage(MILLER_CORPORATE_TAX, MILLER_INTEREST_TAX, MILLER_EQUITY_TAX)
    levered_value = UNLEVERED_VALUE_M + advantage * PERPETUAL_DEBT_M
    print(f"T.9 advantage={advantage:.3f} gain={advantage * PERPETUAL_DEBT_M:.1f} "
          f"V_L={levered_value:.1f}")
    corporate_only = UNLEVERED_VALUE_M + MILLER_CORPORATE_TAX * PERPETUAL_DEBT_M
    sign_flipped = UNLEVERED_VALUE_M - advantage * PERPETUAL_DEBT_M
    without_equity_tax = UNLEVERED_VALUE_M + PERPETUAL_DEBT_M * miller_advantage(
        MILLER_CORPORATE_TAX, MILLER_INTEREST_TAX, NO_TAX)
    print(f"    corporate tax only={corporate_only:.1f} sign flipped={sign_flipped:.1f} "
          f"equity tax omitted={without_equity_tax:.1f}")


def italian_advantage() -> None:
    """Print the net debt advantage and value gain of T.11 and the wrong alternatives."""
    advantage = miller_advantage(IRES, ITALY_INTEREST_TAX, ITALY_EQUITY_TAX)
    without_denominator = 1 - (1 - IRES) * (1 - ITALY_EQUITY_TAX)
    rtad = (1 - ITALY_INTEREST_TAX) / ((1 - IRES) * (1 - ITALY_EQUITY_TAX))
    readings = (("correct", advantage), ("corporate tax only", IRES),
                ("RTAD - 1", rtad - 1), ("interest tax omitted", without_denominator))
    print(f"T.11 RTAD={rtad:.4f}")
    for label, rate in readings:
        print(f"     {label}: advantage={rate:.2%} gain={rate * ITALY_DEBT_M:.2f}")


def theoretical_price(new_shares: int) -> float:
    """Return the ex-rights price of T.14 for a given number of new shares."""
    total_value = OLD_SHARES * CUM_PRICE + new_shares * ISSUE_PRICE
    return total_value / (OLD_SHARES + new_shares)


def rights_lapsed() -> None:
    """Print wealth lost and new stake of the holder of T.14, plus the wrong alternatives."""
    new_shares = OLD_SHARES // OLD_PER_NEW
    ex_price = theoretical_price(new_shares)
    stake_before = HOLDER_SHARES / OLD_SHARES
    print(f"T.14 TO={ex_price:.2f} d={CUM_PRICE - ex_price:.2f} "
          f"loss={HOLDER_SHARES * (CUM_PRICE - ex_price):,.0f} "
          f"stake={stake_before:.1%} -> {HOLDER_SHARES / (OLD_SHARES + new_shares):.1%}")
    issue_ratio = 1 / OLD_PER_NEW
    wrong_right_value = (CUM_PRICE - ISSUE_PRICE) * issue_ratio
    print(f"     m/n instead of m/(n+m): loss={HOLDER_SHARES * wrong_right_value:,.0f} "
          f"stake={stake_before * (1 - issue_ratio):.1%}")
    reversed_shares = OLD_SHARES * OLD_PER_NEW
    reversed_loss = HOLDER_SHARES * (CUM_PRICE - theoretical_price(reversed_shares))
    print(f"     ratio reversed: loss={reversed_loss:,.0f} "
          f"stake={HOLDER_SHARES / (OLD_SHARES + reversed_shares):.1%}")


if __name__ == "__main__":
    swapped_bond()
    coverage_ratios()
    dividend_policy()
    underinvestment()
    levered_equity_cost()
    miller_value()
    italian_advantage()
    rights_lapsed()
