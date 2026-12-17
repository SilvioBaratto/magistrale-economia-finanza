#!/usr/bin/env python3
"""Figures for the solution of the Econometria exam of 17 September 2026.

Each figure visualises the decision of a single question. Every value comes
from the exam text: the text contains no figures, so nothing here is read off a plot.

    python3 figure/2026-09-17/plots.py
"""
import pathlib
import sys

import matplotlib.pyplot as plt
import numpy as np

# econstyle sits one directory above the script, so the path must be extended
# before it can be imported; es.use() then switches pyplot to the PDF backend,
# which matplotlib allows as long as no figure exists yet.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import econstyle as es  # noqa: E402
es.use()
OUT = pathlib.Path(__file__).resolve().parent

MINUS_SIGN = "\N{MINUS SIGN}"
TO_PERCENT = 100
Z_95 = 1.96                        # two-sided 5% normal quantile used by the course
SIGNIFICANCE_LEVEL = 0.05
CONFIDENCE_LEVEL = 1 - SIGNIFICANCE_LEVEL

# ====================================================================== data
# Exercise 1 -- log(wage) on educ, exper, exper^2, training, training x educ, female
BETA_EDUC = 0.072
DELTA_TRAINING, DELTA_INTERACTION, SE_INTERACTION = -0.180, 0.018, 0.006
T_INTERACTION = DELTA_INTERACTION / SE_INTERACTION
EDUC_REFERENCE = 12                # years of schooling fixed in question 1
DIFFERENTIAL_AT_REFERENCE = DELTA_TRAINING + EDUC_REFERENCE * DELTA_INTERACTION
SE_DIFFERENTIAL = 0.030            # given by the text for delta1 + 12 delta2
EDUC_PLOT_MAX = 18
BETA_EXPER, BETA_EXPER_SQ = 0.052, -0.001
EXPER_SUPPORT_MAX = 45             # exper ranges between 0 and 45 in the sample
EXPER_PLOT_MAX = 55
BETA_FEMALE, SE_FEMALE = -0.095, 0.024
HETERO_TESTS = {                   # name: (LM statistic, degrees of freedom, p-value)
    "White": (22.10, 12, 0.0364),
    "Breusch-Pagan": (7.25, 6, 0.2983),
}

# Exercise 2 -- log consumption c_t and log income y_t, quarterly
ADF_CRIT = -2.89
NORMAL_CRIT_LEFT = -1.645          # drawn only to make the wrong decision visible
ADF_AXIS_MIN, ADF_AXIS_MAX = -7.2, -1.0
ADF_STAT = {                       # series: (levels, first differences)
    "$c_t$": (-1.84, -6.42),
    "$y_t$": (-2.11, -5.98),
}
ADF_ROWS = (1.0, 0.0)              # vertical position of each series, in ADF_STAT order
EG_STAT, EG_CRIT = -3.65, -3.34
EG_AXIS_MIN, EG_AXIS_MAX = -4.3, -2.6
DOLS_ALPHA, DOLS_BETA, SE_DOLS_BETA = 0.420, 0.880, 0.050
BETA_NULL = 1.0                    # proportionality between consumption and income
T_PROPORTIONALITY = (DOLS_BETA - BETA_NULL) / SE_DOLS_BETA
ECM_CONST, ECM_SHORT, ECM_ADJUST = 0.003, 0.35, 0.25
C_PREVIOUS, Y_PREVIOUS, DELTA_Y = 4.10, 4.00, -0.02
ECM_DISEQUILIBRIUM = C_PREVIOUS - DOLS_ALPHA - DOLS_BETA * Y_PREVIOUS
TARGET_ABSORBED = 0.40
REMAINING_SHARE = 1 - TARGET_ABSORBED
HORIZON_MAX = 5
ACF = [0.62, 0.38, 0.24, 0.15, 0.09]
PACF = [0.63, 0.02, -0.04, 0.01, 0.00]


def decimal_comma(value, decimals=4):
    """Format `value` as plain text with a decimal comma and a typographic minus."""
    return f"{value:.{decimals}f}".replace(".", ",").replace("-", MINUS_SIGN)


def math_decimal_comma(value, decimals):
    """Format `value` for mathtext: the braces keep the comma from adding a space."""
    return es.math_number(value, f".{decimals}f")


def percent_label(share):
    """Format a share in [0, 1] as a whole percentage, e.g. 0.05 -> "5%"."""
    return f"{share:.0%}"


def _hide_y_axis(ax):
    """Drop the vertical axis of a one-dimensional number-line panel."""
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.grid(axis="y", visible=False)


