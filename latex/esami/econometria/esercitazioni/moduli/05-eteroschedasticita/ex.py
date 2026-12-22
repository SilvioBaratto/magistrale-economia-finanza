"""Module 05 - heteroskedasticity: residual plots, tests, robust standard errors, implications."""

import math
from types import SimpleNamespace

import numpy as np
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.diagnostic import het_breuschpagan, het_white

from esercitazioni.lib import config, figs
from esercitazioni.lib.bank import Draft, Margin, Numero, Quesito, exercise
from esercitazioni.lib.gretl import fmt_p, fmt_sig, fmt_sig_padded, ols_table

TITOLO = "Eteroschedasticità"

# Normal quantile the exam texts fix for a two-sided test at 5%.
Z = 1.96

ALFA = 0.05

# A p-value within half of ALFA from ALFA would let the printed rounding decide.
MARGINE_P = 0.5


def _piene(x, cifre=config.SIG_COEF):
    """Return ``x`` as a Numero with the decimals of a table cell printed with ``cifre`` significant figures.

    A substitution into a formula must show the digits the student reads in the table: with
    fewer decimals the rounded operands would not reproduce the printed result.
    """
    return Numero(x, max(0, cifre - 1 - math.floor(math.log10(abs(x)))))


def _fit(y, columns, dipendente=None):
    """Fit OLS of ``y`` on a constant and the named columns; return result, design matrix and table.

    The table opens with the dependent variable when it is named and prints no SSR, as the
    exam outputs do.
    """
    names = list(columns)
    X = sm.add_constant(np.column_stack([columns[k] for k in names]))
    res = sm.OLS(y, X).fit()
    return res, X, ols_table(res, labels=["const", *names], stats=("n", "r2"), dipendente=dipendente)


def _fit_robusto(y, X, names, dipendente):
    """Fit OLS with HC1 standard errors and t-based p-values; return result and table.

    HC1 is the variant gretl and Stata print by default, and the one of the exam texts.
    """
    res = sm.OLS(y, X).fit(cov_type="HC1", use_t=True)
    return res, ols_table(res, labels=["const", *names], stats=("n", "r2"), dipendente=dipendente)


def _sandwich(X, e):
    """Return the HC1 covariance matrix of the OLS coefficients from the sandwich formula."""
    n, p = X.shape
    pane = np.linalg.inv(X.T @ X)
    carne = (X * (e ** 2)[:, None]).T @ X
    return n / (n - p) * pane @ carne @ pane


def _varianza_white(X, e, j):
    """Return the HC1 variance of coefficient ``j`` as sum(r^2 e^2) / sum(r^2)^2, scaled by n/(n-p).

    ``r`` is the residual of the regression of column ``j`` on the other columns.
    """
    n, p = X.shape
    altri = np.delete(X, j, axis=1)
    r = X[:, j] - altri @ np.linalg.lstsq(altri, X[:, j], rcond=None)[0]
    return n / (n - p) * np.sum(r ** 2 * e ** 2) / np.sum(r ** 2) ** 2


def _decide(t):
    """Return the two-sided decision at 5% for a t ratio, in the words of the exam."""
    return "rifiuta" if abs(t) > Z else "non rifiuta"


def _p_stampato(p):
    """Return ``p`` as the student reads it, after the rounding of the printed output."""
    return float(fmt_p(p).replace(",", "."))


def _decide_p(p_testo):
    """Return the decision at 5% from a printed p-value."""
    return "rifiuta" if p_testo < ALFA else "non rifiuta"


def _risposte_standard_error(naive, robusta, decimali_ic):
    """Return the answers on one coefficient shared by the usual-versus-robust exercises.

    Args:
        naive: Printed ``coef``, ``se`` of the row with the usual standard errors.
        robusta: Printed ``coef``, ``se`` of the row with the HC1 standard errors.
        decimali_ic: Decimals of the interval ends.

    Returns:
        Every figure is rebuilt from the printed coefficient and standard errors, the digits
        a student substitutes, so that a written substitution reproduces the printed result.
    """
    t_usuale = naive["coef"] / naive["se"]
    t_robusto = robusta["coef"] / robusta["se"]
    return {"fattore": Numero(robusta["se"] / naive["se"], 2),
            "dec_usuale": _decide(t_usuale), "dec_robusto": _decide(t_robusto),
            "b": _piene(naive["coef"]), "se_usuale": _piene(naive["se"]),
            "se_robusto": _piene(robusta["se"]), "t_usuale": Numero(t_usuale, 2),
            "t_robusto": Numero(t_robusto, 2),
            "ic_lo": Numero(robusta["coef"] - Z * robusta["se"], decimali_ic),
            "ic_hi": Numero(robusta["coef"] + Z * robusta["se"], decimali_ic)}


def _lm_test(resid, columns, white=False):
    """Run the auxiliary regression of the squared residuals and return LM = n R^2.

    Args:
        resid: OLS residuals of the model under test.
        columns: Regressor name to values, constant excluded.
        white: Whether to add squares and cross products, as the White test does.

    Returns:
        A namespace with the auxiliary fit ``res``, the regressor names ``nomi``, the
        statistic ``lm``, its degrees of freedom ``gl`` and the chi-square p-value ``p``.
    """
    aux = dict(columns)
    if white:
        nomi = list(columns)
        for i, a in enumerate(nomi):
            aux[f"{a}^2"] = columns[a] ** 2
            for b in nomi[i + 1:]:
                aux[f"{a}*{b}"] = columns[a] * columns[b]
    res = sm.OLS(resid ** 2, sm.add_constant(np.column_stack(list(aux.values())))).fit()
    lm = len(resid) * res.rsquared
    return SimpleNamespace(res=res, nomi=list(aux), lm=lm, gl=len(aux),
                           p=float(stats.chi2.sf(lm, len(aux))))


def _blocco(nome, lm, gl, p):
    """Return the printed output of a heteroskedasticity test, in the layout of gretl."""
    stat = fmt_sig_padded(lm, 6).replace(",", "{,}")
    return (f"**{nome} per l'eteroschedasticità.** Ipotesi nulla: eteroschedasticità non presente. "
            f"Statistica test: $LM = {stat}$, con p-value $P(\\chi^2({gl}) > {stat}) =$ "
            f"{fmt_p(p)}.")


def _stile():
    """Install the house plotting style and return ``(econstyle, pyplot)``."""
    es = figs.use_style()
    import matplotlib.pyplot as plt

    return es, plt


def _intervalli(ax, es, voci, xlabel, ancora=-0.4):
    """Draw one 95% interval per entry of ``voci`` = (height, coefficient, se, label, colour)."""
    for altezza, coef, err, etichetta, colore in voci:
        ax.errorbar(coef, altezza, xerr=Z * err, fmt="o", color=colore, capsize=4,
                    label=etichetta)
    ax.axvline(0, color=es.GRAY, lw=0.8)
    ax.set_yticks([])
    ax.set_ylim(-0.6, max(v[0] for v in voci) + 0.6)
    ax.set_xlabel(xlabel)
    es.commas(ax, "x")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, ancora), ncol=2)


