#!/usr/bin/env python3
"""Figures for the solution of the Econometria exam of 16 January 2024.

Every figure shows the decision written in the answer to one question. Values
come from the regression outputs printed in the exam text; the ACF and PACF
bars of question 10 are measured on the pixels of the exam's Figure 2 and are
declared as approximate in the caption of the Markdown source.

    python3 figure/2024-01-16/plots.py
"""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import numpy as np
import matplotlib.pyplot as plt
import econstyle as es
from scipy import stats

es.use()
OUT = pathlib.Path(__file__).resolve().parent

# ====================================================================== data
# Exercise 1: nettfa on log(inc), age, e401k, male, log(inc) x e401k
B_LINC = 22.3235
B_E401K = -78.4839
B_MALE, SE_MALE = 4.29194, 1.46713
B_INTER = 23.8894
SLOPE_WITH_PLAN = B_LINC + B_INTER

# Auxiliary regression of the squared residuals: t ratios as printed
AUX_T = {"l_inc": 1.9400, "age": 1.5661, "e401k": -1.0175,
         "male": 1.7934, "e401k:l_inc": 2.7626}

SIGNIFICANCE = 0.05                     # level of every test and interval of the exam
SIGNIFICANCE_LABEL = f"{SIGNIFICANCE:.0%}"
CONFIDENCE_LABEL = f"{1 - SIGNIFICANCE:.0%}"
Z_TWO_SIDED = stats.norm.ppf(1 - SIGNIFICANCE / 2)  # 1.96, the only quantile the course uses
T_AXIS_LIMIT = 3.6                      # half-width of the t-ratio axis
DOLLARS_PER_WEALTH_UNIT = 1000          # nettfa is measured in thousands of dollars
WEALTH_TARGET = 2.0                     # 2000 dollars, wealth is in thousands
HYPOTHESIZED_SLOPE = 250.0              # 5 / 0.02 from question 2
INCOME_CHANGE_Q2 = 0.02                 # +2% read as Delta log(inc)
INCOME_FOR_Q3 = 100.0                   # 100 thousand dollars
GAP_Q4 = 4.0                            # 4000 dollars

# Exercise 2: annual data 1913-1984, values given by the text
ADF_GFR, ADF_PE = -3.306, -2.871
ADF_CRITICAL_TEXT = -2.38
ADF_CRITICAL_TABLE = -2.89              # drawn only to support a Precisazione
EG_P_VALUE = 0.68
QLR_P_VALUE = 2.37259e-18
N_DIFFERENCES = 71                      # 72 annual observations, then one difference

# ACF/PACF of the differenced series, measured on Figure 2 of the text
# (calibrated on the +-1.96/sqrt(71) bands, lags 1..14)
ACF_BARS = [0.45, 0.17, -0.23, -0.13, -0.21, -0.08, -0.10,
            0.04, 0.07, 0.19, 0.15, 0.14, -0.13, -0.22]
PACF_BARS = [0.44, -0.04, -0.38, 0.19, -0.17, -0.07, 0.01,
             0.01, 0.04, 0.12, 0.01, 0.04, -0.22, -0.08]
ACF_PEAK_LAG = 1                        # the bar lists start at lag 1
PACF_PEAK_LAG = 3


def decimal_comma(value, decimals=4):
    """Format `value` with `decimals` places, a decimal comma and a typographic minus."""
    return f"{value:.{decimals}f}".replace(".", ",").replace("-", "−")


def scientific_mathtext(value, decimals):
    """Format `value` as mantissa times a power of ten, for use inside mathtext."""
    mantissa, exponent = f"{value:.{decimals}e}".split("e")
    return f"{mantissa.replace('.', '{,}')}\\cdot10^{{{int(exponent)}}}"


def mark_point(ax, x, y, text, colour, offset, **text_kwargs):
    """Draw a marker at (x, y) and a bold label displaced by `offset` points."""
    ax.plot([x], [y], "o", color=colour, ms=7, zorder=6)
    ax.annotate(text, xy=(x, y), xytext=offset, textcoords="offset points",
                color=colour, fontweight="bold", **text_kwargs)


def bare_strip(ax):
    """Turn `ax` into a one-dimensional strip: no y axis, no horizontal grid."""
    ax.set_ylim(-1, 1)
    ax.set_yticks([])
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)


