"""regenerar_figuras.py -- regenera las figuras del articulo final (revision de forma G4, M4, M5, M6 y H11).

Solo LEE los JSON de resultados ya existentes (E2, E4, calculos/cruce_l); no calcula fisica ni escribe fuera de
articulo_final_v2/articulo/. Todas las figuras: PNG a 200 dpi, ancho <= 7.4 pulgadas (se incluyen casi a tamano real),
notacion con mathtext, sin titulo general, y cada serie con marcador y trazo propios (legibles en blanco y negro).
Uso:  PYTHONDONTWRITEBYTECODE=1 python3 regenerar_figuras.py [e2|e4|cl]
"""
import json, math, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(os.path.dirname(AQUI), "figuras")
RAIZ = "/mnt/project-files/"
E2 = RAIZ + "fase4/extensiones/E2_cruce_de_cajas/resultados/"
E4 = RAIZ + "fase4/extensiones/E4_extension_segun_l/resultados/"
CL = RAIZ + "articulo_final_v2/calculos/cruce_l/resultados/"
def J(p):
    with open(p) as f:
        return json.load(f)
plt.rcParams.update({"font.size": 8.5, "axes.grid": True, "grid.alpha": 0.3, "grid.linewidth": 0.5,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
                     "savefig.dpi": 200, "figure.dpi": 100, "mathtext.fontset": "dejavusans",
                     "axes.titlesize": 8.5, "axes.labelsize": 8.5, "legend.fontsize": 7.2})
MARC = ["o", "s", "^", "D", "v", "X", "P"]
TRAZ = ["-", "--", "-.", ":", (0, (5, 1, 1, 1, 1, 1)), (0, (8, 2)), (0, (1, 2))]
def grises(n, a=0.62, b=0.0):
    return [str(round(x, 3)) for x in np.linspace(a, b, n)]
hechas = {}
def guardar(fig, nombre, desc):
    fig.savefig(os.path.join(SAL, nombre), bbox_inches="tight", dpi=200)
    plt.close(fig); hechas[nombre] = desc; print("guardada", nombre)
que = sys.argv[1:] or ["e2", "e4", "cl"]

