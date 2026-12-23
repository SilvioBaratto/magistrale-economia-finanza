"""Numbers of PFA practice paper 19, one function per numeric question.

Each function prints the correct value and the values behind the wrong options, so the
solutions copy them from this output. Nothing is written to disk.
"""

PERCENT = 100

EXIT_INVESTMENT_M = 5.0
EXIT_STAKE = 0.35
EXIT_HORIZON_YEARS = 5
EXIT_TARGET_IRR = 0.30
EXIT_EBITDA_M = 6.8

SWAP_NOTIONAL = 8_000_000
SWAP_FIXED_RATE = 0.032
SWAP_EURIBOR_FIRST = 0.045
SWAP_EURIBOR_SECOND = 0.014
SEMESTER_FRACTION = 0.5

BONUS_SHARES_TOTAL = 2_000_000
BONUS_PRICE = 40.0
BONUS_RATE = 0.25
BONUS_HOLDING = 3_000

RIGHTLESS_SHARES_M = 8.0
RIGHTLESS_CAP_M = 120.0
RIGHTLESS_RAISE_M = 24.0
RIGHTLESS_ISSUE_PRICE = 12.0

SHEET_FIXED_ASSETS_M = 50.0
SHEET_EQUITY_M = 38.0
SHEET_LONG_DEBT_M = 16.0
SHEET_NEW_LOAN_M = 20.0
SHEET_LOAN_DUE_M = 8.0

SURPLUS_CORPORATE_TAX = 0.30
SURPLUS_INTEREST_TAX = 0.22
SURPLUS_DIVIDEND_TAX = 0.26
SURPLUS_OTHER_DIVIDEND_TAX = 0.15
SURPLUS_TEST_RATE = 0.04
SURPLUS_TEST_CASH = 1_000.0
SURPLUS_YEARS = 5

MILLER_ADDED_DEBT_M = 15.0
MILLER_CORPORATE_TAX = 0.24
MILLER_INTEREST_TAX = 0.43
MILLER_EQUITY_TAX = 0.10

LEVERAGE_ROA = 0.12
LEVERAGE_DEBT_COST = 0.07
LEVERAGE_TARGET_ROE = 0.20

IPO_SHARES_M = 4.5
IPO_OFFER_PRICE = 16.0
IPO_UNDERWRITER_PRICE = 14.88
IPO_OTHER_COSTS_M = 0.9


def exit_multiple() -> None:
    """Print the minimum exit EV/EBITDA multiple of T.1 and the wrong alternatives."""
    required_value = EXIT_INVESTMENT_M * (1 + EXIT_TARGET_IRR) ** EXIT_HORIZON_YEARS
    terminal_value = required_value / EXIT_STAKE
    multiple = terminal_value / EXIT_EBITDA_M
    print(f"T.1 W={required_value:.3f}M V_T={terminal_value:.3f}M multiple={multiple:.2f}")
    simple_interest = EXIT_INVESTMENT_M * (1 + EXIT_TARGET_IRR * EXIT_HORIZON_YEARS)
    one_year_less = EXIT_INVESTMENT_M * (1 + EXIT_TARGET_IRR) ** (EXIT_HORIZON_YEARS - 1)
    stake_times_ebitda = EXIT_STAKE * EXIT_EBITDA_M
    print(f"    simple interest={simple_interest / stake_times_ebitda:.2f} "
          f"(W={simple_interest:.2f}) one year less={one_year_less / stake_times_ebitda:.2f} "
          f"(W={one_year_less:.3f})")
    capital_added_again = EXIT_INVESTMENT_M + required_value
    print(f"    capital counted twice={capital_added_again / stake_times_ebitda:.2f} "
          f"(W={capital_added_again:.3f})")


def swap_differential(euribor: float) -> float:
    """Return the euros the fixed-rate payer receives for one semester at this Euribor."""
    return (euribor - SWAP_FIXED_RATE) * SWAP_NOTIONAL * SEMESTER_FRACTION


