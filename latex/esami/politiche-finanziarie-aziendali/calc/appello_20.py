"""Numbers of PFA practice paper 20, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

UNLEVERED_VALUE_M = 138.0
ACQUISITION_TAX = 0.24
ACQUISITION_EBITDA_M = 16.0
SENIOR_EBITDA_MULTIPLE = 2.0
ACQUISITION_DEBT_TO_EQUITY = 0.5

PRICE_CUM = 30.0
PRICE_EX = 28.25
DIVIDEND = 2.0
CAPITAL_GAIN_TAX = 0.20

LINTNER_PREVIOUS_DIVIDEND_COEFFICIENT = -0.40
LINTNER_EPS_COEFFICIENT = 0.14

BOND_FACE = 1000.0
BOND_COUPON_RATE = 0.08
BOND_YIELD = 0.12
BOND_YEARS = 3

RAISED_CAPITAL_M = 240.0
ISSUE_PRICE = 4.0
CUM_RIGHTS_PRICE = 6.0
NEW_PER_OLD = 3 / 8

SHARES_SOLD_M = 8.0
UNDERWRITER_PRICE = 11.16
OFFER_PRICE = 12.0
FIRST_DAY_CLOSE = 15.0

SHIELD_DEBT_M = 74.0
IRES = 0.24
INTEREST_TAX = 0.26
EFFECTIVE_EQUITY_TAX = 0.15

FCFO_M = 22.0
UNLEVERED_COST = 0.11
DEBT_COST = 0.06
FIRM_TAX = 0.24
DEBT_TO_EQUITY_BEFORE = 0.5
DEBT_TO_EQUITY_AFTER = 1.0


def debt_at_target_leverage(tax_rate: float) -> float:
    """Return the perpetual debt that sets post-deal D/E to the target, V_L = V_U + T D."""
    value_per_debt = 1 + 1 / ACQUISITION_DEBT_TO_EQUITY
    return UNLEVERED_VALUE_M / (value_per_debt - tax_rate)


def mezzanine_need() -> None:
    """Print the mezzanine debt of T.1 and the values behind the wrong options."""
    senior = SENIOR_EBITDA_MULTIPLE * ACQUISITION_EBITDA_M
    total_debt = debt_at_target_leverage(ACQUISITION_TAX)
    levered_value = UNLEVERED_VALUE_M + ACQUISITION_TAX * total_debt
    equity = levered_value - total_debt
    print(f"T.1 D={total_debt:.1f} senior={senior:.1f} mezzanine={total_debt - senior:.1f}")
    print(f"    V_L={levered_value:.1f} E={equity:.1f} D/E={total_debt / equity:.2f}")
    pre_money_debt = ACQUISITION_DEBT_TO_EQUITY * UNLEVERED_VALUE_M
    pre_money_equity = UNLEVERED_VALUE_M - (1 - ACQUISITION_TAX) * pre_money_debt
    print(f"    pre-money debt={pre_money_debt:.1f} mezzanine={pre_money_debt - senior:.1f} "
          f"closing D/E={pre_money_debt / pre_money_equity:.2f}")
    unshielded_debt = debt_at_target_leverage(0.0)
    print(f"    shield forgotten debt={unshielded_debt:.1f} "
          f"mezzanine={unshielded_debt - senior:.1f}")
    print(f"    senior not subtracted={total_debt:.1f}")


def implied_dividend_tax() -> None:
    """Print the dividend tax rate implied by the ex-dividend price drop of T.3."""
    price_drop = PRICE_CUM - PRICE_EX
    drop_per_dividend = price_drop / DIVIDEND
    implied_tax = 1 - (1 - CAPITAL_GAIN_TAX) * drop_per_dividend
    print(f"T.3 drop={price_drop:.2f} drop/div={drop_per_dividend:.3f} t_o={implied_tax:.1%}")
    inverted_tax = 1 - (1 - CAPITAL_GAIN_TAX) / drop_per_dividend
    print(f"    ratio inverted={inverted_tax:.1%} "
          f"capital gain tax forgotten={1 - drop_per_dividend:.1%}")
    print(f"    rates added={CAPITAL_GAIN_TAX + (1 - drop_per_dividend):.1%}")


def lintner_coefficients() -> None:
    """Print adjustment speed and target payout read from the regression of T.5."""
    speed = -LINTNER_PREVIOUS_DIVIDEND_COEFFICIENT
    payout = LINTNER_EPS_COEFFICIENT / speed
    print(f"T.5 speed={speed:.2f} payout={payout:.1%}")
    print(f"    EPS coefficient read as payout={LINTNER_EPS_COEFFICIENT:.1%}")
    complement_speed = 1 + LINTNER_PREVIOUS_DIVIDEND_COEFFICIENT
    print(f"    speed=1+beta1={complement_speed:.2f} "
          f"payout={LINTNER_EPS_COEFFICIENT / complement_speed:.1%}")
    print(f"    swapped speed={LINTNER_EPS_COEFFICIENT:.2f} payout={speed:.1%}")


def bond_duration() -> None:
    """Print price and duration of the three-year coupon bond of T.7."""
    coupon = BOND_COUPON_RATE * BOND_FACE
    flows = [coupon] * (BOND_YEARS - 1) + [coupon + BOND_FACE]
    present_values = [flow / (1 + BOND_YIELD) ** year for year, flow in enumerate(flows, 1)]
    price = sum(present_values)
    weighted_sum = sum(year * value for year, value in enumerate(present_values, 1))
    duration = weighted_sum / price
    print("T.7 pv=" + " ".join(f"{value:.2f}" for value in present_values))
    print(f"    price={price:.2f} sum t*pv={weighted_sum:.2f} duration={duration:.2f}")
    print(f"    modified={duration / (1 + BOND_YIELD):.2f} "
          f"divided by face={weighted_sum / BOND_FACE:.2f} maturity={BOND_YEARS:.2f}")


def share_counts(subscription_price: float, new_per_old: float) -> tuple[float, float]:
    """Return new and old shares, in millions, for the capital raised at a given price."""
    new_shares = RAISED_CAPITAL_M / subscription_price
    return new_shares, new_shares / new_per_old


def rights_issue() -> None:
    """Print share counts and theoretical capitalisation of the rights issue of T.8."""
    new_shares, old_shares = share_counts(ISSUE_PRICE, NEW_PER_OLD)
    total_shares = new_shares + old_shares
    capitalisation = old_shares * CUM_RIGHTS_PRICE + RAISED_CAPITAL_M
    print(f"T.8 new={new_shares:.1f}M old={old_shares:.1f}M total={total_shares:.1f}M")
    print(f"    P_TO={capitalisation / total_shares:.4f} capitalisation={capitalisation:.0f}M")
    print(f"    all shares at cum price={total_shares * CUM_RIGHTS_PRICE:.0f}M")
    inverted_old = new_shares * NEW_PER_OLD
    inverted_value = inverted_old * CUM_RIGHTS_PRICE + RAISED_CAPITAL_M
    print(f"    ratio inverted old={inverted_old:.1f}M capitalisation={inverted_value:.0f}M")
    cum_new, cum_old = share_counts(CUM_RIGHTS_PRICE, NEW_PER_OLD)
    cum_value = cum_old * CUM_RIGHTS_PRICE + RAISED_CAPITAL_M
    print(f"    issued at cum price new={cum_new:.1f}M old={cum_old:.1f}M "
          f"capitalisation={cum_value:.0f}M")


def money_on_the_table() -> None:
    """Print the money left on the table of T.10 and the values behind the wrong options."""
    money_left = SHARES_SOLD_M * (FIRST_DAY_CLOSE - OFFER_PRICE)
    first_day_return = FIRST_DAY_CLOSE / OFFER_PRICE - 1
    issuer_proceeds = SHARES_SOLD_M * UNDERWRITER_PRICE
    from_underwriter_price = SHARES_SOLD_M * (FIRST_DAY_CLOSE - UNDERWRITER_PRICE)
    spread = SHARES_SOLD_M * (OFFER_PRICE - UNDERWRITER_PRICE)
    print(f"T.10 left={money_left:.1f}M first-day return={first_day_return:.1%}")
    print(f"     from underwriter price={from_underwriter_price:.1f}M spread={spread:.1f}M")
    print(f"     issuer proceeds={issuer_proceeds:.2f}M "
          f"times return={issuer_proceeds * first_day_return:.1f}M")


def debt_advantage(equity_tax: float) -> float:
    """Return the value one unit of perpetual debt adds after personal taxes."""
    return 1 - (1 - IRES) * (1 - equity_tax) / (1 - INTEREST_TAX)


def deferral_loss() -> None:
    """Print the value lost when the effective equity tax replaces the nominal one (T.12)."""
    nominal_gain = debt_advantage(INTEREST_TAX) * SHIELD_DEBT_M
    effective_gain = debt_advantage(EFFECTIVE_EQUITY_TAX) * SHIELD_DEBT_M
    print(f"T.12 nominal advantage={debt_advantage(INTEREST_TAX):.2%} "
          f"effective advantage={debt_advantage(EFFECTIVE_EQUITY_TAX):.2%}")
    print(f"     nominal={nominal_gain:.2f} effective={effective_gain:.2f} "
          f"lost={nominal_gain - effective_gain:.2f}")
    rate_gap = INTEREST_TAX - EFFECTIVE_EQUITY_TAX
    print(f"     rate gap times debt={rate_gap * SHIELD_DEBT_M:.2f}")


def wacc_value(debt_to_equity: float, equity_cost_tax: float, debt_cost_tax: float) -> float:
    """Return FCFO/WACC, with the given tax rates applied inside R_E and on R_D."""
    spread = UNLEVERED_COST - DEBT_COST
    equity_cost = UNLEVERED_COST + debt_to_equity * (1 - equity_cost_tax) * spread
    debt_weight = debt_to_equity / (1 + debt_to_equity)
    net_debt_cost = DEBT_COST * (1 - debt_cost_tax)
    wacc = (1 - debt_weight) * equity_cost + debt_weight * net_debt_cost
    print(f"     D/E={debt_to_equity} R_E={equity_cost:.2%} WACC={wacc:.2%} "
          f"V={FCFO_M / wacc:.2f}")
    return FCFO_M / wacc


def value_gain(equity_cost_tax: float, debt_cost_tax: float) -> tuple[float, float]:
    """Return the value after the leverage change and the gain over the value before it."""
    before = wacc_value(DEBT_TO_EQUITY_BEFORE, equity_cost_tax, debt_cost_tax)
    after = wacc_value(DEBT_TO_EQUITY_AFTER, equity_cost_tax, debt_cost_tax)
    print(f"     gain={after - before:.2f}")
    return after, after - before


def leverage_gain() -> None:
    """Print the value gain of T.14 and the values behind the wrong options."""
    print("T.14 correct")
    value_after, _ = value_gain(FIRM_TAX, FIRM_TAX)
    print("     debt cost taken gross of tax in the WACC")
    value_gain(FIRM_TAX, 0.0)
    print("     R_E without the tax factor")
    value_gain(0.0, FIRM_TAX)
    unlevered = FCFO_M / UNLEVERED_COST
    print(f"     unlevered={unlevered:.2f} gain over unlevered={value_after - unlevered:.2f}")


if __name__ == "__main__":
    mezzanine_need()
    implied_dividend_tax()
    lintner_coefficients()
    bond_duration()
    rights_issue()
    money_on_the_table()
    deferral_loss()
    leverage_gain()