def _percent_interval(estimate, standard_error):
    """Return (estimate, lower, upper) of the 95% interval, scaled to percentage points."""
    half_width = Z_95 * standard_error
    return (TO_PERCENT * estimate,
            TO_PERCENT * (estimate - half_width),
            TO_PERCENT * (estimate + half_width))


# ============================== D1 -- differential of training at 12 years of schooling
def draw_training_differential():
    """Confidence interval of the training differential: zero lies inside."""
    fig, ax = plt.subplots(figsize=(6.1, 1.95))
    es.ci_line(*_percent_interval(DIFFERENTIAL_AT_REFERENCE, SE_DIFFERENTIAL),
               h0=0.0, ax=ax, decimals=2, unit="%",
               xlabel=f"differenziale con {EDUC_REFERENCE} anni di istruzione  "
                      f"(${TO_PERCENT}\\,(\\delta_1+{EDUC_REFERENCE}\\,\\delta_2)$)",
               title=f"IC al {percent_label(CONFIDENCE_LEVEL)} su "
                     f"$\\delta_1+{EDUC_REFERENCE}\\,\\delta_2$: lo zero cade nell'intervallo")
    fig.tight_layout()
    es.save(fig, OUT / "d01-differenziale-training.pdf")


# ================================= D2 -- return to schooling with and without training
def _draw_schooling_lines(ax):
    """Draw the lines without and with training and mark where they cross."""
    slope_trained = BETA_EDUC + DELTA_INTERACTION
    educ = np.linspace(0, EDUC_PLOT_MAX, 100)
    crossing = -DELTA_TRAINING / DELTA_INTERACTION
    ax.plot(educ, BETA_EDUC * educ, color=es.BLUE, lw=1.7,
            label=f"senza training: pendenza ${math_decimal_comma(BETA_EDUC, 3)}$")
    ax.plot(educ, DELTA_TRAINING + slope_trained * educ, color=es.RED, lw=1.7,
            label=f"con training: pendenza ${math_decimal_comma(slope_trained, 3)}$")
    ax.axvline(EDUC_REFERENCE, color=es.TEAL, ls=":", lw=1.1)
    ax.plot([crossing], [BETA_EDUC * crossing], "o", color=es.INK, ms=5, zorder=6)
    ax.annotate(f"le rette si incrociano a ${math_decimal_comma(crossing, 0)}$ anni",
                xy=(crossing, BETA_EDUC * crossing), xytext=(-8, 16),
                textcoords="offset points", ha="right", fontsize=8.3, color=es.INK)


def draw_schooling_return():
    """Two schooling lines: the slopes differ by delta2 and the lines cross at 10 years."""
    fig, ax = plt.subplots(figsize=(6.1, 3.0))
    _draw_schooling_lines(ax)
    ax.annotate(f"{EDUC_REFERENCE} anni: scarto "
                f"$+{math_decimal_comma(DIFFERENTIAL_AT_REFERENCE, 3)}$",
                xy=(EDUC_REFERENCE, 0.4), xytext=(6, 0),
                textcoords="offset points", fontsize=8.3, color=es.TEAL)
    ax.set_xlabel("anni di istruzione")
    ax.set_ylabel("contributo a log(wage)\n(a parità di exper, female)")
    ax.set_title(f"$t(\\delta_2)={math_decimal_comma(T_INTERACTION, 3)}$: "
                 "i due rendimenti marginali differiscono")
    es.commas(ax)
    ax.legend(loc="upper left")
    fig.tight_layout()
    es.save(fig, OUT / "d02-rendimento-istruzione.pdf")


# ==================================== D3 -- experience profile and its turning point
def _draw_experience_panel(ax, exper, curve, turning, ylabel):
    """Draw one curve of the experience profile with the out-of-sample band."""
    ax.axvspan(EXPER_SUPPORT_MAX, exper[-1], color=es.REDBG, zorder=0)
    ax.axvline(turning, color=es.RED, ls="--", lw=1.1)
    ax.plot(exper, curve, color=es.BLUE, lw=1.7)
    ax.set_xlabel("exper (anni)")
    ax.set_ylabel(ylabel)
    ax.set_xlim(0, exper[-1])
    es.commas(ax)