# =============================================================================== E2: cruce de cajas en onda s
if "e2" in que:
    X = J(E2 + "05_cruces.json"); RA = J(E2 + "03_radial.json"); T = J(E2 + "01_teoria.json")
    REF = X["referencia"]; DEL = np.array(X["deltas"]); RS = (50, 100, 200, 400, 800, 1600, 3200)
    TR = {R: J(E2 + f"04_transferencia_R{R}.json")["celdas"] for R in X["R_transferencia"]}
    yde = lambda E, R: 2.0 * R * R * E / math.pi**2
    G7 = grises(7)
    # ---- figura: y frente a delta
    fig, (ax, az) = plt.subplots(1, 2, figsize=(7.3, 3.05), gridspec_kw=dict(width_ratios=[1.35, 1]))
    alto_zoom = 0.275 - 0.235
    for k, R in enumerate(RS):
        yr = np.array([RA["celdas"]["h160"][f"{d:g}"][f"R{R}"]["y"] for d in DEL])
        yt = np.array([yde(TR[R][f"{d:g}"]["E_mejor"], R) for d in DEL])
        et = np.array([yde(TR[R][f"{d:g}"]["err"], R) for d in DEL])
        for a_ in (ax, az):
            a_.plot(DEL, yr, color=G7[k], ls=TRAZ[k], lw=1.0)
        ax.errorbar(DEL, yt, yerr=et, fmt=MARC[k], ms=3.6, color=G7[k], mfc="white", mew=0.9, elinewidth=0.8, capsize=1.5,
                    label=f"$R={R}$")
        m = et < 0.25 * alto_zoom            # en la ampliacion solo los puntos cuya barra cabe en el marco
        az.errorbar(DEL[m], yt[m], yerr=et[m], fmt=MARC[k], ms=3.6, color=G7[k], mfc="white", mew=0.9, elinewidth=0.8,
                    capsize=1.5)
    for a_ in (ax, az):
        a_.axhline(0.25, color="k", lw=0.7, ls="--"); a_.axvline(REF, color="k", lw=0.7, ls=":")
        a_.set_xlabel(r"apantallamiento $\delta$")
    ax.text(1.1851, 0.29, "1/4", fontsize=8)
    ax.set_ylim(-1.6, 1.0); ax.set_ylabel(r"$y=2R^2E_0/\pi^2$")
    ax.set_title("(a) puntos: integral de camino; líneas: radial", loc="left")
    ax.legend(ncol=2, loc="lower right", columnspacing=0.8, handlelength=1.2)
    az.set_xlim(1.1903, 1.1912); az.set_ylim(0.235, 0.275)
    az.set_title(r"(b) ampliación cerca de $\delta_c$ (línea vertical)", loc="left")
    az.ticklabel_format(axis="x", useOffset=False); az.tick_params(axis="x", labelsize=7)
    fig.tight_layout()
    guardar(fig, "e2_y_vs_delta.png", "y frente a delta, 7 cajas; ampliacion solo con barras < 0.01")

    # ---- figura: cruces frente a R
    EST = (("disparo", "disparo sin malla", "s", "0.0", "0.0"), ("radial_h160", "radial $h=1/160$", "^", "0.45", "white"),
           ("transferencia", "integral de camino, A", "o", "0.0", "white"), ("B", "integral de camino, B", "D", "0.45", "0.45"))
    LS = {"transferencia": "--", "B": "-.", "radial_h160": ":"}
    def serie(fu, obs):
        pr = X["transferencia_metodo_B"][obs]["pares"] if fu == "B" else X["fuentes"][fu][obs]["pares"]
        return (np.array([f["R"] for f in pr]), np.array([f["delta"] for f in pr]), np.array([f["sigma"] for f in pr]))
    fig, axs = plt.subplots(2, 2, figsize=(7.3, 5.6))
    for fila, (obs, tit) in enumerate((("y", r"cruce de $2R^2E_0/\pi^2$"), ("rho", r"cruce de $\langle r\rangle/R$"))):
        al, az = axs[fila]
        ere = T["modelo_ERE"]
        Re = np.array([f["R"] for f in ere]); de = np.array([f["delta_y" if obs == "y" else "delta_rho"] for f in ere])
        al.plot(1e4 / Re**2, de - REF, "-", color="k", lw=0.9, label="teoría (rango efectivo)")
        for k, (fu, lab, mk, col, mfc) in enumerate(EST):
            R, d, s = serie(fu, obs)
            f = 1 + 0.07 * (k - 1.5)          # desplazamiento horizontal para separar los metodos
            al.errorbar(1e4 / R**2 * f, d - REF, yerr=s, fmt=mk, ms=4.2, color=col, mfc=mfc, mew=0.9, capsize=2,
                        elinewidth=0.8, label=lab)
            az.errorbar(1e4 / R**2 * f, (d - REF) * 1e6, yerr=s * 1e6, fmt=mk, ms=4.2, color=col, mfc=mfc, mew=0.9,
                        capsize=2, elinewidth=0.8)
        al.set_xscale("log"); al.set_yscale("log"); al.set_ylim(1e-9, 1e-2)
        al.set_xlabel(r"$10^4/R^2$  ($R$: caja menor del par)"); al.set_ylabel(r"$\delta^*(R,2R)-\delta_c$")
        al.set_title(tit + r": ley $1/R^2$", loc="left")
        xx = np.linspace(1e-9, 1e4 / 200**2, 100); Rx = np.sqrt(1e4 / xx)
        for j, (fu, src) in enumerate((("transferencia", X["fuentes"]["transferencia"]), ("B", X["transferencia_metodo_B"]),
                                       ("radial_h160", X["fuentes"]["radial_h160"]))):
            e = src[obs]["extrapolacion"]; a = e["ajuste_ab"]
            az.plot(xx, (a["delta_c"] + a["alpha"] / Rx**2 + a["beta"] / Rx**3 - REF) * 1e6, ls=LS[fu], color="0.3", lw=0.9)
            x0 = -0.012 + 0.004 * j           # barra del intervalo final en R infinito, una por metodo
            az.plot([x0, x0], [(e["intervalo"][0] - REF) * 1e6, (e["intervalo"][1] - REF) * 1e6], ls=LS[fu], color="0.3", lw=2.2)
        az.plot(1e4 / Re**2, (de - REF) * 1e6, "-", color="k", lw=0.9)
        az.axhline(0, color="k", lw=0.6, ls=":")
        az.set_xlim(-0.016, 1e4 / 200**2 * 1.2); az.set_ylim(-70, 90)
        az.set_xlabel(r"$10^4/R^2$"); az.set_ylabel(r"$10^6\,(\delta^*-\delta_c)$")
        az.set_title(r"ampliación: ajustes $\alpha/R^2+\beta/R^3$", loc="left")
    axs[0][0].legend(loc="lower right", fontsize=6.8)
    fig.tight_layout()
    guardar(fig, "e2_cruces_vs_R.png", "cruces de y y de <r>/R frente a 1/R^2, cuatro metodos")

