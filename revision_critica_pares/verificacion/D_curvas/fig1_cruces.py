"""Fig. 1 regenerada como imagen independiente (C4). Mismo contenido que la figura recortada de fig1_pagina.pdf:
(a) y=2R^2E0/pi^2 frente a delta para R=50..800 cerca de delta_c; (b) delta*(R,2R)-delta_c frente a R,
ec. (5) sin ajuste y borde 1/(cR).
Datos: (a) caja de Dirichlet con solver_disparo (sin malla), contrastada con E2/03_radial.json (h=1/160, Richardson);
(b) cruces del solucionador radial h=1/160 de E2/05_cruces.json (los mismos de la figura original).
Salida: fig1_cruces.{png,pdf}, fig1_cruces.json"""
import json, sys, warnings
import numpy as np
from multiprocessing import Pool
E2 = "/mnt/project-files/fase4/extensiones/E2_cruce_de_cajas/resultados/"
RS = (50, 100, 200, 400, 800)
DEL = np.round(np.linspace(1.1895, 1.1920, 26), 6)
C, RE, DC = 0.741192, 1.78063, 1.1906124210606


def y_caja(args):
    warnings.simplefilter("ignore")
    import solver_disparo as s
    d, R = args
    El = s.libre(d)[0] if d < DC else None
    if El is None:   # delta > delta_c: no hay estado libre; se parte de E=0
        El = 0.0
    E, _ = s.caja(d, float(R), El)
    return 2 * R * R * E / np.pi**2


if __name__ == "__main__":
    if "fig" not in sys.argv:
        with Pool(4) as p:
            Y = p.map(y_caja, [(d, R) for R in RS for d in DEL])
        Y = np.array(Y).reshape(len(RS), len(DEL))
        RA = json.load(open(E2 + "03_radial.json"))["celdas"]["h160"]
        dif = [abs(Y[i][j] - RA[f"{d:g}"][f"R{R}"]["y"]) for i, R in enumerate(RS) for j, d in enumerate(DEL)
               if f"{d:g}" in RA]
        print(f"max |y_disparo - y_radial_h160| en puntos comunes: {max(dif):.2e} ({len(dif)} puntos)")
        json.dump(dict(deltas=DEL.tolist(), Rs=RS, y=Y.tolist(), max_dif_radial_h160=max(dif)),
                  open("fig1_cruces.json", "w"), indent=1)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 7.5, "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans", "axes.linewidth": 0.6,
                         "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.3})
    J = json.load(open("fig1_cruces.json")); Y = np.array(J["y"])
    COL = ["#257de0", "#f47230", "#00b894", "#6a4ce2", "#ec4647"]
    MK = ["o", "s", "^", "D", "v"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(17.1 / 2.54, 5.5 / 2.54), gridspec_kw=dict(width_ratios=[1.25, 1]))
    fig.subplots_adjust(left=0.075, right=0.99, bottom=0.2, top=0.97, wspace=0.27)
    for i, R in enumerate(RS):
        a.plot(DEL, Y[i], color=COL[i], lw=1.1, marker=MK[i], ms=2.6, markevery=5, label=f"$R={R}$")
    a.axhline(0.25, color="#666666", lw=0.7, ls="--"); a.axvline(DC, color="#666666", lw=0.7, ls=":")
    a.text(1.19195, 0.243, r"$y=1/4$", ha="right", va="top", fontsize=7.5, color="#444444")
    a.set_xlim(1.1895, 1.1920); a.set_ylim(0.05, 0.42)
    a.set_xticks([1.1895, 1.1900, 1.1905, 1.1910, 1.1915, 1.1920])
    a.ticklabel_format(axis="x", useOffset=False)
    a.set_xlabel(r"$\delta$"); a.set_ylabel(r"$y=2R^2E_0/\pi^2$")
    a.legend(loc="lower right", frameon=False, handlelength=1.5, labelspacing=0.2, ncol=2, columnspacing=0.8)
    a.text(0.015, 0.975, "(a)", transform=a.transAxes, fontweight="bold", va="top")
    X = json.load(open(E2 + "05_cruces.json")); ref = X["referencia"]
    pr = [f for f in X["fuentes"]["radial_h160"]["y"]["pares"] if f["R"] <= 800]
    Rp = np.array([f["R"] for f in pr]); dp = np.array([f["delta"] - ref for f in pr])
    Rl = np.geomspace(40, 1300, 100)
    b.loglog(Rl, np.pi**2 * RE / (16 * C * Rl**2) + 3 * np.pi**2 * RE**2 / (32 * C * Rl**3), color="#f47230", lw=1.2,
             label="ec. (5), sin ajuste")
    b.loglog(Rl, 1 / (C * Rl), color="#666666", lw=0.9, ls="--", label=r"borde del signo, $1/(cR)$")
    b.loglog(Rp, dp, "o", ms=4.5, color="#257de0", label="radial", zorder=3)
    b.set_xlabel(r"$R$ (caja menor del par $(R,2R)$)"); b.set_ylabel(r"$\delta^*(R,2R)-\delta_c$")
    b.set_ylim(5e-7, 6e-2)
    b.legend(loc="lower left", frameon=False, handlelength=1.6, labelspacing=0.25, bbox_to_anchor=(0.0, 0.0))
    b.text(0.97, 0.96, "(b)", transform=b.transAxes, fontweight="bold", va="top", ha="right")
    fig.savefig("fig1_cruces.png", dpi=300); fig.savefig("fig1_cruces.pdf")
    print("ok; cruces:", dict(zip(Rp.tolist(), dp.tolist())))
