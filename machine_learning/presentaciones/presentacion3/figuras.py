"""
figuras.py
========================

Descripción:
------------
Escribe las gráficas de Resultados.qmd. Cada una se calcula desde los
resultados de los experimentos de TAME y se guarda como SVG dentro del
.qmd, entre los comentarios <!-- inicio:nombre --> y <!-- fin:nombre -->;
lo que hay entre esos comentarios no se edita a mano.

Fuentes: los CSV de ~/TAME/TAMEoR_results (E1 y E2) y los conjuntos
guardados de E1 en ~/tame_runs/rails_vs_tame/conjuntos (gráfica Q-Q).

Uso, desde esta carpeta, con el entorno de TAME:

    ~/TAME/.venv/bin/python figuras.py          # Resultados.qmd, en español
    ~/TAME/.venv/bin/python figuras.py --en     # Results.qmd, en inglés

Colores, los mismos de la plantilla: TAME on Rails en teal, TAME en
magenta, TDColER en ámbar y las filas reales al azar en gris.


Metadatos:
----------
 * Autor: zxxz6 (Bryan Violante Arriaga)
 * Versión: 1.0.0
"""
import io, os, re, sys
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
EN = "--en" in sys.argv
QMD = os.path.join(AQUI, "Results.qmd" if EN else "Resultados.qmd")
TAME_REPO = os.path.expanduser("~/TAME")
RES = f"{TAME_REPO}/TAMEoR_results"
RUNS = os.path.expanduser("~/tame_runs")

TEAL, TEAL_OSC, MAG, AMB, GRIS = "#0b9aa6", "#0f4c5c", "#a83487", "#c97a05", "#8a8984"
TINTA, TINTA2, LINEA = "#2b2b2b", "#52514e", "#d9d5c6"
FUENTE = "'Palatino Linotype', 'Book Antiqua', Palatino, 'TeX Gyre Pagella', serif"
ANCHO_PX = 1150          # ancho en la diapositiva (1280 px)
ANCHO_IN = 11.5          # a 13 pt la letra queda de unos 18 px

plt.rcParams.update({
    "svg.fonttype": "none", "font.family": "serif",
    "font.serif": ["TeX Gyre Pagella", "Palatino Linotype", "DejaVu Serif"],
    "font.size": 13, "axes.titlesize": 13, "axes.labelsize": 13,
    "xtick.labelsize": 12, "ytick.labelsize": 12, "legend.fontsize": 12,
    "text.color": TINTA, "axes.labelcolor": TINTA2, "xtick.color": TINTA2,
    "ytick.color": TINTA2, "axes.edgecolor": TINTA2, "axes.linewidth": 0.9,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": LINEA,
    "grid.linewidth": 0.8, "axes.axisbelow": True, "lines.linewidth": 2.2,
    "lines.markersize": 7, "legend.frameon": False,
    "figure.facecolor": "none", "axes.facecolor": "none", "savefig.transparent": True,
})

# Etiquetas en inglés para Results.qmd; T() devuelve la del idioma elegido
INGLES = {
    "filas reales al azar": "random real rows",
    "TDColER, elegido": "TDColER, selected",
    "TDColER, latente": "TDColER, latent",
    "distancia W1 a las columnas reales (menos es más cerca)": "W1 distance to the real columns (lower is closer)",
    "W de Shapiro-Wilk (más es más gaussiano)": "Shapiro-Wilk W (higher is more Gaussian)",
    "balanced accuracy": "balanced accuracy", "accuracy": "accuracy", "AUC": "AUC",
    "TAME on Rails menos TAME (puntos), media sobre 18 datasets e intervalo de 95%":
        "TAME on Rails minus TAME (points), mean over 18 datasets with 95% interval",
    "zona de equivalencia (±1 punto)": "equivalence zone (±1 point)",
    "puntos": "points",
    "filas al azar": "random rows",
    "puntos sobre las filas al azar": "points above random rows",
    "contra la normal: sobre la recta es gaussiana": "against the normal: on the line it is Gaussian",
    "contra la columna real: sobre la diagonal es la real": "against the real column: on the diagonal it is the real one",
    "cuantil normal": "normal quantile", "cuantil estandarizado": "standardized quantile",
    "cuantil real de la clase": "real class quantile", "cuantil sintético": "synthetic quantile",
    "con los cinco clasificadores": "with the five classifiers",
    "sin naive Bayes, como TDColER": "without naive Bayes, as in TDColER",
    "relative regret (mediana)": "relative regret (median)",
    "regresión logística": "logistic regression", "los cinco": "all five",
    "TAME on Rails menos TAME, balanced accuracy (puntos), 23 datasets e intervalo de 95%":
        "TAME on Rails minus TAME, balanced accuracy (points), 23 datasets with 95% interval",
}


