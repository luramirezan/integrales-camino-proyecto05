"""07_figuras.py -- figuras (PNG, 200 dpi, legibles en blanco y negro: R se codifica con tono claro->oscuro de un solo
color Y con marcador y trazo distintos).
  fig_a_panel_y.png        2x2: y = 2R^2E/pi^2 frente a delta - delta_c para 1s, 2s, 2p, 3d (recuadros: Y cerca del umbral)
  fig_b_convergencia.png   |delta* - delta_c| frente a R (log-log) con las pendientes predichas
  fig_c_localizacion.png   P_ext y Pi = R^{2l-1} P_ext para 2p y 3d
"""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import cl_comun as c

plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.5,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
K = c.cargar("01_constantes")["estados"]
AN = c.cargar("04_analisis")
RS = [50, 100, 200, 400, 800, 1600]
TONO = plt.cm.Blues(np.linspace(0.35, 1.0, len(RS)))
MARC = ["o", "s", "^", "D", "v", "x"]
TRAZ = [(0, (1, 1)), (0, (3, 1, 1, 1)), (0, (5, 2)), (0, (3, 1)), (0, (8, 2)), "-"]
NOMBRE = {"1s": "1s (ℓ = 0, primer nivel)", "2s": "2s (ℓ = 0, segundo nivel)", "2p": "2p (ℓ = 1)", "3d": "3d (ℓ = 2)"}

# ------------------------------------------------------------------ (a)
fig, axs = plt.subplots(2, 2, figsize=(9.2, 7.0))
for ax, st in zip(axs.flat, ("1s", "2s", "2p", "3d")):
    G = c.cargar(f"02_rejilla_{st}")
    l = c.ESTADOS[st]["l"]
    ds = np.array(G["ds"])
    for i, R in enumerate(RS):
        y = np.array([G["celdas"][f"R{R}_d{d:g}"]["y"] for d in G["ds"]])
        ax.plot(ds * 1e3, y, color=TONO[i], ls=TRAZ[i], marker=MARC[i], ms=3, lw=1.3, label=f"R = {R}")
    ax.axvline(0, color="0.3", lw=0.8)
    if l == 0:
        ax.axhline(0.25, color="k", lw=0.8, ls="--")
        ax.annotate("punto fijo 1/4", (-3.9, 0.25), xytext=(-3.9, 0.34), fontsize=8)
        ax.axhline(1.0, color="0.5", lw=0.8, ls=":")
        ax.annotate("modo libre: 1", (2.2, 1.03), fontsize=8, color="0.3")
        ax.set_xlim(-4.2, 4.2); ax.set_ylim(-0.6, 1.15)
    else:
        ym = K[st]["y_meseta"]
        ax.axhline(ym, color="0.5", lw=0.8, ls=":")
        ax.annotate(f"modo libre: (x_ℓ/π)² = {ym:.3f}", (8.5, ym * 1.03), fontsize=8, color="0.3")
        ax.axhline(0, color="k", lw=0.8, ls="--")
        ax.set_xlim(-2.2, 20.5); ax.set_ylim(-0.6, ym * 1.18)
        ins = ax.inset_axes([0.52, 0.17, 0.44, 0.42])
        m = np.abs(ds) <= 2.01e-5
        for i, R in enumerate(RS[:3]):
            Y = np.array([G["celdas"][f"R{R}_d{d:g}"]["Y"] for d in G["ds"]])
            ins.plot(ds[m] * 1e5, Y[m], color=TONO[i], ls=TRAZ[i], marker=MARC[i], ms=3, lw=1.2)
        ins.axhline(1, color="k", lw=0.7, ls="--"); ins.axvline(0, color="0.3", lw=0.7)
        ins.set_ylim(-0.3, 2.6); ins.set_title("Y frente a (δ − δ_c) × 10⁵ (punto fijo 1); R = 50, 100, 200", fontsize=6.5)
        ins.tick_params(labelsize=7)
    ax.set_title(NOMBRE[st] + f",  δ_c = {K[st]['delta_c']:.7f}", fontsize=9)
    ax.set_xlabel("(δ − δ_c) × 10³"); ax.set_ylabel("y = 2R²E/π²")
axs[0, 0].legend(loc="upper left", ncol=3, fontsize=7, bbox_to_anchor=(0.0, 0.86))
fig.suptitle("Nivel de la caja en la variable de escala: punto fijo 1/4 para ℓ = 0; escalón hacia el modo libre y punto fijo de Y para ℓ ≥ 1", fontsize=9.5)
fig.tight_layout()
fig.savefig(c.FIG + "/fig_a_panel_y.png", dpi=200)
plt.close(fig)