# =============================================================================== E4: extension segun l
if "e4" in que:
    B = J(E4 + "42_barridos.json")["estados"]; C41 = J(E4 + "41_constantes_umbral.json")
    K, U = C41["constantes"], C41["universales"]; CJ = J(E4 + "43_cajas_l.json")
    MK = {"1s": "o", "2s": "s", "2p": "^", "3d": "D"}
    COL = {"1s": "0.0", "2s": "0.5", "2p": "0.0", "3d": "0.5"}
    MFC = {"1s": "0.0", "2s": "white", "2p": "white", "3d": "0.5"}
    ETQ = {"1s": r"1s ($\ell=0$)", "2s": r"2s ($\ell=0$)", "2p": r"2p ($\ell=1$)", "3d": r"3d ($\ell=2$)"}
    arr = lambda nom, k: np.array([p[k] for p in B[nom]["puntos"]])
    est = lambda n: dict(color=COL[n], mfc=MFC[n], mew=0.9)
    # ---- logaritmo de la onda p
    fig, ax = plt.subplots(1, 2, figsize=(7.3, 3.0))
    kap, r1 = arr("2p", "kappa"), arr("2p", "r_med"); lg = B["2p"]["log"]; x = np.log(1 / kap)
    ax[0].plot(x, r1, "^", ms=5, label="2p, disparo sin caja", **est("2p"))
    ax[0].plot(x, lg["r_formula_lider"], "-", color="0.4", lw=1, label=r"$A^2\ln(1/\kappa)+$cte, sin ajuste")
    ax[0].plot(x, lg["r_formula_refinada"], ":", color="k", lw=1.2, label=r"con el factor $(1+\frac{3}{2}A^2\kappa)$")
    ax[0].set_xlabel(r"$\ln(1/\kappa)$"); ax[0].set_ylabel(r"$\langle r\rangle$  ($\hbar^2/mg$)")
    ax[0].set_title(r"(a) 2p: $\langle r\rangle$ es lineal en $\ln(1/\kappa)$", loc="left"); ax[0].legend()
    for nom, ls in (("1s", "-"), ("2p", "--"), ("3d", "-.")):
        kp = arr(nom, "kappa"); loc = np.array(B[nom]["exponentes_locales"]["r_med"])
        ax[1].semilogx(np.sqrt(kp[1:] * kp[:-1]), loc, marker=MK[nom], ls=ls, ms=3.8, lw=0.8, label=ETQ[nom], **est(nom))
    ax[1].semilogx(kap, np.array(lg["exponente_local_pred"]), ":", color="k", lw=1.2, label=r"$\ell=1$: $A^2/\langle r\rangle$ (predicción)")
    ax[1].axhline(1, color="0.4", lw=0.6, ls=":"); ax[1].axhline(0, color="0.4", lw=0.6, ls=":")
    ax[1].invert_xaxis()
    ax[1].set_xlabel(r"$\kappa$ (el umbral queda a la derecha)"); ax[1].set_ylabel(r"$\mathrm{d}\ln\langle r\rangle/\mathrm{d}\ln(1/\kappa)$")
    ax[1].set_title(r"(b) exponente local de $\langle r\rangle$", loc="left"); ax[1].legend(loc="center right", bbox_to_anchor=(1.0, 0.6))
    fig.tight_layout()
    guardar(fig, "e4_log_onda_p.png", "logaritmo de la onda p; pendiente medida %.4f, A2 = %.4f" % (lg["pendiente"], lg["An2"]))
    # ---- extension frente a kappa
    fig, ax = plt.subplots(1, 2, figsize=(7.3, 3.3))
    for nom in ("1s", "2s", "2p", "3d"):
        kp, a1, a2 = arr(nom, "kappa"), arr(nom, "r_med"), arr(nom, "r2_med")
        for a, y in ((ax[0], a1), (ax[1], a2)):
            a.loglog(kp, y, MK[nom], ms=4.2, label=ETQ[nom], **est(nom))
    kk = np.logspace(-7.2, -0.8, 50); k2p = np.logspace(-5, -0.8, 50)
    ax[0].loglog(kk, 0.5 / kk, "-", color="0.3", lw=0.9, label=r"$\ell=0$: $1/(2\kappa)$")
    ax[0].loglog(k2p, K["2p"]["C0"] + K["2p"]["An2"] * (np.log(1 / k2p) + U["K_1_exacto"]), "--", color="0.3", lw=0.9,
                 label=r"$\ell=1$: $A^2[\ln(1/\kappa)+\frac{5}{4}-\gamma-\ln 2]+C_0$")
    ax[0].axhline(K["3d"]["r_med0"], ls=":", color="0.3", lw=0.9, label=r"$\ell=2$: $\langle r\rangle_0$")
    ax[1].loglog(kk, 0.5 / kk**2, "-", color="0.3", lw=0.9, label=r"$\ell=0$: $1/(2\kappa^2)$")
    ax[1].loglog(k2p, 1.25 * K["2p"]["An2"] / k2p, "--", color="0.3", lw=0.9, label=r"$\ell=1$: $5A^2/(4\kappa)$")
    ax[1].axhline(K["3d"]["r2_med0"], ls=":", color="0.3", lw=0.9, label=r"$\ell=2$: $\langle r^2\rangle_0$")
    for a, yl, t in ((ax[0], r"$\langle r\rangle$  ($\hbar^2/mg$)", "(a) radio medio"), (ax[1], r"$\langle r^2\rangle$  ($(\hbar^2/mg)^2$)", "(b) radio cuadrático medio")):
        a.set_xlabel(r"$\kappa=\sqrt{-2E}$  ($mg/\hbar$)"); a.set_ylabel(yl); a.set_title(t, loc="left"); a.legend(fontsize=6.5)
    fig.tight_layout()
    guardar(fig, "e4_extension_vs_kappa.png", "extension frente a kappa")
    # ---- cajas
    fig, ax = plt.subplots(1, 3, figsize=(7.4, 3.0))
    A = CJ["a_umbral"]
    ax[0].semilogx([f["R"] for f in A["1s"]["filas"]], [f["y"] for f in A["1s"]["filas"]], "o-", lw=0.8, ms=4, label=r"1s: $y$ ($\to1/4$)", **est("1s"))
    for nom, ls in (("2p", "--"), ("3d", "-.")):
        ax[0].semilogx([f["R"] for f in A[nom]["filas"]], [f["Y"] for f in A[nom]["filas"]], marker=MK[nom], ls=ls, lw=0.8, ms=4,
                       label=nom + r": $Y$ ($\to1$)", **est(nom))
        ax[0].semilogx([f["R"] for f in A[nom]["filas"]], [f["y"] for f in A[nom]["filas"]], marker=MK[nom], ls=":", ms=2.5, lw=0.6,
                       label=nom + r": $y$ ($\to0$)", **est(nom))
    ax[0].axhline(0.25, color="0.4", ls=":", lw=0.6); ax[0].axhline(1, color="0.4", ls=":", lw=0.6)
    ax[0].set_ylim(-0.05, 2.4); ax[0].set_xlabel(r"$R$  ($\hbar^2/mg$)"); ax[0].set_ylabel("energía de caja escalada")
    ax[0].set_title(r"(a) caja justo en $\delta_c$", loc="left"); ax[0].legend(fontsize=6.3)
    for nom, ls in (("1s", "-"), ("2p", "--"), ("3d", "-.")):
        F = CJ["b_radio_cruce"][nom]["filas"]; Dr = [f["Delta_rel"] for f in F]
        ax[1].loglog(Dr, [f["R_c"] for f in F], MK[nom], ms=4.5, label=ETQ[nom], **est(nom))
        ax[1].loglog(Dr, [f["R_c_pred"] for f in F], ls=ls, color="0.3", lw=0.8)
    ax[1].set_xlabel(r"$\Delta/\delta_c$"); ax[1].set_ylabel(r"$R_c$ (caja mínima con $E<0$)")
    ax[1].set_title(r"(b) $R_c\propto\Delta^{-1},\ \Delta^{-1/3},\ \Delta^{-1/5}$", loc="left"); ax[1].legend(fontsize=6.5)
    for nom, ls in (("2p", "--"), ("3d", "-.")):
        F = CJ["c_cruces"][nom]["filas"]; Rr = [f["R"] for f in F]
        ax[2].loglog(Rr, [f["y_estrella"] for f in F], MK[nom], ms=4.5, label=nom + r": $y^*$ medido", **est(nom))
        ax[2].loglog(Rr, [f["y_pred"] for f in F], ls=ls, color="0.3", lw=0.8, label=nom + ": predicción")
    ax[2].set_xlabel(r"$R$ (cruce de $R$ y $2R$)"); ax[2].set_ylabel(r"$y^*=2R^2E/\pi^2$ en el cruce")
    ax[2].set_title(r"(c) $y^*\to0$ para $\ell\geq1$", loc="left"); ax[2].legend(fontsize=6.5)
    fig.tight_layout()
    guardar(fig, "e4_cajas_l.png", "cajas segun l")

