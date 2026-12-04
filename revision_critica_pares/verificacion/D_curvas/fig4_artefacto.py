"""Fig. 4 regenerada (C5) a partir de calculos/camino_l/codigo/07_figuras.py (figura 4; copia orig_camino_07_figuras.py).
Mismos datos (camino_l/resultados/06_analisis.json, artefacto_2p). Cambios: tamano final real (10.7 cm), fuentes 7.5-8 pt,
sin titulos largos; 'ligado | no ligado' rotulado junto a la linea vertical. Salida: fig4_artefacto.{png,pdf}"""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
                     "legend.fontsize": 7.5, "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6})
A = json.load(open("/mnt/project-files/articulo_final_v2/calculos/camino_l/resultados/06_analisis.json"))
art = A["artefacto_2p"]["filas"]
COL = ["#257de0", "#f47230", "#00b894"]; MK = ["o", "s", "^"]
x = np.arange(len(art)); labs = [f"{f['desplazamiento'] / 1e-5:g}".replace("-", "\u2212") for f in art]
nl = sum(f["ligado_real"] for f in art)
fig, axs = plt.subplots(1, 2, figsize=(10.7 / 2.54, 4.6 / 2.54), sharex=True)
fig.subplots_adjust(left=0.085, right=0.995, bottom=0.2, top=0.97, wspace=0.3)
for i, R in enumerate((25, 50, 100)):
    E = np.array([f["E"][str(R)]["E"] for f in art]); er = np.array([f["E"][str(R)]["err"] for f in art])
    axs[0].errorbar(x + 0.2 * (i - 1), E * R**3, yerr=er * R**3, fmt=MK[i], color=COL[i], mfc="white", ms=3.6, mew=0.9,
                    elinewidth=0.8, capsize=0, label=f"$R={R}$")
axs[0].set_ylabel(r"$R^3E$", labelpad=1); axs[0].set_ylim(-3, 45)
axs[0].legend(loc="upper left", frameon=False, handlelength=1.0, labelspacing=0.15, borderaxespad=0.2, handletextpad=0.3)
for i, R in enumerate((25, 50)):
    Dv = np.array([f["D"][f"Y_{R}"]["D"] for f in art]); eD = np.array([f["D"][f"Y_{R}"]["err"] for f in art])
    axs[1].errorbar(x + 0.15 * (2 * i - 1), Dv, yerr=eD, fmt=MK[i], color=COL[i], mfc="white", ms=3.6, mew=0.9,
                    elinewidth=0.8, capsize=0, label=f"par {R}/{2 * R}")
axs[1].set_ylabel(r"$D=Y(R)-Y(2R)$", labelpad=1); axs[1].set_ylim(-2.5, 1.2)
axs[1].legend(loc="lower left", frameon=False, handlelength=1.0, labelspacing=0.15, borderaxespad=0.2, handletextpad=0.3)
for k, ax in enumerate(axs):
    ax.axhline(0, color="k", lw=0.5); ax.axvline(nl - 0.5, color="0.4", ls=":", lw=0.8)
    ax.set_xticks(x); ax.set_xticklabels(labs)
    ax.set_xlabel(r"$(\delta-\delta_c)/10^{-5}$", labelpad=1)
    yl = ax.get_ylim()
    ax.text(nl - 0.6, yl[0] + 0.1 * (yl[1] - yl[0]) if k == 0 else yl[1] - 0.02 * (yl[1] - yl[0]), "ligado",
            ha="right", va="bottom" if k == 0 else "top", fontsize=7, color="0.35")
    ax.text(nl - 0.4, yl[0] + 0.1 * (yl[1] - yl[0]) if k == 0 else yl[1] - 0.02 * (yl[1] - yl[0]), "no ligado",
            ha="left", va="bottom" if k == 0 else "top", fontsize=7, color="0.35")
    ax.text(0.98 if k == 0 else 0.98, 0.97 if k == 0 else 0.6, "(%s)" % "ab"[k], transform=ax.transAxes, ha="right", va="top",
            fontweight="bold")
fig.savefig("fig4_artefacto.png", dpi=300); fig.savefig("fig4_artefacto.pdf")
print("ok", labs, "ligados:", nl)