def draw_experience_profile():
    """Concave experience profile: the maximum lies inside the sampled support."""
    turning = -BETA_EXPER / (2 * BETA_EXPER_SQ)
    exper = np.linspace(0, EXPER_PLOT_MAX, 200)
    curves = (BETA_EXPER * exper + BETA_EXPER_SQ * exper**2,
              BETA_EXPER + 2 * BETA_EXPER_SQ * exper)
    fig, axes = plt.subplots(1, 2, figsize=(6.1, 2.9))
    for ax, curve, ylabel in zip(axes, curves,
                                 ("contributo a log(wage)", "effetto marginale di exper")):
        _draw_experience_panel(ax, exper, curve, turning, ylabel)
    peak = BETA_EXPER * turning + BETA_EXPER_SQ * turning**2
    axes[0].plot([turning], [peak], "o", color=es.RED, ms=6, zorder=6)
    axes[0].set_title(f"(a) massimo a ${math_decimal_comma(turning, 0)}$ anni", fontsize=9.5)
    axes[1].axhline(0, color=es.GRAY, lw=0.8)
    axes[1].set_title(f"(b) ${math_decimal_comma(BETA_EXPER, 3)}"
                      f"-{math_decimal_comma(-2 * BETA_EXPER_SQ, 3)}\\,$exper", fontsize=9.5)
    axes[1].annotate("fuori dal\ncampione", xy=((EXPER_SUPPORT_MAX + exper[-1]) / 2, 0.03),
                     ha="center", fontsize=8, color=es.RED)
    fig.tight_layout()
    es.save(fig, OUT / "d03-esperienza-massimo.pdf")


# ======================================== D4 -- gender coefficient: significant, not causal
def draw_female_coefficient():
    """Confidence interval of the female coefficient: zero lies outside."""
    fig, ax = plt.subplots(figsize=(6.1, 1.95))
    es.ci_line(*_percent_interval(BETA_FEMALE, SE_FEMALE),
               h0=0.0, ax=ax, decimals=2, unit="%",
               xlabel=f"differenziale salariale delle donne  (${TO_PERCENT}\\,\\beta_4$)",
               title=f"IC al {percent_label(CONFIDENCE_LEVEL)} su $\\beta_4$: "
                     "lo zero è fuori dall'intervallo")
    fig.tight_layout()
    es.save(fig, OUT / "d04-coefficiente-female.pdf")


# ====================================== D5 -- White and Breusch-Pagan p-values vs 5%
def _draw_pvalue_bars(ax, top_row):
    """Draw one bar per heteroskedasticity test, red where H0 is rejected."""
    rows = range(top_row, -1, -1)
    for row_y, (name, (lm_statistic, degrees_of_freedom, pvalue)) in zip(
            rows, HETERO_TESTS.items()):
        color = es.RED if pvalue < SIGNIFICANCE_LEVEL else es.BLUE
        ax.barh(row_y, pvalue, height=0.38, color=color, alpha=0.8, edgecolor=color, lw=0.8)
        # Starting right of the 5% line keeps the dashed line from striking through the text.
        ax.text(SIGNIFICANCE_LEVEL + 0.008, row_y + 0.26,
                f"{name}: LM = {decimal_comma(lm_statistic, 2)}, "
                f"{degrees_of_freedom} g.d.l., p = {decimal_comma(pvalue, 4)}",
                ha="left", va="bottom", fontsize=8.4)


def draw_heteroskedasticity_pvalues():
    """P-values of the two heteroskedasticity tests against the 5% level."""
    top_row = len(HETERO_TESTS) - 1
    fig, ax = plt.subplots(figsize=(6.1, 2.7))
    _draw_pvalue_bars(ax, top_row)
    ax.axvline(SIGNIFICANCE_LEVEL, color=es.RED, ls="--", lw=1.2)
    ax.annotate(percent_label(SIGNIFICANCE_LEVEL), xy=(SIGNIFICANCE_LEVEL, top_row + 0.78),
                xytext=(4, 0), textcoords="offset points", fontsize=8.5, color=es.RED)
    ax.set_yticks([])
    ax.set_ylim(-0.4, top_row + 0.95)
    ax.set_xlim(0, 0.34)
    ax.set_xlabel("p-value ($H_0$: omoschedasticità)")
    ax.set_title(f"White rifiuta $H_0$ al {percent_label(SIGNIFICANCE_LEVEL)}, "
                 "Breusch-Pagan no")
    es.commas(ax, "x", decimals=2)
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    es.save(fig, OUT / "d05-white-breusch-pagan.pdf")