def swap_balance() -> None:
    """Print the two swap differentials of T.2, their sum and the wrong alternatives."""
    first_differential = swap_differential(SWAP_EURIBOR_FIRST)
    second_differential = swap_differential(SWAP_EURIBOR_SECOND)
    net_differential = first_differential + second_differential
    like_a_cap = max(first_differential, 0) + max(second_differential, 0)
    print(f"T.2 first={first_differential:.0f} second={second_differential:.0f} "
          f"sum={net_differential:.0f}")
    print(f"    annual rates on a semester={net_differential / SEMESTER_FRACTION:.0f} "
          f"positions inverted={-net_differential:.0f} like a cap={like_a_cap:.0f}")


def stock_dividend() -> None:
    """Print shares, theoretical price and package value after the bonus issue of T.4."""
    market_cap = BONUS_SHARES_TOTAL * BONUS_PRICE
    new_total = BONUS_SHARES_TOTAL * (1 + BONUS_RATE)
    new_price = market_cap / new_total
    new_holding = BONUS_HOLDING * (1 + BONUS_RATE)
    print(f"T.4 cap={market_cap:.0f} total={new_total:.0f} price={new_price:.2f} "
          f"holding={new_holding:.0f} value={new_holding * new_price:.0f}")
    print(f"    value before={BONUS_HOLDING * BONUS_PRICE:.0f}")
    cut_price = BONUS_PRICE * (1 - BONUS_RATE)
    print(f"    price cut by the rate: {cut_price:.2f} value={new_holding * cut_price:.0f}")
    print(f"    holding unchanged at new price={BONUS_HOLDING * new_price:.0f}")


def rightless_issue() -> None:
    """Print the new shareholders' total gain of T.5 and the old shareholders' loss."""
    new_shares = RIGHTLESS_RAISE_M / RIGHTLESS_ISSUE_PRICE
    price_before = RIGHTLESS_CAP_M / RIGHTLESS_SHARES_M
    price_after = ((RIGHTLESS_CAP_M + RIGHTLESS_RAISE_M)
                   / (RIGHTLESS_SHARES_M + new_shares))
    new_holders_gain = new_shares * (price_after - RIGHTLESS_ISSUE_PRICE)
    old_holders_loss = RIGHTLESS_SHARES_M * (price_before - price_after)
    print(f"T.5 m={new_shares:.2f}M Pcum={price_before:.2f} PTO={price_after:.2f} "
          f"gain={new_holders_gain:.2f}M loss={old_holders_loss:.2f}M")
    print(f"    m*(Pcum-Pe)={new_shares * (price_before - RIGHTLESS_ISSUE_PRICE):.2f}M "
          f"m*(Pcum-PTO)={new_shares * (price_before - price_after):.2f}M "
          f"n*(PTO-Pe)={RIGHTLESS_SHARES_M * (price_after - RIGHTLESS_ISSUE_PRICE):.2f}M")


def fixed_asset_coverage() -> None:
    """Print the pro forma fixed-asset coverage of T.7 and the wrong alternatives."""
    fixed_assets = SHEET_FIXED_ASSETS_M + SHEET_NEW_LOAN_M
    long_debt = SHEET_LONG_DEBT_M + SHEET_NEW_LOAN_M - SHEET_LOAN_DUE_M
    permanent_capital = SHEET_EQUITY_M + long_debt
    print(f"T.7 assets={fixed_assets:.0f} long debt={long_debt:.0f} "
          f"permanent={permanent_capital:.0f} "
          f"coverage={permanent_capital / fixed_assets:.2f}")
    capital_due_part_kept_long = SHEET_EQUITY_M + SHEET_LONG_DEBT_M + SHEET_NEW_LOAN_M
    capital_loan_all_current = SHEET_EQUITY_M + SHEET_LONG_DEBT_M
    print(f"    due part kept long={capital_due_part_kept_long / fixed_assets:.2f} "
          f"plant missing from assets={permanent_capital / SHEET_FIXED_ASSETS_M:.2f} "
          f"whole loan current={capital_loan_all_current / fixed_assets:.2f}")


def surplus_final_value(dividend_tax: float, interest_tax: float) -> float:
    """Return the net final value of the surplus reinvested at this tax on the return."""
    growth = (1 + SURPLUS_TEST_RATE * (1 - interest_tax)) ** SURPLUS_YEARS
    return SURPLUS_TEST_CASH * (1 - dividend_tax) * growth


