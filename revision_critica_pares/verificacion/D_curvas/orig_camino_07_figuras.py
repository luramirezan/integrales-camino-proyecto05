"""07_figuras.py -- figuras de calculos/camino_l (PNG, 200 dpi, legibles en blanco y negro: cada serie se distingue por
marcador y tipo de linea, no solo por el tono). Solo lee resultados/*.json.
  fig1_cruces_2p_2s.png      cruce de cajas con la integral de camino (puntos) frente al disparo (lineas): Y (2p), y (2s)
  fig2_convergencia_R.png    |delta*(R,2R) - delta_c| frente a R: leyes R^-3, R^-4 (2p) y R^-2 (2s)
  fig3_convergencia_eps.png  convergencia en el paso temporal: crudo (pared, sqrt(eps)) y con la pared corrida (eps^2)
  fig4_artefacto_2p.png      prueba de artefacto: signo de E frente a signo del cruce cerca del umbral 2p
"""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import clcomun as c

plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.3, "grid.linewidth": 0.5,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
                     "savefig.dpi": 200, "figure.dpi": 100})
TONOS = ["#000000", "#3b6fb6", "#8a8a8a", "#c0504d", "#5a5a5a"]
MARC = ["o", "s", "^", "D", "v"]
LIN = ["-", "--", "-.", ":", (0, (5, 1, 1, 1, 1, 1))]
A = c.cargar("06_analisis")
info = dict(script="07_figuras.py", figuras={})


def guardar(fig, nombre, desc):
    fn = f"{c.BASE_PUB}/figuras/{nombre}.png"
    fig.savefig(fn, bbox_inches="tight")
    plt.close(fig)
    info["figuras"][nombre] = dict(archivo=fn, descripcion=desc)
    print("guardada", fn)


# ---------------------------------------------------------------- figura 1
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.3))
for ax, estado, var, Rs, esc, fijo, xl in ((axs[0], "2p", "Y", (25, 50, 100, 200), 1e-4, 1.0, (-0.6, 2.6)),
                                           (axs[1], "2s", "y", (50, 100, 200, 400), 1e-3, 0.25, (-1.2, 5.0))):
    cur = A["curvas_disparo"][estado]
    off = np.array(cur["off"])
    for i, R in enumerate(Rs):
        ax.plot(off / esc, cur["curvas"][str(R)], color=TONOS[i], ls=LIN[i], lw=1.2)
        C = c.cargar(f"03_celdas_{estado}_R{R}")["celdas"]
        xs = np.array(sorted(float(k) for k in C))
        m = (xs / esc >= xl[0]) & (xs / esc <= xl[1])
        f = c.Y_de if var == "Y" else c.y_de
        ys = np.array([f(C[f"{x:g}"]["E_mejor"], R) for x in xs])
        es = np.array([f(C[f"{x:g}"]["err"], R) for x in xs])
        ax.errorbar(xs[m] / esc, ys[m], yerr=es[m], fmt=MARC[i], color=TONOS[i], ms=4.5, mfc="white", mew=1.1,
                    capsize=2, lw=0.8, label=f"R = {R}")
    ax.axhline(fijo, color="k", lw=0.6, ls=":")
    ax.axvline(0, color="k", lw=0.6, ls=":")
    ax.set_xlim(*xl)
    ax.set_xlabel(r"$(\delta-\delta_c)$ / $10^{%d}$" % int(round(math.log10(esc))))
axs[0].set_ylim(-0.5, 3.2); axs[1].set_ylim(0.0, 0.75)
axs[0].set_ylabel(r"$Y = 2R^3E/(3A^2)$"); axs[1].set_ylabel(r"$y = 2R^2E_1/\pi^2$")
axs[0].set_title("(a) onda p (2p): punto fijo Y = 1", fontsize=9)
axs[1].set_title("(b) 2s (segundo autovalor): punto fijo y = 1/4", fontsize=9)
axs[0].legend(title="puntos: integral de camino\nlíneas: disparo", fontsize=8, title_fontsize=8, loc="lower right",
              ncol=2, columnspacing=0.8)
axs[1].legend(fontsize=8, loc="upper left")
fig.tight_layout()
guardar(fig, "fig1_cruces_2p_2s", "Curvas de escala de cada caja frente a delta: integral de camino (puntos con barra, "
        "receta F3) y disparo (lineas); las curvas de cajas distintas se cruzan junto al umbral, en Y=1 (2p) e y=1/4 (2s).")

# ---------------------------------------------------------------- figura 2
fig, ax = plt.subplots(figsize=(5.2, 3.9))
D2 = c.cargar("02_disparo_cruces")
series = (("2s_y", r"2s, $y$: $R^{-2}$", 2), ("2p_y", r"2p, $y$: $R^{-3}$", 3), ("2p_Y", r"2p, $Y$: $R^{-4}$", 4))
for i, (k, lab, p) in enumerate(series):
    d = [x for x in D2["cruces"][k] if x["R"] >= (50 if k == "2s_y" else 25)]
    ax.plot([x["R"] for x in d], [abs(x["dif"]) for x in d], color=TONOS[i], ls=LIN[i], lw=1.0)
    if k in A["cruces"]:
        f = A["cruces"][k]["filas"]
        ax.errorbar([x["R"] for x in f], [abs(x["receta"]) for x in f], yerr=[x["err_receta"] for x in f], fmt=MARC[i],
                    color=TONOS[i], ms=7, mfc="white", mew=1.2, capsize=3, lw=0.9, label=lab)
        ax.plot([x["R"] for x in f], [abs(x["corrida"]) for x in f], MARC[i], color=TONOS[i], ms=3)
    R0 = d[-1]["R"]
    ax.annotate(lab.split(":")[1].strip(), (R0, abs(d[-1]["dif"])), textcoords="offset points", xytext=(4, 4), fontsize=8)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("radio de la caja menor del par, R"); ax.set_ylabel(r"$|\delta^*(R,2R)-\delta_c|$")