def _residui(ax, es, fitted, resid, titolo):
    """Draw the residuals against the fitted values with the zero line."""
    ax.plot(fitted, resid, "o", color=es.BLUE, ms=3, alpha=0.55)
    ax.axhline(0, color=es.RED, lw=1.0)
    ax.set_xlabel(r"valori predetti $\hat y$")
    ax.set_ylabel(r"residui $\hat\epsilon$")
    ax.set_title(titolo, loc="left")
    es.commas(ax)


def _quartili(fitted, resid):
    """Return the standard deviation of the residuals in each quartile of the fitted values."""
    bordi = np.quantile(fitted, [0.25, 0.5, 0.75])
    classe = np.digitize(fitted, bordi)
    return np.array([resid[classe == q].std(ddof=1) for q in range(4)])


@exercise("e05_01", modulo=5, livello=1, tipo="eteroschedasticita-grafico-residui")
def due_grafici(rng):
    """Judge two residual plots: a fan shape against a homogeneous band."""
    n = 300
    x_a = rng.uniform(3, 40, n)
    mu_a = 2 + 2.6 * x_a
    y_a = mu_a + 0.2 * mu_a * rng.normal(0, 1, n)
    x_b = rng.uniform(3, 40, n)
    y_b = 8 + 2.5 * x_b + rng.normal(0, 11, n)
    ra, Xa, _ = _fit(y_a, {"x": x_a})
    rb, Xb, _ = _fit(y_b, {"x": x_b})
    pa, pb = het_breuschpagan(ra.resid, Xa)[1], het_breuschpagan(rb.resid, Xb)[1]
    qa, qb = _quartili(ra.fittedvalues, ra.resid), _quartili(rb.fittedvalues, rb.resid)

    truth = {"a": "no" if pa < ALFA else "sì", "b": "no" if pb < ALFA else "sì",
             "c": "no" if pa < ALFA else "sì",
             "rapporto_a": Numero(qa[3] / qa[0], 1), "rapporto_b": Numero(qb[3] / qb[0], 1)}

    def studente(_tabelle):
        """Return the verdicts, which are read from the figure and not from a table."""
        return dict(truth)

    def figura_dati(path):
        """Draw the two residual plots side by side on the same vertical scale."""
        es, plt = _stile()
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.1, 2.9), sharey=True)
        _residui(a1, es, ra.fittedvalues, ra.resid, "Modello A")
        _residui(a2, es, rb.fittedvalues, rb.resid, "Modello B")
        a2.set_ylabel("")
        fig.subplots_adjust(wspace=0.08)
        es.save(fig, path)

    def figura_quartili(path):
        """Draw the spread of the residuals in each quartile of the fitted values."""
        es, plt = _stile()
        fig, ax = plt.subplots(figsize=(6.1, 2.8))
        pos = np.arange(4)
        ax.bar(pos - 0.2, qa, 0.4, color=es.RED, label="Modello A")
        ax.bar(pos + 0.2, qb, 0.4, color=es.BLUE, label="Modello B")
        ax.set_xticks(pos, ["1°", "2°", "3°", "4°"])
        ax.set_xlabel(r"quartile dei valori predetti $\hat y$")
        ax.set_ylabel(r"deviazione standard dei residui")
        es.commas(ax, "y")
        ax.legend(loc="upper left")
        es.save(fig, path)

    return Draft(
        dati=None, parametri={"n": Numero(n, 0)}, tabelle={}, risposte=truth, studente=studente,
        quesiti={"a": Quesito("a"), "b": Quesito("b"), "c": Quesito("c")},
        attese=[lambda r: np.corrcoef(np.abs(ra.resid), ra.fittedvalues)[0, 1] > 0.3,
                lambda r: abs(np.corrcoef(np.abs(rb.resid), rb.fittedvalues)[0, 1]) < 0.1,
                lambda r: pa < 1e-4 and pb > 0.3, lambda r: qa[3] / qa[0] > 2.5,
                lambda r: qb[3] / qb[0] < 1.5],
        margini=[Margin(stat=pa, crit=ALFA, rel=MARGINE_P), Margin(stat=pb, crit=ALFA, rel=MARGINE_P)],
        figure={"residui": figura_dati, "quartili": figura_quartili})


@exercise("e05_02", modulo=5, livello=1, tipo="test-eteroschedasticita")
def breusch_pagan_lm(rng):
    """Compute LM = n R^2 from the auxiliary regression and decide against a chi-square critical value."""
    n = 250
    sup = rng.normal(95, 25, n)
    dist = rng.gamma(3.0, 1.5, n)
    eta = rng.uniform(0, 60, n)
    sd = 5.0 * np.exp(0.006 * (sup - 95) + 0.008 * (eta - 30))
    y = 40 + 2.2 * sup - 3.5 * dist - 0.5 * eta + sd * rng.normal(0, 1, n)
    cols = {"sup": sup, "dist": dist, "eta": eta}
    res, X, tab = _fit(y, cols, "prezzo")
    bp = _lm_test(res.resid, cols)
    tab_aux = ols_table(bp.res, labels=["const", *cols], stats=("n", "r2"), p=False,
                        dipendente="res_sq")
    crit = float(stats.chi2.ppf(1 - ALFA, bp.gl))
    crit_stampato = float(f"{crit:.3f}")

    def answers(n_oss, r2):
        """Return every answer from the sample size and the R-squared of the auxiliary regression."""
        lm = n_oss * r2
        # The line under the table prints R^2 without trailing zeros, so the solution copies those digits.
        return {"lm": Numero(lm, 2), "dec": "rifiuta" if lm > crit_stampato else "non rifiuta",
                "robusti": "sì",
                "r2": Numero(r2, len(fmt_sig(r2, config.SIG_COEF).partition(",")[2]))}

    def studente(tabelle):
        """Rebuild the answers from the line under the auxiliary table."""
        st = tabelle["aus"].stats
        return answers(st["n"], st["r2"])

    def coerente_con_statsmodels(r):
        """Check that LM is the Koenker statistic n R^2 of the Breusch-Pagan test."""
        return abs(het_breuschpagan(res.resid, X)[0] - r["lm"].valore) < 1e-2

    def figura(path):
        """Draw LM against the rejection region of the chi-square distribution."""
        es = figs.use_style()
        fig, _ = es.dist_test("chi2", bp.gl, stat=bp.lm, crit=crit, tail="right")
        es.save(fig, path)

    truth = answers(n, bp.res.rsquared)
    return Draft(
        dati=None, parametri={"n": Numero(n, 0), "k": Numero(bp.gl, 0), "crit": Numero(crit, 3)},
        tabelle={"ols": tab, "aus": tab_aux}, risposte=truth, studente=studente,
        quesiti={"a": Quesito("lm"), "b": Quesito("dec"), "c": Quesito("robusti")},
        attese=[lambda r: r["dec"] == "rifiuta", coerente_con_statsmodels],
        margini=[Margin(stat=bp.lm, crit=crit_stampato)], figure={"chi2": figura})