def surplus_cash_choice() -> None:
    """Print the two after-tax factors of T.8 and check that the dividend tax cancels."""
    print(f"T.8 1-Tp={1 - SURPLUS_INTEREST_TAX:.2f} 1-Tc={1 - SURPLUS_CORPORATE_TAX:.2f}")
    for dividend_tax in (SURPLUS_DIVIDEND_TAX, SURPLUS_OTHER_DIVIDEND_TAX):
        paid_now = surplus_final_value(dividend_tax, SURPLUS_INTEREST_TAX)
        paid_later = surplus_final_value(dividend_tax, SURPLUS_CORPORATE_TAX)
        print(f"    test r={SURPLUS_TEST_RATE:.0%} to={dividend_tax:.0%} now={paid_now:.2f} "
              f"later={paid_later:.2f} ratio={paid_now / paid_later:.4f}")


def miller_value_change() -> None:
    """Print the change in firm value of T.9 under Miller and the wrong alternatives."""
    interest_side = 1 - MILLER_INTEREST_TAX
    equity_side = (1 - MILLER_CORPORATE_TAX) * (1 - MILLER_EQUITY_TAX)
    advantage_factor = 1 - equity_side / interest_side
    rtad = interest_side / equity_side
    value_change = advantage_factor * MILLER_ADDED_DEBT_M
    print(f"T.9 equity side={equity_side:.3f} interest side={interest_side:.2f} "
          f"RTAD={rtad:.4f} factor={advantage_factor:.2f} change={value_change:.2f}M")
    print(f"    corporate only={MILLER_CORPORATE_TAX * MILLER_ADDED_DEBT_M:.2f}M "
          f"RTAD-1={(rtad - 1) * MILLER_ADDED_DEBT_M:.2f}M "
          f"difference of sides={(interest_side - equity_side) * MILLER_ADDED_DEBT_M:.2f}M")


def target_leverage() -> None:
    """Print the D/E that lifts the ROE of T.11 to its target and the wrong alternatives."""
    return_over_debt_cost = LEVERAGE_ROA - LEVERAGE_DEBT_COST
    debt_to_equity = (LEVERAGE_TARGET_ROE - LEVERAGE_ROA) / return_over_debt_cost
    implied_roe = LEVERAGE_ROA + return_over_debt_cost * debt_to_equity
    target_over_debt_cost = LEVERAGE_TARGET_ROE - LEVERAGE_DEBT_COST
    roe_gap = LEVERAGE_TARGET_ROE - LEVERAGE_ROA
    print(f"T.11 D/E={debt_to_equity:.2f} implied ROE={implied_roe:.1%}")
    print(f"     (ROE-RD)/(ROA-RD)={target_over_debt_cost / return_over_debt_cost:.2f} "
          f"gap over RD={roe_gap / LEVERAGE_DEBT_COST:.2f} "
          f"D/V={debt_to_equity / (1 + debt_to_equity):.2f}")


def ipo_proceeds() -> None:
    """Print net proceeds and underwriting spread of T.14 and the wrong alternatives."""
    gross = IPO_SHARES_M * IPO_OFFER_PRICE
    paid_by_underwriter = IPO_SHARES_M * IPO_UNDERWRITER_PRICE
    net = paid_by_underwriter - IPO_OTHER_COSTS_M
    spread = IPO_OFFER_PRICE - IPO_UNDERWRITER_PRICE
    print(f"T.14 gross={gross:.2f}M paid by underwriter={paid_by_underwriter:.2f}M "
          f"net={net:.2f}M spread={spread:.2f} ({spread / IPO_OFFER_PRICE * PERCENT:.2f}%)")
    print(f"     spread on underwriter price={spread / IPO_UNDERWRITER_PRICE * PERCENT:.2f}% "
          f"fixed costs forgotten={paid_by_underwriter:.2f}M")


if __name__ == "__main__":
    exit_multiple()
    swap_balance()
    stock_dividend()
    rightless_issue()
    fixed_asset_coverage()
    surplus_cash_choice()
    miller_value_change()
    target_leverage()
    ipo_proceeds()
