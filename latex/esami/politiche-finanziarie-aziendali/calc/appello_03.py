"""Numbers of PFA practice paper 03, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

DEBT_MARKET_M = 40.0
EQUITY_MARKET_M = 60.0
DEBT_COST = 0.055
EQUITY_COST = 0.13
PROJECT_OUTLAY_M = 20.0
PROJECT_FLOW_M = 2.4

GAIN_RETURN = 0.13
GAIN_TAX = 0.20
DIVIDEND_TAX = 0.35

CORPORATE_TAX = 0.24
INTEREST_TAX = 0.45
EQUITY_TAX = 0.12

NET_DEBT_M = 21.0
EBITDA_LAST_M = 14.0
EBITDA_STEADY_M = 19.0
COVENANT_MAX = 3.5

OFFERED_SHARES_M = 8.0
OFFER_PRICE = 12.0
GREENSHOE_MAX = 0.15
UNDERWRITING_SPREAD = 0.07

RIGHTS_PER_SHARE = 4
CUM_PRICE = 24.0
RIGHT_VALUE = 1.80

FUND_OUTLAY_M = 5.0
FUND_STAKE = 0.30
EXIT_EBITDA_M = 8.0
PLAN_MULTIPLE = 6
PLAN_HOLDING = 4
REVISED_MULTIPLE = 5
REVISED_HOLDING = 5

FACE_DEBT_M = 60.0
PRUDENT_FIRM_M = (80.0, 100.0)
RISKY_FIRM_M = (30.0, 160.0)


def npv_at(rate: float) -> float:
    """Return the NPV of the perpetual project of T.1 discounted at the given rate."""
    return PROJECT_FLOW_M / rate - PROJECT_OUTLAY_M


def project_npv() -> None:
    """Print the WACC and NPV of T.1, with the values behind the wrong options."""
    debt_weight = DEBT_MARKET_M / (DEBT_MARKET_M + EQUITY_MARKET_M)
    wacc = debt_weight * DEBT_COST + (1 - debt_weight) * EQUITY_COST
    swapped_wacc = (1 - debt_weight) * DEBT_COST + debt_weight * EQUITY_COST
    print(f"T.1 D/V={debt_weight:.2f} WACC={wacc:.2%} PV={PROJECT_FLOW_M / wacc:.2f} "
          f"NPV={npv_at(wacc):.2f}")
    print(f"    at cost of equity: PV={PROJECT_FLOW_M / EQUITY_COST:.2f} "
          f"NPV={npv_at(EQUITY_COST):.2f}")
    print(f"    swapped weights: WACC={swapped_wacc:.2%} "
          f"PV={PROJECT_FLOW_M / swapped_wacc:.2f} NPV={npv_at(swapped_wacc):.2f}")
    print(f"    outlay forgotten: {PROJECT_FLOW_M / wacc:.2f}")


def dividend_gross_up() -> None:
    """Print the gross dividend yield of T.2 that matches the net capital gain."""
    net_gain = GAIN_RETURN * (1 - GAIN_TAX)
    gross_dividend = net_gain / (1 - DIVIDEND_TAX)
    swapped_rates = GAIN_RETURN * (1 - DIVIDEND_TAX) / (1 - GAIN_TAX)
    print(f"T.2 net={net_gain:.2%} gross dividend={gross_dividend:.2%}")
    print(f"    gain tax ignored={GAIN_RETURN / (1 - DIVIDEND_TAX):.2%} "
          f"rates swapped={swapped_rates:.2%}")


def relative_advantage(interest_tax: float, equity_tax: float) -> float:
    """Return Miller's RTAD for the corporate rate of T.5 and two personal rates."""
    return (1 - interest_tax) / ((1 - CORPORATE_TAX) * (1 - equity_tax))


def debt_advantage_index() -> None:
    """Print the RTAD of T.5 and the indices behind the wrong options."""
    advantage_index = relative_advantage(INTEREST_TAX, EQUITY_TAX)
    print(f"T.5 numerator={1 - INTEREST_TAX:.2f} "
          f"denominator={(1 - CORPORATE_TAX) * (1 - EQUITY_TAX):.4f} "
          f"RTAD={advantage_index:.2f}")
    print(f"    ratio inverted={1 / advantage_index:.2f} "
          f"personal rates swapped={relative_advantage(EQUITY_TAX, INTEREST_TAX):.2f} "
          f"equity tax omitted={relative_advantage(INTEREST_TAX, 0.0):.2f}")


def covenant_capacity() -> None:
    """Print the largest new debt of T.6 allowed by the covenant at closing."""
    debt_limit = COVENANT_MAX * EBITDA_LAST_M
    extra_debt = debt_limit - NET_DEBT_M
    print(f"T.6 debt limit={debt_limit:.1f} extra={extra_debt:.1f} "
          f"leverage={(NET_DEBT_M + extra_debt) / EBITDA_LAST_M:.2f}x")
    print(f"    on steady EBITDA: {COVENANT_MAX * EBITDA_STEADY_M - NET_DEBT_M:.1f} "
          f"existing debt added: {debt_limit + NET_DEBT_M:.1f}")


