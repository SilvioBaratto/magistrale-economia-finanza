#!/usr/bin/env python3
"""Figures for the 23 January 2026 Econometria exam solution.

Exercise 1 (university ranking and starting salaries, questions 1-6) and
Exercise 2 (wage and employment in US industry, questions 7-10). Each figure
shows the decision written in the answer of its question, from the numbers
printed in the exam text. The ACF/PACF bars of question 10 are not estimated:
they are read from the vector drawing of Figure 2 of the exam (bar length over
the 23,93 pt per unit of its y axis).

    python3 figure/2026-01-23/plots.py
"""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import numpy as np
import matplotlib.pyplot as plt
import econstyle as es
from matplotlib.patches import Rectangle
from scipy import stats

es.use()
OUT = pathlib.Path(__file__).resolve().parent

# The rounded quantiles of the course, not the exact ones: the written answers
# use 1,96 and 1,645, and the intervals drawn here must match them to the digit.
Z_TWO = 1.96
Z_ONE = 1.645
SIGNIFICANCE = 0.05
SIGNIFICANCE_LABEL = f"{SIGNIFICANCE:.0%}"
CONFIDENCE_LABEL = f"{1 - SIGNIFICANCE:.0%}"


# ====================================================================== data
# Exercise 1, model (1.1): log(salary) on GPA, log(cost) and four ranking dummies
B_GPA, SE_GPA = 0.251318, 0.0709446
DELTA = {                           # delta_j, se(delta_j)
    "top10":  (0.597272, 0.0513290),
    "r11_25": (0.511390, 0.0385513),
    "r26_40": (0.297990, 0.0481137),
    "r41_60": (0.201557, 0.0235675),
}
GPA_STEP = 0.1                      # +0,1 GPA points in question 3
MAX_SALARY_RISE = 0.01              # "at most 1%" in question 3
GPA_THRESHOLD = MAX_SALARY_RISE / GPA_STEP   # so the claim means beta1 <= 0,1

# Exercise 1, model (1.2): interaction of GPA with the top-25 dummy, HC1 errors
B_INTERACTION, SE_INTERACTION, P_INTERACTION = -0.241601, 0.0958460, 0.012743

# Elasticity of salary with respect to cost in the two models (question 6)
B_COST_12, SE_COST_12 = 0.153875, 0.0387131
B_COST_11 = 0.0536039
CLAIMED_ELASTICITY = 15.0           # "+1% of cost gives +15% of salary"

# White and Breusch-Pagan on model (1.2): LM statistic, degrees of freedom, p-value
HETEROSCEDASTICITY_TESTS = {"White": (16.6423, 10, 0.082663),
                            "Breusch-Pagan": (12.3915, 4, 0.014665)}

# Exercise 2: monthly data, January 1954 - December 2004
ADF_STATISTIC = {"wage": 0.119673, "employ": -1.0699}
ADF_CRITICAL = -2.38                # given by the exam text
EG_STATISTIC = -3.303
EG_CRITICAL_TEXT = -2.87            # given by the exam text; it is an ADF value
EG_CRITICAL_LATER = -3.34           # Engle-Granger value of the 17/09/2026 exam
LAMBDA = -0.183510                  # coefficient of ecm_{t-1}

# ACF and PACF of dwage, lags 1-27, read from Figure 2 of the exam
T_DIFFERENCES = 611                 # 612 monthly observations, one lost to differencing
ACF = [0.693, 0.444, 0.194, -0.011, -0.088, -0.118, -0.158, -0.163, -0.123,
       -0.062, 0.001, 0.022, -0.010, -0.056, -0.082, -0.113, -0.131, -0.105,
       -0.065, 0.005, 0.068, 0.110, 0.108, 0.095, 0.086, 0.080, 0.055]
PACF = [0.693, -0.070, -0.168, -0.120, 0.053, -0.011, -0.115, -0.037, 0.060,
        0.042, -0.002, -0.053, -0.072, -0.040, 0.001, -0.064, -0.057, 0.040,
        0.037, 0.045, 0.004, 0.014, -0.021, 0.012, 0.041, 0.029, -0.025]


def decimal_comma(value, decimals=4):
    """Format `value` with `decimals` places, a decimal comma and a typographic minus."""
    return f"{value:.{decimals}f}".replace(".", ",").replace("-", "−")


def mathtext_number(value, decimals):
    """Format `value` with `decimals` places for use inside mathtext, comma included."""
    return es.math_number(value, f".{decimals}f")


