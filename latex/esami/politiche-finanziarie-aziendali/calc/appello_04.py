"""Numbers of PFA practice paper 04, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

UNLEVERED_COST = 0.10
WACC_CORPORATE_TAX = 0.30
TARGET_WACC = 0.088

PRICE_CUM = 36.0
PRICE_EX = 33.0
DIVIDEND_TAX = 0.15
CAPITAL_GAIN_TAX = 0.32

CALL_STRIKE = 40.0
CALL_PREMIUM = 3.0
TARGET_NET_PAYOFF = 5.0

REVOLVING_LIMIT = 10_000_000
REVOLVING_DRAWN = 4_000_000
REVOLVING_RATE = 0.06
UNUSED_FEE = 0.005

UNLEVERED_VALUE_M = 200.0
LEVERED_VALUE_M = 212.0
PERPETUAL_DEBT_M = 80.0
TRADE_OFF_CORPORATE_TAX = 0.25

TAX_ROL_M = 15.0
DEDUCTIBLE_SHARE_OF_ROL = 0.30
EXISTING_INTEREST_M = 1.8
NEW_LOAN_M = 18.0
NEW_LOAN_RATE = 0.05

LAST_DIVIDEND = 2.0
PAYOUT_TARGET = 0.5
ADJUSTMENT_SPEED = 0.4
EARNINGS_PER_SHARE_PATH = (6.0, 5.0, 8.0)
STOPPED_AT_YEAR = 2

FUND_INVESTMENT_M = 6.0
FUND_STAKE = 0.30
EXIT_MULTIPLE = 5.0
HOLDING_PERIOD_YEARS = 4
TARGET_IRR = 0.25


def leverage_for_target_wacc() -> None:
    """Print the debt-to-value ratio that brings the WACC of T.1 to its target."""
    wacc_cut = 1 - TARGET_WACC / UNLEVERED_COST
    debt_to_value = wacc_cut / WACC_CORPORATE_TAX
    wacc_back = UNLEVERED_COST * (1 - WACC_CORPORATE_TAX * debt_to_value)
    debt_to_equity = debt_to_value / (1 - debt_to_value)
    print(f"T.1 D/V={debt_to_value:.1%} WACC back={wacc_back:.2%}")
    print(f"    tax omitted={wacc_cut:.1%} D/E={debt_to_equity:.1%} "
          f"(1-Tc) used={wacc_cut / (1 - WACC_CORPORATE_TAX):.1%}")


def dividend_from_price_drop() -> None:
    """Print the dividend behind the ex-date price drop of T.3."""
    drop = PRICE_CUM - PRICE_EX
    drop_per_euro = (1 - DIVIDEND_TAX) / (1 - CAPITAL_GAIN_TAX)
    dividend = drop / drop_per_euro
    print(f"T.3 drop={drop:.2f} ratio={drop_per_euro:.2f} dividend={dividend:.2f}")
    print(f"    no taxes={drop:.2f} inverted ratio={drop * drop_per_euro:.2f} "
          f"capital gain tax only={drop * (1 - CAPITAL_GAIN_TAX):.2f}")


def call_net_payoff(final_price: float) -> float:
    """Return the net payoff at expiry of the call of T.4."""
    return max(final_price - CALL_STRIKE, 0.0) - CALL_PREMIUM


def quote_for_call_payoff() -> None:
    """Print the final quote that gives the target net payoff of T.4."""
    quote = CALL_STRIKE + CALL_PREMIUM + TARGET_NET_PAYOFF
    premium_omitted = CALL_STRIKE + TARGET_NET_PAYOFF
    premium_subtracted = CALL_STRIKE + TARGET_NET_PAYOFF - CALL_PREMIUM
    put_quote = CALL_STRIKE - CALL_PREMIUM - TARGET_NET_PAYOFF
    put_payoff = max(CALL_STRIKE - put_quote, 0.0) - CALL_PREMIUM
    print(f"T.4 quote={quote:.0f} payoff={call_net_payoff(quote):.0f}")
    for label, wrong_quote in (("premium omitted", premium_omitted),
                               ("premium subtracted", premium_subtracted),
                               ("put formula", put_quote)):
        print(f"    {label}={wrong_quote:.0f} call payoff={call_net_payoff(wrong_quote):.0f}")
    print(f"    put payoff at {put_quote:.0f}={put_payoff:.0f}")


def revolving_cost() -> None:
    """Print the yearly cost of the revolving line of T.6 over the drawn amount."""
    interest = REVOLVING_DRAWN * REVOLVING_RATE
    unused = REVOLVING_LIMIT - REVOLVING_DRAWN
    fee = unused * UNUSED_FEE
    total = interest + fee
    fee_on_limit = (interest + REVOLVING_LIMIT * UNUSED_FEE) / REVOLVING_DRAWN
    print(f"T.6 interest={interest:.0f} unused={unused} fee={fee:.0f} total={total:.0f} "
          f"cost={total / REVOLVING_DRAWN:.2%}")
    print(f"    interest only={interest / REVOLVING_DRAWN:.2%} fee on whole line="
          f"{fee_on_limit:.2%} over whole line={total / REVOLVING_LIMIT:.3%}")


def distress_cost_value() -> None:
    """Print the present value of distress costs implied by the firm values of T.9."""
    shield = TRADE_OFF_CORPORATE_TAX * PERPETUAL_DEBT_M
    distress = UNLEVERED_VALUE_M + shield - LEVERED_VALUE_M
    value_gain = LEVERED_VALUE_M - UNLEVERED_VALUE_M
    print(f"T.9 shield={shield:.0f} distress={distress:.0f} "
          f"V_L back={UNLEVERED_VALUE_M + shield - distress:.0f}")
    print(f"    shield omitted={value_gain:.0f} shield itself={shield:.0f} "
          f"sign flipped={value_gain + shield:.0f}")


def deduction_capacity_use() -> None:
    """Print how much of the 30% deduction capacity the interest of T.11 absorbs."""
    capacity = DEDUCTIBLE_SHARE_OF_ROL * TAX_ROL_M
    new_interest = NEW_LOAN_M * NEW_LOAN_RATE
    total = EXISTING_INTEREST_M + new_interest
    print(f"T.11 capacity={capacity:.1f} new interest={new_interest:.1f} total={total:.1f} "
          f"use={total / capacity:.0%}")
    print(f"     new loan only={new_interest / capacity:.0%} existing only="
          f"{EXISTING_INTEREST_M / capacity:.0%} over ROL={total / TAX_ROL_M:.0%}")


def lintner_step(previous_dividend: float, earnings_per_share: float) -> float:
    """Return the next dividend of the Lintner model used in T.13."""
    distance = PAYOUT_TARGET * earnings_per_share - previous_dividend
    return previous_dividend + ADJUSTMENT_SPEED * distance


def lintner_dividends() -> None:
    """Print the three-year dividend path of T.13 and the wrong alternatives."""
    path = [LAST_DIVIDEND]
    for earnings_per_share in EARNINGS_PER_SHARE_PATH:
        path.append(lintner_step(path[-1], earnings_per_share))
    last_earnings = EARNINGS_PER_SHARE_PATH[-1]
    targets = [PAYOUT_TARGET * earnings for earnings in EARNINGS_PER_SHARE_PATH]
    print("T.13 targets=" + " ".join(f"{target:.2f}" for target in targets))
    print("     path=" + " ".join(f"{dividend:.3f}" for dividend in path))
    print(f"     full adjustment={PAYOUT_TARGET * last_earnings:.2f} "
          f"one step only={lintner_step(LAST_DIVIDEND, last_earnings):.2f} "
          f"stopped at year {STOPPED_AT_YEAR}={path[STOPPED_AT_YEAR]:.2f}")


def minimum_exit_ebitda() -> None:
    """Print the exit EBITDA that just delivers the target IRR of T.14."""
    required = FUND_INVESTMENT_M * (1 + TARGET_IRR) ** HOLDING_PERIOD_YEARS
    proceeds_per_ebitda = EXIT_MULTIPLE * FUND_STAKE
    ebitda = required / proceeds_per_ebitda
    growth = ebitda * proceeds_per_ebitda / FUND_INVESTMENT_M
    irr_back = growth ** (1 / HOLDING_PERIOD_YEARS) - 1
    simple = FUND_INVESTMENT_M * (1 + TARGET_IRR * HOLDING_PERIOD_YEARS)
    print(f"T.14 required={required:.3f} EBITDA={ebitda:.2f} IRR back={irr_back:.2%}")
    print(f"     simple interest={simple / proceeds_per_ebitda:.2f} "
          f"stake omitted={required / EXIT_MULTIPLE:.2f} "
          f"return omitted={FUND_INVESTMENT_M / proceeds_per_ebitda:.2f}")


if __name__ == "__main__":
    leverage_for_target_wacc()
    dividend_from_price_drop()
    quote_for_call_payoff()
    revolving_cost()
    distress_cost_value()
    deduction_capacity_use()
    lintner_dividends()
    minimum_exit_ebitda()
