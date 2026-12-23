"""Numbers of PFA practice paper 02, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

PERCENT = 100
EUROS_PER_MILLION = 1_000_000

OUTSTANDING_SHARES_M = 10.0
MARKET_CAP_M = 250.0
RAISED_M = 60.0
ISSUE_PRICE = 20.0
HOLDER_SHARES_M = 1.3

LOAN_M = 30.0
REFERENCE_RATE = 0.025
FLOATING_SPREAD = 0.022
FLOATING_FEE = 0.015
FIXED_RATE = 0.058
FIXED_FEE = 0.006

GROSS_DEBT_M = 75.0
CASH_M = 12.0
COVENANT_MAX = 3.5
EBITDA_STEADY_M = 24.0

INTEREST_M = 2.4
ROL_FIRST_M = 10.0
ROL_SECOND_M = 6.0
ROL_CAP = 0.30
IRES = 0.24

FUND_INVESTMENT_M = 4.0
FUND_STAKE = 0.25
EXIT_EBITDA_M = 5.0
EXIT_MULTIPLE = 6.0
HISTORIC_MULTIPLE = 4.0
HOLDING_YEARS = 4

ZERO_MATURITY_YEARS = 10
YIELD_BEFORE = 0.05
YIELD_AFTER = 0.07

FACE_DEBT_M = 60.0
RECESSION_FLOW_M = 40.0
EXPANSION_FLOW_M = 80.0
RECESSION_PROBABILITY = 0.4
PROJECT_COST_M = 10.0
PROJECT_FLOW_M = 15.0

NOTIONAL_M = 20.0
PLAIN_RATE = 0.032
PHASE_RATES = (0.023, 0.032, 0.045)
PHASE_YEARS = (2, 3, 2)


def dilution() -> None:
    """Print the dilution, in percentage points, of the holder in T.1."""
    price = MARKET_CAP_M / OUTSTANDING_SHARES_M
    new_shares = RAISED_M / ISSUE_PRICE
    stake_before = HOLDER_SHARES_M / OUTSTANDING_SHARES_M
    stake_after = HOLDER_SHARES_M / (OUTSTANDING_SHARES_M + new_shares)
    print(f"T.1 price={price:.2f} new={new_shares:.1f}M before={stake_before:.2%} "
          f"after={stake_after:.2%} "
          f"dilution={(stake_before - stake_after) * PERCENT:.1f} points")
    shares_at_market = RAISED_M / price
    after_at_market = HOLDER_SHARES_M / (OUTSTANDING_SHARES_M + shares_at_market)
    print(f"    issued at market price: new={shares_at_market:.1f}M after={after_at_market:.2%} "
          f"dilution={(stake_before - after_at_market) * PERCENT:.1f}")
    stake_times_ratio = stake_before * new_shares / OUTSTANDING_SHARES_M
    print(f"    stake times m/n={stake_times_ratio * PERCENT:.1f}")
    ex_price = (MARKET_CAP_M + RAISED_M) / (OUTSTANDING_SHARES_M + new_shares)
    print(f"    price drop instead: ex={ex_price:.2f} "
          f"drop={(1 - ex_price / price) * PERCENT:.1f}")


def first_year_cost(rate: float, fee_rate: float) -> float:
    """Return first-year interest plus upfront fee, in millions, on the whole principal."""
    return LOAN_M * rate + LOAN_M * fee_rate


def loan_offers() -> None:
    """Print the first-year cost of the floating and fixed offers of T.2."""
    floating_rate = REFERENCE_RATE + FLOATING_SPREAD
    floating = first_year_cost(floating_rate, FLOATING_FEE)
    fixed = first_year_cost(FIXED_RATE, FIXED_FEE)
    print(f"T.2 floating rate={floating_rate:.1%} cost={floating:.2f}M fixed cost={fixed:.2f}M "
          f"floating cheaper by={(fixed - floating) * EUROS_PER_MILLION:,.0f}")
    rate_gap = LOAN_M * (FIXED_RATE - floating_rate)
    fee_gap = LOAN_M * (FLOATING_FEE - FIXED_FEE)
    print(f"    fees ignored: floating cheaper by={rate_gap * EUROS_PER_MILLION:,.0f}")
    print(f"    fees only: fixed cheaper by={fee_gap * EUROS_PER_MILLION:,.0f}")
    spread_only = first_year_cost(FLOATING_SPREAD, FLOATING_FEE)
    print(f"    reference rate forgotten: floating={spread_only:.2f}M "
          f"cheaper by={(fixed - spread_only) * EUROS_PER_MILLION:,.0f}")


def covenant() -> None:
    """Print the minimum EBITDA and steady-state headroom of T.4."""
    net_debt = GROSS_DEBT_M - CASH_M
    minimum = net_debt / COVENANT_MAX
    print(f"T.4 net debt={net_debt:.0f}M min EBITDA={minimum:.1f} "
          f"headroom={1 - minimum / EBITDA_STEADY_M:.1%} "
          f"leverage={net_debt / EBITDA_STEADY_M:.2f}x")
    print(f"    excess over minimum={EBITDA_STEADY_M / minimum - 1:.1%}")
    gross_minimum = GROSS_DEBT_M / COVENANT_MAX
    print(f"    gross debt: min={gross_minimum:.2f} "
          f"headroom={1 - gross_minimum / EBITDA_STEADY_M:.1%} "
          f"excess={EBITDA_STEADY_M / gross_minimum - 1:.1%}")


def interest_shield() -> None:
    """Print the IRES saving of both years under the 30% ROL cap of T.6."""
    print(f"T.6 no cap, each year={INTEREST_M * IRES * EUROS_PER_MILLION:,.0f}")
    for year_label, rol_m in (("first", ROL_FIRST_M), ("second", ROL_SECOND_M)):
        capacity = ROL_CAP * rol_m
        deductible = min(INTEREST_M, capacity)
        print(f"    {year_label} year capacity={capacity:.1f}M deductible={deductible:.1f}M "
              f"shield={deductible * IRES * EUROS_PER_MILLION:,.0f}")
        print(f"      cap as deduction={capacity * IRES * EUROS_PER_MILLION:,.0f} "
              f"base instead of tax={deductible * EUROS_PER_MILLION:,.0f}")


def annual_rate(final_value: float, initial_value: float) -> float:
    """Return the compound yearly return over the fund's holding period."""
    return (final_value / initial_value) ** (1 / HOLDING_YEARS) - 1


