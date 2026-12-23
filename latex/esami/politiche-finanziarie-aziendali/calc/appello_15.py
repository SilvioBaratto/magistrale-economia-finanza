"""Numbers of PFA practice paper 15, one function per question that has figures.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

SHIELD_DEBT_M = 45.0
SHIELD_DEBT_COST = 0.05
SHIELD_UNLEVERED_COST = 0.12
SHIELD_TAX = 0.24

DIVIDEND_TAX = 0.35
CAPITAL_GAIN_TAX = 0.20
GROSS_PAYMENT = 100.0

PLAN_YEARS = 4
LAST_PLAN_FLOW_M = 12.0
TERMINAL_GROWTH = 0.04
TERMINAL_UNLEVERED_COST = 0.11

PIE_TOTAL_M = 500.0
EQUITY_SLICE_BEFORE_M = 270.0
DEBT_SLICE_BEFORE_M = 150.0
TAX_SLICE_BEFORE_M = 68.0
DISTRESS_SLICE_BEFORE_M = 12.0
EQUITY_SLICE_AFTER_M = 185.0
DEBT_SLICE_AFTER_M = 245.0
DISTRESS_SLICE_AFTER_M = 22.0

EQUITY_M = 60.0
DEBT_M = 40.0
EQUITY_COST = 0.16
DEBT_COST = 0.07
NEW_BORROWING_M = 20.0
NEW_DEBT_COST = 0.09

PAYOUT_TARGET = 0.30
EARNINGS_PER_SHARE = 8.00
PREVIOUS_DIVIDEND = 1.60
NEW_DIVIDEND = 1.88

IRES = 0.24
PERSONAL_TAX = 0.26
HIGHER_IRES = 0.30
LOWER_EQUITY_TAX = 0.20
HIGHER_INTEREST_TAX = 0.30
LOWER_INTEREST_TAX = 0.20

PAR_VALUE = 100.0
HALF_YEAR_COUPON = 4.5
HALF_YEARS_TO_MATURITY = 6
HALF_YEARS_PER_YEAR = 2

HELD_SHARES = 3000
RIGHTS_NEW = 2
RIGHTS_OLD = 5
MISREAD_RIGHTS_NEW = 1
ISSUE_PRICE = 3.00
CUM_PRICE = 5.80

FUND_CAPITAL_M = 4.0
FUND_IRR = 0.40
FUND_HOLDING_YEARS = 5
EXIT_EBITDA_M = 9.0
EXIT_MULTIPLE = 8.0


def present_value(amount: float, rate: float, periods: int) -> float:
    """Return the value today of an amount received after the given number of periods."""
    return amount / (1 + rate) ** periods


def tax_shield() -> None:
    """Print the present value of the perpetual tax shield of T.1 and the wrong values."""
    yearly_shield = SHIELD_TAX * SHIELD_DEBT_COST * SHIELD_DEBT_M
    shield_value = yearly_shield / SHIELD_DEBT_COST
    print(f"T.1 yearly shield={yearly_shield:.2f}M present value={shield_value:.2f}M")
    print(f"    discounted at R0={yearly_shield / SHIELD_UNLEVERED_COST:.2f}M "
          f"(1-Tc)D={(1 - SHIELD_TAX) * SHIELD_DEBT_M:.2f}M")


def net_payments() -> None:
    """Print what the investor of T.2 keeps of a dividend and of an equal capital gain."""
    print(f"T.2 net dividend={GROSS_PAYMENT * (1 - DIVIDEND_TAX):.0f} "
          f"net gain={GROSS_PAYMENT * (1 - CAPITAL_GAIN_TAX):.0f}")


def terminal_value() -> None:
    """Print today's value of the terminal value of T.3 and the wrong values."""
    first_flow = LAST_PLAN_FLOW_M * (1 + TERMINAL_GROWTH)
    cost_net_of_growth = TERMINAL_UNLEVERED_COST - TERMINAL_GROWTH
    value_at_plan_end = first_flow / cost_net_of_growth
    value_today = present_value(value_at_plan_end, TERMINAL_UNLEVERED_COST, PLAN_YEARS)
    print(f"T.3 first flow={first_flow:.2f} value at year {PLAN_YEARS}={value_at_plan_end:.2f} "
          f"today={value_today:.2f}")
    from_last_plan_flow = present_value(
        LAST_PLAN_FLOW_M / cost_net_of_growth, TERMINAL_UNLEVERED_COST, PLAN_YEARS
    )
    one_year_too_many = present_value(value_at_plan_end, TERMINAL_UNLEVERED_COST, PLAN_YEARS + 1)
    print(f"    from last plan flow={from_last_plan_flow:.2f} "
          f"one year too many={one_year_too_many:.2f} not discounted={value_at_plan_end:.2f}")