def T(s):
    return INGLES.get(s, s) if EN else s


ESTILO = {
    "random": dict(color=GRIS, marker="o", ls=(0, (5, 3)), label="filas reales al azar"),
    "tame": dict(color=MAG, marker="s", ls="-", label="TAME"),
    "rails": dict(color=TEAL, marker="^", ls="-", label="TAME on Rails"),
    "sel": dict(color=AMB, marker="D", ls="-", label="TDColER, elegido"),
    "lat": dict(color=AMB, marker="D", ls=(0, (2, 2)), label="TDColER, latente"),
}


# ---------------------------------------------------------------- utilidades
def a_svg(fig):
    """La figura como un <svg> listo para el HTML de la diapositiva."""
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)
    s = buf.getvalue()
    s = s[s.index("<svg"):]
    s = re.sub(r"<metadata>.*?</metadata>", "", s, flags=re.S)
    s = re.sub(r"<style type=\"text/css\">.*?</style>", "", s, flags=re.S)
    w = float(re.search(r'width="([\d.]+)pt"', s).group(1))
    h = float(re.search(r'height="([\d.]+)pt"', s).group(1))
    alto = round(ANCHO_PX * h / w)
    s = re.sub(r'width="[\d.]+pt" height="[\d.]+pt"',
               f'width="{ANCHO_PX}" height="{alto}" style="display:block;margin:0 auto;"', s, count=1)
    s = re.sub(r"font-family: *'[^']*'", f"font-family: {FUENTE}", s)
    s = re.sub(r"font: (\d+(?:\.\d+)?)px '[^']*'", lambda m: f"font-size: {m.group(1)}px; font-family: {FUENTE}", s)
    return s.strip()


def insertar(texto, nombre, svg):
    ini, fin = f"<!-- inicio:{nombre} -->", f"<!-- fin:{nombre} -->"
    a, b = texto.index(ini) + len(ini), texto.index(fin)
    return texto[:a] + "\n```{=html}\n" + svg + "\n```\n" + texto[b:]


def ic95(x, n=10000, semilla=0):
    x = np.asarray(x, float); x = x[~np.isnan(x)]
    b = np.random.default_rng(semilla).choice(x, (n, len(x))).mean(1)
    return np.percentile(b, 2.5), np.percentile(b, 97.5)


def serie(ax, x, y, clave, **kw):
    e = {**ESTILO[clave], **kw}
    ax.plot(x, y, color=e["color"], marker=e["marker"], ls=e["ls"], label=T(e["label"]),
            mfc=e.get("mfc", e["color"]), mec=e["color"])


def barras_error(ax, x, mu, lo, hi, clave):
    e = ESTILO[clave]
    mu, lo, hi = map(np.asarray, (mu, lo, hi))
    ax.errorbar(x, mu, yerr=[mu - lo, hi - mu], color=e["color"], marker=e["marker"], ls=e["ls"],
                label=T(e["label"]), elinewidth=1.2, capsize=4, capthick=1.2)


def linea_cero(ax, etiqueta=None):
    ax.axhline(0, color=TINTA2, lw=1.0, ls=(0, (4, 3)), zorder=1)
    if etiqueta:
        ax.annotate(T(etiqueta), (0.02, 0), xycoords=("axes fraction", "data"), xytext=(0, -4),
                    textcoords="offset points", va="top", fontsize=11, color=TINTA2)


def leyenda_arriba(fig, ax, n=None):
    h, l = ax.get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=n or len(l))


# ---------------------------------------------------------------- datos de E1
def e1():
    return pd.read_csv(f"{RES}/tame_vs_tameonrails/eval/results.csv")