# ================================== D6 -- ADF statistics against -2,89 (and the wrong -1,645)
def _plot_adf_points(ax):
    """Mark the level and first-difference statistic of each series on its own row."""
    for row, (level, diff) in zip(ADF_ROWS, ADF_STAT.values()):
        first = row == ADF_ROWS[0]
        ax.plot([level], [row], "o", color=es.BLUE, ms=8, zorder=5,
                label="livelli" if first else None)
        ax.plot([diff], [row], "D", color=es.GREEN, ms=8, zorder=5,
                label="differenze prime" if first else None)
        for value in (level, diff):
            ax.annotate(decimal_comma(value, 2), xy=(value, row), xytext=(-7, 9),
                        textcoords="offset points", ha="center", fontsize=8.4,
                        bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.85))


def draw_adf_statistics():
    """ADF statistics for levels and differences against the ADF critical value."""
    adf_crit_label = math_decimal_comma(ADF_CRIT, 2)
    fig, ax = plt.subplots(figsize=(6.1, 2.6))
    ax.axvspan(ADF_AXIS_MIN, ADF_CRIT, color=es.GREENBG, alpha=0.9)
    ax.axvline(ADF_CRIT, color=es.RED, ls="--", lw=1.3)
    ax.axvline(NORMAL_CRIT_LEFT, color=es.GRAY, ls=":", lw=1.2)
    ax.annotate(f"${adf_crit_label}$ (ADF)", xy=(ADF_CRIT, 1.55), xytext=(-4, 0),
                textcoords="offset points", ha="right", va="top", fontsize=8.5, color=es.RED)
    ax.annotate(f"${math_decimal_comma(NORMAL_CRIT_LEFT, 3)}$\n(gaussiana: non valido)",
                xy=(NORMAL_CRIT_LEFT, 1.55), xytext=(4, 0), textcoords="offset points",
                ha="left", va="top", fontsize=8.2, color=es.GRAY)
    _plot_adf_points(ax)
    ax.set_yticks(list(ADF_ROWS))
    ax.set_yticklabels(list(ADF_STAT))
    ax.set_ylim(-0.75, 1.65)
    ax.set_xlim(ADF_AXIS_MIN, ADF_AXIS_MAX)
    ax.set_xlabel(f"statistica ADF (con costante); a sinistra di ${adf_crit_label}$ "
                  "si rifiuta $H_0$")
    ax.grid(axis="y", visible=False)
    es.commas(ax, "x", decimals=0)
    ax.legend(loc="lower left", ncol=2)
    fig.tight_layout()
    es.save(fig, OUT / "d06-adf-livelli-differenze.pdf")


# ============================ D7 -- Engle-Granger statistic and the test of beta = 1
def _eg_panel(ax):
    """Draw the Engle-Granger statistic against its own critical value."""
    eg_crit_label = math_decimal_comma(EG_CRIT, 2)
    ax.axvspan(EG_AXIS_MIN, EG_CRIT, color=es.GREENBG, alpha=0.9)
    ax.axvline(EG_CRIT, color=es.RED, ls="--", lw=1.3)
    ax.axvline(ADF_CRIT, color=es.GRAY, ls=":", lw=1.1)
    ax.plot([EG_STAT], [0.5], "D", color=es.GREEN, ms=10, zorder=5)
    ax.annotate(f"EG $={math_decimal_comma(EG_STAT, 2)}$", xy=(EG_STAT, 0.5), xytext=(0, -22),
                textcoords="offset points", ha="center", fontsize=9, color=es.GREEN,
                fontweight="bold")
    ax.annotate(f"${eg_crit_label}$ (EG)", xy=(EG_CRIT, 0.95), xytext=(4, 0),
                textcoords="offset points", fontsize=8.5, color=es.RED, va="top")
    ax.annotate(f"${math_decimal_comma(ADF_CRIT, 2)}$: critico ADF,\nnon di EG",
                xy=(ADF_CRIT, 0.95), xytext=(4, 0),
                textcoords="offset points", fontsize=8.2, color=es.GRAY, va="top")
    ax.set_xlim(EG_AXIS_MIN, EG_AXIS_MAX)
    ax.set_ylim(0, 1)
    _hide_y_axis(ax)
    ax.set_xlabel("statistica ADF sui residui $\\hat e_t$ ($H_0$: assenza di cointegrazione)")
    ax.set_title(f"(a) a sinistra di ${eg_crit_label}$ si rifiuta $H_0$", fontsize=9.5)
    es.commas(ax, "x", decimals=1)