def tax_slice() -> None:
    """Print the tax authority's slice of the pie after more debt in T.4."""
    pie_before = (EQUITY_SLICE_BEFORE_M + DEBT_SLICE_BEFORE_M
                  + TAX_SLICE_BEFORE_M + DISTRESS_SLICE_BEFORE_M)
    financiers_slices = EQUITY_SLICE_AFTER_M + DEBT_SLICE_AFTER_M
    tax_slice_after = PIE_TOTAL_M - financiers_slices - DISTRESS_SLICE_AFTER_M
    print(f"T.4 pie before={pie_before:.0f} tax slice after={tax_slice_after:.0f} "
          f"change={tax_slice_after - TAX_SLICE_BEFORE_M:.0f}")
    print(f"    old distress slice={PIE_TOTAL_M - financiers_slices - DISTRESS_SLICE_BEFORE_M:.0f} "
          f"distress omitted={PIE_TOTAL_M - financiers_slices:.0f} "
          f"distress added={PIE_TOTAL_M - financiers_slices + DISTRESS_SLICE_AFTER_M:.0f}")


def equity_cost_by_proposition_two(
    unlevered_cost: float, debt_cost: float, debt_to_equity: float
) -> float:
    """Return the cost of equity of M&M proposition II without taxes."""
    return unlevered_cost + debt_to_equity * (unlevered_cost - debt_cost)


def cost_of_equity_after_buyback() -> None:
    """Print the cost of equity of T.7 after the buyback and the wrong values."""
    firm_value = EQUITY_M + DEBT_M
    unlevered = (EQUITY_M * EQUITY_COST + DEBT_M * DEBT_COST) / firm_value
    new_debt = DEBT_M + NEW_BORROWING_M
    new_equity = EQUITY_M - NEW_BORROWING_M
    leverage = new_debt / new_equity
    equity_cost_after = equity_cost_by_proposition_two(unlevered, NEW_DEBT_COST, leverage)
    wacc_after = (new_debt * NEW_DEBT_COST + new_equity * equity_cost_after) / firm_value
    print(f"T.7 R0={unlevered:.2%} D={new_debt:.0f} E={new_equity:.0f} D/E={leverage:.2f} "
          f"RE={equity_cost_after:.2%} WACC after={wacc_after:.2%}")
    with_debt_to_value = equity_cost_by_proposition_two(
        unlevered, NEW_DEBT_COST, new_debt / firm_value
    )
    with_old_debt_cost = equity_cost_by_proposition_two(unlevered, DEBT_COST, leverage)
    with_old_equity_cost = equity_cost_by_proposition_two(EQUITY_COST, NEW_DEBT_COST, leverage)
    print(f"    D/V={new_debt / firm_value:.1f} gives {with_debt_to_value:.2%} "
          f"old RD={with_old_debt_cost:.2%} old RE as R0={with_old_equity_cost:.2%}")


def adjustment_speed() -> None:
    """Print Lintner's adjustment speed of T.8 and the ratios behind the wrong options."""
    target_dividend = PAYOUT_TARGET * EARNINGS_PER_SHARE
    dividend_gap = target_dividend - PREVIOUS_DIVIDEND
    dividend_change = NEW_DIVIDEND - PREVIOUS_DIVIDEND
    print(f"T.8 target={target_dividend:.2f} gap={dividend_gap:.2f} "
          f"change={dividend_change:.2f} s={dividend_change / dividend_gap:.2f}")
    print(f"    change/target={dividend_change / target_dividend:.2f} "
          f"remaining gap share={(target_dividend - NEW_DIVIDEND) / dividend_gap:.2f} "
          f"new/target={NEW_DIVIDEND / target_dividend:.2f}")


def debt_advantage(corporate_tax: float, interest_tax: float, equity_tax: float) -> float:
    """Return Miller's tax advantage of one unit of perpetual debt."""
    return 1 - (1 - corporate_tax) * (1 - equity_tax) / (1 - interest_tax)


def advantage_directions() -> None:
    """Print how Miller's advantage moves under the changes named in T.9."""
    base_advantage = debt_advantage(IRES, PERSONAL_TAX, PERSONAL_TAX)
    with_higher_ires = debt_advantage(HIGHER_IRES, PERSONAL_TAX, PERSONAL_TAX)
    with_deferral = debt_advantage(IRES, PERSONAL_TAX, LOWER_EQUITY_TAX)
    with_higher_interest_tax = debt_advantage(IRES, HIGHER_INTEREST_TAX, PERSONAL_TAX)
    with_lower_interest_tax = debt_advantage(IRES, LOWER_INTEREST_TAX, PERSONAL_TAX)
    print(f"T.9 base={base_advantage:.2%} higher IRES={with_higher_ires:.2%} "
          f"lower Tpe={with_deferral:.2%}")
    print(f"    higher Tp={with_higher_interest_tax:.2%} lower Tp={with_lower_interest_tax:.2%}")


