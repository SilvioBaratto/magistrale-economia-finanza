"""Tests for the gretl-style regression table printer and parser."""

import unittest
from types import SimpleNamespace

import numpy as np
import statsmodels.api as sm

from esercitazioni.lib import config
from esercitazioni.lib.gretl import (
    fmt_p, fmt_sig, fmt_sig_padded, ols_table, parse_table, parse_vif, vif_table,
)

EXAM_ROW = "| crime | $-0{,}0127792$ | $0{,}00248715$ | $-5{,}138$ | 3,99e-07 |"
HEADER = "| | coefficiente | errore std. | rapporto $t$ | p-value |\n|---|---|---|---|---|\n"


def _fit(seed: int = 0, n: int = 50):
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(n, 2))
    y = 1.0 + 0.5 * x[:, 0] - 0.3 * x[:, 1] + rng.normal(size=n)
    return sm.OLS(y, sm.add_constant(x)).fit()


def _round_values_fit():
    """A stand-in result whose printed cells end in zeros under ``%g`` formatting."""
    return SimpleNamespace(
        model=SimpleNamespace(exog_names=["const", "x1"]),
        params=[32.0, -0.1813], bse=[0.5, 0.01], tvalues=[64.0, -18.13], pvalues=[0.0, 0.0125],
        nobs=50, rsquared=0.5, ssr=12.5,
    )


class FmtTest(unittest.TestCase):
    """Number formatting follows the rows printed in the real exam texts."""

    def test_fmt_sig_matches_exam_rows(self):
        """Significant-figure formatting reproduces three real exam cells."""
        self.assertEqual(fmt_sig(-0.0127792, 6), "-0,0127792")
        self.assertEqual(fmt_sig(88.52, 4), "88,52")
        self.assertEqual(fmt_sig(12.1767, 6), "12,1767")

    def test_fmt_p(self):
        """P-values use four decimals, or scientific notation below 1e-4."""
        self.assertEqual(fmt_p(0.0007), "0,0007")
        self.assertEqual(fmt_p(0.011), "0,0110")
        self.assertEqual(fmt_p(3.99e-07), "3,99e-07")

    def test_tiny_coefficient_never_prints_negative_zero(self):
        """A tiny negative coefficient is never rounded to a signed zero."""
        self.assertNotIn("0,0000", fmt_sig(-0.00000004, config.SIG_COEF))


class PaddedFmtTest(unittest.TestCase):
    """``fmt_sig_padded`` prints the zeros that gretl prints and ``fmt_sig`` drops."""

    def test_keeps_trailing_zeros(self):
        """The digit count is exact: integers and short decimals are padded."""
        self.assertEqual(fmt_sig_padded(32.0, 4), "32,00")
        self.assertEqual(fmt_sig_padded(32.0, 6), "32,0000")
        self.assertEqual(fmt_sig_padded(-0.1813, 6), "-0,181300")
        self.assertEqual(fmt_sig_padded(0.5, 6), "0,500000")

    def test_matches_exam_rows(self):
        """Values that already use every digit read as in the real exam rows."""
        self.assertEqual(fmt_sig_padded(-0.0127792, 6), "-0,0127792")
        self.assertEqual(fmt_sig_padded(88.52, 4), "88,52")
        self.assertEqual(fmt_sig_padded(12.1767, 6), "12,1767")

    def test_integer_with_as_many_digits_as_figures_has_no_dangling_comma(self):
        """A six-digit integer at six figures is printed without a trailing comma."""
        self.assertEqual(fmt_sig_padded(123456.7, 6), "123457")
        self.assertEqual(fmt_sig_padded(1234.4, 4), "1234")

    def test_scientific_notation_outside_the_fixed_range(self):
        """Below 1e-4 and from 10**sig up the notation is the one of ``fmt_sig``."""
        self.assertEqual(fmt_sig_padded(1e-5, 6), "1,00000e-05")
        self.assertEqual(fmt_sig_padded(-4e-8, config.SIG_COEF), "-4,00000e-08")
        self.assertEqual(fmt_sig_padded(1234567.0, 6), "1,23457e+06")
        self.assertEqual(fmt_sig_padded(0.0001, 6), "0,000100000")

    def test_same_value_as_fmt_sig(self):
        """Padding never changes the printed value, only how many zeros follow it."""
        rng = np.random.default_rng(3)
        for x in np.concatenate([rng.normal(size=40), rng.normal(size=40) * 1e-3, rng.normal(size=40) * 1e3]):
            for sig in (config.SIG_COEF, config.SIG_T):
                self.assertEqual(float(fmt_sig_padded(x, sig).replace(",", ".")),
                                 float(fmt_sig(x, sig).replace(",", ".")))


