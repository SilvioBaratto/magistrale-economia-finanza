"""Numbers of PFA practice paper 07, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

UNLEVERED_COST = 0.09
DEBT_COST = 0.05
TARGET_EQUITY_COST = 0.15

ACQUISITION_FLOWS_M = (8.0, 10.0, 12.0)
ACQUISITION_RATE = 0.11
TERMINAL_GROWTH = 0.03

COMPANY_VALUE_M = 360.0
OLD_SHARES_M = 8.0
STOCK_DIVIDEND = 0.20
SPLIT_RATIO = 3

VALUE_UNLEVERED_M = 180.0
VALUE_LEVERED_M = 198.0
PERPETUAL_DEBT_M = 75.0

OFFERED_SHARES_M = 6.0
OFFER_PRICE = 25.0
UNDERWRITER_PRICE = 24.0
ADMIN_COSTS_M = 1.5

SWAP_LOAN_M = 10.0
EURIBOR_PATH = (0.020, 0.028, 0.039, 0.045)
LOAN_SPREAD = 0.012
SWAP_FIXED_RATE = 0.030

PLANT_FLOWS_M = (2.0, 3.0, 4.0, 5.0)
PLANT_WACC = 0.09
DEBT_DURATION_YEARS = 2.0

CUM_PRICE = 20.0
DIVIDEND_PER_SHARE = 1.50
EXPECTED_EX_PRICE = 19.0

EBITDA_M = 20.0
DEPRECIATION_M = 14.0
BANK_DEBT_M = 50.0
BANK_DEBT_RATE = 0.08


def present_values(flows: tuple[float, ...], rate: float) -> list[float]:
    """Return the present value of each end-of-year flow, the first one a year from now."""
    return [flow / (1 + rate) ** year for year, flow in enumerate(flows, start=1)]


def duration(flows: tuple[float, ...], rate: float) -> float:
    """Return the duration of yearly flows, each weighted by its present value."""
    discounted_flows = present_values(flows, rate)
    weighted = sum(year * amount for year, amount in enumerate(discounted_flows, start=1))
    return weighted / sum(discounted_flows)


def target_leverage() -> None:
    """Print the debt to equity ratio that yields the target cost of equity of T.2."""
    operating_spread = UNLEVERED_COST - DEBT_COST
    equity_premium = TARGET_EQUITY_COST - UNLEVERED_COST
    ratio = equity_premium / operating_spread
    equity_debt_gap = TARGET_EQUITY_COST - DEBT_COST
    print(f"T.2 D/E={ratio:.2f} R_E back={UNLEVERED_COST + ratio * operating_spread:.1%}")
    print(f"    D/V={equity_premium / equity_debt_gap:.2f} "
          f"spread taken as R_0={equity_premium / UNLEVERED_COST:.2f} "
          f"V/E={equity_debt_gap / operating_spread:.2f}")


def acquisition_value() -> None:
    """Print the unlevered value of the target of T.4 and the values of the usual slips."""
    discounted_flows = present_values(ACQUISITION_FLOWS_M, ACQUISITION_RATE)
    explicit = sum(discounted_flows)
    discount_factor = (1 + ACQUISITION_RATE) ** len(ACQUISITION_FLOWS_M)
    last_flow = ACQUISITION_FLOWS_M[-1]
    next_flow = last_flow * (1 + TERMINAL_GROWTH)
    terminal = next_flow / (ACQUISITION_RATE - TERMINAL_GROWTH)
    stale_terminal = last_flow / (ACQUISITION_RATE - TERMINAL_GROWTH)
    print("T.4 pv=" + " ".join(f"{amount:.3f}" for amount in discounted_flows))
    print(f"    explicit={explicit:.2f} next flow={next_flow:.2f} terminal={terminal:.2f} "
          f"pv terminal={terminal / discount_factor:.2f} "
          f"V_U={explicit + terminal / discount_factor:.1f}")
    print(f"    last flow in terminal={explicit + stale_terminal / discount_factor:.1f} "
          f"terminal not discounted={explicit + terminal:.1f} "
          f"one year too many={explicit + terminal / discount_factor / (1 + ACQUISITION_RATE):.1f}")


def price_after_issues() -> None:
    """Print the share price of T.6 after the stock dividend and then the split."""
    old_price = COMPANY_VALUE_M / OLD_SHARES_M
    shares_after_dividend = OLD_SHARES_M * (1 + STOCK_DIVIDEND)
    shares_after_split = shares_after_dividend * SPLIT_RATIO
    print(f"T.6 old price={old_price:.2f} shares={shares_after_dividend:.1f}M "
          f"then {shares_after_split:.1f}M price={COMPANY_VALUE_M / shares_after_split:.2f}")
    print(f"    percentage subtracted={old_price * (1 - STOCK_DIVIDEND) / SPLIT_RATIO:.2f} "
          f"split only={old_price / SPLIT_RATIO:.2f} "
          f"dividend only={old_price / (1 + STOCK_DIVIDEND):.2f}")


def implied_tax_rate() -> None:
    """Print the corporate tax rate implied by the two company values of T.8."""
    shield_value = VALUE_LEVERED_M - VALUE_UNLEVERED_M
    equity = VALUE_LEVERED_M - PERPETUAL_DEBT_M
    print(f"T.8 shield={shield_value:.0f}M Tc={shield_value / PERPETUAL_DEBT_M:.1%}")
    print(f"    over V_U={shield_value / VALUE_UNLEVERED_M:.1%} "
          f"over E={shield_value / equity:.1%} (E={equity:.0f}M) "
          f"D over V_U={PERPETUAL_DEBT_M / VALUE_UNLEVERED_M:.1%}")


def offering_proceeds() -> None:
    """Print net proceeds and direct cost ratio of the seasoned offering of T.9."""
    gross_proceeds = OFFERED_SHARES_M * OFFER_PRICE
    spread_total = OFFERED_SHARES_M * (OFFER_PRICE - UNDERWRITER_PRICE)
    costs_by_reading = {
        "correct": spread_total + ADMIN_COSTS_M,
        "admin ignored": spread_total,
        "spread ignored": ADMIN_COSTS_M,
        "spread taken twice": spread_total + spread_total + ADMIN_COSTS_M,
    }
    print(f"T.9 gross={gross_proceeds:.1f}M spread={spread_total:.1f}M")
    for reading, costs in costs_by_reading.items():
        print(f"    {reading}: costs={costs:.1f}M net={gross_proceeds - costs:.1f}M "
              f"ratio={costs / gross_proceeds:.1%}")


def swap_interest() -> None:
    """Print four-year interest of the floating loan of T.12, unhedged and swapped."""
    loan_years = len(EURIBOR_PATH)
    spread_total = loan_years * LOAN_SPREAD
    unhedged = SWAP_LOAN_M * (sum(EURIBOR_PATH) + spread_total)
    swapped = SWAP_LOAN_M * (loan_years * SWAP_FIXED_RATE + spread_total)
    print(f"T.12 sum euribor={sum(EURIBOR_PATH):.1%} unhedged={unhedged:.2f}M "
          f"swapped={swapped:.2f}M saved={unhedged - swapped:.2f}M "
          f"spread={SWAP_LOAN_M * spread_total:.2f}M")
    print(f"     no spread: unhedged={SWAP_LOAN_M * sum(EURIBOR_PATH):.2f}M "
          f"swapped={SWAP_LOAN_M * loan_years * SWAP_FIXED_RATE:.2f}M")
    print("     yearly unhedged=" + " ".join(
        f"{SWAP_LOAN_M * (euribor + LOAN_SPREAD):.2f}" for euribor in EURIBOR_PATH)
          + f" yearly swapped={SWAP_LOAN_M * (SWAP_FIXED_RATE + LOAN_SPREAD):.2f}")


def duration_gap() -> None:
    """Print the duration of the plant of T.13 and its gap against the debt."""
    discounted_flows = present_values(PLANT_FLOWS_M, PLANT_WACC)
    plant_duration = duration(PLANT_FLOWS_M, PLANT_WACC)
    undiscounted = duration(PLANT_FLOWS_M, rate=0.0)
    print("T.13 pv=" + " ".join(f"{amount:.3f}" for amount in discounted_flows)
          + f" sum={sum(discounted_flows):.3f} "
          f"sum t*pv={plant_duration * sum(discounted_flows):.3f}")
    print(f"     duration={plant_duration:.2f} "
          f"gap={plant_duration - DEBT_DURATION_YEARS:+.2f}")
    print(f"     undiscounted duration={undiscounted:.2f} "
          f"gap={undiscounted - DEBT_DURATION_YEARS:+.2f}")


def arbitrage_gain() -> None:
    """Print the theoretical ex-dividend price of T.14 and the riskless gain per share."""
    theoretical_ex_price = CUM_PRICE - DIVIDEND_PER_SHARE
    riskless_gain = EXPECTED_EX_PRICE + DIVIDEND_PER_SHARE - CUM_PRICE
    print(f"T.14 theoretical ex={theoretical_ex_price:.2f} expected={EXPECTED_EX_PRICE:.2f} "
          f"gain buy-then-sell={riskless_gain:.2f} gain sell-then-buy={-riskless_gain:.2f}")


def coverage_ratios() -> None:
    """Print the two interest coverage ratios of T.15 and those of the usual slips."""
    interest_charge = BANK_DEBT_M * BANK_DEBT_RATE
    ebit = EBITDA_M - DEPRECIATION_M
    print(f"T.15 interest={interest_charge:.1f}M EBIT={ebit:.1f}M "
          f"EBIT/OF={ebit / interest_charge:.1f} EBITDA/OF={EBITDA_M / interest_charge:.1f}")
    print(f"     EBITDA read as EBIT: {EBITDA_M / interest_charge:.1f} and "
          f"{(EBITDA_M + DEPRECIATION_M) / interest_charge:.1f}")
    print(f"     after interest: {(ebit - interest_charge) / interest_charge:.1f} and "
          f"{(EBITDA_M - interest_charge) / interest_charge:.1f}")
    print(f"     over debt: {ebit / BANK_DEBT_M:.2f} and {EBITDA_M / BANK_DEBT_M:.2f}")


if __name__ == "__main__":
    target_leverage()
    acquisition_value()
    price_after_issues()
    implied_tax_rate()
    offering_proceeds()
    swap_interest()
    duration_gap()
    arbitrage_gain()
    coverage_ratios()