# ================================================ D1 -- income rise for +2000 $
def d01():
    """Wealth gained from an income rise, for holders and non-holders of the plan."""
    rise_pct = np.linspace(0, 12, 300)
    fig, ax = plt.subplots(figsize=(6.1, 3.1))
    # Labels sit where the other group's line does not cross them
    for slope, colour, name, label_offset, label_align in (
            (SLOPE_WITH_PLAN, es.BLUE, "e401k = 1", (-8, 12), "right"),
            (B_LINC, es.TEAL, "e401k = 0", (8, -30), "left")):
        ax.plot(rise_pct, slope * np.log1p(rise_pct / 100), color=colour, lw=1.7,
                label=name)
        exact = 100 * np.expm1(WEALTH_TARGET / slope)
        approx = 100 * WEALTH_TARGET / slope
        mark_point(ax, exact, WEALTH_TARGET,
                   f"+{decimal_comma(exact, 2)}%\n"
                   f"(approssimato {decimal_comma(approx, 2)}%)", colour,
                   label_offset, fontsize=8.2, ha=label_align)
    ax.axhline(WEALTH_TARGET, color=es.RED, ls="--", lw=1.1)
    ax.annotate(f"richiesto: +{WEALTH_TARGET:.0f} "
                f"({WEALTH_TARGET * DOLLARS_PER_WEALTH_UNIT:.0f} dollari)",
                xy=(0.15, WEALTH_TARGET),
                xytext=(0, -6), textcoords="offset points", va="top",
                fontsize=8.2, color=es.RED)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 3.6)
    ax.set_xlabel("aumento percentuale del reddito")
    ax.set_ylabel("incremento atteso di nettfa (migliaia di dollari)")
    es.commas(ax)
    ax.legend(loc="upper left", fontsize=8.5)
    fig.tight_layout()
    es.save(fig, OUT / "d01-aumento-reddito.pdf")


# ========================================== D2 -- 5000 $ for a 2% rise: H0 line
def d02():
    """Expected wealth change per unit of log-income change: estimate against H0."""
    log_income_change = np.linspace(0, 0.03, 100)
    fig, ax = plt.subplots(figsize=(6.1, 3.1))
    ax.plot(log_income_change, SLOPE_WITH_PLAN * log_income_change, color=es.BLUE, lw=1.7,
            label="stima: $\\hat\\beta_1+\\hat\\beta_5$ = "
                  f"{decimal_comma(SLOPE_WITH_PLAN, 4)}")
    ax.plot(log_income_change, HYPOTHESIZED_SLOPE * log_income_change, "--",
            color=es.RED, lw=1.5,
            label=f"$H_0$: $\\beta_1+\\beta_5$ = {HYPOTHESIZED_SLOPE:.0f}")
    ax.axvline(INCOME_CHANGE_Q2, color=es.GRAY, ls=":", lw=1.1)
    mark_point(ax, INCOME_CHANGE_Q2, SLOPE_WITH_PLAN * INCOME_CHANGE_Q2,
               decimal_comma(SLOPE_WITH_PLAN * INCOME_CHANGE_Q2, 2), es.BLUE, (8, -4),
               fontsize=8.8, ha="left", va="top")
    mark_point(ax, INCOME_CHANGE_Q2, HYPOTHESIZED_SLOPE * INCOME_CHANGE_Q2,
               decimal_comma(HYPOTHESIZED_SLOPE * INCOME_CHANGE_Q2, 2), es.RED, (8, -4),
               fontsize=8.8, ha="left", va="top")
    ax.set_xlim(0, 0.03)
    ax.set_ylim(0, 7.6)
    ax.set_xlabel("$\\Delta\\log(\\mathrm{inc})$ "
                  f"({decimal_comma(INCOME_CHANGE_Q2, 2)} = reddito "
                  f"$+{100 * INCOME_CHANGE_Q2:.0f}\\%$)")
    ax.set_ylabel("variazione attesa di nettfa (migliaia di dollari)")
    es.commas(ax)
    ax.legend(loc="upper left", fontsize=8.5)
    fig.tight_layout()
    es.save(fig, OUT / "d02-variazione-attesa-2pct.pdf")