@exercise("e05_03", modulo=5, livello=1, tipo="errori-standard-robusti")
def usuali_contro_robusti(rng):
    """Compare usual and HC1 standard errors, and see a decision change with no change of coefficients."""
    n = 250
    sup = rng.normal(110, 30, n).clip(40, None)
    giard = rng.gamma(1.6, 1.2, n)
    cam = rng.integers(1, 6, n).astype(float)
    mu = 20 + 1.2 * sup + 2.0 * giard + 2.0 * cam
    y = mu + (4 + 5.0 * giard + 0.05 * sup) * rng.normal(0, 1, n)
    cols = {"sup": sup, "giardino": giard, "camere": cam}
    res, X, tab = _fit(y, cols, "prezzo")
    rob, tab_rob = _fit_robusto(y, X, list(cols), "prezzo")
    j = 2

    def answers(naive, robusta):
        """Return every answer from the printed ``giardino`` rows of the two tables."""
        return {**_risposte_standard_error(naive, robusta, decimali_ic=3),
                "cambiano": "no" if naive["coef"] == robusta["coef"] else "sì",
                "bp_cambia": "no"}

    def studente(tabelle):
        """Rebuild the answers from the ``giardino`` row of both printed tables."""
        return answers(tabelle["ols"].rows["giardino"], tabelle["rob"].rows["giardino"])

    def riga(fit):
        """Return the ``giardino`` row of a fit as the dictionary the table parser would give."""
        return {"coef": fit.params[j], "se": fit.bse[j], "t": fit.tvalues[j]}

    def sandwich_coerente(_risposte):
        """Check HC1 against the sandwich formula, whole and coefficient by coefficient, and against HC0 times n/(n-k-1)."""
        v = _sandwich(X, res.resid)
        per_coefficiente = [_varianza_white(X, res.resid, i) for i in range(X.shape[1])]
        hc0 = sm.OLS(y, X).fit(cov_type="HC0")
        return (np.allclose(np.sqrt(np.diag(v)), rob.bse, rtol=1e-10)
                and np.allclose(np.sqrt(per_coefficiente), rob.bse, rtol=1e-10)
                and np.allclose(rob.bse ** 2 / hc0.bse ** 2, n / (n - X.shape[1]), rtol=1e-10))

    def residui_invariati(_risposte):
        """Check that robust standard errors leave the residuals, hence Breusch-Pagan, unchanged."""
        return (np.allclose(res.resid, rob.resid)
                and abs(het_breuschpagan(res.resid, X)[0] - het_breuschpagan(rob.resid, X)[0]) < 1e-9)

    def figura(path):
        """Draw the 95% intervals of the garden coefficient with the usual and the robust errors."""
        es, plt = _stile()
        fig, ax = plt.subplots(figsize=(6.1, 2.0))
        _intervalli(ax, es, [(1, res.params[j], res.bse[j], "errori standard usuali", es.RED),
                             (0, rob.params[j], rob.bse[j], "errori standard robusti", es.BLUE)],
                    "coefficiente di giardino, con intervallo al 95%")
        es.save(fig, path)

    truth = answers(riga(res), riga(rob))
    return Draft(
        dati=None, parametri={"n": Numero(n, 0)}, tabelle={"ols": tab, "rob": tab_rob},
        risposte=truth, studente=studente,
        quesiti={"a": Quesito("fattore"), "b": Quesito("dec_usuale"),
                 "c": Quesito("dec_robusto"), "d": Quesito("cambiano"),
                 "e": Quesito("bp_cambia")},
        attese=[lambda r: r["dec_usuale"] == "rifiuta", lambda r: r["dec_robusto"] == "non rifiuta",
                lambda r: r["cambiano"] == "no", sandwich_coerente, residui_invariati],
        margini=[Margin(stat=res.tvalues[j], crit=Z), Margin(stat=rob.tvalues[j], crit=Z)],
        figure={"intervalli": figura})


@exercise("e05_04", modulo=5, livello=2,
          tipo=("eteroschedasticita-grafico-residui", "test-eteroschedasticita"))
def residui_quadrati_su_previsti(rng):
    """Read a narrowing funnel, test the squared residuals on the fitted values and use the fit."""
    n, y0 = 300, 50.0
    ore = rng.uniform(2, 40, n)
    media = rng.normal(24, 2.5, n)
    mu = 15 + 1.5 * ore + 1.2 * (media - 24)
    # The variance is linear in the mean, as the auxiliary line assumes: a convex variance would
    # put the fitted line below zero inside the sample.
    y = mu + np.sqrt(np.clip(90 - 1.1 * mu, 1.0, None)) * rng.normal(0, 1, n)
    res, X, tab = _fit(y, {"ore": ore, "media": media}, "punteggio")
    previsti, e = res.fittedvalues, res.resid
    aux = sm.OLS(e ** 2, sm.add_constant(previsti)).fit()
    tab_aux = ols_table(aux, labels=["const", "y_pred"], stats=("n", "r2"), dipendente="res_sq")

    def answers(a, b, se_b):
        """Return every answer from the intercept, slope and slope error of the auxiliary regression."""
        ratio, var = b / se_b, a + b * y0
        return {"cresce": "sì" if b > 0 else "no", "dec": _decide(ratio),
                "sd": Numero(np.sqrt(var), 2), "robusti": "sì",
                "a": _piene(a), "b": _piene(b), "se_b": _piene(se_b), "t": Numero(ratio, 2),
                "var": Numero(var, 3), "soglia": Numero(-a / b, 1)}

    def studente(tabelle):
        """Rebuild the answers from the printed rows of the auxiliary regression."""
        rows = tabelle["aus"].rows
        return answers(rows["const"]["coef"], rows["y_pred"]["coef"], rows["y_pred"]["se"])

    def figura_dati(path):
        """Draw the residuals against the fitted values."""
        es, plt = _stile()
        fig, ax = plt.subplots(figsize=(6.1, 3.0))
        _residui(ax, es, previsti, e, "")
        ax.set_title("")
        es.save(fig, path)

    def figura(path):
        """Draw the squared residuals with the auxiliary line and its value at the chosen point."""
        es, plt = _stile()
        fig, ax = plt.subplots(figsize=(6.1, 3.0))
        ax.plot(previsti, e ** 2, "o", color=es.GRAY, ms=3, alpha=0.5)
        g = np.linspace(previsti.min(), previsti.max(), 50)
        ax.plot(g, aux.params[0] + aux.params[1] * g, color=es.BLUE, lw=1.8,
                label=r"$\hat a+\hat b\,\hat y$")
        ax.plot([y0], [aux.params[0] + aux.params[1] * y0], "o", color=es.RED, ms=7, zorder=5,
                label=f"valore stimato in {y0:g}".replace(".", ","))
        ax.set_xlabel(r"valori predetti $\hat y$")
        ax.set_ylabel(r"residui al quadrato $\hat\epsilon^2$")
        es.commas(ax)
        ax.legend(loc="upper right")
        es.save(fig, path)

    truth = answers(aux.params[0], aux.params[1], aux.bse[1])
    return Draft(
        dati=None, parametri={"n": Numero(n, 0), "y0": Numero(y0, 0)},
        tabelle={"ols": tab, "aus": tab_aux}, risposte=truth, studente=studente,
        quesiti={"a": Quesito("cresce"), "b": Quesito("dec"), "c": Quesito("sd"),
                 "d": Quesito("robusti")},
        attese=[lambda r: r["cresce"] == "no", lambda r: r["dec"] == "rifiuta",
                lambda r: np.corrcoef(np.abs(e), previsti)[0, 1] < -0.3,
                lambda r: r["var"].valore > 1.0, lambda r: previsti.min() < y0 < previsti.max(),
                lambda r: r["soglia"].valore > previsti.max(),
                lambda r: abs(float(aux.predict([[1.0, y0]])[0]) - r["var"].valore) < 1e-2],
        margini=[Margin(stat=aux.tvalues[1], crit=Z)],
        figure={"residui": figura_dati, "ausiliaria": figura})