def headroom(ax, factor):
    """Raise the top of the y axis by `factor` to free a band for the legend."""
    low, high = ax.get_ylim()
    ax.set_ylim(low, low + (high - low) * factor)


def cap_vlines(ax, fraction):
    """Shorten the full-height vertical lines of `ax` so they stop under the legend."""
    for line in ax.lines:
        x_data, y_data = np.asarray(line.get_xdata()), np.asarray(line.get_ydata())
        if x_data.size == 2 and x_data[0] == x_data[1] and tuple(y_data) == (0.0, 1.0):
            line.set_ydata([0.0, fraction])


def bare_strip(ax):
    """Turn `ax` into a unit-height horizontal strip: no y axis, no horizontal grid."""
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.grid(axis="y", visible=False)


def confidence_interval(estimate, standard_error):
    """Return the 95% normal interval of `estimate`."""
    return estimate - Z_TWO * standard_error, estimate + Z_TWO * standard_error


# ================================ D1 -- no exact collinearity: the reference group
TABLE_LEFT, TABLE_TOP = 0.2, 0.86   # axes-fraction origin of the dummy table
CELL_WIDTH, CELL_HEIGHT = 0.14, 0.1
DUMMY_ROWS = (("1ª-10ª", (1, 0, 0, 0)), ("11ª-25ª", (0, 1, 0, 0)),
              ("26ª-40ª", (0, 0, 1, 0)), ("41ª-60ª", (0, 0, 0, 1)),
              ("oltre la 60ª", (0, 0, 0, 0)))
INDICATOR_COLORS = {0: ("white", es.GRAY), 1: (es.BLUEBG, es.BLUE)}   # cell fill, digit


def draw_table_header(ax):
    """Write the dummy names and the sum heading above the columns of the table."""
    header_y = TABLE_TOP + 0.5 * CELL_HEIGHT + 0.03
    for column, name in enumerate(DELTA):
        ax.text(TABLE_LEFT + (column + 0.46) * CELL_WIDTH, header_y, name,
                ha="center", va="bottom", fontsize=7.6, color=es.GRAY)
    ax.text(TABLE_LEFT + 4.72 * CELL_WIDTH, header_y, "somma", ha="center",
            va="bottom", fontsize=7.6, color=es.RED)


def draw_indicator_cell(ax, column, row_y, indicator):
    """Draw the 0/1 cell of dummy `column` at height `row_y`, shaded when it is 1."""
    fill, digit_color = INDICATOR_COLORS[indicator]
    ax.add_patch(Rectangle((TABLE_LEFT + column * CELL_WIDTH, row_y - CELL_HEIGHT / 2),
                           CELL_WIDTH * 0.92, CELL_HEIGHT * 0.86,
                           facecolor=fill, edgecolor=es.RULE, lw=0.6))
    ax.text(TABLE_LEFT + (column + 0.46) * CELL_WIDTH, row_y, str(indicator),
            ha="center", va="center", fontsize=8.6, color=digit_color)


def draw_sum_cell(ax, row_y, total):
    """Draw the red cell holding the row sum, faded when the dummies add up to zero."""
    fill, alpha = (es.REDBG, 0.9) if total else (es.AMBER, 0.35)
    ax.add_patch(Rectangle((TABLE_LEFT + 4.3 * CELL_WIDTH, row_y - CELL_HEIGHT / 2),
                           CELL_WIDTH * 0.92, CELL_HEIGHT * 0.86,
                           facecolor=fill, edgecolor=es.RED, lw=0.8, alpha=alpha))
    ax.text(TABLE_LEFT + 4.76 * CELL_WIDTH, row_y, str(total), ha="center",
            va="center", fontsize=8.6, color=es.RED, fontweight="bold")


def draw_table_row(ax, row_y, label, indicators):
    """Draw one ranking group: its label, its four indicator cells and their sum."""
    ax.text(TABLE_LEFT - 0.02, row_y, label, ha="right", va="center", fontsize=7.6,
            color=es.GRAY)
    for column, indicator in enumerate(indicators):
        draw_indicator_cell(ax, column, row_y, indicator)
    draw_sum_cell(ax, row_y, sum(indicators))


