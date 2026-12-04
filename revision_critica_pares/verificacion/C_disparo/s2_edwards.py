"""s2: procedimiento de Edwards et al. 2017 (Sec. 5): g'' + 2 e^{-mu r} g / r = 0, g(r0)=r0, g'(r0)=1, r0=1e-10.
Criterio: el umbral aparente es el mu en que g'(r_max) = 0 (pendiente negativa a r grande <=> ligado).
(a) tolerancias por defecto de solve_ivp (RK45 rtol 1e-3 atol 1e-6, LSODA) y odeint (rtol=atol=1.49e-8), r_max grande;
(b) tolerancias estrictas, r_max finito: mu_ap(r_max); radio r_max con el que sale 1.1906122105.
Salida: s2_edwards.json"""
import json, math
import numpy as np
from scipy.integrate import solve_ivp, odeint
from scipy.optimize import brentq
DC = 1.19061242106061770534
ED = 1.1906122105
r0 = 1e-10
f = lambda r, y, mu: [y[1], -2 * math.exp(-mu * r) / r * y[0]]

def gp_ivp(mu, rmax, method="RK45", **kw):
    s = solve_ivp(f, [r0, rmax], [r0, 1.0], method=method, args=(mu,), **kw)
    return s.y[1, -1]
def gp_odeint(mu, rmax, **kw):
    y = odeint(lambda y, r: f(r, y, mu), [r0, 1.0], [r0, rmax], **kw)
    return y[-1, 1]
def raiz(fun):
    return brentq(fun, 1.15, 1.25, xtol=1e-15, rtol=8.9e-16, maxiter=200)

out = {"defecto": {}, "r_max_finito": {}}
for rmax in (30, 50, 100):
    for nombre, fun in (("solve_ivp RK45 defecto", lambda m: gp_ivp(m, rmax)),
                        ("solve_ivp DOP853 defecto", lambda m: gp_ivp(m, rmax, method="DOP853")),
                        ("solve_ivp LSODA defecto", lambda m: gp_ivp(m, rmax, method="LSODA")),
                        ("odeint defecto", lambda m: gp_odeint(m, rmax)),
                        ("DOP853 rtol1e-13", lambda m: gp_ivp(m, rmax, method="DOP853", rtol=1e-13, atol=1e-30))):
        try:
            v = raiz(fun)
        except Exception as e:
            v = float("nan")
        out["defecto"][f"{nombre} r_max={rmax}"] = dict(mu=v, dif_dc=v - DC, dif_Edwards=v - ED)
        print(f"{nombre:28s} r_max={rmax:4d}  mu_c={v:.12f}  -dc={v-DC:+.2e}  -Edw={v-ED:+.2e}", flush=True)
# (b) r_max finito con integracion precisa
g = lambda m, rm: gp_ivp(m, rm, method="DOP853", rtol=1e-13, atol=1e-30)
for rm in (6, 8, 10, 11, 12, 13, 14, 16, 20, 25):
    v = raiz(lambda m: g(m, rm))
    out["r_max_finito"][str(rm)] = dict(mu=v, dif_dc=v - DC)
    print(f"r_max={rm:3d}  mu_ap={v:.12f}  mu_ap-dc={v-DC:+.3e}", flush=True)
# r_max para el que mu_ap = 1.1906122105 (y los extremos 1.190612210, 1.190612211)
def mu_ap(rm):
    return raiz(lambda m: g(m, rm))
for objetivo in (1.190612210, ED, 1.190612211):
    rm = brentq(lambda rm: mu_ap(rm) - objetivo, 8, 20, xtol=1e-6)
    out[f"r_max_para_{objetivo}"] = rm
    print("r_max que da", objetivo, "=", rm)
# formula asintotica de la cola: g'(R) - g'(inf) ~ 2 C e^{-mu R}/(mu R)  =>  mu_ap - dc ~ -2 e^{-dc R}/(dc R) / (c)
c = 0.7411917652
for rm in (10, 11.5, 12, 14):
    out.setdefault("estimacion_cola", {})[str(rm)] = -2 * math.exp(-DC * rm) / (DC * rm) / c
json.dump(out, open("/home/claude/work/C_disparo/s2_edwards.json", "w"), indent=1)
