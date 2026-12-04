"""s1: delta_c(1s) y delta_c(2p) por disparo a energia cero (propio), variando r_m (radio de empalme con la
solucion libre exacta A r^-l + B r^(l+1)), rtol del DOP853 y arranque.  Ademas, referencia mpmath (Taylor, odefun)
para el 1s y el 2p. Salida: s1_umbral_sensibilidad.json"""
import json, math, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

REF40 = {0: 1.19061242106061770534, 1: 0.22021680660657304040}  # revision cruce_l (40 cifras) solo para comparar

def frob(l, d, r0, K=10):
    # u = r^{l+1} sum a_k r^k, E=0
    c = {j: -2.0 * (-d)**(j + 1) / math.factorial(j + 1) for j in range(-1, K)}
    a = [1.0]
    for k in range(1, K + 1):
        a.append(sum(c[j] * a[k - 2 - j] for j in range(-1, k - 1)) / (k * (k + 2 * l + 1)))
    u = sum(ak * r0**(k + l + 1) for k, ak in enumerate(a)); up = sum(ak * (k + l + 1) * r0**(k + l) for k, ak in enumerate(a))
    return u, up

def B_coef(l, d, rm, rtol=1e-13, r0=1e-3, arranque="frob", atol=1e-200, metodo="DOP853"):
    if arranque == "frob":
        u0, up0 = frob(l, d, r0)
    else:  # lineal tipo Edwards: u=r0^{l+1}, u'=(l+1) r0^l
        u0, up0 = r0**(l + 1), (l + 1) * r0**l
    f = lambda r, y: [y[1], (l * (l + 1) / r**2 - 2 * math.exp(-d * r) / r) * y[0]]
    s = solve_ivp(f, [r0, rm], [u0, up0], method=metodo, rtol=rtol, atol=atol)
    u, up = s.y[0, -1], s.y[1, -1]
    A = ((l + 1) * u - rm * up) * rm**l / (2 * l + 1)
    B = (l * u + rm * up) * rm**(-l - 1) / (2 * l + 1)
    return B * rm**(2 * l + 1) / math.hypot(A, B * rm**(2 * l + 1))

def umbral(l, rm, **kw):
    br = (1.15, 1.25) if l == 0 else (0.20, 0.24)
    return brentq(lambda d: B_coef(l, d, rm, **kw), *br, xtol=1e-16, rtol=8.9e-16, maxiter=200)

out = {}
for l, nombre in ((0, "1s"), (1, "2p")):
    dc0 = REF40[l]
    res = {"r_m": {}, "rtol": {}, "arranque": {}}
    for rm in (10, 15, 20, 30, 40, 60, 80, 120, 42 / dc0, 300):
        v = umbral(l, rm); res["r_m"][f"{rm:.4g}"] = dict(dc=v, dif_ref40=v - dc0)
        print(nombre, "r_m", f"{rm:.4g}", f"{v:.15f}", f"{v-dc0:+.2e}", flush=True)
    rm = 42 / dc0
    for rt in (1e-8, 1e-10, 1e-11, 1e-12, 1e-13, 3e-14):
        v = umbral(l, rm, rtol=rt); res["rtol"][f"{rt:g}"] = dict(dc=v, dif_ref40=v - dc0)
        print(nombre, "rtol", rt, f"{v:.15f}", f"{v-dc0:+.2e}", flush=True)
    for arr, r0 in (("frob", 1e-3), ("frob", 1e-5), ("lineal", 1e-8), ("lineal", 1e-10)):
        v = umbral(l, rm, r0=r0, arranque=arr); res["arranque"][f"{arr}_{r0:g}"] = dict(dc=v, dif_ref40=v - dc0)
        print(nombre, "arranque", arr, r0, f"{v:.15f}", f"{v-dc0:+.2e}", flush=True)
    vr = umbral(l, rm, metodo="Radau", rtol=1e-12, atol=1e-30)
    res["Radau_rtol1e-12"] = dict(dc=vr, dif_ref40=vr - dc0)
    print(nombre, "Radau", f"{vr:.15f}", f"{vr-dc0:+.2e}")
    out[nombre] = res

# referencia propia en precision arbitraria (mpmath, Taylor): 1s y 2p con r_m = 42/delta, 25 cifras
import mpmath as mp
mp.mp.dps = 30
def B_mp(l, d, rm):
    d = mp.mpf(d); r0 = mp.mpf("1e-3")
    # serie de Frobenius exacta con 40 terminos
    K = 40
    c = {j: -2 * (-d)**(j + 1) / mp.factorial(j + 1) for j in range(-1, K)}
    a = [mp.mpf(1)]
    for k in range(1, K + 1):
        a.append(sum(c[j] * a[k - 2 - j] for j in range(-1, k - 1)) / (k * (k + 2 * l + 1)))
    u0 = sum(ak * r0**(k + l + 1) for k, ak in enumerate(a)); up0 = sum(ak * (k + l + 1) * r0**(k + l) for k, ak in enumerate(a))
    F = mp.odefun(lambda r, y: [y[1], (l * (l + 1) / r**2 - 2 * mp.exp(-d * r) / r) * y[0]], r0, [u0, up0], tol=mp.mpf(10)**-26, degree=30)
    u, up = F(mp.mpf(rm))
    B = (l * u + rm * up) * mp.mpf(rm)**(-l - 1) / (2 * l + 1)
    return B
mpres = {}
for l, nombre in ((0, "1s"),):
    rm = 50 if l == 0 else 200
    d0 = REF40[l]
    # secante en mpmath alrededor del valor doble
    x0, x1 = mp.mpf(d0) - mp.mpf("1e-9"), mp.mpf(d0) + mp.mpf("1e-9")
    f0, f1 = B_mp(l, x0, rm), B_mp(l, x1, rm)
    for it in range(4):
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0); x0, f0, x1 = x1, f1, x2; f1 = B_mp(l, x1, rm)
        print("mp", nombre, it, mp.nstr(x1, 22), flush=True)
    mpres[nombre] = dict(r_m=rm, dc=mp.nstr(x1, 22), dif_ref40=float(x1 - mp.mpf("1.19061242106061770534")))
out["mpmath"] = mpres
json.dump(out, open("/home/claude/work/C_disparo/s1_umbral_sensibilidad.json", "w"), indent=1)