# ------------------------------------------------------------------ (b)
fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.4), sharey=True)
est = {"1s": ("o", "-", "0.0"), "2s": ("s", "--", "0.45"), "2p": ("^", "-", "#1f5fa8"), "3d": ("D", "--", "#b3421f")}
for ax, modo in zip(axs, ("y", "mejor")):
    for st, (mk, ls, col) in est.items():
        l = c.ESTADOS[st]["l"]
        nb = "y" if (modo == "y" or l == 0) else "Y"
        res = AN["estados"][st]["cruces"][nb]
        F = [f for f in res["filas"] if f["ok"] and f["d"] > 0]
        Ru = np.array([f["R"] for f in F]); du = np.array([f["d"] for f in F])
        util = np.array([f.get("utilizable", True) for f in F])
        ax.loglog(Ru[util], du[util], marker=mk, ls="none", color=col, ms=5.5, mfc=col if st in ("1s", "2p") else "white",
                  label=f"{st}: {nb}, pendiente predicha −{res['p_teorico']}")
        ax.loglog(Ru[~util], du[~util], marker=mk, ls="none", color="0.75", ms=5.5, mfc="white")
        pd = np.array([f["pred_dom"] for f in F])
        ax.loglog(Ru, pd, ls=ls, color=col, lw=1.0)
        rvm = res.get("revision_mp")
        if modo == "mejor" and rvm:      # [revision] cruces recalculados en precision arbitraria (hasta el par 3200/6400)
            Fr = [f for f in rvm["filas"] if f["d_rev"] > 0]
            ax.loglog([f["R"] for f in Fr], [f["d_rev"] for f in Fr], marker="x", ls="none", color="k", ms=4, mew=0.9,
                      label="× : precisión arbitraria (revisión)" if st == "3d" else None)
            if l >= 1:
                Rl = np.array([Ru[-1], 3200.0])
                ax.loglog(Rl, pd[-1] * (Rl / Ru[-1])**(-res["p_teorico"]), ls=ls, color=col, lw=1.0)
        sg = AN["estados"][st]["signo"]
        if modo == "mejor":
            ax.loglog([s["R"] for s in sg], [abs(s["d"]) for s in sg], marker="+", ls=":", color=col, lw=0.8, ms=6)
    ax.set_xlabel("R (caja menor del par R, 2R)")
    ax.set_title("cruce de y = 2R²E/π²" if modo == "y" else "mejor variable: y (ℓ = 0), Y ∝ R^{2ℓ+1}E (ℓ ≥ 1);  + : borde del signo |δ₀(R) − δ_c|", fontsize=8.5)
    ax.legend(fontsize=7.5, loc="lower left")
    ax.set_ylim(1e-21, 1e-1)
axs[0].set_ylabel("δ*(R, 2R) − δ_c")
fig.suptitle("Convergencia del cruce de cajas: símbolos = disparo; líneas = término dominante predicho sin parámetros libres (gris: bajo el piso de la doble precisión)", fontsize=9)
fig.tight_layout()
fig.savefig(c.FIG + "/fig_b_convergencia.png", dpi=200)
plt.close(fig)

# ------------------------------------------------------------------ (c)
fig, axs = plt.subplots(2, 2, figsize=(9.2, 6.6))
RE = [50, 100, 200, 400, 800]
T2 = plt.cm.Blues(np.linspace(0.35, 1.0, len(RE)))
for j, st in enumerate(("2p", "3d")):
    G = c.cargar(f"02_rejilla_{st}")
    l = c.ESTADOS[st]["l"]
    lib = AN["modo_libre"][str(l)]
    ax = axs[0, j]
    for i, R in enumerate(RE):
        F = G["escala"][f"R{R}"]
        ax.plot([f["tau"] for f in F], [f["P_ext"] for f in F], color=T2[i], ls=TRAZ[i], marker=MARC[i], ms=3, lw=1.3, label=f"R = {R}")
    ax.axhline(lib["P_ext"], color="0.5", ls=":", lw=0.8)
    ax.axvline(lib["tau_escalon"], color="0.3", ls="--", lw=0.8)
    ax.annotate(f"modo libre: {lib['P_ext']:.3f}", (-5.5, lib["P_ext"] - 0.06), fontsize=8, color="0.3")
    ax.annotate("τ = x_ℓ²/2", (lib["tau_escalon"] + 0.4, 0.05), fontsize=8)
    ax.set_xlabel("τ = S (δ − δ_c) R²"); ax.set_ylabel("P_ext = probabilidad en R/2 < r < R")
    ax.set_title(f"{st}: escalón de localización", fontsize=9)
    ax.legend(fontsize=7.5, loc="center left")
    ax = axs[1, j]
    ds = np.array(G["ds"])
    for i, R in enumerate(RE):
        w = -2 * K[st]["S"] * ds * R**(2 * l + 1) / ((2 * l + 1) * K[st]["A2"])
        Pi = np.array([G["celdas"][f"R{R}_d{d:g}"]["Pi"] for d in G["ds"]]) / K[st]["Pi_fijo"]
        m = np.abs(w) <= 3
        ax.plot(-w[m], Pi[m], color=T2[i], ls=TRAZ[i], marker=MARC[i], ms=3.5, lw=1.3, label=f"R = {R}")
    ax.axhline(1, color="k", ls="--", lw=0.8); ax.axvline(0, color="0.3", lw=0.8)
    ax.set_xlabel("−w = 2S (δ − δ_c) R^{2ℓ+1} / ((2ℓ+1)A²)")
    ax.set_ylabel("Π / (κ_ℓ A²),   Π = R^{2ℓ−1} P_ext")
    ax.set_title(f"{st}: punto fijo del testigo Π (κ_ℓA² = {K[st]['Pi_fijo']:.4g})", fontsize=9)
    ax.set_ylim(0.3, 2.2)
fig.suptitle("Observable de localización para ℓ ≥ 1: arriba, escalón en la variable de escala; abajo, punto fijo de Π en el umbral", fontsize=9.5)
fig.tight_layout()
fig.savefig(c.FIG + "/fig_c_localizacion.png", dpi=200)
plt.close(fig)
print("figuras listas")