def draw_dummy_table(ax):
    """Panel (a): the four ranking dummies and the constant, with the row sums."""
    ax.set_axis_off()
    draw_table_header(ax)
    for row_index, (label, indicators) in enumerate(DUMMY_ROWS):
        draw_table_row(ax, TABLE_TOP - row_index * CELL_HEIGHT, label, indicators)
    ax.text(0.5, 0.2,
            "la somma delle quattro dummy vale 1\n"
            "solo entro la 60ª posizione, 0 oltre:\n"
            "non coincide con la colonna della costante\n"
            "$\\Rightarrow$ nessuna collinearità esatta;\n"
            "la categoria omessa è «oltre la 60ª»",
            ha="center", va="center", fontsize=7.8, color=es.INK,
            bbox=dict(boxstyle="round,pad=0.45", facecolor=es.GREENBG,
                      edgecolor=es.GREEN, lw=0.7))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_title("(a) le quattro dummy e la costante", loc="left", fontsize=9)


def draw_differentials(ax):
    """Panel (b): each dummy coefficient with its interval, against the reference at zero."""
    names = list(DELTA)
    estimates = np.array([DELTA[name][0] for name in names])
    errors = np.array([DELTA[name][1] for name in names])
    y_positions = np.arange(len(names))[::-1]
    ax.errorbar(estimates, y_positions, xerr=Z_TWO * errors, fmt="o", color=es.BLUE,
                ms=5.5, capsize=3.5, lw=1.3,
                label=f"stima $\\pm$ {decimal_comma(Z_TWO, 2)} s.e.")
    ax.axvline(0, color=es.RED, ls="--", lw=1.1, label="«oltre la 60ª» (riferimento)")
    ax.set_yticks(y_positions)
    ax.set_yticklabels(names)
    ax.set_xlabel("differenziale di log-salario ($\\hat\\delta_j$)")
    ax.set_title("(b) ogni $\\delta_j$ è un\ndifferenziale rispetto al riferimento",
                 loc="left", fontsize=9)
    ax.set_xlim(-0.12, 0.8)
    ax.set_ylim(-1.5, len(names) - 0.2)
    es.commas(ax, "x", decimals=1)
    ax.legend(loc="lower right", fontsize=7.4)


def d01():
    """Question 1: the dummies sum to 0 beyond the 60th position, so none is dropped."""
    fig, axes = plt.subplots(1, 2, figsize=(6.1, 3.4),
                             gridspec_kw={"width_ratios": [1.15, 1.0]})
    draw_dummy_table(axes[0])
    draw_differentials(axes[1])
    fig.tight_layout()
    es.save(fig, OUT / "d01-collinearita-dummy-ranking.pdf")


# ============================ D2 -- confidence intervals of top10, r11_25, r26_40
def draw_interval(ax, row_y, estimate, low, high, color):
    """Draw [`low`, `high`] as a thick bar at `row_y`, with its estimate and end values."""
    ax.hlines(row_y, low, high, color=color, lw=5, alpha=0.55)
    ax.plot([estimate], [row_y], "o", color=color, ms=6, zorder=5)
    for end in (low, high):
        ax.vlines(end, row_y - 0.14, row_y + 0.14, color=color, lw=1.5)
        ax.annotate(decimal_comma(end, 4), xy=(end, row_y - 0.2), ha="center", va="top",
                    fontsize=7.8, color=color)


def mark_overlap(ax, top10, r11_25):
    """Shade the stretch where the top10 and r11_25 intervals overlap and name it."""
    ax.axvspan(top10[0], r11_25[1], color=es.AMBER, alpha=0.18, zorder=0)
    ax.annotate("sovrapposizione\ntop10 e r11_25", xy=(0.5 * (top10[0] + r11_25[1]), 2.55),
                ha="center", va="bottom", fontsize=8, color=es.AMBER, fontweight="bold")


def mark_gap(ax, top10, r26_40):
    """Draw the arrow across the gap between the top10 and r26_40 intervals and name it."""
    ax.annotate("", xy=(top10[0], 0.0), xytext=(r26_40[1], 0.0),
                arrowprops=dict(arrowstyle="<->", color=es.RED, lw=1.1))
    ax.annotate("intervalli disgiunti", xy=(0.5 * (top10[0] + r26_40[1]), 0.0),
                xytext=(0, 7), textcoords="offset points", ha="center",
                fontsize=8, color=es.RED, fontweight="bold")


