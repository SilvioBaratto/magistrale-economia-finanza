"""Numbers of PFA practice paper 16, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

DCF_FLOWS_M = (6.0, 8.0, 10.0)
EXIT_EBITDA_M = 15.0
EXIT_MULTIPLE = 6.0
DCF_RATE = 0.12
NET_DEBT_M = 25.0

PLANT_COST_M = 32.0
PLANT_FLOW_M = 7.0
PLANT_YEARS = 7
PLANT_WACC = 0.09

COLLAR_LOAN_SPREAD = 0.018
CAP_STRIKE = 0.045
FLOOR_STRIKE = 0.02
EURIBOR_HIGH = 0.056
EURIBOR_LOW = 0.012

UNLEVERED_VALUE_M = 160.0
PERPETUAL_DEBT_M = 70.0
FAILURE_PROBABILITY = 0.20
FAILURE_COST_OF_UNLEVERED = 0.25

SHARES_HELD = 2300
PURCHASE_PRICE = 20.0
CUM_PRICE = 25.0
WITHHELD_DIVIDEND = 2.0

EQUITY_COST = 0.16
DEBT_COST = 0.06
DEBT_WEIGHT = 0.40

EXISTING_INTEREST_M = 2.1
NEW_LOAN_M = 30.0
NEW_LOAN_RATE = 0.05
DEDUCTIBLE_SHARE_OF_ROL = 0.30
IRES = 0.24

TERM_LOAN_M = 24.0
TERM_YEARS = 4
BASE_RATE = 0.032
TERM_LOAN_SPREAD = 0.018
UPFRONT_FEE_RATE = 0.015


def discounted(flow: float, rate: float, year: int) -> float:
    """Return today's value of one flow paid at the end of the given year."""
    return flow / (1 + rate) ** year


def present_value(flows: tuple[float, ...], rate: float) -> float:
    """Return the present value of flows paid at the end of years 1, 2, and so on."""
    return sum(discounted(flow, rate, year) for year, flow in enumerate(flows, start=1))


def equity_from_dcf() -> None:
    """Print the equity value of T.2 and the values of its wrong options."""
    terminal_value = EXIT_EBITDA_M * EXIT_MULTIPLE
    last_year = len(DCF_FLOWS_M)
    flows = DCF_FLOWS_M[:-1] + (DCF_FLOWS_M[-1] + terminal_value,)
    firm_value = present_value(flows, DCF_RATE)
    equity_with_discounted_debt = firm_value - discounted(NET_DEBT_M, DCF_RATE, last_year)
    equity_with_late_terminal = (present_value(DCF_FLOWS_M, DCF_RATE)
                                 + discounted(terminal_value, DCF_RATE, last_year + 1)
                                 - NET_DEBT_M)
    print(f"T.2 TV={terminal_value:.1f} V={firm_value:.2f} E={firm_value - NET_DEBT_M:.2f}")
    print("    pv=" + " ".join(f"{discounted(flow, DCF_RATE, year):.2f}"
                               for year, flow in enumerate(flows, start=1)))
    print(f"    debt not subtracted={firm_value:.2f} "
          f"debt discounted={equity_with_discounted_debt:.2f} "
          f"terminal discounted one year more={equity_with_late_terminal:.3f}")


def plant_npv() -> None:
    """Print the NPV of the plant of T.4 and the values of its wrong options."""
    flows = (PLANT_FLOW_M,) * PLANT_YEARS
    flows_present_value = present_value(flows, PLANT_WACC)
    annuity_factor = flows_present_value / PLANT_FLOW_M
    print(f"T.4 factor={annuity_factor:.4f} pv={flows_present_value:.2f} "
          f"npv={flows_present_value - PLANT_COST_M:.2f}")
    print(f"    undiscounted={sum(flows) - PLANT_COST_M:.2f} "
          f"investment not subtracted={flows_present_value:.2f} "
          f"flows one year earlier={flows_present_value * (1 + PLANT_WACC) - PLANT_COST_M:.2f}")


def collared(rate: float) -> float:
    """Return the rate after the floor and the cap of T.7."""
    return min(max(rate, FLOOR_STRIKE), CAP_STRIKE)


def collar_rates() -> None:
    """Print the all-in rate of T.7 in both Euribor scenarios and the wrong options."""
    spread = COLLAR_LOAN_SPREAD
    for label, euribor in (("high", EURIBOR_HIGH), ("low", EURIBOR_LOW)):
        print(f"T.7 {label}: all-in={collared(euribor) + spread:.2%} "
              f"cap only={min(euribor, CAP_STRIKE) + spread:.2%} "
              f"no spread={collared(euribor):.2%} "
              f"strikes on total={collared(euribor + spread):.2%}")