# ============================================ D3 -- differential at inc = 100
def d03():
    """Plan-versus-no-plan wealth differential as a function of income."""
    income = np.linspace(5, 200, 400)
    differential = B_E401K + B_INTER * np.log(income)
    differential_at_q3_income = B_E401K + B_INTER * np.log(INCOME_FOR_Q3)
    zero_income = float(np.exp(-B_E401K / B_INTER))

    fig, ax = plt.subplots(figsize=(6.1, 3.1))
    ax.plot(income, differential, color=es.BLUE, lw=1.7,
            label="$\\hat\\beta_3+\\hat\\beta_5\\log(\\mathrm{inc})$")
    ax.axhline(0, color=es.GRAY, lw=0.8)
    for colour, region in ((es.GREENBG, differential > 0), (es.REDBG, differential <= 0)):
        ax.fill_between(income, differential, 0, where=region, color=colour, alpha=0.9)
    mark_point(ax, INCOME_FOR_Q3, differential_at_q3_income,
               f"inc = {INCOME_FOR_Q3:.0f}: {decimal_comma(differential_at_q3_income, 2)} "
               "(migliaia di dollari)", es.RED,
               (-10, 10), ha="right", fontsize=8.8)
    ax.plot([zero_income], [0], "s", color=es.AMBER, ms=6, zorder=6)
    ax.annotate(f"differenziale nullo a inc $\\simeq$ {decimal_comma(zero_income, 1)}",
                xy=(zero_income, 0), xytext=(8, -22), textcoords="offset points",
                fontsize=8.2, color=es.AMBER)
    ax.set_xlabel("reddito inc (migliaia di dollari)")
    ax.set_ylabel("differenziale di nettfa (migliaia di dollari)")
    ax.set_xlim(0, 200)
    es.commas(ax)
    ax.legend(loc="lower right", fontsize=8.5)
    fig.tight_layout()
    es.save(fig, OUT / "d03-differenziale-e401k.pdf")


# ============================================ D4 -- 4000 $ gap between sexes
def d04():
    """Confidence interval for the coefficient of male with the hypothesized 4."""
    lower = B_MALE - Z_TWO_SIDED * SE_MALE
    upper = B_MALE + Z_TWO_SIDED * SE_MALE
    fig, ax = plt.subplots(figsize=(6.1, 1.95))
    es.ci_line(B_MALE, lower, upper, h0=GAP_Q4, ax=ax, decimals=4,
               xlabel="$\\beta_4$ = differenza uomini $-$ donne (migliaia di dollari)",
               title=f"IC al {CONFIDENCE_LABEL} su $\\beta_4$: il valore {GAP_Q4:.0f} "
                     "cade nell'intervallo")
    fig.tight_layout()
    es.save(fig, OUT / "d04-differenza-uomini-donne.pdf")


# ===================================== D5 -- auxiliary regression: t ratios
def d05():
    """t ratios of the auxiliary regression against the +-1.96 band."""
    names = list(AUX_T)
    row_positions = np.arange(len(names))[::-1]
    fig, ax = plt.subplots(figsize=(6.1, 2.9))
    ax.axvspan(-Z_TWO_SIDED, Z_TWO_SIDED, color=es.BLUEBG, zorder=0)
    for row_y, name in zip(row_positions, names):
        t_ratio = AUX_T[name]
        colour = es.RED if abs(t_ratio) > Z_TWO_SIDED else es.BLUE
        ax.barh(row_y, t_ratio, height=0.55, color=colour, alpha=0.85)
        # Values go in a fixed column: next to the bar they hit the +-1.96 line
        ax.text(T_AXIS_LIMIT - 0.1, row_y, decimal_comma(t_ratio, 4), va="center", ha="right",
                fontsize=8.4, color=es.INK)
    for edge in (-Z_TWO_SIDED, Z_TWO_SIDED):
        ax.axvline(edge, color=es.RED, ls="--", lw=1.1)
    ax.axvline(0, color=es.GRAY, lw=0.8)
    ax.set_yticks(row_positions)
    ax.set_yticklabels(names)
    ax.set_xlim(-T_AXIS_LIMIT, T_AXIS_LIMIT)
    ax.set_xlabel("rapporto $t$ nella regressione di $\\hat\\epsilon^2$ "
                  f"(banda $\\pm${decimal_comma(Z_TWO_SIDED, 2)})")
    ax.set_title("solo e401k:l_inc esce dalla banda", loc="left")
    es.commas(ax, "x", decimals=1)
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    es.save(fig, OUT / "d05-regressione-ausiliaria.pdf")