def greenshoe() -> None:
    """Print total shares and gross proceeds of T.8 under each reading of the option."""
    placements = {
        "full greenshoe": OFFERED_SHARES_M * (1 + GREENSHOE_MAX),
        "greenshoe ignored": OFFERED_SHARES_M,
        "spread used as size": OFFERED_SHARES_M * (1 + UNDERWRITING_SPREAD),
        "share of the total": OFFERED_SHARES_M / (1 - GREENSHOE_MAX),
    }
    for reading, shares in placements.items():
        print(f"T.8 {reading}: shares={shares:.2f}M proceeds={shares * OFFER_PRICE:.1f}M")


def subscription_price() -> None:
    """Print the subscription price of T.11 and check it through the ex-rights price."""
    issue_price = CUM_PRICE - RIGHT_VALUE * (RIGHTS_PER_SHARE + 1)
    theoretical = (RIGHTS_PER_SHARE * CUM_PRICE + issue_price) / (RIGHTS_PER_SHARE + 1)
    print(f"T.11 price={issue_price:.2f} theoretical ex price={theoretical:.2f} "
          f"right={CUM_PRICE - theoretical:.2f}")
    print(f"     plus one forgotten={CUM_PRICE - RIGHT_VALUE * RIGHTS_PER_SHARE:.2f} "
          f"ex price={CUM_PRICE - RIGHT_VALUE:.2f} "
          f"discount={RIGHT_VALUE * (RIGHTS_PER_SHARE + 1):.2f}")


def exit_irr(multiple: int, holding: int) -> float:
    """Return the fund's IRR of T.13 for an exit multiple and a holding period."""
    stake_value = EXIT_EBITDA_M * multiple * FUND_STAKE
    return (stake_value / FUND_OUTLAY_M) ** (1 / holding) - 1


def fund_return() -> None:
    """Print the revised IRR of T.13 and the rates behind the wrong options."""
    stake_value = EXIT_EBITDA_M * REVISED_MULTIPLE * FUND_STAKE
    simple_rate = (stake_value / FUND_OUTLAY_M - 1) / REVISED_HOLDING
    print(f"T.13 W={stake_value:.1f}M IRR={exit_irr(REVISED_MULTIPLE, REVISED_HOLDING):.2%}")
    print(f"     old horizon={exit_irr(REVISED_MULTIPLE, PLAN_HOLDING):.2%} "
          f"old multiple={exit_irr(PLAN_MULTIPLE, REVISED_HOLDING):.2%} "
          f"simple return={simple_rate:.2%}")
    plan_value = EXIT_EBITDA_M * PLAN_MULTIPLE * FUND_STAKE
    print(f"     plan W={plan_value:.1f}M plan IRR={exit_irr(PLAN_MULTIPLE, PLAN_HOLDING):.2%}")


def equal_value_probability(prudent: tuple, risky: tuple) -> float:
    """Return the good-state probability equating two (bad, good) expected payoffs."""
    risky_spread = risky[1] - risky[0]
    prudent_spread = prudent[1] - prudent[0]
    return (prudent[0] - risky[0]) / (risky_spread - prudent_spread)


def risk_shifting_threshold() -> None:
    """Print the probability of T.15 above which shareholders take the risky project."""
    prudent = tuple(max(firm - FACE_DEBT_M, 0.0) for firm in PRUDENT_FIRM_M)
    risky = tuple(max(firm - FACE_DEBT_M, 0.0) for firm in RISKY_FIRM_M)
    threshold = equal_value_probability(prudent, risky)
    print(f"T.15 equity prudent={prudent} risky={risky} p={threshold:.1%}")
    print(f"     firm values instead of equity: "
          f"p={equal_value_probability(PRUDENT_FIRM_M, RISKY_FIRM_M):.1%}")
    print(f"     prudent good / risky good={prudent[1] / risky[1]:.1%} "
          f"prudent bad / risky good={prudent[0] / risky[1]:.1%}")
    prudent_firm = PRUDENT_FIRM_M[0] + threshold * (PRUDENT_FIRM_M[1] - PRUDENT_FIRM_M[0])
    risky_firm = RISKY_FIRM_M[0] + threshold * (RISKY_FIRM_M[1] - RISKY_FIRM_M[0])
    print(f"     firm value at p: prudent={prudent_firm:.1f} risky={risky_firm:.1f}")


if __name__ == "__main__":
    project_npv()
    dividend_gross_up()
    debt_advantage_index()
    covenant_capacity()
    greenshoe()
    subscription_price()
    fund_return()
    risk_shifting_threshold()