def _proportionality_panel(ax):
    """Draw the 95% interval of beta with the value 1 of H0."""
    half_width = Z_95 * SE_DOLS_BETA
    lower, upper = DOLS_BETA - half_width, DOLS_BETA + half_width
    ax.hlines(0, lower, upper, color=es.BLUE, lw=5, alpha=0.5)
    ax.plot([DOLS_BETA], [0], "o", color=es.BLUE, ms=7, zorder=5)
    ax.plot([BETA_NULL], [0], "D", color=es.RED, ms=8, zorder=6)
    ax.annotate("stima " + decimal_comma(DOLS_BETA, 3), xy=(DOLS_BETA, 0.2), ha="center",
                fontsize=9, color=es.BLUE, fontweight="bold")
    ax.annotate(f"$H_0$: $\\beta={math_decimal_comma(BETA_NULL, 0)}$ (fuori: rifiuto)",
                xy=(BETA_NULL, 0.2), ha="center", fontsize=8.5, color=es.RED,
                fontweight="bold")
    for bound, side in ((lower, -1), (upper, 1)):
        ax.annotate(decimal_comma(bound, 3), xy=(bound, -0.18), xytext=(4 * side, 0),
                    textcoords="offset points", ha="center", va="top", fontsize=8.5,
                    color=es.BLUE)
    ax.set_xlim(0.74, 1.05)
    ax.set_ylim(-0.6, 0.6)
    _hide_y_axis(ax)
    ax.set_xlabel("elasticità di lungo periodo $\\beta$")
    ax.set_title(f"(b) IC al {percent_label(CONFIDENCE_LEVEL)} su $\\beta$: "
                 f"$t={math_decimal_comma(T_PROPORTIONALITY, 1)}$, "
                 f"il valore {math_decimal_comma(BETA_NULL, 0)} è fuori", fontsize=9.5)
    es.commas(ax, "x", decimals=2)


def draw_cointegration_proportionality():
    """Cointegration test (panel a) and proportionality test beta = 1 (panel b)."""
    fig, axes = plt.subplots(2, 1, figsize=(6.1, 3.9))
    _eg_panel(axes[0])
    _proportionality_panel(axes[1])
    fig.tight_layout()
    es.save(fig, OUT / "d07-cointegrazione-proporzionalita.pdf")


# =================================== D8 -- the three contributions to the forecast of dc
def _draw_contribution_bars(ax, steps, total):
    """Stack the contributions as a waterfall and add the bar of their total."""
    base = 0.0
    for position, (_, value) in enumerate(steps):
        ax.bar(position, value, bottom=base, width=0.55,
               color=es.BLUE if value > 0 else es.RED, alpha=0.85)
        ax.annotate(("+" if value > 0 else MINUS_SIGN) + decimal_comma(abs(value), 3),
                    xy=(position, max(base, base + value)), xytext=(0, 4),
                    textcoords="offset points", ha="center", fontsize=8.6)
        base += value
    ax.bar(len(steps), total, width=0.55, color=es.GREEN, alpha=0.85)
    ax.annotate(decimal_comma(total, 3), xy=(len(steps), total), xytext=(0, 4),
                textcoords="offset points", ha="center", fontsize=8.8, fontweight="bold")


def draw_ecm_contributions():
    """Waterfall of the ECM forecast: the adjustment term outweighs the income term."""
    steps = [("costante", ECM_CONST),
             (f"${math_decimal_comma(ECM_SHORT, 2)}\\,\\Delta y_t$", ECM_SHORT * DELTA_Y),
             (f"${math_decimal_comma(ECM_ADJUST, 2)}\\,e_{{t-1}}$",
              ECM_ADJUST * ECM_DISEQUILIBRIUM)]
    total = sum(value for _, value in steps)
    fig, ax = plt.subplots(figsize=(6.1, 2.9))
    _draw_contribution_bars(ax, steps, total)
    ax.axhline(0, color=es.GRAY, lw=0.8)
    ax.set_xticks(range(len(steps) + 1))
    ax.set_xticklabels([label for label, _ in steps] + ["$\\Delta\\hat c_t$"])
    ax.set_ylim(-0.012, 0.05)
    ax.set_ylabel("contributo a $\\Delta c_t$")
    ax.set_title(f"$e_{{t-1}}={math_decimal_comma(ECM_DISEQUILIBRIUM, 3)}$: i consumi salgono "
                 f"($\\hat c_t={math_decimal_comma(C_PREVIOUS + total, 3)}$)")
    ax.grid(axis="x", visible=False)
    es.commas(ax, "y", decimals=2)
    fig.tight_layout()
    es.save(fig, OUT / "d08-ecm-contributi.pdf")