def tradeoff_value() -> None:
    """Print the levered value of T.8 and the values of its wrong options."""
    tax_shield = IRES * PERPETUAL_DEBT_M
    cost_if_failed = FAILURE_COST_OF_UNLEVERED * UNLEVERED_VALUE_M
    expected_cost = FAILURE_PROBABILITY * cost_if_failed
    value_before_distress = UNLEVERED_VALUE_M + tax_shield
    print(f"T.8 shield={tax_shield:.1f} cost if failed={cost_if_failed:.1f} "
          f"expected={expected_cost:.1f} V_L={value_before_distress - expected_cost:.1f}")
    print(f"    no distress={value_before_distress:.1f} "
          f"full cost={value_before_distress - cost_if_failed:.1f} "
          f"cost added={value_before_distress + expected_cost:.1f}")


def homemade_dividend() -> None:
    """Print the shares to sell and to keep in T.10, and the wrong options."""
    cash_needed = SHARES_HELD * WITHHELD_DIVIDEND
    sale_prices = (
        ("market price", CUM_PRICE),
        ("ex price", CUM_PRICE - WITHHELD_DIVIDEND),
        ("purchase price", PURCHASE_PRICE),
        ("gain only", CUM_PRICE - PURCHASE_PRICE),
    )
    print(f"T.10 cash={cash_needed:.0f}")
    for label, price in sale_prices:
        sold = cash_needed / price
        print(f"     {label}: price={price:.0f} sold={sold:.2f} kept={SHARES_HELD - sold:.2f}")


def unlevered_cost() -> None:
    """Print the unlevered cost of capital of T.11 and the values of its wrong options."""
    equity_weight = 1 - DEBT_WEIGHT
    unlevered = DEBT_WEIGHT * DEBT_COST + equity_weight * EQUITY_COST
    debt_to_equity = DEBT_WEIGHT / equity_weight
    weight_read_as_leverage = (EQUITY_COST + DEBT_WEIGHT * DEBT_COST) / (1 + DEBT_WEIGHT)
    leverage_read_as_weight = debt_to_equity * DEBT_COST + (1 - debt_to_equity) * EQUITY_COST
    swapped_weights = DEBT_WEIGHT * EQUITY_COST + equity_weight * DEBT_COST
    implied_equity_cost = unlevered + debt_to_equity * (unlevered - DEBT_COST)
    print(f"T.11 R0={unlevered:.2%} D/E={debt_to_equity:.4f} "
          f"R_E implied by R0={implied_equity_cost:.2%}")
    print(f"     D/V used as D/E={weight_read_as_leverage:.2%} "
          f"D/E used as weight={leverage_read_as_weight:.2%} "
          f"swapped weights={swapped_weights:.2%}")


def minimum_rol() -> None:
    """Print the smallest fiscal ROL of T.13 and the values of its wrong options."""
    new_interest = NEW_LOAN_M * NEW_LOAN_RATE
    all_interest = EXISTING_INTEREST_M + new_interest
    print(f"T.13 new={new_interest:.2f} total={all_interest:.2f} "
          f"ROL={all_interest / DEDUCTIBLE_SHARE_OF_ROL:.2f}")
    print(f"     new only={new_interest / DEDUCTIBLE_SHARE_OF_ROL:.2f} "
          f"existing only={EXISTING_INTEREST_M / DEDUCTIBLE_SHARE_OF_ROL:.2f} "
          f"IRES as the limit={all_interest / IRES:.2f}")


def loan_interest(rate: float, balances: list[float]) -> float:
    """Return the total interest at one rate on the yearly balances of the loan of T.15."""
    return sum(rate * balance for balance in balances)


def loan_charges() -> None:
    """Print the nominal charges of the loan of T.15 and the values of its wrong options."""
    yearly_principal = TERM_LOAN_M / TERM_YEARS
    opening_balances = [TERM_LOAN_M - yearly_principal * done for done in range(TERM_YEARS)]
    loan_rate = BASE_RATE + TERM_LOAN_SPREAD
    upfront_fee = UPFRONT_FEE_RATE * TERM_LOAN_M
    total_interest = loan_interest(loan_rate, opening_balances)
    print(f"T.15 rate={loan_rate:.2%} balances="
          + " ".join(f"{balance:.0f}" for balance in opening_balances)
          + " interest=" + " ".join(f"{loan_rate * balance:.2f}" for balance in opening_balances))
    print(f"     sum={total_interest:.2f} fee={upfront_fee:.2f} "
          f"total={total_interest + upfront_fee:.2f}")
    bullet_interest = loan_interest(loan_rate, [TERM_LOAN_M] * TERM_YEARS)
    base_only_interest = loan_interest(BASE_RATE, opening_balances)
    print(f"     fee omitted={total_interest:.2f} "
          f"full amount every year={bullet_interest + upfront_fee:.2f} "
          f"spread omitted={base_only_interest + upfront_fee:.2f}")


if __name__ == "__main__":
    equity_from_dcf()
    plant_npv()
    collar_rates()
    tradeoff_value()
    homemade_dividend()
    unlevered_cost()
    minimum_rol()
    loan_charges()
