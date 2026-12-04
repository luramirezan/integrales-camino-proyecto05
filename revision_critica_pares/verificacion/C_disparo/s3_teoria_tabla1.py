"""s3 (C7): columna "Teoria" de la Tabla 1 = cruce de y en el modelo de rango efectivo x cot x = R/a - r_e x^2/(2R).
Variantes: (i) a(delta) y r_e(delta) calculados a energia cero en cada delta (lo que hizo E2/01_teoria.py);
(ii) a(delta) exacto, r_e fijo en delta_c; (iii) 1/a = c (delta_c - delta) lineal, r_e fijo;
(iv) 1/a = c Delta - c2 Delta^2/2... (cuadratico) con r_e fijo. Tambien el cruce exacto por disparo en la caja (50/100).
Salida: s3_teoria_tabla1.json"""
import json, math
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
DC = 1.19061242106061770534
R0 = 1e-7

def ez(d, Rf=200.0):
    f = lambda r, s: [s[1], -2 * math.exp(-d * r) / r * s[0]]
    s = solve_ivp(f, [R0, Rf], [R0 * (1 - R0), 1 - 2 * R0], method="DOP853", rtol=1e-13, atol=1e-30, dense_output=True)
    uR, upR = s.y[0, -1], s.y[1, -1]
    inv_a = upR / (upR * Rf - uR)      # 1/a con u -> A (r - a)
    # r_e = 2 int_0^inf [ (1 - r/a)^2 - (u/(A(-a)))^2 ] dr  ->  usar w = u/(u(Rf)-... ) en forma sin a: phi = 1 - r/a
    A = upR; a = 1 / inv_a
    g = lambda r: (1 - r * inv_a)**2 - (s.sol(r)[0] / (-A * a))**2
    pts = [0, 1, 2, 5, 10, 20, 40, 80, Rf]
    re = 2 * sum(quad(g, max(pts[i], R0), pts[i + 1], epsabs=1e-14, epsrel=1e-13, limit=200)[0] for i in range(len(pts) - 1))
    return inv_a, re

def xcotx(s):
    if s > 1e-14: x = math.sqrt(s); return x / math.tan(x)
    if s < -1e-14: q = math.sqrt(-s); return q / math.tanh(q)
    return 1 - s / 3

def y_ere(inv_a, re, R):
    z = R * inv_a
    fn = lambda s: xcotx(s) - z + re * s / (2 * R)
    lo = -1.0
    while fn(lo) < 0: lo *= 2
    return brentq(fn, lo, math.pi**2 * (1 - 1e-12), xtol=1e-15, rtol=1e-15) / math.pi**2

cache = {}
def EZ(d):
    if d not in cache: cache[d] = ez(d)
    return cache[d]
ia_c, re_c = EZ(DC)
h = 2e-5
ia = {k: EZ(DC + k * h)[0] for k in (-2, -1, 1, 2)}
c = -(8 * (ia[1] - ia[-1]) - (ia[2] - ia[-2])) / (12 * h)
c2 = (ia[1] + ia[-1] - 2 * ia_c) / h**2           # d^2(1/a)/d delta^2
print("1/a(dc)=", ia_c, " r_e(dc)=", re_c, " c=", c, " d2(1/a)=", c2)
variantes = {
    "i_a_y_re_en_cada_delta": lambda d, R: y_ere(EZ(d)[0], EZ(d)[1], R),
    "ii_a_exacto_re_fijo": lambda d, R: y_ere(EZ(d)[0], re_c, R),
    "iii_1/a_lineal_re_fijo": lambda d, R: y_ere(-c * (d - DC), re_c, R),
    "iv_1/a_cuadratico_re_fijo": lambda d, R: y_ere(-c * (d - DC) + 0.5 * c2 * (d - DC)**2, re_c, R),
}
out = dict(r_e_dc=re_c, c=c, d2_inv_a=c2, pares={})
for R in (50, 100, 200, 400):
    fila = {}
    for k, fun in variantes.items():
        v = brentq(lambda d: fun(d, R) - fun(d, 2 * R), 1.1895, 1.1935, xtol=1e-13, rtol=8.9e-16)
        fila[k] = v
        print(f"R={R:4d} {k:28s} delta*={v:.10f}", flush=True)
    out["pares"][f"{R}/{2*R}"] = fila
json.dump(out, open("/home/claude/work/C_disparo/s3_teoria_tabla1.json", "w"), indent=1)
