"""02_rejillas.py <estado> -- niveles de caja por disparo con exterior exacto en una rejilla de delta y R.

Rejilla fijada antes de correr (igual para los cuatro estados, en d = delta - delta_c):
  30 valores de d entre -4e-3 y 2e-2, densos cerca de 0;  R = 25, 50, ..., 1600.
Guarda E, y = 2R^2E/pi^2, Y = 2R^{2l+1}E/((2l+1)A^2) (l >= 1), <r>/R, P_ext, Pi = R^{2l-1}P_ext, nodos.
Segunda parte (figura c): barrido en la variable de escala tau = S (delta - delta_c) R^2 para l >= 1.
Salida incremental: resultados/02_rejilla_<estado>.json.   ~1-2 min por estado.
"""
import math, sys, time
import numpy as np
import cl_comun as c

st = sys.argv[1]
l, n = c.ESTADOS[st]["l"], c.ESTADOS[st]["n"]
cons = c.cargar("01_constantes")["estados"][st]
dc = cons["delta_c"]
DS = [-4e-3, -3e-3, -2e-3, -1.5e-3, -1e-3, -5e-4, -2e-4, -1e-4, -5e-5, -2e-5, -1e-5, 0.0, 1e-5, 2e-5, 5e-5, 1e-4,
      2e-4, 3.5e-4, 5e-4, 7.5e-4, 1e-3, 1.5e-3, 2e-3, 3e-3, 4e-3, 6e-3, 8e-3, 1.2e-2, 1.6e-2, 2e-2]
RS = [25, 50, 100, 200, 400, 800, 1600]
T0 = time.time()
out = dict(script="02_rejillas.py", estado=st, fecha=c.ahora(), delta_c=dc, ds=DS, Rs=RS, celdas={}, escala={})


def celda(d, R):
    Eg, w = c.E_guess_l(l, n, dc + d, R, cons)
    x = c.nivel(l, dc + d, R, n, Eg, w)
    x["y"] = 2 * R * R * x["E"] / math.pi**2
    if l >= 1:
        x["Y"] = 2 * R**(2 * l + 1) * x["E"] / ((2 * l + 1) * cons["A2"])
        x["Pi"] = R**(2 * l - 1) * x["P_ext"]
    return x


for R in RS:
    for d in DS:
        x = celda(d, R)
        out["celdas"][f"R{R}_d{d:g}"] = x
        if x["nodos"] != n - 1:
            print("AVISO nodos", R, d, x["nodos"])
    print(f"R={R} listo, t={time.time()-T0:.0f}s", flush=True)
    out["tiempo_s"] = time.time() - T0
    c.guardar(f"02_rejilla_{st}", out)

if l >= 1:
    TAUS = [float(t) for t in np.arange(-6, 30.01, 1.5)] + [float(c.X_L[l]**2 / 2 + s) for s in (-1, -0.5, -0.25, 0, 0.25, 0.5, 1)]
    TAUS = sorted(TAUS)
    out["escala"]["taus"] = TAUS
    for R in (50, 100, 200, 400, 800):
        fila = []
        for tau in TAUS:
            d = tau / (cons["S"] * R * R)
            x = celda(d, R)
            x["tau"] = tau; x["d"] = d
            fila.append(x)
        out["escala"][f"R{R}"] = fila
        print(f"escala R={R} listo, t={time.time()-T0:.0f}s", flush=True)
        out["tiempo_s"] = time.time() - T0
        c.guardar(f"02_rejilla_{st}", out)
print("fin", time.time() - T0)