# ===================================== D9 -- path of the disequilibrium under the ECM term
def draw_ecm_disequilibrium():
    """Share of the initial disequilibrium left after h adjustments, for two signs."""
    horizon = np.arange(0, HORIZON_MAX + 1)
    adjust_label = math_decimal_comma(ECM_ADJUST, 2)
    fig, ax = plt.subplots(figsize=(6.1, 3.0))
    ax.plot(horizon, (1 + ECM_ADJUST) ** horizon, "o-", color=es.RED, lw=1.6, ms=4.5,
            label=f"$\\lambda=+{adjust_label}$ (testo): "
                  f"${math_decimal_comma(1 + ECM_ADJUST, 2)}^h$")
    ax.plot(horizon, (1 - ECM_ADJUST) ** horizon, "o--", color=es.GRAY, lw=1.2, ms=4,
            label=f"$\\lambda=-{adjust_label}$ (ipotetico): "
                  f"${math_decimal_comma(1 - ECM_ADJUST, 2)}^h$")
    ax.axhline(REMAINING_SHARE, color=es.AMBER, ls=":", lw=1.3)
    ax.annotate(f"soglia: {percent_label(TARGET_ABSORBED)} assorbito "
                f"(resta il {percent_label(REMAINING_SHARE)})",
                xy=(horizon[-1], REMAINING_SHARE),
                xytext=(0, 5), textcoords="offset points", ha="right", fontsize=8.4,
                color=es.AMBER)
    ax.set_xlabel("aggiustamenti dopo il disequilibrio in $t-1$ ($h=1$ è quello di $t$)")
    ax.set_ylabel("quota del disequilibrio iniziale\nancora presente")
    ax.set_title("con $\\lambda>0$ il disequilibrio cresce: "
                 f"il {percent_label(TARGET_ABSORBED)} non viene mai assorbito")
    es.commas(ax, "y", decimals=1)
    ax.set_xlim(-0.2, horizon[-1] + 0.2)
    ax.legend(loc="upper left")
    fig.tight_layout()
    es.save(fig, OUT / "d09-ecm-disequilibrio.pdf")


# ===================== D10 -- numerical ACF and PACF of the centred first differences
def _draw_stems(ax, lags, values, label):
    """Draw the stems of one correlogram on its own panel."""
    ax.axhline(0, color=es.GRAY, lw=0.8)
    ax.vlines(lags, 0, values, color=es.BLUE, lw=2.4)
    ax.plot(lags, values, "o", ms=4.5, color=es.BLUE, mfc="white", mec=es.BLUE, zorder=5)
    ax.set_ylabel(label)
    ax.set_ylim(-0.15, 0.75)
    es.commas(ax, "y", decimals=1)


def draw_acf_pacf():
    """Stems of the given ACF and PACF, with the geometric decay of an AR(1)."""
    lags = np.arange(1, len(ACF) + 1)
    fig, axes = plt.subplots(2, 1, figsize=(6.1, 3.9), sharex=True)
    for ax, values, label in ((axes[0], ACF, "ACF"), (axes[1], PACF, "PACF")):
        _draw_stems(ax, lags, values, label)
    axes[0].plot(lags, ACF[0] ** lags, "s--", color=es.RED, lw=1.1, ms=4,
                 label=f"${math_decimal_comma(ACF[0], 2)}^{{\\,h}}$: decadimento di un AR(1)")
    axes[0].legend(loc="upper right")
    axes[1].annotate("un solo valore alto,\npoi $\\approx 0$: AR(1)", xy=(1, PACF[0]),
                     xytext=(18, -4), textcoords="offset points", fontsize=8.4,
                     color=es.RED, fontweight="bold",
                     arrowprops=dict(arrowstyle="->", color=es.RED, lw=1.0))
    axes[1].set_xlabel("ritardo (il testo non fornisce $T$: nessuna banda "
                       f"$\\pm {math_decimal_comma(Z_95, 2)}/\\sqrt{{T}}$)")
    axes[1].set_xticks(lags)
    fig.tight_layout()
    es.save(fig, OUT / "d10-acf-pacf-numerici.pdf")


if __name__ == "__main__":
    for draw_figure in (draw_training_differential, draw_schooling_return,
                        draw_experience_profile, draw_female_coefficient,
                        draw_heteroskedasticity_pvalues, draw_adf_statistics,
                        draw_cointegration_proportionality, draw_ecm_contributions,
                        draw_ecm_disequilibrium, draw_acf_pacf):
        draw_figure()
    print("fatto.")