def d02():
    """Question 2: overlapping intervals for r11_25, disjoint ones for r26_40."""
    top10, r11_25, r26_40 = (confidence_interval(*DELTA[name])
                             for name in ("top10", "r11_25", "r26_40"))
    fig, ax = plt.subplots(figsize=(6.1, 2.8))
    entries = [("top10", top10, es.BLUE), ("r11_25", r11_25, es.TEAL),
               ("r26_40", r26_40, es.AMBER)]
    y_positions = [2, 1, 0]
    mark_overlap(ax, top10, r11_25)
    for (name, interval, color), row_y in zip(entries, y_positions):
        draw_interval(ax, row_y, DELTA[name][0], *interval, color)
    mark_gap(ax, top10, r26_40)
    ax.set_yticks(y_positions)
    ax.set_yticklabels([name for name, _, _ in entries])
    ax.set_ylim(-0.7, 3.2)
    ax.set_xlim(0.12, 0.76)
    ax.set_xlabel(f"coefficiente della dummy (intervallo di confidenza al {CONFIDENCE_LABEL})")
    ax.set_title("top10 contro r11_25: intervalli sovrapposti, nessuna conclusione; "
                 "contro r26_40: disgiunti, si rifiuta $H_0$", loc="left", fontsize=8.6)
    ax.grid(axis="y", visible=False)
    es.commas(ax, "x", decimals=2)
    fig.tight_layout()
    es.save(fig, OUT / "d02-ic-differenziali-ranking.pdf")


# ============================================ D3 -- "al massimo l'1%": one-sided test
def mark_threshold(ax):
    """Mark the GPA threshold on the interval line as a one-sided null value."""
    # ci_line labels a threshold as a two-sided H0; here H0 is one-sided, so mark it by hand
    ax.plot([GPA_THRESHOLD], [0], "D", color=es.AMBER, ms=8, zorder=6)
    ax.annotate(f"soglia ${mathtext_number(GPA_THRESHOLD, 1)}$", xy=(GPA_THRESHOLD, 0.2),
                ha="center", va="bottom", fontsize=8.5, color=es.AMBER, fontweight="bold")


def d03():
    """Question 3: right-tailed test of beta1 <= 0,1 and interval of confidence."""
    fig, axes = plt.subplots(2, 1, figsize=(6.1, 4.4),
                             gridspec_kw={"height_ratios": [1.5, 1]})
    threshold = mathtext_number(GPA_THRESHOLD, 1)
    t_observed = (B_GPA - GPA_THRESHOLD) / SE_GPA
    es.dist_test("z", stat=t_observed, crit=Z_ONE, tail="right", ax=axes[0],
                 statlabel=f"$t$ osservata = {decimal_comma(t_observed, 4)}",
                 pvalue=stats.norm.sf(t_observed),
                 title=f"(a) $H_0:\\beta_1\\leq {threshold}$ contro "
                       f"$H_1:\\beta_1>{threshold}$: rifiuto in coda destra")
    axes[0].set_xlim(-4.2, 4.2)
    headroom(axes[0], 1.42)
    cap_vlines(axes[0], 0.6)

    low, high = confidence_interval(B_GPA, SE_GPA)
    es.ci_line(B_GPA, low, high, ax=axes[1], decimals=4,
               xlabel=f"coefficiente $\\beta_1$ di GPA (la soglia è ${threshold}$, cioè "
                      f"${mathtext_number(GPA_STEP, 1)}\\,\\beta_1 = "
                      f"{mathtext_number(MAX_SALARY_RISE, 2)}$)",
               title=f"(b) IC al {CONFIDENCE_LABEL} su $\\beta_1$: "
                     "la soglia sta a sinistra dell'intervallo")
    mark_threshold(axes[1])
    pad = 0.12 * (high - low)
    axes[1].set_xlim(GPA_THRESHOLD - 2 * pad, high + pad)
    fig.tight_layout()
    es.save(fig, OUT / "d03-gpa-al-massimo-1pct.pdf")


