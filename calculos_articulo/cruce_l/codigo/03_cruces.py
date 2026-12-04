"""03_cruces.py <estado> [rtol] -- cruces delta*(R, 2R) por busqueda directa de raiz (sin interpolar en delta).

Para cada par (R, 2R), R = 25 ... 1600:
  l >= 1:  cruce de y = 2R^2E/pi^2 (equivale a R^2 E), de Y (equivale a R^{2l+1} E; no necesita A^2) y de
           Pi = R^{2l-1} P_ext;
  l = 0:   cruce de y, de rho = <r>/R y de P_ext.
Tambien delta_0(R): donde el nivel de la caja R vale E = 0 (borde del criterio de signo).
La raiz en delta se busca con brentq (xtol 1e-16) partiendo de la prediccion de teoria.md como semilla;
el intervalo se amplia hasta encontrar cambio de signo, asi que el resultado no depende de la semilla.
Salida incremental: resultados/03_cruces_<estado>[_rtolX].json.  ~3-6 min por estado.
"""
import math, sys, time
import numpy as np
from scipy.optimize import brentq
import cl_comun as c

st = sys.argv[1]
rtol = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-13
suf = "" if rtol == 1e-13 else f"_rtol{rtol:g}"
l, n = c.ESTADOS[st]["l"], c.ESTADOS[st]["n"]
cons = c.cargar("01_constantes")["estados"][st]
dc = cons["delta_c"]
RS = [25, 50, 100, 200, 400, 800, 1600]
T0 = time.time()
out = dict(script="03_cruces.py", estado=st, rtol=rtol, fecha=c.ahora(), delta_c=dc, pares={}, delta_cero={})
memo = {}


def niv(d, R, obs):
    key = (d, R)
    if key in memo and (not obs or "P_ext" in memo[key]):
        return memo[key]
    Eg, w = c.E_guess_l(l, n, dc + d, R, cons)
    x = c.nivel(l, dc + d, R, n, Eg, w, rtol=rtol, obs=obs)
    memo[key] = x
    return x


def O(nombre, d, R):
    if nombre == "y":
        return R * R * niv(d, R, False)["E"]
    if nombre == "Y":
        return R**(2 * l + 1) * niv(d, R, False)["E"]
    x = niv(d, R, True)
    if nombre == "Pi":
        return R**(2 * l - 1) * x["P_ext"]
    if nombre == "rho":
        return x["r_sobre_R"]
    if nombre == "Pext":
        return x["P_ext"]


def semilla(nombre, R):
    if l == 0:
        return {"y": cons["alfa_y"], "rho": cons["alfa_rho"], "Pext": cons["alfa_rho"]}[nombre] / R**2
    if nombre == "Y":
        return cons["alfa_Y"] / R**(4 * l)
    return {"y": cons["alfa_y"], "Pi": cons["alfa_Pi"]}[nombre] / R**(2 * l + 1)


def cruce(nombre, R):
    g = lambda d: O(nombre, d, R) - O(nombre, d, 2 * R)
    s = semilla(nombre, R)
    a, b = 0.3 * s, 3.0 * s
    ga, gb = g(a), g(b)
    k = 0
    while ga * gb > 0 and k < 14:
        k += 1
        if k % 2:
            b = min(b * 3 if abs(b) < 5e-3 else b + 5e-3, 0.5 * dc)
            gb = g(b)
        else:
            a = max(a - 3 * abs(a) - 1e-15, -0.2 * dc)
            ga = g(a)
    if ga * gb > 0:
        return dict(ok=False, a=a, b=b, ga=ga, gb=gb)
    d = brentq(g, a, b, xtol=1e-17, rtol=8.9e-16, maxiter=100)
    x1, x2 = niv(d, R, nombre not in ("y", "Y")), niv(d, 2 * R, nombre not in ("y", "Y"))
    return dict(ok=True, d=float(d), delta=float(dc + d), semilla=s, intervalo=[a, b], ampliaciones=k,
                E_R=x1["E"], E_2R=x2["E"], valor=float(O(nombre, d, R)), valor_2R=float(O(nombre, d, 2 * R)))


nombres = ["y", "Y", "Pi"] if l >= 1 else ["y", "rho", "Pext"]
for R in RS + [3200]:
    br = (dc - 0.3 * dc, dc + 1e-9) if not (st == "2s") else (dc - 0.08, dc + 1e-9)
    try:
        d0 = c.delta_cero(l, n, R, br)
        nn = c.evalua(l, d0, 0.0, R)[0]
        out["delta_cero"][f"R{R}"] = dict(delta=d0, d=d0 - dc, nodos_con_pared=nn)
    except Exception as e:
        out["delta_cero"][f"R{R}"] = dict(error=str(e))
for R in RS:
    fila = {}
    for nb in nombres:
        t = time.time()
        try:
            fila[nb] = cruce(nb, R)
        except Exception as e:
            fila[nb] = dict(ok=False, error=repr(e))
        fila[nb]["t"] = time.time() - t
        print(st, R, nb, fila[nb].get("d"), fila[nb].get("semilla"), fila[nb].get("valor"), f"{fila[nb]['t']:.0f}s", flush=True)
    out["pares"][f"R{R}"] = fila
    out["tiempo_s"] = time.time() - T0
    c.guardar(f"03_cruces_{st}{suf}", out)
    memo.clear()
print("fin", time.time() - T0)