class ParseTest(unittest.TestCase):
    """The parser reads what the exam texts print."""

    def test_parse_real_exam_row(self):
        """A row copied from the 2025-01-21 exam parses to its printed values."""
        row = parse_table(HEADER + EXAM_ROW).rows["crime"]
        self.assertEqual(row["coef"], -0.0127792)
        self.assertEqual(row["se"], 0.00248715)
        self.assertEqual(row["t"], -5.138)
        self.assertEqual(row["p"], 3.99e-07)

    def test_parse_zero_p_value(self):
        """A p-value printed as 0,0000 parses to zero."""
        text = HEADER + "| zona2 | $11{,}8342$ | $0{,}132916$ | $89{,}04$ | 0,0000 |"
        self.assertEqual(parse_table(text).rows["zona2"]["p"], 0.0)

    def test_stats_line(self):
        """The line under the table gives back the sample size."""
        text = ols_table(_fit(), labels=["const", "x1", "x2"])
        self.assertEqual(parse_table(text).stats["n"], 50)


class RoundTripTest(unittest.TestCase):
    """Printing then parsing keeps exactly the printed precision."""

    def test_roundtrip_precision(self):
        """Coefficients, errors and t ratios come back rounded, never more precise."""
        res = _fit()
        labels = ["const", "x1", "x2"]
        table = parse_table(ols_table(res, labels=labels))
        for i, name in enumerate(labels):
            row = table.rows[name]
            self.assertEqual(row["coef"], float(f"{res.params[i]:.{config.SIG_COEF}g}"))
            self.assertEqual(row["se"], float(f"{res.bse[i]:.{config.SIG_COEF}g}"))
            self.assertEqual(row["t"], float(f"{res.tvalues[i]:.{config.SIG_T}g}"))

    def test_default_labels_come_from_the_model(self):
        """Without explicit labels the row names are the model's regressor names."""
        self.assertEqual(set(parse_table(ols_table(_fit())).rows), {"const", "x1", "x2"})


class NoPValueTest(unittest.TestCase):
    """Dickey-Fuller regressions are printed without the misleading t-based p-value."""

    def test_table_without_p_value_column(self):
        """The p-value column and the p cells are dropped; the other columns parse back."""
        text = ols_table(_fit(), labels=["const", "x1", "x2"], p=False)
        self.assertNotIn("p-value", text)
        row = parse_table(text).rows["x1"]
        self.assertEqual(set(row), {"coef", "se", "t"})
        self.assertEqual(parse_table(text).stats["n"], 50)

    def test_default_keeps_the_p_value_column(self):
        """Without the option the table is unchanged."""
        self.assertIn("p-value", ols_table(_fit(), labels=["const", "x1", "x2"]))


class TableLayoutTest(unittest.TestCase):
    """Trailing zeros and the dependent-variable line, printed and read back."""

    def test_cells_keep_trailing_zeros(self):
        """Coefficients and standard errors show six figures, the t ratio four."""
        text = ols_table(_round_values_fit())
        self.assertIn("| const | $32{,}0000$ | $0{,}500000$ | $64{,}00$ | 0,0000 |", text)
        self.assertIn("| x1 | $-0{,}181300$ | $0{,}0100000$ | $-18{,}13$ | 0,0125 |", text)

    def test_zeros_do_not_change_the_parsed_values(self):
        """Reading the padded table back gives exactly the printed numbers."""
        rows = parse_table(ols_table(_round_values_fit())).rows
        self.assertEqual(rows["const"], {"coef": 32.0, "se": 0.5, "t": 64.0, "p": 0.0})
        self.assertEqual(rows["x1"], {"coef": -0.1813, "se": 0.01, "t": -18.13, "p": 0.0125})

    def test_tiny_cell_stays_plain_text_and_parses(self):
        """Scientific notation is left outside math mode and still parses back."""
        res = _round_values_fit()
        res.params = [1e-5, 1234567.0]
        text = ols_table(res)
        self.assertIn("| const | 1,00000e-05 |", text)
        self.assertEqual(parse_table(text).rows["x1"]["coef"], 1234570.0)

    def test_dependent_variable_line_precedes_the_table(self):
        """The line sits above the table, separated from it by a blank line."""
        text = ols_table(_fit(), labels=["const", "x1", "x2"], dipendente="l_salario")
        self.assertTrue(text.startswith("Variabile dipendente: `l_salario`\n\n| |"))

    def test_dependent_variable_line_is_ignored_by_the_parser(self):
        """With or without the line the parser returns the same rows and statistics."""
        res = _fit()
        plain = parse_table(ols_table(res, labels=["const", "x1", "x2"]))
        named = parse_table(ols_table(res, labels=["const", "x1", "x2"], dipendente="y"))
        self.assertEqual(named, plain)

    def test_default_prints_no_dependent_variable_line(self):
        """Without the option the output starts with the table header."""
        self.assertTrue(ols_table(_fit()).startswith("| |"))
        self.assertNotIn("Variabile dipendente", ols_table(_fit()))

    def test_ssr_is_dropped_by_the_exam_statistics(self):
        """The real tables print n and R^2 only; the SSR is opt-out through ``stats``."""
        text = ols_table(_fit(), labels=["const", "x1", "x2"], stats=("n", "r2"))
        self.assertNotIn("SSR", text)
        self.assertIn("SSR", ols_table(_fit()))