ax.set_title("Convergencia del cruce de cajas con R (líneas: disparo)", fontsize=9)
ax.plot([], [], "o", color="k", mfc="white", ms=7, label="símbolo hueco: camino, receta F3")
ax.plot([], [], "o", color="k", ms=3, label="símbolo lleno: camino, pared corrida")
ax.plot([], [], "-", color="k", lw=1, label="línea: disparo")
ax.legend(fontsize=7.5, loc="lower left")
fig.tight_layout()
guardar(fig, "fig2_convergencia_R", "Distancia del cruce delta*(R,2R) al umbral frente a R en escala log-log: integral de "
        "camino (marcadores) sobre las lineas del disparo; pendientes -2 (2s), -3 (2p con y) y -4 (2p con Y).")

# ---------------------------------------------------------------- figura 3
K6 = c.cargar("05_controles")["K6"]
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.3))
for ax, clave, tit, yl in ((axs[0], "energia", "(a) energía, umbral 2p, R = 50", r"$|E_{\rm camino}-E_{\rm disparo}|$"),
                           (axs[1], "cruce", "(b) cruce de Y, par (25, 50)", r"$|\delta^*_{\rm camino}-\delta^*_{\rm disparo}|$")):
    e = np.array(sorted(float(k) for k in K6[clave]))
    cr = np.array([abs(K6[clave][f"{x:g}"]["crudo_hRich"]) for x in e])
    re = np.array([abs(K6[clave][f"{x:g}"]["resto_hRich"]) for x in e])
    ax.plot(e, cr, "o-", color="k", mfc="white", ms=6, lw=1.0, label="crudo (referencia: caja R)")
    ax.plot(e, re, "s--", color=TONOS[1], ms=5, lw=1.0, label=r"pared corrida (caja $R_{\rm ef}$)")
    ax.plot(e, cr[-1] * (e / e[-1])**0.5, ":", color="gray", lw=0.9, label=r"$\propto\varepsilon^{1/2}$")
    ax.plot(e, re[-1] * (e / e[-1])**2, "-.", color="gray", lw=0.9, label=r"$\propto\varepsilon^{2}$")
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel(r"paso temporal $\varepsilon$"); ax.set_ylabel(yl)
    ax.set_title(tit, fontsize=9)
    ax.set_xticks(e); ax.set_xticklabels([f"{x:g}" for x in e]); ax.minorticks_off()
hh, ll = axs[0].get_legend_handles_labels()
fig.legend(hh, ll, fontsize=8, loc="lower center", ncol=4)
fig.tight_layout(rect=(0, 0.08, 1, 1))
guardar(fig, "fig3_convergencia_eps", "Convergencia en el paso temporal (eps = 0.2 a 0.025, Richardson en h): la diferencia "
        "cruda con el disparo cae como eps^(1/2) (pared sin imagen); con la pared corrida a R_ef cae como eps^2.")

# ---------------------------------------------------------------- figura 4
art = A["artefacto_2p"]["filas"]
if art:
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.3), sharex=True)
    x = np.arange(len(art))
    labs = [f"{f['desplazamiento'] / 1e-5:+g}" for f in art]
    for i, R in enumerate((25, 50, 100)):
        E = np.array([f["E"][str(R)]["E"] for f in art]); er = np.array([f["E"][str(R)]["err"] for f in art])
        axs[0].errorbar(x + 0.18 * (i - 1), E * R**3, yerr=er * R**3, fmt=MARC[i], color=TONOS[i], mfc="white", ms=5,
                        capsize=2, lw=0.8, label=f"R = {R}")
    axs[0].axhline(0, color="k", lw=0.7)
    axs[0].set_ylabel(r"$R^3E$ (integral de camino)"); axs[0].set_title("(a) signo de la energía en la caja", fontsize=9)
    axs[0].legend(fontsize=8)
    for i, R in enumerate((25, 50)):
        Dv = np.array([f["D"][f"Y_{R}"]["D"] for f in art]); eD = np.array([f["D"][f"Y_{R}"]["err"] for f in art])
        axs[1].errorbar(x + 0.12 * (2 * i - 1), Dv, yerr=eD, fmt=MARC[i], color=TONOS[i], mfc="white", ms=5, capsize=2,
                        lw=0.8, label=f"par ({R}, {2 * R})")
    axs[1].axhline(0, color="k", lw=0.7)
    axs[1].set_ylabel(r"$D = Y(R)-Y(2R)$"); axs[1].set_title("(b) signo del cruce: D > 0 es ligado", fontsize=9)
    axs[1].legend(fontsize=8)
    nl = sum(f["ligado_real"] for f in art)
    for ax in axs:
        ax.axvline(nl - 0.5, color="k", ls=":", lw=0.8)
        ax.set_xticks(x); ax.set_xticklabels(labs)
        ax.set_xlabel(r"$(\delta-\delta_c)$ / $10^{-5}$   (izquierda: ligado; derecha: no ligado)")
    fig.tight_layout()
    guardar(fig, "fig4_artefacto_2p", "Prueba de artefacto en la onda p con cajas R <= 100: (a) la energia es positiva en "
            "todas las cajas a ambos lados del umbral (el signo no distingue); (b) el signo de D = Y(R) - Y(2R) si.")
c.guardar("07_figuras", info)
