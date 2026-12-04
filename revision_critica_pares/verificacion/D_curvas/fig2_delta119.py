"""Fig. 2 (delta=1.19) regenerada para legibilidad (C5). Basada en fase3/codigo/23_figuras.py (seccion 4):
mismos datos de integral de camino (20_cajas.json y 26_transferencia_grande.json); la curva radial es ahora la caja
exacta del disparo (delta119_cajas.json), que coincide con radial h=1/160 y evita la curva h=1/40 (sesgo de malla).
Referencias: a_s, 1/2-2/pi^2=0.2974 (punto fijo en el umbral), 1/2 (modo libre de la caja), 0.95 (criterio (b)).
Salida: fig2_delta119.{png,pdf}"""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
                     "legend.fontsize": 7.5, "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.3})
RES3 = "/mnt/project-files/fase3/resultados/"
CJ = json.load(open(RES3 + "20_cajas.json"))["celdas"]["1.19"]
TG = json.load(open(RES3 + "26_transferencia_grande.json"))["celdas"]
A_S = json.load(open(RES3 + "20c_umbral_119_fino.json"))["a_s"]
EX = json.load(open("delta119_cajas.json"))
AZ, NA, GR = "#257de0", "#f47230", "#666666"
Rx = np.array([f["R"] for f in EX])
pts = [(int(k[1:]), v["E_mejor"], v["err"], v["obs"]) for k, v in CJ.items()] + \
      [(int(k[1:]), v["E_mejor"], v["err"], v["obs"]) for k, v in TG.items()]
pts.sort()
Rp = np.array([p[0] for p in pts])
fig, ax = plt.subplots(1, 3, figsize=(14.8 / 2.54, 4.6 / 2.54))
fig.subplots_adjust(left=0.1, right=0.995, bottom=0.235, top=0.97, wspace=0.42)
kw = dict(fmt="o", ms=3.6, mfc="white", mec=NA, mew=1.0, ecolor=NA, elinewidth=0.8, capsize=0, zorder=3)
# (a)
ax[0].plot(Rx, [f["E"] for f in EX], color=AZ, label="radial", zorder=2)
ax[0].errorbar(Rp, [p[1] for p in pts], yerr=[p[2] for p in pts], label="int. de camino", **kw)
ax[0].set_yscale("symlog", linthresh=1e-8, linscale=0.6); ax[0].axhline(0, color="k", lw=0.5)
ax[0].set_yticks([-1e-7, 0, 1e-7, 1e-5, 1e-3]); ax[0].set_ylim(-3e-7, 3e-3)
ax[0].set_ylabel(r"$E_0(R)$", labelpad=1)
ax[0].legend(loc="lower left", bbox_to_anchor=(0.0, 0.3), frameon=False, handlelength=1.4, borderaxespad=0.1, labelspacing=0.2)
# (b), (c)
for j, q in ((1, "r_sobre_R"), (2, "F12")):
    ax[j].plot(Rx, [f[q] for f in EX], color=AZ, zorder=2)
    ax[j].errorbar(Rp, [p[3][q]["mejor"] for p in pts], yerr=[p[3][q]["err"] for p in pts], **kw)
ax[1].axhline(0.5 - 2 / np.pi**2, color=GR, lw=0.7, ls="--"); ax[1].axhline(0.5, color=GR, lw=0.7, ls="-.")
ax[1].text(30000, 0.2974 + 0.01, r"umbral: $1/2-2/\pi^2$", fontsize=7, color=GR, va="bottom", ha="right")
ax[1].text(45, 0.49, "modo libre: 1/2", fontsize=7, color=GR, va="top")
ax[1].set_ylim(0, 0.53); ax[1].set_ylabel(r"$\langle r\rangle/R$", labelpad=1)
ax[2].axhline(0.95, color=GR, lw=0.7, ls="--")
ax[2].text(45, 0.945, "criterio 0.95", fontsize=7, color=GR, va="top", ha="left")
ax[2].set_ylim(0.79, 1.01); ax[2].set_ylabel(r"$F_{1/2}$", labelpad=1)
for k, a in enumerate(ax):
    a.set_xscale("log"); a.set_xlim(35, 35000); a.set_xticks([1e2, 1e3, 1e4])
    a.set_xlabel(r"radio de la caja $R$", labelpad=1)
    a.axvline(A_S, color=GR, lw=0.7, ls=":")
    pos = {0: (0.97, 0.95, "right", "top"), 1: (0.03, 0.04, "left", "bottom"), 2: (0.03, 0.95, "left", "top")}[k]
    a.text(pos[0], pos[1], "(%s)" % "abc"[k], transform=a.transAxes, fontweight="bold", ha=pos[2], va=pos[3])
ax[0].text(A_S * 1.12, 2e-5, r"$a_s$", color=GR, fontsize=8)
fig.savefig("fig2_delta119.png", dpi=300); fig.savefig("fig2_delta119.pdf")
print("puntos int. camino:", [(p[0], p[1]) for p in pts])