@exercise("e05_05", modulo=5, livello=2, tipo="test-eteroschedasticita")
def white_contro_breusch_pagan(rng):
    """Read two tests that disagree: Breusch-Pagan rejects homoskedasticity and White does not."""
    n = 250
    z = [rng.normal(0, 1, n) for _ in range(4)]
    # Variance linear in the first regressor only: White spends 14 d.f. on terms that add no power.
    sd = np.sqrt(np.clip(1 + 0.5 * z[0], 0.15, None))
    y = 10 + z[0] + 0.8 * z[1] - 0.6 * z[2] + 0.4 * z[3] + sd * rng.normal(0, 1, n)
    cols = {"istr": 13 + 2.5 * z[0], "esper": 12 + 7 * z[1], "ore": 38 + 5 * z[2],
            "anz": 8 + 5 * z[3]}
    res, X, _ = _fit(y, cols, "salario")
    bp, wh = _lm_test(res.resid, cols), _lm_test(res.resid, cols, white=True)
    p_bp, p_w = _p_stampato(bp.p), _p_stampato(wh.p)

    def studente(_tabelle):
        """Return the answers read from the two printed tests."""
        return truth

    def coerente_con_statsmodels(_risposte):
        """Check both statistics and their degrees of freedom against statsmodels."""
        return (abs(het_breuschpagan(res.resid, X)[0] - bp.lm) < 1e-8
                and abs(het_white(res.resid, X)[0] - wh.lm) < 1e-8 and bp.gl == 4 and wh.gl == 14)

    def figura(path):
        """Draw the two statistics against the rejection region of their chi-square distributions."""
        es, plt = _stile()
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.1, 3.4))
        for ax, t, nome in ((a1, bp, "Breusch-Pagan"), (a2, wh, "White")):
            es.dist_test("chi2", t.gl, stat=t.lm, crit=float(stats.chi2.ppf(1 - ALFA, t.gl)),
                         tail="right", ax=ax, title=nome)
            ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.28))
        fig.subplots_adjust(wspace=0.2, bottom=0.34)
        es.save(fig, path)

    truth = {"dec_bp": _decide_p(p_bp), "dec_w": _decide_p(p_w), "accetta": "no",
             "etero": "sì", "scopo": "no", "p_bp": fmt_p(bp.p), "p_w": fmt_p(wh.p),
             "gl_bp": Numero(bp.gl, 0), "gl_w": Numero(wh.gl, 0)}
    return Draft(
        dati=None, parametri={"n": Numero(n, 0)},
        tabelle={"bp": _blocco("Test di Breusch-Pagan", bp.lm, bp.gl, bp.p),
                 "white": _blocco("Test di White", wh.lm, wh.gl, wh.p)},
        risposte=truth, studente=studente,
        quesiti={"a": Quesito("dec_bp"), "b": Quesito("dec_w"), "c": Quesito("accetta"),
                 "d": Quesito("etero"), "e": Quesito("scopo")},
        attese=[lambda r: r["dec_bp"] == "rifiuta", lambda r: r["dec_w"] == "non rifiuta",
                coerente_con_statsmodels],
        margini=[Margin(stat=p_bp, crit=ALFA, rel=MARGINE_P),
                 Margin(stat=p_w, crit=ALFA, rel=MARGINE_P)],
        figure={"test": figura})


def _monte_carlo(x, e, beta):
    """Estimate the slope of ``y = 1 + beta x + e`` in every sample and summarise the estimates.

    Args:
        x: Regressor, one sample per row.
        e: Errors, same shape as ``x``.
        beta: True slope, which the t ratios are centred on.

    Returns:
        A namespace with the slopes ``b``, the usual and HC1 standard errors ``se_u`` and
        ``se_r`` per sample, the summaries ``media``, ``dev``, ``mcse``, ``mse_u``, ``mse_r``,
        and the percentage of samples in which each t ratio rejects the true ``beta``
        (``rif_u``, ``rif_r``).
    """
    reps, n = x.shape
    y = 1.0 + beta * x + e
    xc = x - x.mean(axis=1, keepdims=True)
    sxx = np.sum(xc ** 2, axis=1)
    b = np.sum(xc * y, axis=1) / sxx
    res = y - y.mean(axis=1, keepdims=True) - b[:, None] * xc
    se_u = np.sqrt(np.sum(res ** 2, axis=1) / (n - 2) / sxx)
    se_r = np.sqrt(n / (n - 2) * np.sum(xc ** 2 * res ** 2, axis=1)) / sxx
    return SimpleNamespace(
        b=b, se_u=se_u, se_r=se_r, media=b.mean(), dev=b.std(ddof=1),
        mcse=b.std(ddof=1) / np.sqrt(reps), mse_u=se_u.mean(), mse_r=se_r.mean(),
        rif_u=100 * np.mean(np.abs((b - beta) / se_u) > Z),
        rif_r=100 * np.mean(np.abs((b - beta) / se_r) > Z))


def _tabella(intestazioni, righe):
    """Render a Markdown pipe table from header cells and ``(label, cells)`` rows."""
    out = ["| | " + " | ".join(intestazioni) + " |", "|---|" + "---|" * len(intestazioni)]
    out += [f"| {etichetta} | " + " | ".join(celle) + " |" for etichetta, celle in righe]
    return "\n".join(out)