def fig_valores():
    """W1 a las columnas reales y W de Shapiro-Wilk por IPC."""
    e = e1()
    s = e[(e.classifier == "rf") & e.metodo.isin(["random", "tame", "rails"])]
    m = s.groupby(["dataset", "ipc", "metodo"])[["w1", "swc_w"]].mean().reset_index()
    fig, axs = plt.subplots(1, 2, figsize=(ANCHO_IN, 3.6))
    for ax, (col, tit) in zip(axs, [("w1", "distancia W1 a las columnas reales (menos es más cerca)"),
                                    ("swc_w", "W de Shapiro-Wilk (más es más gaussiano)")]):
        p = m.pivot_table(index=["dataset", "ipc"], columns="metodo", values=col).dropna()
        for clave, dx in [("random", -0.1), ("tame", 0), ("rails", 0.1)]:
            v = [p.xs(i, level="ipc")[clave].values for i in [10, 50, 200]]
            lohi = [ic95(x) for x in v]
            barras_error(ax, np.arange(3) + dx, [x.mean() for x in v], [a for a, _ in lohi], [b for _, b in lohi], clave)
        ax.set_xticks(range(3), ["IPC 10", "IPC 50", "IPC 200"])
        ax.set_title(T(tit), loc="left", fontsize=12.5, color=TEAL_OSC)
    leyenda_arriba(fig, axs[0])
    fig.tight_layout(w_pad=2)
    return a_svg(fig)


def fig_e1_bosque():
    """On rails menos TAME por clasificador y medida, con su intervalo y la ROPE."""
    e = e1()
    c = e[e.metodo.isin(["tame", "rails"])].groupby(["dataset", "embedder", "ipc", "classifier", "metodo"])[
        ["acc", "bal_acc", "auc"]].mean().reset_index()
    filas = []
    for clf, nc in [("rf", "Random forest"), ("xgboost", "XGBoost"), ("mlp", "MLP")]:
        for med, nm in [("bal_acc", "balanced accuracy"), ("acc", "accuracy"), ("auc", "AUC")]:
            p = c[c.classifier == clf].pivot_table(index=["dataset", "embedder", "ipc"], columns="metodo", values=med)
            x = ((p.rails - p.tame) * 100).groupby("dataset").mean()
            lo, hi = ic95(x)
            filas.append((f"{nc}, {T(nm)}", x.mean(), lo, hi, clf))
    fig, ax = plt.subplots(figsize=(ANCHO_IN, 4.3))
    y = np.arange(len(filas))[::-1]
    ax.axvspan(-1, 1, color=TEAL, alpha=0.10, lw=0, zorder=0)
    ax.axvline(0, color=TINTA2, lw=1.0)
    for yi, (nom, mu, lo, hi, clf) in zip(y, filas):
        col = MAG if clf == "mlp" else TEAL
        ax.plot([lo, hi], [yi, yi], color=col, lw=2.4, solid_capstyle="round")
        ax.plot(mu, yi, "o", color=col, ms=9)
        ax.annotate(f"{mu:+.2f}", (hi, yi), xytext=(8, 0), textcoords="offset points", va="center", fontsize=12, color=TINTA)
    ax.set_yticks(y, [f[0] for f in filas])
    ax.grid(axis="y", visible=False); ax.grid(axis="x", visible=True)
    ax.set_xlabel(T("TAME on Rails menos TAME (puntos), media sobre 18 datasets e intervalo de 95%"))
    ax.annotate(T("zona de equivalencia (±1 punto)"), (0, len(filas) - 0.35), ha="center", fontsize=11, color=TEAL_OSC)
    ax.set_xlim(-2.2, 5.2)
    fig.tight_layout()
    return a_svg(fig)


def fig_e1_datasets():
    e = e1()
    d = e[e.metodo.isin(["tame", "rails"])].groupby(["dataset", "classifier", "metodo"]).bal_acc.mean().unstack("metodo")
    g = ((d.rails - d.tame) * 100).unstack("classifier")
    g = g.loc[((g.rf + g.xgboost) / 2).sort_values().index]
    fig, axs = plt.subplots(1, 3, figsize=(ANCHO_IN, 5.0), sharey=True)
    y = np.arange(len(g))
    for ax, (clf, nom) in zip(axs, [("rf", "Random forest"), ("xgboost", "XGBoost"), ("mlp", "MLP")]):
        col = MAG if clf == "mlp" else TEAL
        ax.hlines(y, 0, g[clf], color=col, lw=1.6)
        ax.plot(g[clf], y, "o", color=col, ms=7)
        ax.axvline(0, color=TINTA2, lw=1.0)
        ax.set_title(nom, loc="left", color=TEAL_OSC)
        ax.grid(axis="y", visible=False); ax.grid(axis="x", visible=True)
        ax.set_xlabel(T("puntos"))
    axs[0].set_yticks(y, list(g.index), fontsize=11)
    fig.tight_layout(w_pad=1.5)
    return a_svg(fig)