# ============================ D4 -- does the ranking differential depend on GPA?
def d04():
    """Question 4: two-sided test of delta2 = 0 and interval of confidence."""
    fig, axes = plt.subplots(2, 1, figsize=(6.1, 4.8))
    t_observed = B_INTERACTION / SE_INTERACTION
    es.dist_test("z", stat=t_observed, crit=Z_TWO, tail="two", ax=axes[0],
                 statlabel=f"$t$ = {decimal_comma(t_observed, 4)}",
                 pvalue=P_INTERACTION,
                 title="(a) $H_0:\\delta_2=0$ contro $H_1:\\delta_2\\neq 0$: test bilaterale")
    axes[0].set_xlim(-4.6, 4.6)
    headroom(axes[0], 1.42)
    cap_vlines(axes[0], 0.6)
    low, high = confidence_interval(B_INTERACTION, SE_INTERACTION)
    es.ci_line(B_INTERACTION, low, high, h0=0.0, ax=axes[1], decimals=4,
               xlabel="$\\delta_2$ = variazione del differenziale di ranking per punto di GPA",
               title=f"(b) intervallo di confidenza al {CONFIDENCE_LABEL} per $\\delta_2$")
    fig.tight_layout()
    es.save(fig, OUT / "d04-interazione-gpa-t25.pdf")


# ================== D5 -- White and Breusch-Pagan: p-values against the 5% level
def d05():
    """Question 5: the two p-values on either side of the 5% level."""
    fig, ax = plt.subplots(figsize=(6.1, 2.4))
    names = list(HETEROSCEDASTICITY_TESTS)
    y_positions = np.arange(len(names))[::-1]
    for row_y, name, color in zip(y_positions, names, (es.BLUE, es.TEAL)):
        lm_statistic, degrees, p_value = HETEROSCEDASTICITY_TESTS[name]
        ax.barh(row_y, p_value, height=0.5, color=color, alpha=0.8, edgecolor=color, lw=0.8)
        # one text column right of the 5% line, so no label crosses it
        ax.text(0.094, row_y,
                f"LM = {decimal_comma(lm_statistic, 4)},  {degrees} gdl,  "
                f"p = {decimal_comma(p_value, 6)}",
                ha="left", va="center", fontsize=8.2, color=es.INK)
    ax.axvline(SIGNIFICANCE, color=es.RED, ls="--", lw=1.2)
    ax.annotate(SIGNIFICANCE_LABEL, xy=(SIGNIFICANCE, len(names) - 0.45), xytext=(4, 0),
                textcoords="offset points", fontsize=8.5, color=es.RED)
    ax.set_yticks(y_positions)
    ax.set_yticklabels(names)
    ax.set_xlim(0, 0.2)
    ax.set_ylim(-0.6, len(names) - 0.35)
    ax.set_xlabel("p-value ($H_0$: eteroschedasticità non presente)")
    ax.set_title(f"Breusch-Pagan rifiuta $H_0$ al {SIGNIFICANCE_LABEL}, White no", loc="left")
    es.commas(ax, "x", decimals=2)
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    es.save(fig, OUT / "d05-white-breusch-pagan.pdf")


# =============== D6 -- elasticity of salary with respect to cost: 0,15 versus 15
def d06():
    """Question 6: the claimed elasticity 15 against the two estimated ones."""
    fig, ax = plt.subplots(figsize=(6.1, 3.0))
    cost_change = np.linspace(0, 1.2, 100)      # percentage change of cost
    low, high = confidence_interval(B_COST_12, SE_COST_12)
    ax.fill_between(cost_change, low * cost_change, high * cost_change, color=es.BLUEBG,
                    label=f"IC {CONFIDENCE_LABEL} di $\\beta_2$ in (1.2)")
    ax.plot(cost_change, B_COST_12 * cost_change, color=es.BLUE, lw=1.7,
            label=f"(1.2): $\\hat\\beta_2$ = {decimal_comma(B_COST_12, 4)}")
    ax.plot(cost_change, B_COST_11 * cost_change, color=es.TEAL, lw=1.4, ls="-.",
            label=f"(1.1): $\\hat\\beta_2$ = {decimal_comma(B_COST_11, 4)}")
    ax.plot(cost_change, CLAIMED_ELASTICITY * cost_change, "--", color=es.RED, lw=1.4,
            label=f"affermazione: elasticità {CLAIMED_ELASTICITY:.0f}")
    ax.axvline(1, color=es.GRAY, ls=":", lw=1.1)
    ax.plot([1], [CLAIMED_ELASTICITY], "o", color=es.RED, ms=6, zorder=6)
    ax.plot([1], [B_COST_12], "o", color=es.BLUE, ms=6, zorder=6)
    ax.annotate(f"{CLAIMED_ELASTICITY:.0f}%", xy=(1, CLAIMED_ELASTICITY), xytext=(-8, 0),
                textcoords="offset points", ha="right", va="center", fontsize=8.5,
                color=es.RED, fontweight="bold")
    ax.annotate(f"{decimal_comma(B_COST_12, 2)}%", xy=(1, B_COST_12), xytext=(-8, 9),
                textcoords="offset points", ha="right", fontsize=8.5, color=es.BLUE,
                fontweight="bold")
    ax.set_xlabel("variazione percentuale del costo di iscrizione")
    ax.set_ylabel("variazione percentuale del salario")
    ax.set_xlim(0, 1.2)
    ax.set_ylim(-1, 18.5)
    es.commas(ax)
    ax.legend(loc="upper left", fontsize=8.2)
    fig.tight_layout()
    es.save(fig, OUT / "d06-elasticita-costo.pdf")