def _celle(valori, decimali):
    """Return the cells of a row at the printed precision, and the values the student reads back."""
    testi = [f"{v:.{decimali}f}" for v in valori]
    return [t.replace(".", ",") for t in testi], [float(t) for t in testi]


@exercise("e05_06", modulo=5, livello=2, tipo="eteroschedasticita-implicazioni")
def consistenza_con_eteroschedasticita(rng):
    """Read a Monte Carlo of OLS under heteroskedasticity: unbiased, but the usual errors never converge."""
    reps, beta, tol, dimensioni = 6000, 2.0, 1.5, (50, 200, 800)
    sim = []
    for n in dimensioni:
        x = rng.normal(0, 1, (reps, n))
        sim.append(_monte_carlo(x, np.abs(x) * rng.normal(0, 1, (reps, n)), beta))
    spec = [("media delle stime di $\\beta_1$", "media", 3),
            ("deviazione standard delle stime", "dev", 5),
            ("errore di simulazione della media", "mcse", 5),
            ("media dell'errore standard usuale", "mse_u", 5),
            ("media dell'errore standard robusto (HC1)", "mse_r", 5),
            ("rifiuti di $H_0$ vera con il $t$ usuale (\\%)", "rif_u", 1),
            ("rifiuti di $H_0$ vera con il $t$ robusto (\\%)", "rif_r", 1)]
    righe, letti = [], {}
    for etichetta, campo, dec in spec:
        celle, valori = _celle([getattr(s, campo) for s in sim], dec)
        righe.append((etichetta, celle))
        letti[campo] = valori
    tab = _tabella([f"$n={m}$" for m in dimensioni], righe)

    def answers(v):
        """Return every answer from the printed values of the table."""
        z = [abs(m - beta) / s for m, s in zip(v["media"], v["mcse"])]
        return {"distorto": "sì" if max(z) > 2 else "no",
                "rapporto": Numero(v["dev"][2] / v["mse_u"][2], 2),
                "usuali_ok": "sì" if abs(v["rif_u"][2] - 5) <= tol else "no",
                "robusti_ok": "sì" if abs(v["rif_r"][2] - 5) <= tol else "no",
                "teorico": Numero(np.sqrt(3.0), 2), "z_max": Numero(max(z), 2),
                "rif_u": Numero(v["rif_u"][2], 1), "rif_r": Numero(v["rif_r"][2], 1),
                "media": Numero(v["media"][2], 3), "dev": Numero(v["dev"][2], 5),
                "mse_u": Numero(v["mse_u"][2], 5)}

    def studente(_tabelle):
        """Rebuild the answers from the values printed in the table."""
        return answers(letti)

    def sandwich_coerente(_risposte):
        """Check the closed-form HC1 error of the simulation against the matrix sandwich of statsmodels."""
        x0 = np.random.default_rng(0).normal(0, 1, (2, 60))
        e0 = np.abs(x0) * np.random.default_rng(1).normal(0, 1, (2, 60))
        sample = _monte_carlo(x0, e0, beta)
        y0 = 1.0 + beta * x0[0] + e0[0]
        robusto = sm.OLS(y0, sm.add_constant(x0[0])).fit(cov_type="HC1").bse[1]
        usuale = sm.OLS(y0, sm.add_constant(x0[0])).fit().bse[1]
        return abs(sample.se_r[0] - robusto) < 1e-12 and abs(sample.se_u[0] - usuale) < 1e-12

    def figura(path):
        """Draw the rejection frequency of the true null for both t ratios against the sample size."""
        es, plt = _stile()
        fig, ax = plt.subplots(figsize=(6.1, 2.9))
        ax.plot(dimensioni, [s.rif_u for s in sim], "o-", color=es.RED, lw=1.6,
                label="errori standard usuali")
        ax.plot(dimensioni, [s.rif_r for s in sim], "o-", color=es.BLUE, lw=1.6,
                label="errori standard robusti")
        ax.axhline(100 * ALFA, color=es.GRAY, ls="--", lw=1.0)
        ax.set_xscale("log")
        ax.set_xticks(dimensioni, [str(m) for m in dimensioni])
        ax.minorticks_off()
        ax.set_xlabel("numerosità campionaria $n$")
        ax.set_ylabel("rifiuti della $H_0$ vera (%)")
        es.commas(ax, "y")
        ax.legend(loc="center right")
        es.save(fig, path)

    truth = answers(letti)
    return Draft(
        dati=None,
        parametri={"R": Numero(reps, 0), "beta": Numero(beta, 0), "tol": Numero(tol, 1),
                   "n1": Numero(dimensioni[0], 0), "n2": Numero(dimensioni[1], 0),
                   "n3": Numero(dimensioni[2], 0)},
        tabelle={"mc": tab}, risposte=truth, studente=studente,
        quesiti={"a": Quesito("distorto"), "b": Quesito("rapporto"), "c": Quesito("usuali_ok"),
                 "d": Quesito("robusti_ok")},
        attese=[lambda r: r["distorto"] == "no", lambda r: r["usuali_ok"] == "no",
                lambda r: r["robusti_ok"] == "sì",
                lambda r: abs(r["rapporto"].valore - r["teorico"].valore) < 0.1,
                lambda r: r["z_max"].valore < 1.7, sandwich_coerente],
        margini=[Margin(stat=truth["z_max"].valore, crit=2.0),
                 Margin(stat=letti["rif_r"][2] - 5, crit=tol),
                 Margin(stat=letti["rif_u"][2] - 5, crit=tol)],
        figure={"frequenze": figura})