def fig_e1_azar():
    e = e1()
    c = e[e.metodo.isin(["tame", "rails"])].groupby(["dataset", "embedder", "ipc", "classifier", "metodo"]).bal_acc.mean().reset_index()
    r = e[e.metodo == "random"].groupby(["dataset", "ipc", "classifier"]).bal_acc.mean().rename("r").reset_index()
    c = c.merge(r); c["g"] = (c.bal_acc - c.r) * 100
    fig, axs = plt.subplots(1, 3, figsize=(ANCHO_IN, 3.6), sharey=True)
    for ax, (clf, nom) in zip(axs, [("rf", "Random forest"), ("xgboost", "XGBoost"), ("mlp", "MLP")]):
        for clave, dx in [("tame", -0.05), ("rails", 0.05)]:
            v = [c[(c.classifier == clf) & (c.metodo == clave) & (c.ipc == i)].groupby("dataset").g.mean().values for i in [10, 50, 200]]
            lohi = [ic95(x) for x in v]
            barras_error(ax, np.arange(3) + dx, [x.mean() for x in v], [a for a, _ in lohi], [b for _, b in lohi], clave)
        linea_cero(ax, "filas al azar")
        ax.set_xticks(range(3), ["IPC 10", "IPC 50", "IPC 200"])
        ax.set_title(nom, loc="left", color=TEAL_OSC)
    axs[0].set_ylabel(T("puntos sobre las filas al azar"))
    leyenda_arriba(fig, axs[0])
    fig.tight_layout(w_pad=1.5)
    return a_svg(fig)


def fig_qq():
    """Columna x19 de credit (clase 0; LnRes, IPC 50, semilla 132)."""
    sys.path.insert(0, TAME_REPO); sys.path.insert(0, f"{TAME_REPO}/scripts")
    import torch
    from scipy import stats
    from rails_common import cargar
    d = cargar("credit", 132)
    X = d["X_train"].cpu().numpy(); y = d["y_train"].cpu().numpy()
    real = X[y == 0, 18]
    R = f"{RUNS}/rails_vs_tame/conjuntos/credit/ln_res_l/ipc50"
    t = torch.load(f"{R}/tame/seed132.pt", weights_only=False)
    ra = torch.load(f"{R}/rails/seed132.pt", weights_only=False)
    conj = {"random": t["X_init"].numpy()[t["y_syn"].numpy() == 0, 18],
            "tame": t["X_syn"].numpy()[t["y_syn"].numpy() == 0, 18],
            "rails": ra["X_syn"].numpy()[ra["y_syn"].numpy() == 0, 18]}
    n = len(conj["tame"]); u = (np.arange(1, n + 1) - 0.5) / n
    fig, axs = plt.subplots(1, 2, figsize=(ANCHO_IN, 4.0))
    for clave in ["random", "tame", "rails"]:
        v = np.sort(conj[clave])
        serie(axs[0], stats.norm.ppf(u), (v - v.mean()) / v.std(), clave, ms=4.5, lw=1.6)
        serie(axs[1], np.quantile(real, u), v, clave, ms=4.5, lw=1.6)
    axs[0].plot([-2.6, 2.6], [-2.6, 2.6], color=TINTA2, lw=1.0, ls=(0, (4, 3)))
    lo = min(axs[1].get_xlim()[0], axs[1].get_ylim()[0]); hi = max(axs[1].get_xlim()[1], axs[1].get_ylim()[1])
    axs[1].plot([lo, hi], [lo, hi], color=TINTA2, lw=1.0, ls=(0, (4, 3)))
    axs[0].set_title(T("contra la normal: sobre la recta es gaussiana"), loc="left", fontsize=12.5, color=TEAL_OSC)
    axs[1].set_title(T("contra la columna real: sobre la diagonal es la real"), loc="left", fontsize=12.5, color=TEAL_OSC)
    axs[0].set_xlabel(T("cuantil normal")); axs[0].set_ylabel(T("cuantil estandarizado"))
    axs[1].set_xlabel(T("cuantil real de la clase")); axs[1].set_ylabel(T("cuantil sintético"))
    axs[0].set_xlim(-2.6, 2.6)
    for ax in axs:
        ax.grid(axis="x", visible=True)
    leyenda_arriba(fig, axs[0])
    fig.tight_layout(w_pad=2)
    return a_svg(fig)