def fund_irr() -> None:
    """Print the fund's IRR of T.8 and the three wrong readings."""
    enterprise_value = EXIT_EBITDA_M * EXIT_MULTIPLE
    exit_stake_value = enterprise_value * FUND_STAKE
    print(f"T.8 V_T={enterprise_value:.1f}M W={exit_stake_value:.2f}M "
          f"irr={annual_rate(exit_stake_value, FUND_INVESTMENT_M):.1%}")
    historic_stake_value = EXIT_EBITDA_M * HISTORIC_MULTIPLE * FUND_STAKE
    print(f"    historic multiple: W={historic_stake_value:.2f}M "
          f"irr={annual_rate(historic_stake_value, FUND_INVESTMENT_M):.1%}")
    simple_yearly = (exit_stake_value / FUND_INVESTMENT_M - 1) / HOLDING_YEARS
    print(f"    simple yearly={simple_yearly:.1%}")
    print(f"    stake ignored: irr={annual_rate(enterprise_value, FUND_INVESTMENT_M):.1%}")


def zero_coupon() -> None:
    """Print the error of the linear price estimate against the exact repricing of T.9."""
    yield_change = YIELD_AFTER - YIELD_BEFORE
    modified_duration = ZERO_MATURITY_YEARS / (1 + YIELD_BEFORE)
    estimate = -modified_duration * yield_change
    exact = ((1 + YIELD_BEFORE) / (1 + YIELD_AFTER)) ** ZERO_MATURITY_YEARS - 1
    print(f"T.9 modified duration={modified_duration:.3f} estimate={estimate:.2%} "
          f"exact={exact:.2%} loss overstated by={(exact - estimate) * PERCENT:.2f} points")
    plain_estimate = -ZERO_MATURITY_YEARS * yield_change
    print(f"    duration not modified: estimate={plain_estimate:.2%} "
          f"overstated by={(exact - plain_estimate) * PERCENT:.2f}")


def expected_claims(project_flow: float) -> tuple[float, float]:
    """Return expected equity and debt values when every state gains `project_flow`."""
    equity, debt = 0.0, 0.0
    for state_flow, probability in ((RECESSION_FLOW_M, RECESSION_PROBABILITY),
                                    (EXPANSION_FLOW_M, 1 - RECESSION_PROBABILITY)):
        firm_value = state_flow + project_flow
        debt += probability * min(firm_value, FACE_DEBT_M)
        equity += probability * max(firm_value - FACE_DEBT_M, 0.0)
    return equity, debt


def underinvestment() -> None:
    """Print the shareholders' expected net gain from the project of T.12."""
    equity_before, debt_before = expected_claims(0.0)
    equity_after, debt_after = expected_claims(PROJECT_FLOW_M)
    equity_change = equity_after - equity_before
    print(f"T.12 equity {equity_before:.1f}->{equity_after:.1f} change={equity_change:.1f} "
          f"net of cost={equity_change - PROJECT_COST_M:.1f}")
    print(f"     debt {debt_before:.1f}->{debt_after:.1f} change={debt_after - debt_before:.1f}")
    print(f"     firm NPV={PROJECT_FLOW_M - PROJECT_COST_M:.1f}")


def stepped_swap() -> None:
    """Print the extra fixed payments of the step-up swap of T.15 over the plain one."""
    annual_changes = [(rate - PLAIN_RATE) * NOTIONAL_M for rate in PHASE_RATES]
    phase_totals = [change * length for change, length in zip(annual_changes, PHASE_YEARS)]
    print("T.15 per year=" + " ".join(f"{change:+.2f}M" for change in annual_changes))
    print("     per phase=" + " ".join(f"{total:+.2f}M" for total in phase_totals)
          + f" extra cost={sum(phase_totals) * EUROS_PER_MILLION:+,.0f}")
    print(f"     one year per phase={sum(annual_changes) * EUROS_PER_MILLION:+,.0f}")
    print(f"     first phase only={phase_totals[0] * EUROS_PER_MILLION:+,.0f}")


if __name__ == "__main__":
    dilution()
    loan_offers()
    covenant()
    interest_shield()
    fund_irr()
    zero_coupon()
    underinvestment()
    stepped_swap()