@exercise("e05_07", modulo=5, livello=2, tipo="errori-standard-robusti")
def errori_robusti_piu_piccoli(rng):
    """Show robust errors smaller than the usual ones, which turns a coefficient significant."""
    n = 200
    z1, z2 = rng.normal(0, 1, n), rng.normal(0, 1, n)
    irrig = rng.integers(0, 2, n).astype(float)
    # Large errors sit where the temperature gap is small, i.e. where r^2 is small, so HC1 shrinks the error.
    sd = 0.3 + 3.0 * np.exp(-z2 ** 2)
    y = 50 + z1 + 0.1 * z2 + 0.5 * irrig + sd * rng.normal(0, 1, n)
    cols = {"azoto": 120 + 25 * z1, "scarto": 4 * z2, "irrig": irrig}
    res, X, tab = _fit(y, cols, "resa")
    rob, tab_rob = _fit_robusto(y, X, list(cols), "resa")
    j = 2

    def studente(tabelle):
        """Rebuild the answers from the ``scarto`` row of both printed tables."""
        return _risposte_standard_error(tabelle["ols"].rows["scarto"], tabelle["rob"].rows["scarto"],
                                        decimali_ic=4)

    def riga(fit):
        """Return the ``scarto`` row of a fit as the dictionary the table parser would give."""
        return {"coef": fit.params[j], "se": fit.bse[j], "t": fit.tvalues[j]}

    def sandwich_coerente(_risposte):
        """Check the printed robust error against the coefficient-by-coefficient sandwich formula."""
        return abs(np.sqrt(_varianza_white(X, res.resid, j)) - rob.bse[j]) < 1e-12

    def figura(path):
        """Draw the residuals against the temperature gap, and the two intervals of its coefficient."""
        es, plt = _stile()
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.1, 2.9), gridspec_kw={"width_ratios": [1, 1.1]})
        a1.plot(cols["scarto"], res.resid, "o", color=es.BLUE, ms=3, alpha=0.5)
        a1.axhline(0, color=es.RED, lw=1.0)
        a1.set_xlabel("scarto")
        a1.set_ylabel(r"residui $\hat\epsilon$")
        es.commas(a1)
        _intervalli(a2, es, [(1, res.params[j], res.bse[j], "usuali", es.RED),
                             (0, rob.params[j], rob.bse[j], "robusti", es.BLUE)],
                    "coefficiente di scarto", ancora=-0.25)
        fig.subplots_adjust(wspace=0.25)
        es.save(fig, path)

    truth = _risposte_standard_error(riga(res), riga(rob), decimali_ic=4)
    return Draft(
        dati=None, parametri={"n": Numero(n, 0)}, tabelle={"ols": tab, "rob": tab_rob},
        risposte=truth, studente=studente,
        quesiti={"a": Quesito("fattore"), "b": Quesito("dec_usuale"),
                 "c": Quesito("dec_robusto"), "d": Quesito("ic_lo")},
        attese=[lambda r: r["dec_usuale"] == "non rifiuta", lambda r: r["dec_robusto"] == "rifiuta",
                lambda r: r["fattore"].valore < 0.8, lambda r: r["ic_lo"].valore > 0.002,
                sandwich_coerente],
        margini=[Margin(stat=res.tvalues[j], crit=Z), Margin(stat=rob.tvalues[j], crit=Z)],
        figure={"scarto": figura})


@exercise("e05_08", modulo=5, livello=3, punti=4,
          tipo=("eteroschedasticita-grafico-residui", "test-eteroschedasticita",
                "eteroschedasticita-implicazioni", "errori-standard-robusti"))
def grafico_pulito_test_rifiuta(rng):
    """Combine a homogeneous residual plot with a rejecting Breusch-Pagan test and robust errors."""
    n = 300
    cap = rng.normal(50, 10, n)
    z2, z3 = rng.normal(0, 1, n), rng.normal(0, 1, n)
    # The variance moves with one weak regressor, which barely moves the fitted values.
    sd = 3.0 * np.exp(0.45 * z2)
    y = 20 + 1.5 * cap + 1.0 * z2 + 0.5 * z3 + sd * rng.normal(0, 1, n)
    cols = {"capitale": cap, "formazione": 20 + 5 * z2, "anzianita": 10 + 4 * z3}
    res, X, tab = _fit(y, cols, "prod")
    rob, tab_rob = _fit_robusto(y, X, list(cols), "prod")
    bp = _lm_test(res.resid, cols)
    p_bp = _p_stampato(bp.p)
    previsti, e = res.fittedvalues, res.resid
    p_previsti = sm.OLS(e ** 2, sm.add_constant(previsti)).fit().pvalues[1]
    j = 2

    def answers(riga_rob):
        """Return every answer from the printed p-value and the robust row of ``formazione``."""
        t_rob = riga_rob["coef"] / riga_rob["se"]
        return {"coerente": "sì" if p_previsti > ALFA else "no", "dec_bp": _decide_p(p_bp),
                "basta": "no", "t_rob": Numero(t_rob, 2), "dec_rob": _decide(t_rob),
                "p_bp": fmt_p(bp.p), "b": _piene(riga_rob["coef"]),
                "se_rob": _piene(riga_rob["se"])}

    def studente(tabelle):
        """Rebuild the answers from the robust row of ``formazione``."""
        return answers(tabelle["rob"].rows["formazione"])

    def sandwich_coerente(_risposte):
        """Check the printed robust error against the coefficient-by-coefficient sandwich formula."""
        return abs(np.sqrt(_varianza_white(X, e, j)) - rob.bse[j]) < 1e-12

    def figura_dati(path):
        """Draw the residuals against the fitted values."""
        es, plt = _stile()
        fig, ax = plt.subplots(figsize=(6.1, 3.0))
        _residui(ax, es, previsti, e, "")
        es.save(fig, path)

    def figura(path):
        """Draw the residuals against the fitted values and against the regressor that drives the variance."""
        es, plt = _stile()
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.1, 2.9), sharey=True)
        a1.plot(previsti, e, "o", color=es.BLUE, ms=3, alpha=0.5)
        a2.plot(cols["formazione"], e, "o", color=es.RED, ms=3, alpha=0.5)
        for ax, nome in ((a1, r"valori predetti $\hat y$"), (a2, "formazione")):
            ax.axhline(0, color=es.GRAY, lw=0.8)
            ax.set_xlabel(nome)
            es.commas(ax)
        a1.set_ylabel(r"residui $\hat\epsilon$")
        fig.subplots_adjust(wspace=0.08)
        es.save(fig, path)

    truth = answers({"coef": rob.params[j], "se": rob.bse[j], "t": rob.tvalues[j]})
    return Draft(
        dati=None, parametri={"n": Numero(n, 0)},
        tabelle={"ols": tab, "rob": tab_rob,
                 "bp": _blocco("Test di Breusch-Pagan", bp.lm, bp.gl, bp.p)},
        risposte=truth, studente=studente,
        quesiti={"a": Quesito("coerente"), "b": Quesito("dec_bp"), "c": Quesito("basta"),
                 "d": Quesito("t_rob"), "e": Quesito("dec_rob")},
        attese=[lambda r: r["coerente"] == "sì", lambda r: r["dec_bp"] == "rifiuta",
                lambda r: r["dec_rob"] == "rifiuta",
                lambda r: abs(np.corrcoef(np.abs(e), previsti)[0, 1]) < 0.1,
                lambda r: bp.p < 1e-6, sandwich_coerente],
        margini=[Margin(stat=p_previsti, crit=ALFA, rel=MARGINE_P),
                 Margin(stat=p_bp, crit=ALFA, rel=MARGINE_P), Margin(stat=rob.tvalues[j], crit=Z)],
        figure={"residui": figura_dati, "confronto": figura})


def _wald_f(cov, params, restr):
    """Return the F statistic W/q of ``restr @ beta = 0`` from a covariance matrix of the estimates."""
    scarto = restr @ params
    return float(scarto @ np.linalg.solve(restr @ cov @ restr.T, scarto) / restr.shape[0])


_F_USUALE = "errori standard usuali"
_F_ROBUSTA = "errori standard robusti (HC1)"