# ================================== D6 -- measurement error: attenuation factor
def d06():
    """Attenuation factor of OLS under classical measurement error."""
    noise_to_signal = np.linspace(0, 2, 200)
    fig, ax = plt.subplots(figsize=(6.1, 2.9))
    ax.plot(noise_to_signal, 1 / (1 + noise_to_signal), color=es.BLUE, lw=1.7,
            label="$\\mathrm{Var}(a)/[\\mathrm{Var}(a)+\\mathrm{Var}(v)]$")
    ax.axhline(1, color=es.RED, ls="--", lw=1.1)
    ax.annotate("valore vero: $\\beta_2$ (nessun errore, $v=0$)", xy=(2.0, 1.0),
                xytext=(0, 4), textcoords="offset points", ha="right",
                fontsize=8.2, color=es.RED)
    mark_point(ax, 1, 0.5, "$\\mathrm{Var}(v)=\\mathrm{Var}(a)$: la stima si dimezza",
               es.AMBER, (10, 6), fontsize=8.2)
    ax.set_xlim(0, 2)
    ax.set_ylim(0.2, 1.12)
    ax.set_xlabel("$\\mathrm{Var}(v)/\\mathrm{Var}(a)$, con $a$ = parte di age "
                  "non spiegata dagli altri regressori")
    ax.set_ylabel("limite in probabilità di $\\hat\\beta_2$ / $\\beta_2$")
    ax.set_title("figura illustrativa: attenuazione verso zero", loc="left", fontsize=9.3)
    es.commas(ax)
    ax.legend(loc="center right", fontsize=8.5)
    fig.tight_layout()
    es.save(fig, OUT / "d06-errore-di-misura.pdf")


# ================================================== D7 -- ADF against -2.38
def label_adf_critical_values(ax):
    """Annotate the critical value the text gives and the tabulated one it replaces."""
    ax.annotate(f"valore critico {SIGNIFICANCE_LABEL}\nfornito dal testo: "
                f"{decimal_comma(ADF_CRITICAL_TEXT, 2)}",
                xy=(ADF_CRITICAL_TEXT, 0.62), xytext=(5, 0),
                textcoords="offset points", fontsize=8.5, color=es.RED,
                fontweight="bold", va="center", ha="left")
    ax.axvline(ADF_CRITICAL_TABLE, color=es.GRAY, ls=":", lw=1.2)
    ax.annotate(f"{decimal_comma(ADF_CRITICAL_TABLE, 2)}\n(Precisazione)",
                xy=(ADF_CRITICAL_TABLE, -0.62), xytext=(-4, 0),
                textcoords="offset points", fontsize=8.0, color=es.GRAY,
                va="center", ha="right")


def d07():
    """ADF statistics of gfr and pe against the critical value given by the text."""
    left_edge, right_edge = -4.25, -1.00
    fig, ax = plt.subplots(figsize=(6.1, 2.6))
    ax.set_xlim(left_edge, right_edge)
    bare_strip(ax)
    ax.axvspan(left_edge, ADF_CRITICAL_TEXT, color=es.REDBG, alpha=0.75)
    ax.axvline(ADF_CRITICAL_TEXT, color=es.RED, lw=1.8)
    label_adf_critical_values(ax)
    # The pe label goes to the left of its marker: above it the dotted -2.89 line crosses it
    for value, label, height, offset, align, vert in (
            (ADF_GFR, "gfr", 0.22, (0, 12), "center", "bottom"),
            (ADF_PE, "pe", -0.22, (-10, 0), "right", "center")):
        mark_point(ax, value, height, f"{label}: {decimal_comma(value, 3)}", es.BLUE, offset,
                   ha=align, va=vert, fontsize=9)
    ax.annotate("regione di rifiuto di $H_0$ (radice unitaria)",
                xy=(left_edge + 0.08, -0.84), fontsize=8.5, color=es.RED,
                ha="left", va="center")
    ax.set_xlabel("statistica ADF (test unilaterale sinistro)")
    es.commas(ax, "x", decimals=2)
    fig.tight_layout()
    es.save(fig, OUT / "d07-adf-gfr-pe.pdf")


