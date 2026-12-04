"""Fig. 3 regenerada (C5), a partir de la seccion "(b) convergencia" de
articulo_final_v2/articulo/figuras_codigo/regenerar_figuras.py (copia: orig_regenerar_figuras.py). Mismos datos
(cruce_l/resultados/04_analisis.json). Cambios: tamano final real (11.1 cm, fuentes 7-8 pt), un color y marcador por
estado; en (b) los cruces son los de precision arbitraria (revision_mp), sin simbolos tachados ni aspas; el borde del
signo se dibuja como linea punteada sin marcadores; eje y cortado en 1e-16 (resolucion de la doble precision en delta).
Salida: fig3_convergencia.{png,pdf}"""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
                     "legend.fontsize": 7, "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.0})
CL = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/resultados/"
AN = json.load(open(CL + "04_analisis.json"))["estados"]
L = {"1s": 0, "2s": 0, "2p": 1, "3d": 2}
EST = {"1s": ("#257de0", "o", "white"), "2s": ("#f47230", "s", "white"), "2p": ("#00b894", "^", None), "3d": ("#6a4ce2", "D", None)}
YMIN = 1e-16
fig, axs = plt.subplots(1, 2, figsize=(11.1 / 2.54, 5.8 / 2.54), sharey=True)
fig.subplots_adjust(left=0.135, right=0.995, bottom=0.17, top=0.98, wspace=0.06)
fuera = {}
for ax, modo in zip(axs, ("y", "mejor")):
    for st, (col, mk, mfc) in EST.items():
        nb = "y" if (modo == "y" or L[st] == 0) else "Y"
        res = AN[st]["cruces"][nb]
        p = res["p_teorico"]
        F = [f for f in res["filas"] if f["ok"] and f["d"] is not None]
        Rl = np.array([f["R"] for f in F]); pdm = np.array([f["pred_dom"] for f in F])
        if modo == "y":
            R = np.array([f["R"] for f in F if f["d"] > 0]); d = np.array([f["d"] for f in F if f["d"] > 0])
        else:
            Fr = [f for f in res["revision_mp"]["filas"] if f["d_rev"] > 0]
            R = np.array([f["R"] for f in Fr]); d = np.array([f["d_rev"] for f in Fr])
            Rl = np.append(Rl, 3200.0); pdm = np.append(pdm, pdm[-1] * 2.0**(-p))
            sg = AN[st]["signo"]
            ax.loglog([s["R"] for s in sg], [abs(s["d"]) for s in sg], ls=(0, (1, 1.5)), color=col, lw=1.0)
        fuera[f"{modo}_{st}"] = [(int(r), float(x)) for r, x in zip(R, d) if x < YMIN]
        ax.loglog(Rl, pdm, ls="-", color=col, lw=0.9, alpha=0.8)
        ax.loglog(R, d, ls="none", marker=mk, ms=3.6, color=col, mfc=mfc or col, mew=0.9,
                  label=f"{st}: ${nb}$, $-{p}$")
    ax.set_ylim(YMIN, 0.3); ax.set_xlim(18, 4500)
    ax.set_xlabel(r"$R$ (par $R$, $2R$)", labelpad=1)
    ax.legend(loc="lower left", frameon=False, handlelength=1.0, borderaxespad=0.2, labelspacing=0.15, handletextpad=0.4)
axs[1].plot([], [], ls=(0, (1, 1.5)), color="0.4", label=r"borde del signo")
axs[1].legend(loc="lower left", frameon=False, handlelength=1.6, borderaxespad=0.2, labelspacing=0.15, handletextpad=0.4)
axs[0].set_ylabel(r"$\delta^*(R,2R)-\delta_c$", labelpad=1)
axs[0].set_yticks([1e-15, 1e-12, 1e-9, 1e-6, 1e-3])
for a, t in zip(axs, ("(a) cruce de $y$", "(b) mejor variable")):
    a.text(0.97, 0.97, t, transform=a.transAxes, ha="right", va="top", fontweight="bold", fontsize=7.5)
fig.savefig("fig3_convergencia.png", dpi=300); fig.savefig("fig3_convergencia.pdf")
print("fuera de escala (< 1e-16):", {k: v for k, v in fuera.items() if v})