# =============================================================================== cruce generalizado (disparo)
if "cl" in que:
    K = J(CL + "01_constantes.json")["estados"]; AN = J(CL + "04_analisis.json")
    L = {"1s": 0, "2s": 0, "2p": 1, "3d": 2}
    RS = [50, 100, 200, 400, 800, 1600]; G6 = grises(6)
    NOM = {"1s": r"1s ($\ell=0$, primer nivel)", "2s": r"2s ($\ell=0$, segundo nivel)", "2p": r"2p ($\ell=1$)", "3d": r"3d ($\ell=2$)"}
    # ---- (a) panel de y y de Y: 2 filas x 3 columnas
    fig, axs = plt.subplots(2, 3, figsize=(7.4, 4.5))
    orden = (("1s", axs[0, 0]), ("2s", axs[1, 0]), ("2p", axs[0, 1]), ("3d", axs[1, 1]))
    for st, ax in orden:
        G = J(CL + f"02_rejilla_{st}.json"); l = L[st]; ds = np.array(G["ds"])
        for i, R in enumerate(RS):
            y = np.array([G["celdas"][f"R{R}_d{d:g}"]["y"] for d in G["ds"]])
            ax.plot(ds * 1e3, y, color=G6[i], ls=TRAZ[i], marker=MARC[i], ms=2.6, lw=1.0, mfc="white", mew=0.7, label=f"$R={R}$")
        ax.axvline(0, color="k", lw=0.6, ls=":")
        if l == 0:
            ax.axhline(0.25, color="k", lw=0.7, ls="--"); ax.text(-4.0, 0.31, "punto fijo 1/4", fontsize=7)
            ax.axhline(1.0, color="0.4", lw=0.7, ls=":"); ax.text(1.4, 1.04, "modo libre: 1", fontsize=7)
            ax.set_xlim(-4.2, 4.2); ax.set_ylim(-0.6, 1.2)
        else:
            ym = K[st]["y_meseta"]
            ax.axhline(ym, color="0.4", lw=0.7, ls=":"); ax.text(6.0, ym * 1.04, r"modo libre: $(x_\ell/\pi)^2=%.3f$" % ym, fontsize=7)
            ax.axhline(0, color="k", lw=0.7, ls="--"); ax.set_xlim(-2.2, 20.5); ax.set_ylim(-0.6, ym * 1.2)
        ax.set_title(NOM[st], loc="left"); ax.set_xlabel(r"$(\delta-\delta_c)\times10^3$"); ax.set_ylabel(r"$y=2R^2E/\pi^2$")
    for st, ax in (("2p", axs[0, 2]), ("3d", axs[1, 2])):
        G = J(CL + f"02_rejilla_{st}.json"); ds = np.array(G["ds"]); m = np.abs(ds) <= 2.01e-5
        for i, R in enumerate(RS[:3]):
            Y = np.array([G["celdas"][f"R{R}_d{d:g}"]["Y"] for d in G["ds"]])
            ax.plot(ds[m] * 1e5, Y[m], color=G6[i], ls=TRAZ[i], marker=MARC[i], ms=3.2, lw=1.0, mfc="white", mew=0.7, label=f"$R={R}$")
        ax.axhline(1, color="k", lw=0.7, ls="--"); ax.axvline(0, color="k", lw=0.6, ls=":"); ax.set_ylim(-0.3, 2.6)
        ax.set_title(st + r": variable $Y$ (punto fijo 1)", loc="left")
        ax.set_xlabel(r"$(\delta-\delta_c)\times10^5$"); ax.set_ylabel(r"$Y=2R^{2\ell+1}E/[(2\ell+1)A^2]$")
        ax.legend(fontsize=6.5, loc="upper right", handlelength=2.2)
    hd, lb = axs[0, 0].get_legend_handles_labels()
    fig.legend(hd, lb, loc="lower center", ncol=6, fontsize=7.2, handlelength=2.6, columnspacing=1.2)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    guardar(fig, "cl_fig_a_panel_y.png", "y frente a delta-delta_c para 1s, 2s, 2p, 3d y variable Y para 2p y 3d")

    # ---- (b) convergencia
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.9), sharey=True)
    est = {"1s": ("o", "-", "0.0", "0.0"), "2s": ("s", "--", "0.0", "white"), "2p": ("^", "-.", "0.45", "0.45"), "3d": ("D", ":", "0.45", "white")}
    hay_piso = False
    for ax, modo in zip(axs, ("y", "mejor")):
        for st, (mk, ls, col, mfc) in est.items():
            l = L[st]; nb = "y" if (modo == "y" or l == 0) else "Y"
            res = AN["estados"][st]["cruces"][nb]
            F = [f for f in res["filas"] if f["ok"] and f["d"] > 0]
            Ru = np.array([f["R"] for f in F]); du = np.array([f["d"] for f in F])
            util = np.array([f.get("utilizable", True) for f in F])
            ax.loglog(Ru[util], du[util], marker=mk, ls="none", color=col, ms=5, mfc=mfc, mew=0.9,
                      label=f"{st}: ${nb}$, pendiente $-{res['p_teorico']}$")
            if (~util).any():                 # bajo el piso de la doble precision: simbolo hueco tachado
                ax.loglog(Ru[~util], du[~util], marker=mk, ls="none", color=col, ms=6.5, mfc="white", mew=0.7)
                ax.loglog(Ru[~util], du[~util], marker="|", ls="none", color="k", ms=11, mew=1.0,
                          label=None if hay_piso else "tachado: bajo el piso de la doble precisión")
                hay_piso = True
            pd = np.array([f["pred_dom"] for f in F])
            ax.loglog(Ru, pd, ls=ls, color=col, lw=1.0)
            rvm = res.get("revision_mp")
            if modo == "mejor" and rvm:
                Fr = [f for f in rvm["filas"] if f["d_rev"] > 0]
                ax.loglog([f["R"] for f in Fr], [f["d_rev"] for f in Fr], marker="x", ls="none", color="k", ms=3.8, mew=0.9,
                          label=r"$\times$: precisión arbitraria" if st == "3d" else None)
                if l >= 1:
                    Rl = np.array([Ru[-1], 3200.0])
                    ax.loglog(Rl, pd[-1] * (Rl / Ru[-1])**(-res["p_teorico"]), ls=ls, color=col, lw=1.0)
            if modo == "mejor":
                sg = AN["estados"][st]["signo"]
                ax.loglog([s["R"] for s in sg], [abs(s["d"]) for s in sg], marker="+", ls="none", color=col, ms=5.5, mew=0.9,
                          label=r"$+$: borde del signo $|\delta_0(R)-\delta_c|$" if st == "3d" else None)
        ax.set_xlabel(r"$R$ (caja menor del par $R$, $2R$)")
        ax.set_title(r"(a) cruce de $y=2R^2E/\pi^2$" if modo == "y" else r"(b) mejor variable: $y$ ($\ell=0$), $Y\propto R^{2\ell+1}E$ ($\ell\geq1$)", loc="left")
        ax.legend(fontsize=6.6, loc="lower left"); ax.set_ylim(1e-21, 1e-1)
    axs[0].set_ylabel(r"$\delta^*(R,2R)-\delta_c$")
    fig.tight_layout()
    guardar(fig, "cl_fig_b_convergencia.png", "convergencia del cruce con R; 3d-Y en R=25 y 50 es negativo y no se dibuja")

    # ---- (c) localizacion
    fig, axs = plt.subplots(2, 2, figsize=(7.3, 5.3))
    RE = [50, 100, 200, 400, 800]; G5 = grises(5)
    for j, st in enumerate(("2p", "3d")):
        G = J(CL + f"02_rejilla_{st}.json"); l = L[st]; lib = AN["modo_libre"][str(l)]
        ax = axs[0, j]
        for i, R in enumerate(RE):
            F = G["escala"][f"R{R}"]
            ax.plot([f["tau"] for f in F], [f["P_ext"] for f in F], color=G5[i], ls=TRAZ[i], marker=MARC[i], ms=2.8, lw=1.0, mfc="white", mew=0.7, label=f"$R={R}$")
        ax.axhline(lib["P_ext"], color="0.4", ls=":", lw=0.7); ax.axvline(lib["tau_escalon"], color="k", ls="--", lw=0.7)
        ax.text(-5.5, lib["P_ext"] - 0.07, "modo libre: %.3f" % lib["P_ext"], fontsize=7)
        ax.text(lib["tau_escalon"] + 0.4, 0.05, r"$\tau=x_\ell^2/2$", fontsize=7.5)
        ax.set_xlabel(r"$\tau=S(\delta-\delta_c)R^2$"); ax.set_ylabel(r"$P_{\rm ext}$ (probabilidad en $R/2<r<R$)")
        ax.set_title(f"{st}: escalón de localización", loc="left"); ax.legend(loc="center left", fontsize=6.5)
        ax = axs[1, j]; ds = np.array(G["ds"])
        for i, R in enumerate(RE):
            w = -2 * K[st]["S"] * ds * R**(2 * l + 1) / ((2 * l + 1) * K[st]["A2"])
            Pi = np.array([G["celdas"][f"R{R}_d{d:g}"]["Pi"] for d in G["ds"]]) / K[st]["Pi_fijo"]
            m = np.abs(w) <= 3
            ax.plot(-w[m], Pi[m], color=G5[i], ls=TRAZ[i], marker=MARC[i], ms=3, lw=1.0, mfc="white", mew=0.7)
        ax.axhline(1, color="k", ls="--", lw=0.7); ax.axvline(0, color="k", lw=0.6, ls=":")
        ax.set_xlabel(r"$-w=2S(\delta-\delta_c)R^{2\ell+1}/[(2\ell+1)A^2]$"); ax.set_ylabel(r"$\Pi/(p_\ell A^2)$,  $\Pi=R^{2\ell-1}P_{\rm ext}$")
        ax.set_title(f"{st}: punto fijo del testigo $\\Pi$", loc="left"); ax.set_ylim(0.3, 2.2)
    fig.tight_layout()
    guardar(fig, "cl_fig_c_localizacion.png", "testigo de localizacion")

reg = os.path.join(AQUI, "regenerar_figuras.json")
prev = J(reg) if os.path.exists(reg) else {"figuras": {}}
prev["figuras"].update(hechas); prev["script"] = "regenerar_figuras.py"; prev["dpi"] = 200
with open(reg, "w") as f:
    json.dump(prev, f, indent=1, ensure_ascii=False)
