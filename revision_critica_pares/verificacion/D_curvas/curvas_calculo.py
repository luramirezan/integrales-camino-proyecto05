"""Curvas E0(delta) y <r>(delta) del 1s de delta=0 a delta_c (espacio libre, disparo) y en cajas R=100,400,1600.
Salida: curvas.json"""
import json, warnings, time
import numpy as np
from multiprocessing import Pool
import solver_disparo as s
DC = s.DELTA_C
D_LIN = list(np.round(np.linspace(0.02, 1.18, 59), 6))
D_LOG = list(DC - np.geomspace(1e-8, 0.6, 40))
RS = (100.0, 400.0, 1600.0)


def libre(d):
    warnings.simplefilter("ignore")
    E, r = s.libre(d)
    return dict(delta=float(d), Delta=float(DC - d), E=float(E), r=float(r))


def caja(args):
    warnings.simplefilter("ignore")
    d, R, El = args
    E, r = s.caja(d, R, El)
    return dict(delta=float(d), Delta=float(DC - d), R=R, E=float(E), r=float(r))


if __name__ == "__main__":
    t0 = time.time()
    with Pool(4) as p:
        lin = p.map(libre, D_LIN)
        log = p.map(libre, D_LOG)
        tareas = [(f["delta"], R, f["E"]) for f in log for R in RS if np.sqrt(-2 * f["E"]) * R < 40]
        cj = p.map(caja, tareas)
    # pendiente c: kappa/Delta en el Delta mas pequeno y ajuste kappa = c D + b D^2 en D<1e-3
    D = np.array([f["Delta"] for f in log]); k = np.array([np.sqrt(-2 * f["E"]) for f in log])
    m = D < 1e-3
    A = np.vstack([D[m], D[m]**2]).T
    coef = np.linalg.lstsq(A, k[m], rcond=None)[0]
    rk = np.array([f["r"] for f in log]) * k
    print(f"c ajustada (D<1e-3) = {coef[0]:.6f}, b={coef[1]:.4f}; kappa/Delta en D=1e-8: {k[0]/D[0]:.6f}; "
          f"<r>kappa en D=1e-8: {rk[0]:.6f}")
    out = dict(delta_c=DC, c_ref=s.C_PEND, lin=[dict(delta=0.0, Delta=DC, E=-0.5, r=1.5)] + lin, log=log, cajas=cj,
               c_ajuste=coef.tolist(), t=time.time() - t0)
    json.dump(out, open("curvas.json", "w"), indent=1)
    print(f"{len(lin)} + {len(log)} libres, {len(cj)} en caja, {time.time()-t0:.0f} s")
