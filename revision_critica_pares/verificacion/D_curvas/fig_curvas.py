"""Figura M1: (a) E0(delta) de 0 a delta_c, radial (disparo) e integral de camino; recuadro kappa/Delta -> c.
(b) <r> frente a Delta en log-log con 1/(2 c Delta) y cajas R=100, 400, 1600.
Lee curvas.json y tabla_radial_camino.json. Salida: fig_curvas_1s.{png,pdf} (18.4 x 5.0 cm)."""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8,
                     "legend.fontsize": 7.5, "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
                     "xtick.minor.width": 0.4, "ytick.minor.width": 0.4, "lines.linewidth": 1.4})
AZ, NA, AQ, VI, GR = "#257de0", "#f47230", "#00b894", "#6a4ce2", "#666666"
cv = json.load(open("curvas.json")); tb = json.load(open("tabla_radial_camino.json"))
DC, C = cv["delta_c"], cv["c_ref"]
lin = sorted(cv["lin"] + cv["log"], key=lambda f: f["delta"])
d = np.array([f["delta"] for f in lin] + [DC]); E = np.array([f["E"] for f in lin] + [0.0])
lg = sorted(cv["log"], key=lambda f: f["Delta"])
D = np.array([f["Delta"] for f in lg]); k = np.sqrt(-2 * np.array([f["E"] for f in lg])); r = np.array([f["r"] for f in lg])
# todos los libres para el recuadro y (b)
todos = sorted(cv["lin"][1:] + cv["log"], key=lambda f: f["Delta"])
Dt = np.array([f["Delta"] for f in todos]); kt = np.sqrt(-2 * np.array([f["E"] for f in todos]))
rt = np.array([f["r"] for f in todos])
# integral de camino: 8 delta (cajas R=200..3200; para 1.19 se usa R=12800, donde el estado cabe)
pi = [f for f in tb["filas"] if f["delta"] != 1.19]
x = tb["delta119_R12800"]
pd = np.array([f["delta"] for f in pi] + [1.19]); pE = np.array([f["E_tr"] for f in pi] + [x["E_tr"]])
pr = np.array([f["r_tr"] for f in pi] + [x["r_sobre_R_tr"] * 12800]); prerr = np.array([f["err_r_tr"] for f in pi] + [x["err_rR"] * 12800])
pDe = DC - pd; pk = np.sqrt(-2 * pE)

fig, (a, b) = plt.subplots(1, 2, figsize=(18.4 / 2.54, 5.0 / 2.54))
fig.subplots_adjust(left=0.075, right=0.99, bottom=0.21, top=0.97, wspace=0.22)
# (a)
a.plot(d, E, color=AZ, lw=1.4, label="radial (disparo)", zorder=2)
a.plot(pd, pE, "o", ms=4, mfc="white", mec=NA, mew=1.1, label="integral de camino", zorder=3)
a.axhline(-0.5, color=GR, lw=0.8, ls="--"); a.text(0.25, -0.49, r"Coulomb, $-1/2$", color=GR, fontsize=7.5, va="bottom")
a.axvline(DC, color=GR, lw=0.8, ls=":"); a.text(DC - 0.015, -0.2, r"$\delta_c$", ha="right", color=GR, fontsize=8)
a.set_xlim(0, 1.25); a.set_ylim(-0.53, 0.02)
a.set_xlabel(r"$\delta$"); a.set_ylabel(r"$E_0$")
a.legend(loc="upper left", bbox_to_anchor=(0.06, 1.0), frameon=False, handlelength=1.6, borderaxespad=0.2)
a.text(0.015, 0.975, "(a)", transform=a.transAxes, fontweight="bold", va="top")
ia = inset_axes(a, width="40%", height="36%", loc="lower right", bbox_to_anchor=(0.0, 0.25, 0.9, 1),
                bbox_transform=a.transAxes, borderpad=0.4)
ia.semilogx(Dt, kt / Dt, color=AZ, lw=1.2)
ia.plot(pDe, pk / pDe, "o", ms=3, mfc="white", mec=NA, mew=0.9)
ia.axhline(C, color=GR, lw=0.8, ls="--")
ia.text(2e-8, C + 0.012, r"$c=0.741192$", fontsize=7.5, color=GR, va="bottom")
ia.set_xlim(1e-8, 1.5); ia.set_ylim(0.73, 0.86); ia.set_xticks([1e-8, 1e-4, 1]); ia.set_yticks([0.75, 0.85])
ia.tick_params(labelsize=7.5, pad=1.5, length=2)
ia.set_xlabel(r"$\Delta$", fontsize=7.5, labelpad=0); ia.set_ylabel(r"$\sqrt{-2E_0}/\Delta$", fontsize=7.5, labelpad=1)
ia.patch.set_alpha(0.9)
# (b)
b.loglog(Dt, rt, color=AZ, lw=1.4, label=r"radial, $R=\infty$", zorder=3)
b.loglog(Dt, 1 / (2 * C * Dt), color=GR, lw=0.9, ls="--", label=r"$1/(2c\Delta)$", zorder=2)
for R, col in ((100.0, NA), (400.0, AQ), (1600.0, VI)):
    cj = sorted([f for f in cv["cajas"] if f["R"] == R], key=lambda f: f["Delta"])
    Dc = np.array([f["Delta"] for f in cj]); rc = np.array([f["r"] for f in cj])
    m = Dt > Dc.max() * 1.0001
    Dc = np.concatenate([Dc, Dt[m]]); rc = np.concatenate([rc, rt[m]])
    b.loglog(Dc, rc, color=col, lw=1.1, label=f"caja $R={R:.0f}$", zorder=2.5)
b.errorbar(pDe, pr, yerr=prerr, fmt="o", ms=4, mfc="white", mec=NA, mew=1.1, ecolor=NA, elinewidth=0.8, capsize=0,
           label="integral de camino", zorder=4)
b.set_xlim(1e-8, 1.5); b.set_ylim(1, 1e8)
b.set_xticks([1e-8, 1e-6, 1e-4, 1e-2, 1]); b.set_yticks([1, 1e2, 1e4, 1e6, 1e8])
b.set_xlabel(r"$\Delta=\delta_c-\delta$"); b.set_ylabel(r"$\langle r\rangle$")
b.legend(loc="upper right", frameon=False, ncol=2, handlelength=1.6, columnspacing=1.0, borderaxespad=0.2)
b.text(0.015, 0.04, "(b)", transform=b.transAxes, fontweight="bold", va="bottom")
fig.savefig("fig_curvas_1s.png", dpi=300); fig.savefig("fig_curvas_1s.pdf")
print("ok")