# ============== D7 -- ADF on the two series against the critical value of the text
def d07():
    """Question 7: both ADF statistics lie right of the critical value."""
    fig, ax = plt.subplots(figsize=(6.1, 2.2))
    left_edge = -4.2
    ax.axvspan(left_edge, ADF_CRITICAL, color=es.REDBG, alpha=0.9)
    ax.axvline(ADF_CRITICAL, color=es.RED, ls="--", lw=1.2)
    ax.annotate(f"valore critico del testo: ${mathtext_number(ADF_CRITICAL, 2)}$",
                xy=(ADF_CRITICAL, 1.0), xytext=(-5, -2), textcoords="offset points",
                ha="right", va="top", fontsize=8.3, color=es.RED)
    ax.text(left_edge + 0.08, 0.24, "si rifiuta $H_0$", ha="left", fontsize=8.2,
            color=es.GRAY)
    for (name, value), color in zip(ADF_STATISTIC.items(), (es.GREEN, es.BLUE)):
        ax.plot([value], [0.5], "D", color=color, ms=10, zorder=6)
        ax.annotate(f"{name}: {decimal_comma(value, 4)}", xy=(value, 0.5), xytext=(0, -22),
                    textcoords="offset points", ha="center", fontsize=8.6, color=color,
                    fontweight="bold")
    ax.set_xlim(left_edge, 1.2)
    bare_strip(ax)
    ax.set_xlabel("statistica del test ADF ($H_0$: radice unitaria)")
    ax.set_title("entrambe le statistiche stanno a destra del valore critico: "
                 "non si rifiuta $H_0$", loc="left", fontsize=9.6)
    es.commas(ax, "x", decimals=0)
    fig.tight_layout()
    es.save(fig, OUT / "d07-adf-wage-employ.pdf")


# =================== D8 -- Engle-Granger: the decision depends on the critical value
def label_critical_values(ax):
    """Name the two vertical critical-value lines on either side of the line itself."""
    ax.annotate(f"valore del testo\n${mathtext_number(EG_CRITICAL_TEXT, 2)}$ (ADF)",
                xy=(EG_CRITICAL_TEXT, 1.0), xytext=(5, -3), textcoords="offset points",
                ha="left", va="top", fontsize=8.1, color=es.RED)
    ax.annotate(f"${mathtext_number(EG_CRITICAL_LATER, 2)}$: valore EG\ndel testo 17/09/2026",
                xy=(EG_CRITICAL_LATER, 1.0), xytext=(-5, -3), textcoords="offset points",
                ha="right", va="top", fontsize=8.1, color=es.GRAY)


def d08():
    """Question 8: -3,303 rejects with the ADF value of the text, not with -3,34."""
    fig, ax = plt.subplots(figsize=(6.1, 2.5))
    left_edge = -4.5
    ax.axvspan(left_edge, EG_CRITICAL_TEXT, color=es.GREENBG, alpha=0.9)
    ax.axvline(EG_CRITICAL_TEXT, color=es.RED, ls="--", lw=1.2)
    ax.axvline(EG_CRITICAL_LATER, color=es.GRAY, ls=":", lw=1.4)
    ax.text(left_edge + 0.05, 0.12, "si rifiuta $H_0$ con il valore del testo", ha="left",
            fontsize=8.2, color=es.GRAY)
    label_critical_values(ax)
    ax.plot([EG_STATISTIC], [0.45], "D", color=es.GREEN, ms=11, zorder=6)
    # opaque backing: the dotted EG_CRITICAL_LATER line would otherwise cut through the label
    ax.annotate(f"Engle-Granger: {decimal_comma(EG_STATISTIC, 3)}", xy=(EG_STATISTIC, 0.45),
                xytext=(0, -26), textcoords="offset points", ha="center", fontsize=9,
                color=es.GREEN, fontweight="bold",
                bbox=dict(facecolor=es.GREENBG, edgecolor="none", pad=1.5), zorder=7)
    ax.set_xlim(left_edge, -1.8)
    bare_strip(ax)
    ax.set_xlabel("statistica del test sui residui ($H_0$: assenza di cointegrazione)")
    ax.set_title(f"rifiuta con ${mathtext_number(EG_CRITICAL_TEXT, 2)}$, non rifiuterebbe "
                 f"con ${mathtext_number(EG_CRITICAL_LATER, 2)}$", loc="left", fontsize=9.8)
    es.commas(ax, "x", decimals=1)
    fig.tight_layout()
    es.save(fig, OUT / "d08-engle-granger-critici.pdf")


