"""Numbers of PFA practice paper 06, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

EUROS_PER_MILLION = 1_000_000

BOND_NOMINAL_EUR = 4_000_000
BOND_COUPON_RATE = 0.06
SWAP_FIXED_RATE = 0.05
BOT_RATE = 0.058
SWAP_SPREAD = 0.004
PAYMENTS_PER_YEAR = 2

UNLEVERED_COST = 0.11
DEBT_COST = 0.05
CORPORATE_TAX = 0.24
DEBT_TO_EQUITY = 1.5

TOTAL_SHARES = 12_000_000
HOLDER_SHARES = 1_200_000
OLD_PER_NEW_SHARE = 3
CUM_PRICE_EUR = 9.0
ISSUE_PRICE_EUR = 5.0
EXERCISED_FRACTION = 0.5

PREVIOUS_REVENUE_M = 50.0
REVENUE_GROWTH = 0.20
EBITDA_MARGIN = 0.20
DEPRECIATION_M = 3.0
CAPEX_M = 4.0
PROFIT_TAX = 0.30
PREVIOUS_NWC_RATIO = 0.10
NEXT_NWC_RATIO = 0.12

TARGET_EBITDA_M = 8.0
EV_EBITDA_MULTIPLE = 7.0
TARGET_DEBT_M = 20.0
TARGET_NET_INCOME_M = 3.5
PRICE_EARNINGS_MULTIPLE = 14.0
EV_METHOD_WEIGHT = 0.6

ARBITRAGE_EQUITY_M = 45.0
ARBITRAGE_DEBT_M = 30.0
ARBITRAGE_DEBT_RATE = 0.06
ARBITRAGE_EBIT_M = 9.0
ARBITRAGE_STAKE = 0.02

CASH_EUR = 840_000
MONTHLY_COSTS_EUR = 95_000
SUBSCRIBERS = 1_400
MONTHLY_FEE_EUR = 25

PERPETUAL_DEBT_M = 35.0
IRES = 0.24
EXCLUDED_DIVIDEND_SHARE = 0.95


def hedged_bond_flow() -> None:
    """Print the half-year net flow of the bond plus swap of T.1."""
    coupon = BOND_NOMINAL_EUR * BOND_COUPON_RATE / PAYMENTS_PER_YEAR
    fixed_leg = BOND_NOMINAL_EUR * SWAP_FIXED_RATE / PAYMENTS_PER_YEAR
    floating_rate = BOT_RATE + SWAP_SPREAD
    floating_leg = BOND_NOMINAL_EUR * floating_rate / PAYMENTS_PER_YEAR
    print(f"T.1 coupon={coupon:.0f} fixed={fixed_leg:.0f} floating={floating_leg:.0f} "
          f"net={coupon - fixed_leg + floating_leg:.0f}")
    no_spread_leg = BOND_NOMINAL_EUR * BOT_RATE / PAYMENTS_PER_YEAR
    print(f"    legs reversed={coupon + fixed_leg - floating_leg:.0f} "
          f"floating not halved={coupon - fixed_leg + BOND_NOMINAL_EUR * floating_rate:.0f} "
          f"no spread={coupon - fixed_leg + no_spread_leg:.0f}")


def weighted_cost(equity_weight: float, equity_cost: float, debt_cost: float) -> float:
    """Return the average cost of capital for a given equity weight."""
    return equity_weight * equity_cost + (1 - equity_weight) * debt_cost


def levered_wacc() -> None:
    """Print R_E, weights and WACC with taxes of T.2 and the wrong alternatives."""
    spread = UNLEVERED_COST - DEBT_COST
    equity_cost = UNLEVERED_COST + DEBT_TO_EQUITY * (1 - CORPORATE_TAX) * spread
    equity_weight = 1 / (1 + DEBT_TO_EQUITY)
    after_tax_debt_cost = DEBT_COST * (1 - CORPORATE_TAX)
    wacc = weighted_cost(equity_weight, equity_cost, after_tax_debt_cost)
    closed_form = UNLEVERED_COST * (1 - CORPORATE_TAX * (1 - equity_weight))
    print(f"T.2 R_E={equity_cost:.2%} E/V={equity_weight:.2f} D/V={1 - equity_weight:.2f} "
          f"net R_D={after_tax_debt_cost:.2%} WACC={wacc:.2%} check={closed_form:.2%}")
    swapped = weighted_cost(1 - equity_weight, equity_cost, after_tax_debt_cost)
    gross = weighted_cost(equity_weight, equity_cost, DEBT_COST)
    ratio_as_weight = UNLEVERED_COST * (1 - CORPORATE_TAX * DEBT_TO_EQUITY)
    print(f"    weights swapped={swapped:.2%} gross debt={gross:.2%} "
          f"D/E used as D/V={ratio_as_weight:.2%}")


def rights_offer() -> None:
    """Print net cash and final stake of the holder who uses half the rights in T.4."""
    ex_price = (OLD_PER_NEW_SHARE * CUM_PRICE_EUR + ISSUE_PRICE_EUR) / (OLD_PER_NEW_SHARE + 1)
    right_value = CUM_PRICE_EUR - ex_price
    exercised = HOLDER_SHARES * EXERCISED_FRACTION
    new_shares = exercised / OLD_PER_NEW_SHARE
    subscription = new_shares * ISSUE_PRICE_EUR
    sale = (HOLDER_SHARES - exercised) * right_value
    total_after = TOTAL_SHARES * (1 + 1 / OLD_PER_NEW_SHARE)
    stake = (HOLDER_SHARES + new_shares) / total_after
    print(f"T.4 P_TO={ex_price:.2f} d={right_value:.2f} new shares={new_shares:.0f} "
          f"paid={subscription:.0f} sale={sale:.0f} net outlay={subscription - sale:.0f}")
    print(f"    shares after={total_after:.0f} stake={stake:.2%} "
          f"stake before={HOLDER_SHARES / TOTAL_SHARES:.2%} "
          f"stake if nothing={HOLDER_SHARES / total_after:.2%}")


def free_cash_flow(ebit: float, nwc_change: float) -> float:
    """Return the operating free cash flow of T.5 from EBIT and the NWC change, in millions."""
    return ebit * (1 - PROFIT_TAX) + DEPRECIATION_M - CAPEX_M - nwc_change


def operating_cash_flow() -> None:
    """Print the FCFO of the plan year of T.5 and the wrong alternatives."""
    next_revenue = PREVIOUS_REVENUE_M * (1 + REVENUE_GROWTH)
    ebitda = next_revenue * EBITDA_MARGIN
    ebit = ebitda - DEPRECIATION_M
    previous_nwc = PREVIOUS_REVENUE_M * PREVIOUS_NWC_RATIO
    next_nwc = next_revenue * NEXT_NWC_RATIO
    nwc_change = next_nwc - previous_nwc
    print(f"T.5 revenue={next_revenue:.1f} EBITDA={ebitda:.1f} EBIT={ebit:.1f} "
          f"tax={ebit * PROFIT_TAX:.2f} NWC {previous_nwc:.1f}->{next_nwc:.1f} "
          f"change={nwc_change:.1f} FCFO={free_cash_flow(ebit, nwc_change):.1f}")
    tax_on_ebitda = ebitda * (1 - PROFIT_TAX) - CAPEX_M - nwc_change
    nwc_change_at_previous_ratio = PREVIOUS_NWC_RATIO * (next_revenue - PREVIOUS_REVENUE_M)
    print(f"    tax on EBITDA={tax_on_ebitda:.1f} "
          f"ratio unchanged={free_cash_flow(ebit, nwc_change_at_previous_ratio):.1f} "
          f"NWC sign reversed={free_cash_flow(ebit, -nwc_change):.1f}")


def blended_equity(ev_side: float, earnings_side: float, ev_weight: float) -> float:
    """Return the weighted average of two equity estimates, in millions."""
    return ev_weight * ev_side + (1 - ev_weight) * earnings_side


def multiples_valuation() -> None:
    """Print the two equity estimates of T.7, their weighted mean and the wrong ones."""
    enterprise_value = TARGET_EBITDA_M * EV_EBITDA_MULTIPLE
    from_enterprise = enterprise_value - TARGET_DEBT_M
    from_earnings = TARGET_NET_INCOME_M * PRICE_EARNINGS_MULTIPLE
    mean = blended_equity(from_enterprise, from_earnings, EV_METHOD_WEIGHT)
    print(f"T.7 EV={enterprise_value:.1f} E(EV/EBITDA)={from_enterprise:.1f} "
          f"E(P/E)={from_earnings:.1f} weighted={mean:.1f}")
    no_debt = blended_equity(enterprise_value, from_earnings, EV_METHOD_WEIGHT)
    debt_twice = blended_equity(from_enterprise, from_earnings - TARGET_DEBT_M, EV_METHOD_WEIGHT)
    swapped = blended_equity(from_enterprise, from_earnings, 1 - EV_METHOD_WEIGHT)
    print(f"    debt not subtracted={no_debt:.1f} debt from P/E too={debt_twice:.1f} "
          f"weights swapped={swapped:.1f}")


def arbitrage_purchase() -> None:
    """Print cost and yearly income of the 2% purchase of T.10, in euros."""
    interest_m = ARBITRAGE_DEBT_RATE * ARBITRAGE_DEBT_M
    firm_value_m = ARBITRAGE_EQUITY_M + ARBITRAGE_DEBT_M
    cost = ARBITRAGE_STAKE * firm_value_m * EUROS_PER_MILLION
    dividends = ARBITRAGE_STAKE * (ARBITRAGE_EBIT_M - interest_m) * EUROS_PER_MILLION
    coupons = ARBITRAGE_STAKE * interest_m * EUROS_PER_MILLION
    print(f"T.10 interest={interest_m:.2f}M cost={cost:.0f} dividends={dividends:.0f} "
          f"coupons={coupons:.0f} income={dividends + coupons:.0f}")
    equity_only = ARBITRAGE_STAKE * ARBITRAGE_EQUITY_M * EUROS_PER_MILLION
    print(f"     equity only: cost={equity_only:.0f} income={dividends:.0f}")


def runway() -> None:
    """Print net monthly burn and runway of the start-up of T.12."""
    revenue = SUBSCRIBERS * MONTHLY_FEE_EUR
    burn = MONTHLY_COSTS_EUR - revenue
    print(f"T.12 MRR={revenue} burn={burn} runway={CASH_EUR / burn:.1f}")
    print(f"     revenue ignored={CASH_EUR / MONTHLY_COSTS_EUR:.1f} "
          f"cash on revenue={CASH_EUR / revenue:.1f} "
          f"revenue added to costs={CASH_EUR / (MONTHLY_COSTS_EUR + revenue):.1f}")


def corporate_investor_gain() -> None:
    """Print T_pe, the advantage and the value gain of the corporate investor of T.14."""
    taxable_share = 1 - EXCLUDED_DIVIDEND_SHARE
    equity_tax = taxable_share * IRES
    interest_tax = IRES
    advantage = 1 - (1 - IRES) * (1 - equity_tax) / (1 - interest_tax)
    print(f"T.14 T_pe={equity_tax:.1%} advantage={advantage:.1%} "
          f"gain={advantage * PERPETUAL_DEBT_M:.2f}M")
    print(f"     personal taxes ignored={IRES * PERPETUAL_DEBT_M:.2f}M "
          f"taxable share as T_pe={taxable_share * PERPETUAL_DEBT_M:.2f}M "
          f"rate difference={(IRES - equity_tax) * PERPETUAL_DEBT_M:.2f}M")


if __name__ == "__main__":
    hedged_bond_flow()
    levered_wacc()
    rights_offer()
    operating_cash_flow()
    multiples_valuation()
    arbitrage_purchase()
    runway()
    corporate_investor_gain()