def _tabella_f(voci, q, gl):
    """Render joint F tests as a table of statistic, degrees of freedom and p-value.

    Args:
        voci: ``(label, F, p-value)`` triples, one table row each.
        q: Numerator degrees of freedom, the number of restrictions.
        gl: Denominator degrees of freedom.

    Returns:
        The Markdown table, one row per test.
    """
    # parse_table reads the first four numeric cells of a row as coef, se, t and p: here F, the
    # two degrees of freedom and the p-value, so the p-value lands in the "p" slot.
    righe = ["| | statistica $F$ | gl numeratore | gl denominatore | p-value |", "|---|---|---|---|---|"]
    righe += [f"| {etichetta} | {fmt_sig_padded(f, 6)} | {q} | {gl} | {fmt_p(p)} |"
              for etichetta, f, p in voci]
    return "\n".join(righe)


@exercise("e05_09", modulo=5, livello=3, punti=4,
          tipo=("test-eteroschedasticita", "errori-standard-robusti"))
def f_usuale_contro_f_robusta(rng):
    """Test two coefficients jointly with the usual F and the robust F, which disagree."""
    n, q = 200, 2
    z = [rng.normal(0, 1, n) for _ in range(3)]
    sd = 0.3 * np.exp(0.5 * np.abs(z[1]) + 0.5 * np.abs(z[2]))
    y = 1 + z[0] + 0.22 * z[1] + 0.22 * z[2] + sd * rng.normal(0, 1, n)
    cols = {"capitale": 40 + 8 * z[0], "formazione": 20 + 5 * z[1], "ricerca": 10 + 4 * z[2]}
    res, X, tab = _fit(y, cols, "prod")
    wh = _lm_test(res.resid, cols, white=True)
    p_w = _p_stampato(wh.p)
    gl = n - X.shape[1]
    crit = float(stats.f.ppf(1 - ALFA, q, gl))
    restr = np.array([[0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
    usuale = res.f_test(restr)
    f_us, p_us = float(usuale.fvalue), float(usuale.pvalue)
    f_rob = _wald_f(_sandwich(X, res.resid), res.params, restr)
    p_rob = float(stats.f.sf(f_rob, q, gl))
    tab_f = _tabella_f([(_F_USUALE, f_us, p_us), (_F_ROBUSTA, f_rob, p_rob)], q, gl)

    def answers(f_usuale, p_usuale, f_robusta, p_robusta):
        """Return every answer from the printed F statistics and p-values of the two tests."""
        dec_f, dec_f_rob = _decide_p(p_usuale), _decide_p(p_robusta)
        return {"dec_w": _decide_p(p_w), "dec_f": dec_f, "dec_f_rob": dec_f_rob,
                "cambia": "sì" if dec_f != dec_f_rob else "no", "p_w": fmt_p(wh.p),
                "F_us": _piene(f_usuale), "p_us": fmt_p(p_usuale),
                "F_rob": _piene(f_robusta), "p_rob": fmt_p(p_robusta)}

    def studente(tabelle):
        """Rebuild the answers from the printed rows of the two F tests."""
        us, rob = tabelle["f"].rows[_F_USUALE], tabelle["f"].rows[_F_ROBUSTA]
        return answers(us["coef"], us["p"], rob["coef"], rob["p"])

    def wald_coerente(_risposte):
        """Check the printed robust F and p-value against statsmodels and the usual F against its SSR form."""
        rob = sm.OLS(y, X).fit(cov_type="HC1", use_t=True).f_test(restr)
        ridotto = sm.OLS(y, X[:, :2]).fit()
        f_ssr = (ridotto.ssr - res.ssr) / q / (res.ssr / gl)
        return (abs(float(rob.fvalue) - f_rob) < 1e-8 and abs(float(rob.pvalue) - p_rob) < 1e-12
                and abs(f_us - f_ssr) < 1e-8)

    def figura(path):
        """Draw the usual and the robust F against the 5% critical value."""
        es, plt = _stile()
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.1, 3.4))
        for ax, stat, nome in ((a1, f_us, "F usuale"), (a2, f_rob, "F robusta")):
            es.dist_test("F", (q, gl), stat=stat, crit=crit, tail="right", ax=ax, title=nome)
            ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.28))
        fig.subplots_adjust(wspace=0.2, bottom=0.34)
        es.save(fig, path)

    truth = answers(f_us, p_us, f_rob, p_rob)
    return Draft(
        dati=None,
        parametri={"n": Numero(n, 0), "q": Numero(q, 0), "gl": Numero(gl, 0),
                   "crit": Numero(crit, 3)},
        tabelle={"ols": tab, "white": _blocco("Test di White", wh.lm, wh.gl, wh.p), "f": tab_f},
        risposte=truth, studente=studente,
        quesiti={"a": Quesito("dec_w"), "b": Quesito("dec_f"), "c": Quesito("dec_f_rob"),
                 "d": Quesito("cambia")},
        attese=[lambda r: r["dec_w"] == "rifiuta", lambda r: r["dec_f"] == "rifiuta",
                lambda r: r["dec_f_rob"] == "non rifiuta", lambda r: r["cambia"] == "sì",
                wald_coerente],
        margini=[Margin(stat=p_w, crit=ALFA, rel=MARGINE_P),
                 Margin(stat=p_us, crit=ALFA, rel=MARGINE_P),
                 Margin(stat=p_rob, crit=ALFA, rel=MARGINE_P)],
        figure={"f": figura})


@exercise("e05_10", modulo=5, livello=3, punti=4,
          tipo=("eteroschedasticita-implicazioni", "errori-standard-robusti"))
def eteroschedasticita_non_e_endogeneita(rng):
    """Read two rejecting tests without inferring anything about E[e|X], and keep robust errors apart from bias."""
    n = 250
    z0, z1 = rng.normal(0, 1, n), rng.normal(0, 1, n)
    reddito, ricchezza = 30 + 8 * z0, 150 + 40 * z1
    # The errors have zero mean given X by construction: both tests reject on the variance alone,
    # which is exactly what they cannot tell apart from a mean that depends on X.
    y = 5 + 0.6 * reddito + 0.02 * ricchezza + np.exp(0.4 * z0) * rng.normal(0, 1, n)
    cols = {"reddito": reddito, "ricchezza": ricchezza}
    res, X, tab = _fit(y, cols, "consumo")
    bp, wh = _lm_test(res.resid, cols), _lm_test(res.resid, cols, white=True)
    p_bp, p_w = _p_stampato(bp.p), _p_stampato(wh.p)

    def studente(_tabelle):
        """Return the answers read from the two printed tests."""
        return truth

    def coerente_con_statsmodels(_risposte):
        """Check both statistics and their degrees of freedom against statsmodels."""
        return (abs(het_breuschpagan(res.resid, X)[0] - bp.lm) < 1e-8
                and abs(het_white(res.resid, X)[0] - wh.lm) < 1e-8 and bp.gl == 2 and wh.gl == 5)

    truth = {"dec_w": _decide_p(p_w), "dec_bp": _decide_p(p_bp), "esogeno": "no",
             "correggono": "no", "p_w": fmt_p(wh.p), "p_bp": fmt_p(bp.p),
             "gl_w": Numero(wh.gl, 0), "gl_bp": Numero(bp.gl, 0)}
    return Draft(
        dati=None, parametri={"n": Numero(n, 0)},
        tabelle={"ols": tab, "bp": _blocco("Test di Breusch-Pagan", bp.lm, bp.gl, bp.p),
                 "white": _blocco("Test di White", wh.lm, wh.gl, wh.p)},
        risposte=truth, studente=studente,
        quesiti={"a": Quesito("dec_w"), "b": Quesito("dec_bp"), "c": Quesito("esogeno"),
                 "d": Quesito("correggono")},
        attese=[lambda r: r["dec_w"] == "rifiuta", lambda r: r["dec_bp"] == "rifiuta",
                coerente_con_statsmodels],
        margini=[Margin(stat=p_w, crit=ALFA, rel=MARGINE_P),
                 Margin(stat=p_bp, crit=ALFA, rel=MARGINE_P)])


