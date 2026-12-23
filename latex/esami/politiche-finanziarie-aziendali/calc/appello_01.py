"""Numbers of PFA practice paper 01, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

BUYBACK_SHARES_M = 24.0
BUYBACK_PRICE = 15.0
BUYBACK_NET_INCOME_M = 42.0
BUYBACK_CASH_M = 60.0

PRE_MONEY_M = 42.0
FUND_CAPITAL_M = 18.0

PROCEEDS_M = 140.0
SECURED_M = 60.0
UNSECURED_M = 55.0
SUBORDINATED_M = 40.0

CORPORATE_TAX = 0.25
EQUITY_TAX = 0.12

INVENTORY_M = (9.0, 11.5)
RECEIVABLES_M = (14.0, 17.0)
PAYABLES_M = (8.0, 10.0)

LOAN_M = 18.0
LOAN_YEARS = 3
LOAN_RATE = 0.07

IRES = 0.24
INTEREST_TAX = 0.26
TARGET_ADVANTAGE = 0.15

NET_DEBT_M = 45.0
EBITDA_CLOSING_M = 12.0
EBITDA_STEADY_M = 18.0
COVENANT_MAX = 3.6


def buyback() -> None:
    """Print shares left and earnings per share after the buyback of T.2."""
    bought = BUYBACK_CASH_M / BUYBACK_PRICE
    left = BUYBACK_SHARES_M - bought
    eps_before = BUYBACK_NET_INCOME_M / BUYBACK_SHARES_M
    print(f"T.2 bought={bought:.1f}M left={left:.1f}M eps={BUYBACK_NET_INCOME_M / left:.2f}")
    print(f"    market cap before={BUYBACK_SHARES_M * BUYBACK_PRICE:.0f}M "
          f"eps unchanged={eps_before:.2f}")
    added = BUYBACK_SHARES_M + bought
    print(f"    shares added: {added:.1f}M eps={BUYBACK_NET_INCOME_M / added:.2f}")
    cash_per_share = BUYBACK_CASH_M / BUYBACK_SHARES_M
    ex_price = BUYBACK_PRICE - cash_per_share
    left_ex = BUYBACK_SHARES_M - BUYBACK_CASH_M / ex_price
    print(f"    cash per share={cash_per_share:.2f} ex price={ex_price:.2f} "
          f"left={left_ex:.1f}M eps={BUYBACK_NET_INCOME_M / left_ex:.2f}")


def fund_stake() -> None:
    """Print the fund's stake after the capital increase of T.3."""
    post_money = PRE_MONEY_M + FUND_CAPITAL_M
    stake = FUND_CAPITAL_M / post_money
    print(f"T.3 post={post_money:.1f}M stake={stake:.1%} old={1 - stake:.1%}")
    print(f"    on pre-money={FUND_CAPITAL_M / PRE_MONEY_M:.1%}")
    double_counted = post_money + FUND_CAPITAL_M
    print(f"    capital counted twice: {double_counted:.0f}M "
          f"stake={FUND_CAPITAL_M / double_counted:.1%}")


def subordinated_recovery() -> None:
    """Print the recovery rate of subordinated creditors in the liquidation of T.5."""
    after_secured = PROCEEDS_M - min(PROCEEDS_M, SECURED_M)
    after_unsecured = after_secured - min(after_secured, UNSECURED_M)
    paid = min(after_unsecured, SUBORDINATED_M)
    rate = paid / SUBORDINATED_M
    print(f"T.5 after secured={after_secured:.0f} left for subordinated={after_unsecured:.0f} "
          f"recovery={rate:.1%} loss={1 - rate:.1%}")
    junior = UNSECURED_M + SUBORDINATED_M
    print(f"    ranked with unsecured: {junior:.0f} -> {after_secured / junior:.1%}")
    claims = SECURED_M + junior
    print(f"    all pro rata: {claims:.0f} -> {PROCEEDS_M / claims:.1%}")


def miller_equilibrium() -> None:
    """Print the interest tax rate that cancels the debt advantage in T.8."""
    kept_by_equity = (1 - CORPORATE_TAX) * (1 - EQUITY_TAX)
    interest_tax = 1 - kept_by_equity
    residual_advantage = 1 - kept_by_equity / (1 - interest_tax)
    print(f"T.8 (1-Tc)(1-Tpe)={kept_by_equity:.3f} Tp={interest_tax:.1%} "
          f"check={residual_advantage:.6f}")
    print(f"    sum={CORPORATE_TAX + EQUITY_TAX:.1%} product={kept_by_equity:.1%} "
          f"difference={CORPORATE_TAX - EQUITY_TAX:.1%}")