def compound_yield() -> None:
    """Print the yearly compound yield of the par bond of T.10 and the wrong values."""
    half_year_rate = HALF_YEAR_COUPON / PAR_VALUE
    coupons_value = sum(present_value(HALF_YEAR_COUPON, half_year_rate, period)
                        for period in range(1, HALF_YEARS_TO_MATURITY + 1))
    bond_price = coupons_value + present_value(PAR_VALUE, half_year_rate, HALF_YEARS_TO_MATURITY)
    nominal_yearly_rate = HALF_YEARS_PER_YEAR * half_year_rate
    yearly_yield = (1 + half_year_rate) ** HALF_YEARS_PER_YEAR - 1
    twice_compounded = (1 + nominal_yearly_rate) ** HALF_YEARS_PER_YEAR - 1
    print(f"T.10 half-year={half_year_rate:.2%} price check={bond_price:.2f} "
          f"yearly={yearly_yield:.2%}")
    print(f"     doubled={nominal_yearly_rate:.2%} "
          f"nominal compounded twice={twice_compounded:.2%}")


def holding_after_issue(new_per_block: int) -> tuple[float, float, float, float]:
    """Return new shares, outlay, ex-rights price and package value of T.11's shareholder.

    Args:
        new_per_block: new shares offered for every block of RIGHTS_OLD shares held.
    """
    new_shares = HELD_SHARES * new_per_block / RIGHTS_OLD
    outlay = new_shares * ISSUE_PRICE
    ex_price = ((RIGHTS_OLD * CUM_PRICE + new_per_block * ISSUE_PRICE)
                / (RIGHTS_OLD + new_per_block))
    package_value = (HELD_SHARES + new_shares) * ex_price
    return new_shares, outlay, ex_price, package_value


def rights_issue() -> None:
    """Print the correct holding of T.11 and the figures behind the wrong options."""
    new_shares, outlay, ex_price, package_value = holding_after_issue(RIGHTS_NEW)
    print(f"T.11 new={new_shares:.0f} total={HELD_SHARES + new_shares:.0f} "
          f"outlay={outlay:.0f} ex price={ex_price:.2f} package={package_value:.0f}")
    print(f"     wealth check={HELD_SHARES * CUM_PRICE + outlay:.0f} "
          f"right={CUM_PRICE - ex_price:.2f} "
          f"at cum price={(HELD_SHARES + new_shares) * CUM_PRICE:.0f}")
    misread_shares, misread_outlay, misread_price, misread_value = holding_after_issue(
        MISREAD_RIGHTS_NEW
    )
    print(f"     {MISREAD_RIGHTS_NEW} for {RIGHTS_OLD}: total={HELD_SHARES + misread_shares:.0f} "
          f"outlay={misread_outlay:.0f} ex price={misread_price:.4f} "
          f"package={misread_value:.0f} "
          f"at cum price={(HELD_SHARES + misread_shares) * CUM_PRICE:.0f}")


def old_owners_at_exit() -> None:
    """Print what is left to the old shareholders at the exit of T.14."""
    exit_value = EXIT_EBITDA_M * EXIT_MULTIPLE
    fund_payout = FUND_CAPITAL_M * (1 + FUND_IRR) ** FUND_HOLDING_YEARS
    old_owners_value = exit_value - fund_payout
    print(f"T.14 exit value={exit_value:.2f} fund payout={fund_payout:.2f} "
          f"stake={fund_payout / exit_value:.2%} old owners={old_owners_value:.2f}")
    pre_money = present_value(exit_value, FUND_IRR, FUND_HOLDING_YEARS) - FUND_CAPITAL_M
    simple_interest_payout = FUND_CAPITAL_M * (1 + FUND_IRR * FUND_HOLDING_YEARS)
    print(f"     pre-money today={pre_money:.2f} "
          f"simple interest payout={simple_interest_payout:.2f} "
          f"left={exit_value - simple_interest_payout:.2f}")


if __name__ == "__main__":
    tax_shield()
    net_payments()
    terminal_value()
    tax_slice()
    cost_of_equity_after_buyback()
    adjustment_speed()
    advantage_directions()
    compound_yield()
    rights_issue()
    old_owners_at_exit()