# =================== D9 -- ECM: cumulative share of a unit disequilibrium absorbed
def d09():
    """Question 9: share absorbed after one to four adjustments."""
    persistence = 1 + LAMBDA
    adjustments = [1, 2, 3, 4]
    labels = ["1 aggiustamento\n(in $t+1$)", "2 aggiustamenti\n(entro $t+2$)",
              "3 aggiustamenti\n(entro $t+3$)", "4 aggiustamenti\n(da $t$ a $t+3$)"]
    absorbed = [100 * (1 - persistence ** count) for count in adjustments]
    colors = [es.BLUE, es.BLUE, es.BLUE, es.GRAY]
    # Kept short so the figure and its caption still fit under the long answer on the same page.
    fig, ax = plt.subplots(figsize=(6.1, 2.4))
    bars = ax.bar(labels, absorbed, width=0.55, color=colors, alpha=0.8,
                  edgecolor=colors, lw=0.8)
    for bar, value in zip(bars, absorbed):
        ax.annotate(decimal_comma(value, 2) + "%",
                    xy=(bar.get_x() + bar.get_width() / 2, value),
                    xytext=(0, 4), textcoords="offset points", ha="center",
                    fontsize=8.6, color=es.INK, fontweight="bold")
    ax.set_ylim(0, 70)
    ax.set_ylabel("quota del disequilibrio assorbita (%)")
    ax.tick_params(axis="x", labelsize=7.6)
    ax.set_xlabel("disequilibrio unitario presente in $t$ (le prime tre barre) "
                  "oppure in $t-1$ (l'ultima)")
    ax.set_title("assorbimento cumulato $1-(1+\\hat\\lambda)^h$, con $\\hat\\lambda$ = "
                 f"$-${decimal_comma(abs(LAMBDA), 4)}", loc="left")
    es.commas(ax, "y", decimals=0)
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    es.save(fig, OUT / "d09-ecm-assorbimento.pdf")


# ================================== D10 -- ACF and PACF of dwage from Figure 2
def d10():
    """Question 10: three positive ACF spikes, one dominant PACF spike."""
    fig, axes = plt.subplots(2, 1, figsize=(6.2, 4.6), sharex=True)
    es.acf_pacf(ACF, PACF, n=T_DIFFERENCES, axes=axes,
                labels=("ACF letta dalla Figura 2", "PACF letta dalla Figura 2"))
    axes[0].annotate("tre picchi positivi\n(ritardi 1-3)", xy=(2, ACF[1]),
                     xytext=(40, 8), textcoords="offset points", fontsize=8.2,
                     color=es.RED, fontweight="bold",
                     arrowprops=dict(arrowstyle="->", color=es.RED, lw=1.0))
    axes[1].annotate(f"picco dominante, $\\approx$ {decimal_comma(PACF[0], 2)}: AR(1)",
                     xy=(1, PACF[0]), xytext=(40, -14), textcoords="offset points",
                     fontsize=8.2, color=es.RED, fontweight="bold",
                     arrowprops=dict(arrowstyle="->", color=es.RED, lw=1.0))
    band = Z_TWO / np.sqrt(T_DIFFERENCES)
    axes[1].set_xlabel(f"ritardo (bande $\\pm${decimal_comma(Z_TWO, 2)}/"
                       f"$\\sqrt{{{T_DIFFERENCES}}}$ = $\\pm$ {decimal_comma(band, 4)})")
    fig.tight_layout()
    es.save(fig, OUT / "d10-acf-pacf-dwage.pdf")


if __name__ == "__main__":
    for figure in (d01, d02, d03, d04, d05, d06, d07, d08, d09, d10):
        figure()
    print("fatto.")