# ---------------------------------------------------------------- datos de E2
def e2_casillas():
    e2 = pd.read_csv(f"{RES}/tame_tameonrails_vs_tdcoler/eval/results.csv")
    M = ["acc", "bal_acc", "auc"]
    dr = e2[e2.metodo.isin(["tdcoler_dec", "tdcoler_real"])]
    sel = dr.loc[dr.groupby(["dataset", "seed", "ipc", "classifier"]).val_bal.idxmax()]
    c2 = pd.concat([e2[e2.ipc > 0], sel.assign(metodo="tdcoler_sel")]).groupby(["dataset", "classifier", "ipc", "metodo"])[M].mean().reset_index()
    c2 = (c2.merge(e2[e2.metodo == "full"].groupby(["dataset", "classifier"])[M].mean().add_suffix("_full").reset_index())
            .merge(e2[(e2.metodo == "random") & (e2.ipc == 10)].groupby(["dataset", "classifier"])[M].mean().add_suffix("_r10").reset_index()))
    c2["rr"] = (c2.bal_acc_full - c2.bal_acc) / (c2.bal_acc_full - c2.bal_acc_r10)
    c2["facil"] = c2.bal_acc_r10 >= c2.bal_acc_full
    return c2


def fig_e2_rr():
    c2 = e2_casillas(); v = c2[~c2.facil]
    claves = [("random", "random"), ("tdcoler_sel", "sel"), ("tame", "tame"), ("rails", "rails"), ("tdcoler_lat", "lat")]
    fig, axs = plt.subplots(1, 2, figsize=(ANCHO_IN, 3.6), sharey=True)
    for ax, (s, tit) in zip(axs, [(v, "con los cinco clasificadores"), (v[v.classifier != "nb"], "sin naive Bayes, como TDColER")]):
        for met, clave in claves:
            serie(ax, range(3), [s[(s.ipc == i) & (s.metodo == met)].rr.median() for i in [10, 50, 100]], clave)
        ax.set_xticks(range(3), ["IPC 10", "IPC 50", "IPC 100"])
        ax.set_ylim(0, 1.1)
        ax.set_title(T(tit), loc="left", color=TEAL_OSC)
    axs[0].set_ylabel(T("relative regret (mediana)"))
    leyenda_arriba(fig, axs[0])
    fig.tight_layout(w_pad=2)
    return a_svg(fig)


def fig_e2_clf():
    c2 = e2_casillas()
    p = c2[c2.metodo.isin(["tame", "rails"])].pivot_table(index=["dataset", "classifier", "ipc"], columns="metodo", values="bal_acc")
    d = ((p.rails - p.tame) * 100)
    filas = []
    for clf, nom in [("xgboost", "XGBoost"), ("mlp_sci", "MLP"), ("lr", "regresión logística"), ("knn", "k-NN"), ("nb", "naive Bayes"), (None, "los cinco")]:
        x = (d if clf is None else d.xs(clf, level="classifier")).groupby("dataset").mean()
        lo, hi = ic95(x); filas.append((nom, x.mean(), lo, hi, clf))
    fig, ax = plt.subplots(figsize=(ANCHO_IN, 3.4))
    y = np.arange(len(filas))[::-1]
    ax.axvspan(-1, 1, color=TEAL, alpha=0.10, lw=0, zorder=0)
    ax.axvline(0, color=TINTA2, lw=1.0)
    for yi, (nom, mu, lo, hi, clf) in zip(y, filas):
        col = TEAL_OSC if clf is None else TEAL
        ax.plot([lo, hi], [yi, yi], color=col, lw=2.4, solid_capstyle="round")
        ax.plot(mu, yi, "o", color=col, ms=9)
        ax.annotate(f"{mu:+.2f}", (hi, yi), xytext=(8, 0), textcoords="offset points", va="center", fontsize=12)
    ax.set_yticks(y, [T(f[0]) for f in filas])
    ax.grid(axis="y", visible=False); ax.grid(axis="x", visible=True)
    ax.set_xlabel(T("TAME on Rails menos TAME, balanced accuracy (puntos), 23 datasets e intervalo de 95%"))
    ax.set_xlim(-3, 5)
    fig.tight_layout()
    return a_svg(fig)


FIGURAS = {"valores": fig_valores, "e1_bosque": fig_e1_bosque, "e1_datasets": fig_e1_datasets,
           "e1_azar": fig_e1_azar, "qq": fig_qq, "e2_rr": fig_e2_rr, "e2_clf": fig_e2_clf}

if __name__ == "__main__":
    texto = open(QMD, encoding="utf-8").read()
    for nombre in ([a for a in sys.argv[1:] if a != "--en"] or FIGURAS):
        texto = insertar(texto, nombre, FIGURAS[nombre]())
        print("escrita:", nombre)
    open(QMD, "w", encoding="utf-8").write(texto)
