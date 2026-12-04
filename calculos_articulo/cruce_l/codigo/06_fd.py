"""06_fd.py -- control con diferencias finitas (fase2/codigo/radial.py a traves de comun4.fd_rich de E4, solo lectura).

(a) Niveles: E del disparo con exterior exacto frente a FD con Richardson (h = 1/40 y 1/80) en 12 casos
    (2s, 2p, 3d;  R = 50, 100;  d = delta - delta_c = -1e-3, +1e-3).  Criterio previo: |dif| <= 1e-8.
(b) Cruces: delta*(R, 2R) de y para el par (50, 100) con FD (brentq en delta sobre los niveles FD-Richardson)
    frente al disparo.  Criterio previo: |dif| <= 1e-6 (el error de FD en E, ~1e-9, dividido por la
    pendiente dE/d delta ~ S, y ampliado por la diferencia pequena de dos cajas).
Salida: resultados/06_fd.json.  ~3 min.
"""
import math, sys, time
import numpy as np
from scipy.optimize import brentq
import cl_comun as c
sys.path.insert(0, c.E4 + "/codigo")
import comun4  # noqa: E402

T0 = time.time()
K = c.cargar("01_constantes")["estados"]
out = dict(script="06_fd.py", fecha=c.ahora(), niveles=[], cruces={})


def E_fd(l, n, delta, R, h=1 / 40):
    x = comun4.fd_rich(comun4.V_yukawa_np(delta), l, R, h=h, nev=n)
    return x["E0"] if n == 1 else x["E1"]


for st in ("2s", "2p", "3d"):
    l, n = c.ESTADOS[st]["l"], c.ESTADOS[st]["n"]
    cons = K[st]; dc = cons["delta_c"]
    for R in (50, 100):
        for d in (-1e-3, 1e-3):
            Eg, w = c.E_guess_l(l, n, dc + d, R, cons)
            Ed = c.nivel(l, dc + d, R, n, Eg, w, obs=False)["E"]
            Ef = E_fd(l, n, dc + d, R)
            out["niveles"].append(dict(estado=st, R=R, d=d, E_disparo=Ed, E_fd=Ef, dif=Ef - Ed))
            print(st, R, d, Ed, Ef, Ef - Ed, flush=True)
    c.guardar("06_fd", out)
    cr = c.cargar(f"03_cruces_{st}")["pares"]["R50"]["y"]
    if cr.get("ok"):
        g = lambda d: E_fd(l, n, dc + d, 50) - 4 * E_fd(l, n, dc + d, 100)
        s = cr["d"]
        a, b = s - max(0.5 * abs(s), 2e-5), s + max(0.5 * abs(s), 2e-5)
        dfd = brentq(g, a, b, xtol=1e-12)
        out["cruces"][st] = dict(par="50/100", d_disparo=s, d_fd=dfd, dif=dfd - s)
        print(st, "cruce y 50/100: disparo", s, "FD", dfd, "dif", dfd - s, flush=True)
    c.guardar("06_fd", out)
out["tiempo_s"] = time.time() - T0
c.guardar("06_fd", out)
print("fin", time.time() - T0)
