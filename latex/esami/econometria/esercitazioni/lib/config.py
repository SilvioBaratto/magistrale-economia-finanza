"""Constants shared by the exercise bank, calibrated on the real exam texts."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LATEX = ROOT.parents[2]
BUILD = LATEX / "build" / "esercitazioni-econometria"

# Digits gretl prints in the exam texts: six for coefficients and standard
# errors, four for the t ratio (see ECON_Sol_2025-01-21.md, first table).
SIG_COEF = 6
SIG_T = 4

# A test statistic closer than this fraction to its critical value makes the
# decision depend on the rounding of the printed table, so the exercise is rejected.
MARGINE_BORDERLINE = 0.15

# Dickey-Fuller and Engle-Granger 5% critical values the exam texts give for
# the sample sizes of the exercises (T around 120-150). The -2.38 of the older
# bank is in no table: it sits near the 15% quantile, so it is not to be used.
# -2.89 is the value of the 17/09/2026 text (finite-sample MacKinnon gives
# -2.88/-2.89); -3.43 is the value of the 2022-23 texts; -3.34 is the
# Engle-Granger critical value of the 17/09/2026 text.
ADF_CRIT_COSTANTE = -2.89
ADF_CRIT_TREND = -3.43
EG_CRIT = -3.34

# Constants a solution may type by hand: textbook critical values and levels.
LINT_DECIMALI_AMMESSI = frozenset(
    {"1,96", "2,58", "1,645", "1,64", "2,57", "0,05", "0,01", "0,10", "0,5", "0,95", "0,99", "0,975"}
)
LINT_INTERI_AMMESSI = frozenset({"100"})
