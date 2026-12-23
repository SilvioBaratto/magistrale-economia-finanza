"""Numbers of PFA practice paper 08, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

PERCENT = 100
EUROS_PER_MILLION = 1_000_000

NEW_PLANT_M = 18.0
INVENTORY_INCREASE_M = 4.5
RECEIVABLES_INCREASE_M = 3.0
PAYABLES_INCREASE_M = 2.0
SEASONAL_PEAK_M = 4.0
CASH_M = 9.0
CASH_RESERVE_M = 4.0
SHAREHOLDER_CAPITAL_M = 3.5

EXISTING_SHARES = 2_400_000
FUND_STAKE = 0.375

DIVIDEND_SHARES_M = 8.0
DIVIDEND_PER_SHARE = 1.50
DIVIDEND_TAX = 0.35
CAPITAL_GAIN_TAX = 0.20

EX_RIGHTS_PRICE = 6.25
ISSUE_PRICE = 4.00
NEW_PER_BLOCK = 3
OLD_PER_BLOCK = 5
ONE_FOR_ONE = 1

CAP_NOTIONAL_M = 20.0
LOAN_SPREAD = 0.015
CAP_STRIKE = 0.035
CAP_PREMIUM_RATE = 0.012
EURIBOR_PATH = (0.030, 0.038, 0.049, 0.041)

INVENTORY_M = 14.0
RECEIVABLES_M = 19.0
LIQUIDITY_M = 6.0
CURRENT_LIABILITIES_M = 30.0
MATURING_DEBT_M = 12.0

FCFO_M = 10.7
UNLEVERED_COST = 0.10
DEBT_COST = 0.05
DEBT_TO_EQUITY = 1.5

CORPORATE_TAX = 0.24
PERPETUAL_DEBT_M = 45.0


def residual_loan() -> None:
    """Print the term loan left after internal cash and new equity in T.1."""
    working_capital = INVENTORY_INCREASE_M + RECEIVABLES_INCREASE_M - PAYABLES_INCREASE_M
    stable_need = NEW_PLANT_M + working_capital
    usable_cash = CASH_M - CASH_RESERVE_M
    loan_m = stable_need - usable_cash - SHAREHOLDER_CAPITAL_M
    print(f"T.1 ccno={working_capital:.1f} need={stable_need:.1f} cash={usable_cash:.1f} "
          f"loan={loan_m:.1f}")
    print(f"    with seasonal peak={loan_m + SEASONAL_PEAK_M:.1f} "
          f"reserve spent={stable_need - CASH_M - SHAREHOLDER_CAPITAL_M:.1f} "
          f"payables ignored={loan_m + PAYABLES_INCREASE_M:.1f}")


def new_shares() -> None:
    """Print the new shares that give the fund its target stake in T.3."""
    new_share_count = EXISTING_SHARES * FUND_STAKE / (1 - FUND_STAKE)
    total_share_count = EXISTING_SHARES + new_share_count
    print(f"T.3 q/(1-q)={FUND_STAKE / (1 - FUND_STAKE):.4f} new={new_share_count:,.0f} "
          f"total={total_share_count:,.0f} stake={new_share_count / total_share_count:.4f}")
    print(f"    q x old={EXISTING_SHARES * FUND_STAKE:,.0f} "
          f"(1-q) x old={EXISTING_SHARES * (1 - FUND_STAKE):,.0f} "
          f"old/(1-q)={EXISTING_SHARES / (1 - FUND_STAKE):,.0f}")
    print(f"    stake held after q x old new shares={FUND_STAKE / (1 + FUND_STAKE):.4f}")


def taxed_round_trip(dividend_m: float, tax_rate: float) -> tuple[float, float]:
    """Return tax and net cash when a dividend of dividend_m bears tax_rate."""
    tax = dividend_m * tax_rate
    return tax, dividend_m - tax


def wash_dividend() -> None:
    """Print tax revenue and net cash of the dividend paid with new shares in T.6."""
    dividend_total = DIVIDEND_SHARES_M * DIVIDEND_PER_SHARE
    cases = (("dividend rate", DIVIDEND_TAX), ("capital gain rate", CAPITAL_GAIN_TAX),
             ("no tax", 0.0), ("rates summed", DIVIDEND_TAX + CAPITAL_GAIN_TAX))
    print(f"T.6 amount={dividend_total:.2f}")
    for label, tax_rate in cases:
        tax, net_cash = taxed_round_trip(dividend_total, tax_rate)
        print(f"    {label} {tax_rate * PERCENT:.0f}%: tax={tax:.2f} net={net_cash:.2f}")


def cum_rights_price(new_per_block: int, old_per_block: int) -> float:
    """Return the cum-rights price implied by the theoretical ex-rights price."""
    block_value = (old_per_block + new_per_block) * EX_RIGHTS_PRICE
    return (block_value - new_per_block * ISSUE_PRICE) / old_per_block


def rights_price() -> None:
    """Print the implied cum-rights price of T.7 and the wrong alternatives."""
    implied_price = cum_rights_price(NEW_PER_BLOCK, OLD_PER_BLOCK)
    right_value = implied_price - EX_RIGHTS_PRICE
    right_by_formula = (implied_price - ISSUE_PRICE) / (OLD_PER_BLOCK / NEW_PER_BLOCK + 1)
    new_share_weight = NEW_PER_BLOCK / (OLD_PER_BLOCK + NEW_PER_BLOCK)
    price_wrong_weight = EX_RIGHTS_PRICE + (EX_RIGHTS_PRICE - ISSUE_PRICE) * new_share_weight
    print(f"T.7 cum={implied_price:.2f} right={right_value:.2f} "
          f"right by formula={right_by_formula:.2f}")
    print(f"    inverted ratio={cum_rights_price(OLD_PER_BLOCK, NEW_PER_BLOCK):.2f} "
          f"weight m/(n+m)={price_wrong_weight:.4f} "
          f"ratio ignored={cum_rights_price(ONE_FOR_ONE, ONE_FOR_ONE):.2f}")


def cap_payments() -> list[float]:
    """Return the yearly cap payments in euros along the Euribor path."""
    notional = CAP_NOTIONAL_M * EUROS_PER_MILLION
    return [max(rate - CAP_STRIKE, 0.0) * notional for rate in EURIBOR_PATH]


def cap_balance() -> None:
    """Print premium balance and peak-year outlay of the cap in T.9."""
    notional = CAP_NOTIONAL_M * EUROS_PER_MILLION
    payments = cap_payments()
    premium = CAP_PREMIUM_RATE * notional
    peak_rate = max(EURIBOR_PATH)
    peak_interest = (peak_rate + LOAN_SPREAD) * notional
    peak_payment = max(payments)
    print("T.9 payments=" + " ".join(f"{payment:,.0f}" for payment in payments))
    print(f"    total={sum(payments):,.0f} premium={premium:,.0f} "
          f"balance={sum(payments) - premium:,.0f}")
    print(f"    peak rate={peak_rate * PERCENT:.1f}% interest={peak_interest:,.0f} "
          f"payment={peak_payment:,.0f} outlay={peak_interest - peak_payment:,.0f}")


def liquidity_ratios() -> None:
    """Print the current ratio before and after reclassifying the maturing debt in T.12."""
    current_assets = INVENTORY_M + RECEIVABLES_M + LIQUIDITY_M
    quick_assets = current_assets - INVENTORY_M
    due_before = CURRENT_LIABILITIES_M
    due_after = CURRENT_LIABILITIES_M + MATURING_DEBT_M
    enlarged_assets = current_assets + MATURING_DEBT_M
    print(f"T.12 assets={current_assets:.0f} ratio before={current_assets / due_before:.2f} "
          f"after={current_assets / due_after:.2f} (liabilities {due_after:.0f})")
    print(f"     added to both={enlarged_assets:.0f}/{due_after:.0f}="
          f"{enlarged_assets / due_after:.2f}")
    print(f"     acid={quick_assets:.0f}: {quick_assets / due_before:.2f} "
          f"and {quick_assets / due_after:.2f}")
    print(f"     inverted={due_before / current_assets:.2f} "
          f"and {due_after / current_assets:.2f}")


def equity_value() -> None:
    """Print the equity value of T.13 from the perpetual operating cash flow."""
    debt_weight = DEBT_TO_EQUITY / (1 + DEBT_TO_EQUITY)
    equity_cost = UNLEVERED_COST + DEBT_TO_EQUITY * (1 - CORPORATE_TAX) * (
        UNLEVERED_COST - DEBT_COST)
    wacc = (1 - debt_weight) * equity_cost + debt_weight * DEBT_COST * (1 - CORPORATE_TAX)
    wacc_from_weight = UNLEVERED_COST * (1 - CORPORATE_TAX * debt_weight)
    levered_value = FCFO_M / wacc
    equity_m = levered_value * (1 - debt_weight)
    print(f"T.13 Re={equity_cost * PERCENT:.2f}% wacc={wacc * PERCENT:.2f}% "
          f"(by D/V {wacc_from_weight * PERCENT:.2f}%) VL={levered_value:.1f} E={equity_m:.1f}")
    unshielded_value = FCFO_M / UNLEVERED_COST
    print(f"     D/V={debt_weight:.2f} debt={levered_value * debt_weight:.1f} "
          f"FCFO/Re={FCFO_M / equity_cost:.2f}")
    print(f"     no shield: V={unshielded_value:.1f} E={unshielded_value * (1 - debt_weight):.1f}")


def debt_advantage() -> None:
    """Print RTAD without personal taxes and the value added by the debt of T.15."""
    rtad = 1 / (1 - CORPORATE_TAX)
    inverted_rtad = 1 - CORPORATE_TAX
    print(f"T.15 RTAD={rtad:.4f} added value={(1 - 1 / rtad) * PERPETUAL_DEBT_M:.2f}")
    print(f"     (RTAD-1) x D={(rtad - 1) * PERPETUAL_DEBT_M:.2f}")
    print(f"     inverted RTAD={inverted_rtad:.2f} "
          f"(1-RTAD) x D={(1 - inverted_rtad) * PERPETUAL_DEBT_M:.2f} "
          f"(1/RTAD-1) x D={(1 / inverted_rtad - 1) * PERPETUAL_DEBT_M:.2f}")


if __name__ == "__main__":
    residual_loan()
    new_shares()
    wash_dividend()
    rights_price()
    cap_balance()
    liquidity_ratios()
    equity_value()
    debt_advantage()