class VifTest(unittest.TestCase):
    """The VIF table of the exam texts, printed and read back."""

    def test_vif_table_format(self):
        """Three decimals and a decimal comma, one row per regressor."""
        text = vif_table({"reddito": 12.3456, "famiglia": 1.2})
        self.assertIn("| reddito | 12,346 |", text)
        self.assertIn("| famiglia | 1,200 |", text)

    def test_vif_roundtrip_at_printed_precision(self):
        """Reading the table back gives the three-decimal values, not the originals."""
        self.assertEqual(parse_vif(vif_table({"reddito": 12.3456})), {"reddito": 12.346})

    def test_parse_table_ignores_the_vif_table(self):
        """A two-column table is not mistaken for a regression table."""
        self.assertEqual(parse_table(vif_table({"x": 2.0})).rows, {})


def _fit_with_p(pvalues):
    """A stand-in result with chosen p-values, one regressor per value."""
    k = len(pvalues)
    return SimpleNamespace(
        model=SimpleNamespace(exog_names=[f"x{i}" for i in range(k)]),
        params=[1.0] * k, bse=[0.5] * k, tvalues=[2.0] * k, pvalues=list(pvalues),
        nobs=50, rsquared=0.5, ssr=12.5,
    )


class StelleTest(unittest.TestCase):
    """Significance stars as the exam texts print them, in a column the parser ignores."""

    def test_stars_follow_the_thresholds(self):
        """Three stars below 1%, two below 5%, one below 10%, none above."""
        text = ols_table(_fit_with_p([0.0004, 0.03, 0.07, 0.2]), stelle=True)
        self.assertIn(r"| 0,0004 | \*\*\* |", text)
        self.assertIn(r"| 0,0300 | \*\* |", text)
        self.assertIn(r"| 0,0700 | \* |", text)
        self.assertIn("| 0,2000 |  |", text)

    def test_stars_use_the_printed_p_value(self):
        """A p-value printed as 0,0500 or 0,1000 gets the stars of the printed number."""
        text = ols_table(_fit_with_p([0.049996, 0.0999996]), stelle=True)
        self.assertIn(r"| 0,0500 | \* |", text)
        self.assertIn("| 0,1000 |  |", text)

    def test_header_has_an_unnamed_column(self):
        """The stars sit in a sixth column without header, as in the exam texts."""
        text = ols_table(_fit(), labels=["const", "x1", "x2"], stelle=True)
        self.assertIn("| p-value | |\n|---|---|---|---|---|---|", text)

    def test_parser_ignores_the_stars(self):
        """The same fit parses to the same rows and statistics with or without stars."""
        res = _fit()
        plain = parse_table(ols_table(res, labels=["const", "x1", "x2"]))
        starred = parse_table(ols_table(res, labels=["const", "x1", "x2"], stelle=True))
        self.assertEqual(starred, plain)

    def test_stars_need_the_p_value_column(self):
        """Without the p-value column the stars would be read as a p-value: refused."""
        with self.assertRaises(ValueError):
            ols_table(_fit(), p=False, stelle=True)

    def test_default_prints_no_stars(self):
        """Existing tables are unchanged."""
        self.assertNotIn("| p-value | |", ols_table(_fit()))


if __name__ == "__main__":
    unittest.main()
