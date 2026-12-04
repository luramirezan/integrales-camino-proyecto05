"""C1: <r>(kappa) del 2p en espacio infinito (disparo propio + cola analitica) y pendientes en ln(1/kappa)."""
import numpy as np, json
from scipy.optimize import brentq
from scipy.special import expn, exp1
import comun as c
K = json.load(open("01_umbral.json"))["1"]; A2, S, dcr = K["A2"], K["S"], K["d_c"]
l, rm = 1, 400.0
dc = c.DC0[1] + dcr
xg, wg = np.polynomial.legendre.leggauss(12)
ed = np.geomspace(0.01, rm, 3000)
def estado(Drel):
    d = dcr - Drel * dc
    E0 = -S * Drel * dc - 0.5 * A2 * (2 * S * Drel * dc)**1.5
    rc = min(rm, max(170.0, 16 / np.sqrt(-2 * E0)))      # empalme: potencial ya nulo y cola aun sin contaminar
    def g(E):
        kap = np.sqrt(-2 * E); x = kap * rc
        u, du = c.integra(l, d, E, [rc])[:, -1]
        vo = 1 + 1 / x; dvo = kap * (-(1 + 1 / x) - 1 / x**2)     # exterior e^{-x}(1+1/x), sin el factor e^{-x}
        return (u * dvo - du * vo) / np.hypot(u, du)
    E = brentq(g, E0 * 3, E0 * 0.3, xtol=abs(E0) * 1e-14, rtol=1e-14)
    kap = np.sqrt(-2 * E); x = kap * rc
    sol = c.integra(l, d, E, [rc], dense=True)
    N = R1 = 0.0
    edg = np.geomspace(0.01, rc, 3000)
    for a, b in zip(edg[:-1], edg[1:]):
        r = 0.5 * (b - a) * xg + 0.5 * (a + b); w = 0.5 * (b - a) * wg; u = sol.sol(r)[0]
        N += np.sum(w * u * u); R1 += np.sum(w * u * u * r)
    N += 0.01**5 / 5; R1 += 0.01**6 / 6
    C = sol.sol(rc)[0] / (np.exp(-x) * (1 + 1 / x))
    N += C**2 / kap * (np.exp(-2 * x) / 2 + 2 * exp1(2 * x) + expn(2, 2 * x) / x)
    R1 += C**2 / kap**2 * (np.exp(-2 * x) * (x / 2 + 0.25) + np.exp(-2 * x) + exp1(2 * x))
    return E, kap, R1 / N
Drels = 10.0**np.arange(-1.0, -9.01, -0.25)
P = []
for D in Drels:
    E, kap, r1 = estado(D); P.append((D, E, kap, r1))
P = np.array(P); kap, r1 = P[:, 2], P[:, 3]; L = np.log(1 / kap)
gE = 0.5772156649015329
C0 = -13.428   # constante de la Tabla 2 del articulo (no se ajusta)
lider = A2 * L + C0 + A2 * (1.25 - gE - np.log(2))
loc = np.diff(r1) / np.diff(L); kmid = np.sqrt(kap[:-1] * kap[1:])
print(" Delta/dc     kappa        <r>      ley lider   pendiente local d<r>/dln(1/kappa) (hacia el punto siguiente)")
for i in range(len(P)):
    print(f" {P[i,0]:.3e}  {kap[i]:.4e}  {r1[i]:9.5f}  {lider[i]:9.5f}  " + (f"{loc[i]:.4f}" if i < len(loc) else ""))
def ajuste(m):
    a, b = np.polyfit(L[m], r1[m], 1); res = r1[m] - (a * L[m] + b)
    se = np.sqrt(np.sum(res**2) / (m.sum() - 2) / np.sum((L[m] - L[m].mean())**2))
    return a, b, se, np.abs(res).max()
out = dict(A2=A2, puntos=[dict(Drel=p[0], E=p[1], kappa=p[2], r=p[3]) for p in P], pendiente_local=list(loc), kappa_medio=list(kmid))
print(f"\nextremos: kappa = {kap[0]:.4f} -> {kap[-1]:.3e}, <r> = {r1[0]:.3f} -> {r1[-1]:.3f}")
pe = (r1[-1] - r1[0]) / (L[-1] - L[0]); print(f"pendiente entre extremos: {pe:.4f}"); out["pendiente_extremos"] = pe
print(f"pendientes locales: de {loc[0]:.3f} (kappa~{kmid[0]:.3f}) a {loc[-1]:.4f} (kappa~{kmid[-1]:.2e});  A^2 = {A2:.4f}")
for nom, m in (("todo el barrido (33 puntos)", np.ones(len(P), bool)),
               ("dos ultimas decadas de Delta (9 puntos, Delta/dc de 1e-7 a 1e-9)", P[:, 0] <= 1.0001e-7),
               ("primera mitad (Delta/dc >= 1e-5)", P[:, 0] >= 0.999e-5)):
    a, b, se, mx = ajuste(m)
    print(f"ajuste lineal, {nom}: pendiente {a:.4f} +- {se:.4f} (error estandar del ajuste), ordenada {b:.3f}, "
          f"residuo max {mx:.3f}, kappa de {kap[m].max():.2e} a {kap[m].min():.2e}")
    out["ajuste_" + nom.split(" (")[0].replace(" ", "_")] = dict(pendiente=a, err=se, ordenada=b, residuo_max=mx,
                                                               kappa_max=kap[m].max(), kappa_min=kap[m].min(), n=int(m.sum()))
# donde la pendiente local alcanza 6.597 y el 1 % de A^2
for obj in (6.28, 0.99 * A2, 6.597):
    i = np.where(loc >= obj)[0]
    print(f"pendiente local >= {obj:.3f} a partir de kappa ~ {kmid[i[0]]:.2e}" if len(i) else f"pendiente local nunca llega a {obj:.3f}")
# prediccion de la pendiente local con la formula refinada (7'): <r> = {C0 + A2[L + 5/4 - g - ln2]}(1 + 3 A2 kappa/2)
ref = lider * (1 + 1.5 * A2 * kap)
print(f"formula lider: error relativo max en la ventana final {np.abs(lider/r1-1)[P[:,0]<=1.0001e-7].max():.2e}, en todo el barrido {np.abs(lider/r1-1).max():.2e}")
print(f"formula con norma (1+3A^2 kappa/2): ventana final {np.abs(ref/r1-1)[P[:,0]<=1.0001e-7].max():.2e}")
print(f"<r^2> no calculado aqui. pendiente/A^2 - 1 en la ventana final: {ajuste(P[:,0]<=1.0001e-7)[0]/A2-1:+.2e}")
json.dump(out, open("05_r_medio_2p.json", "w"), indent=1)
# figura
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(8, 3.2))
ax[0].semilogx(kap, r1, "o", ms=3, label=r"$\langle r\rangle$ (disparo)"); ax[0].semilogx(kap, lider, "-", lw=1, label="ley de la Tabla 2")
ax[0].invert_xaxis(); ax[0].set_xlabel(r"$\kappa$"); ax[0].set_ylabel(r"$\langle r\rangle$"); ax[0].legend(fontsize=8)
ax[1].semilogx(kmid, loc, "o-", ms=3); ax[1].axhline(A2, color="k", ls="--", lw=0.8, label=r"$A^2=6.610$")
ax[1].invert_xaxis(); ax[1].set_xlabel(r"$\kappa$"); ax[1].set_ylabel(r"pendiente local d$\langle r\rangle$/d ln(1/$\kappa$)"); ax[1].legend(fontsize=8)
fig.tight_layout(); fig.savefig("05_r_medio_2p.png", dpi=150)