def working_capital() -> None:
    """Print the increase in operating working capital of T.9."""
    before = INVENTORY_M[0] + RECEIVABLES_M[0] - PAYABLES_M[0]
    after = INVENTORY_M[1] + RECEIVABLES_M[1] - PAYABLES_M[1]
    inventory_change, receivables_change, payables_change = (
        new - old for old, new in (INVENTORY_M, RECEIVABLES_M, PAYABLES_M)
    )
    payables_ignored = inventory_change + receivables_change
    print(f"T.9 before={before:.1f} after={after:.1f} increase={after - before:.1f}")
    print(f"    deltas inv={inventory_change:.1f} rec={receivables_change:.1f} "
          f"pay={payables_change:.1f}")
    print(f"    payables ignored={payables_ignored:.1f} "
          f"added={payables_ignored + payables_change:.1f} level={after:.1f}")


def discounted(flows: list[float], rate: float) -> tuple[list[float], float, float]:
    """Return present values, time-weighted sum and duration of yearly flows."""
    present_values = [flow / (1 + rate) ** year for year, flow in enumerate(flows, start=1)]
    weighted = sum(year * value for year, value in enumerate(present_values, start=1))
    return present_values, weighted, weighted / sum(present_values)


def loan_duration() -> None:
    """Print the duration of the amortising loan of T.11 and the wrong alternatives."""
    principal = LOAN_M / LOAN_YEARS
    flows = [principal + LOAN_RATE * (LOAN_M - principal * done) for done in range(LOAN_YEARS)]
    present_values, weighted, duration = discounted(flows, LOAN_RATE)
    print("T.11 flows=" + " ".join(f"{flow:.2f}" for flow in flows))
    print("     pv=" + " ".join(f"{value:.3f}" for value in present_values)
          + f" sum={sum(present_values):.3f}")
    print(f"     sum t*pv={weighted:.3f} duration={duration:.2f}")
    principal_only = sum(range(1, LOAN_YEARS + 1)) / LOAN_YEARS
    bullet = [LOAN_RATE * LOAN_M] * (LOAN_YEARS - 1) + [LOAN_M * (1 + LOAN_RATE)]
    _, _, bullet_duration = discounted(bullet, LOAN_RATE)
    print(f"     principal years only={principal_only:.2f} bullet={bullet_duration:.2f} "
          f"modified={duration / (1 + LOAN_RATE):.2f}")


def equity_tax_rate() -> None:
    """Print the effective equity tax rate of T.13 and check it against the advantage."""
    equity_tax = 1 - (1 - TARGET_ADVANTAGE) * (1 - INTEREST_TAX) / (1 - IRES)
    implied_advantage = 1 - (1 - IRES) * (1 - equity_tax) / (1 - INTEREST_TAX)
    inverted = 1 - (1 - IRES) * (1 - INTEREST_TAX) / (1 - TARGET_ADVANTAGE)
    at_equal_rates = 1 - (1 - IRES) * (1 - INTEREST_TAX) / (1 - INTEREST_TAX)
    print(f"T.13 1-Tpe={1 - equity_tax:.4f} Tpe={equity_tax:.1%} check={implied_advantage:.1%}")
    print(f"     inverted ratio={inverted:.1%} advantage as rate={TARGET_ADVANTAGE:.1%} "
          f"same rate={INTEREST_TAX:.1%} giving advantage={at_equal_rates:.1%}")


def covenant() -> None:
    """Print leverage and headroom at closing and at steady state for T.15."""
    closing = NET_DEBT_M / EBITDA_CLOSING_M
    steady = NET_DEBT_M / EBITDA_STEADY_M
    minimum = NET_DEBT_M / COVENANT_MAX
    print(f"T.15 closing={closing:.2f}x steady={steady:.2f}x min EBITDA={minimum:.2f}")
    print(f"     steady headroom={1 - minimum / EBITDA_STEADY_M:.1%} "
          f"excess over minimum={EBITDA_STEADY_M / minimum - 1:.1%}")
    print(f"     closing gap read as margin={1 - COVENANT_MAX / closing:.1%}")


if __name__ == "__main__":
    buyback()
    fund_stake()
    subordinated_recovery()
    miller_equilibrium()
    working_capital()
    loan_duration()
    equity_tax_rate()
    covenant()