# ======================================= D8 / D9 -- p-values against the 5%
def d08():
    """Engle-Granger p-value of 68% against the 5% threshold."""
    fig, ax = plt.subplots(figsize=(6.1, 2.4))
    ax.set_xlim(0, 1)
    bare_strip(ax)
    ax.axvspan(0, SIGNIFICANCE, color=es.REDBG)
    ax.axvline(SIGNIFICANCE, color=es.RED, lw=1.6)
    ax.annotate(f"rifiuto di $H_0$ se p-value < {decimal_comma(SIGNIFICANCE, 2)}",
                xy=(SIGNIFICANCE, -0.62),
                xytext=(6, 0), textcoords="offset points", fontsize=8.5,
                color=es.RED, va="center")
    mark_point(ax, EG_P_VALUE, 0.15,
               f"Engle-Granger: p-value = {decimal_comma(EG_P_VALUE, 2)}\n"
               "non si rifiuta $H_0$ (assenza di cointegrazione)",
               es.BLUE, (0, 16), ha="center", fontsize=8.8)
    ax.set_xlabel("p-value del test sui residui $\\hat u_t$")
    es.commas(ax, "x", decimals=2)
    fig.tight_layout()
    es.save(fig, OUT / "d08-engle-granger.pdf")


def d09():
    """QLR p-value on a logarithmic axis, because it is of order 1e-18."""
    decades = (-20, -15, -10, -5, 0)
    fig, ax = plt.subplots(figsize=(6.1, 2.4))
    ax.set_xscale("log")
    ax.set_xlim(1e-20, 1)
    bare_strip(ax)
    ax.axvspan(1e-20, SIGNIFICANCE, color=es.REDBG)
    ax.axvline(SIGNIFICANCE, color=es.RED, lw=1.6)
    ax.annotate("rifiuto di $H_0$ (esiste un break)\n"
                f"se p-value < {decimal_comma(SIGNIFICANCE, 2)}",
                xy=(SIGNIFICANCE, -0.55), xytext=(-6, 0), textcoords="offset points",
                ha="right", fontsize=8.5, color=es.RED, va="center")
    mark_point(ax, QLR_P_VALUE, 0.15,
               f"QLR: p-value = ${scientific_mathtext(QLR_P_VALUE, 5)}$\n"
               "si rifiuta $H_0$: break nel 1943",
               es.BLUE, (14, 6), ha="left", fontsize=8.8)
    ax.set_xticks([10.0 ** k for k in decades])
    ax.set_xticklabels([f"$10^{{{k}}}$" for k in decades])
    ax.minorticks_off()
    ax.set_xlabel("p-value del test QLR (scala logaritmica)")
    fig.tight_layout()
    es.save(fig, OUT / "d09-qlr-break.pdf")


# ================================================== D10 -- ACF and PACF of dgfr
def d10():
    """ACF and PACF of the differenced series, with the 5% bands."""
    fig, axes = plt.subplots(2, 1, figsize=(6.1, 4.3), sharex=True)
    es.acf_pacf(ACF_BARS, PACF_BARS, n=N_DIFFERENCES, axes=axes,
                labels=("ACF letta dalla Figura 2", "PACF letta dalla Figura 2"))
    for ax in axes:
        ax.set_ylim(-0.48, 0.58)
        ax.set_xticks(range(0, 15, 2))
        ax.legend(loc="lower right", fontsize=7.4)
    arrow = dict(arrowstyle="->", color=es.RED, lw=1.0)
    axes[0].annotate("un solo picco, poi decadimento rapido",
                     xy=(ACF_PEAK_LAG, ACF_BARS[ACF_PEAK_LAG - 1]),
                     xytext=(30, -2), textcoords="offset points",
                     fontsize=8.2, color=es.RED, fontweight="bold", arrowprops=arrow)
    axes[1].annotate(f"picchi ai ritardi 1 e {PACF_PEAK_LAG}: AR({PACF_PEAK_LAG})",
                     xy=(PACF_PEAK_LAG, PACF_BARS[PACF_PEAK_LAG - 1]),
                     xytext=(34, 6), textcoords="offset points",
                     fontsize=8.2, color=es.RED, fontweight="bold", arrowprops=arrow)
    fig.tight_layout()
    es.save(fig, OUT / "d10-acf-pacf-dgfr.pdf")


if __name__ == "__main__":
    for draw in (d01, d02, d03, d04, d05, d06, d07, d08, d09, d10):
        draw()
    print("fatto.")