_INTERAZIONE = "figli_lred"


def _spesa_viaggi(rng, n):
    """Draw the travel spending of ``n`` families, with a variance that grows with income only when there are children.

    Returns:
        The dependent variable and the regressors by name, in the order of the printed tables.
    """
    l_red = rng.normal(3.6, 0.45, n)
    eta = rng.integers(25, 66, n).astype(float)
    figli = rng.binomial(1, 0.4, n).astype(float)
    citta = rng.binomial(1, 0.5, n).astype(float)
    interazione = figli * l_red
    # Linear in the interaction: an exponential would make the dummy alone significant too, and
    # the story needs exactly one significant coefficient in the squared-residual regression.
    sd = 9.0 * np.sqrt(1 + 1.2 * interazione)
    y = -30 + 12 * l_red + 0.35 * eta - 25 * figli + 2.0 * citta + 6.0 * interazione + sd * rng.normal(0, 1, n)
    return y, {"l_red": l_red, "eta": eta, "figli": figli, "citta": citta, _INTERAZIONE: interazione}


def _righe_stampate(aux, nomi):
    """Return coefficient, error and printed p-value of each regressor of ``aux``, constant excluded."""
    return {nome: {"coef": aux.params[i], "se": aux.bse[i], "p": _p_stampato(aux.pvalues[i])}
            for i, nome in enumerate(nomi, start=1)}


def _risposte_ausiliaria(righe):
    """Return every answer on the squared-residual regression from the ``coef``, ``se`` and ``p`` of its rows.

    The printed output has no R-squared, LM or F, so only single coefficients can be read and the
    joint test is declared unavailable.
    """
    significativi = [nome for nome, riga in righe.items() if _decide_p(riga["p"]) == "rifiuta"]
    riga = righe[_INTERAZIONE]
    return {"conta": Numero(len(significativi), 0), "dec5": _decide_p(riga["p"]),
            "b5": _piene(riga["coef"]), "se5": _piene(riga["se"]),
            "t5": Numero(riga["coef"] / riga["se"], 2), "p5": fmt_p(riga["p"]),
            "congiunto": "no", "omosch": "no" if significativi else "sì",
            "cambia": "no", "rinuncia": "no"}


def _residui_invariati(res, rob, aux, X):
    """Return whether robust errors leave coefficients, residuals and the auxiliary fit unchanged."""
    ausiliaria_robusta = sm.OLS(rob.resid ** 2, X).fit()
    return (np.allclose(res.params, rob.params) and np.allclose(res.resid, rob.resid)
            and np.allclose(ausiliaria_robusta.params, aux.params))


def _sandwich_coerente(res, rob, X):
    """Return whether every robust error equals the coefficient-by-coefficient sandwich formula."""
    varianze = [_varianza_white(X, res.resid, j) for j in range(X.shape[1])]
    return np.allclose(np.sqrt(varianze), rob.bse, rtol=1e-10)


def _figura_rapporti_t(path, rapporti):
    """Draw the t ratio of each auxiliary coefficient against the 5% band, the interaction in red.

    Args:
        path: Where the PDF is written.
        rapporti: Regressor name to the t ratio of its coefficient.
    """
    es, plt = _stile()
    fig, ax = plt.subplots(figsize=(6.1, 2.6))
    posizioni = range(len(rapporti))
    colori = [es.RED if nome == _INTERAZIONE else es.BLUE for nome in rapporti]
    ax.axvspan(-Z, Z, color=es.GRAY, alpha=0.25, label="banda ±1,96")
    ax.barh(posizioni, list(rapporti.values()), color=colori)
    ax.set_yticks(posizioni, list(rapporti))
    ax.invert_yaxis()
    ax.set_xlabel(r"rapporto $t$ del coefficiente nella regressione di $\hat\epsilon^2$")
    es.commas(ax, "x")
    ax.legend(loc="upper right")
    es.save(fig, path)


@exercise("e05_11", modulo=5, livello=3, punti=4,
          tipo=("test-eteroschedasticita", "eteroschedasticita-implicazioni", "errori-standard-robusti"))
def residui_quadrati_cinque_regressori(rng):
    """Read the squared-residual regression from its table alone, and say what the analysis is for."""
    n = 600
    y, cols = _spesa_viaggi(rng, n)
    res, X, _ = _fit(y, cols, "viaggi")
    rob, tab_rob = _fit_robusto(y, X, list(cols), "viaggi")
    aux = sm.OLS(res.resid ** 2, X).fit()
    tab_aux = ols_table(aux, labels=["const", *cols], stats=("n",), dipendente="e_sq")

    def studente(tabelle):
        """Rebuild the answers from the printed rows of the auxiliary regression."""
        return _risposte_ausiliaria({nome: tabelle["aus"].rows[nome] for nome in cols})

    def figura(path):
        """Draw the t ratios of the auxiliary regression against the 5% band."""
        _figura_rapporti_t(path, dict(zip(cols, aux.tvalues[1:])))

    return Draft(
        dati=None, parametri={"n": Numero(n, 0)}, tabelle={"ols": tab_rob, "aus": tab_aux},
        risposte=_risposte_ausiliaria(_righe_stampate(aux, list(cols))), studente=studente,
        quesiti={"a": Quesito("conta"), "b": Quesito("t5"), "c": Quesito("dec5"),
                 "d": Quesito("congiunto"), "e": Quesito("omosch"), "f": Quesito("cambia"),
                 "g": Quesito("rinuncia")},
        attese=[lambda r: r["conta"].valore == 1 and r["dec5"] == "rifiuta",
                lambda r: _residui_invariati(res, rob, aux, X),
                lambda r: _sandwich_coerente(res, rob, X)],
        margini=[Margin(stat=t, crit=Z) for t in aux.tvalues[1:]],
        figure={"ausiliaria": figura})
