"""rev_01_independiente.py -- REVISION: recalculo independiente (series de Taylor propias, rev_taylor.py; sin el
codigo del autor ni de E4/E2) de: umbrales delta_c(2p), delta_c(2s); constantes A^2, S (2p), r_e, c0 (2s);
niveles de caja en el umbral; cruces delta*(R,2R) de Y, y (2p) e y (2s); exponentes locales.
Uso: python rev_01_independiente.py [etapa]   etapas: umbral, niveles, cruces2pY, cruces2py, cruces2s
Salida incremental: revision/resultados/rev_01.json
"""
import json, math, os, sys, time
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
import rev_taylor as rt

AQUI = os.path.dirname(os.path.abspath(__file__))
FN = os.path.join(AQUI, "resultados", "rev_01.json")
out = json.load(open(FN)) if os.path.exists(FN) else {}
def guardar():
    json.dump(out, open(FN + ".tmp", "w"), indent=1); os.replace(FN + ".tmp", FN)

REF = {"2p": 0.2202168066066, "2s": 0.3102092827139}     # valores que el autor toma de E4 (solo para comparar)
EST = {"2p": (1, 0), "2s": (0, 1)}

def f_umbral(l, delta, nodos=False):
    r = 60.0 / delta                      # e^{-60}: potencial nulo a precision doble
    u, up, nn = rt.integrar(l, delta, 0.0, r, nodos=nodos)
    return (r * up + l * u, nn)           # u ~ r^{-l} (l>=1) o u' = 0 (l=0)

etapa = sys.argv[1] if len(sys.argv) > 1 else "umbral"
t0 = time.time()
if etapa == "umbral":
    um = {}
    for est, (l, n) in EST.items():
        g = lambda d: f_umbral(l, d)[0]
        dc = brentq(g, REF[est] - 2e-3, REF[est] + 2e-3, xtol=1e-16, rtol=8.9e-16)
        nn = f_umbral(l, dc * (1 - 1e-9), nodos=True)[1]
        um[est] = dict(delta_c=dc, dif_ref=dc - REF[est], nodos=nn)
        print(est, f"{dc:.13f}", f"{dc - REF[est]:+.1e}", "nodos", nn)
    # constantes con solve_ivp (cuadraturas aumentadas), codigo propio
    # 2p: u0 normalizada -> A/r ; A^2 y S = <e^{-delta r}>
    dc = um["2p"]["delta_c"]
    def rhs(r, y):
        u, up = y[0], y[1]
        e = math.exp(-dc * r)
        return [up, (2.0 / r**2 - 2.0 * e / r) * u, u * u, u * u * e]
    r0 = 1e-4
    s = solve_ivp(rhs, [r0, 60 / dc], [r0**2 * (1 - r0 / 2), 2 * r0 * (1 - 0.75 * r0), r0**5 / 5, r0**5 / 5],
                  method="DOP853", rtol=1e-13, atol=1e-300)
    u, I2, Ie = s.y[0, -1], s.y[2, -1], s.y[3, -1]
    rm = s.t[-1]
    Araw2 = (u * rm)**2
    norma = I2 + Araw2 / rm               # cola A^2/r^2 integrada de rm a infinito
    um["2p"].update(A2=Araw2 / norma, S=Ie / norma)
    # 2s: r_e = 2 int (1 - u^2/u_inf^2), c0 = d(1/a)/d(delta) con signo 1/a = c0 (delta_c - delta)
    dc = um["2s"]["delta_c"]
    def rhs0(d):
        return lambda r, y: [y[1], (-2.0 * math.exp(-d * r) / r) * y[0], y[0]**2]
    s = solve_ivp(rhs0(dc), [r0, 60 / dc], [r0 * (1 - r0), 1 - 2 * r0, r0**3 / 3], method="DOP853", rtol=1e-13, atol=1e-300)
    rm = s.t[-1]
    re = 2 * (rm - s.y[2, -1] / s.y[0, -1]**2)
    def inva(d):
        u, up, _ = rt.integrar(0, d, 0.0, 60 / dc)
        r = 60 / dc
        return -up / (u - r * up)
    hd = 1e-5
    c0 = -(inva(dc + hd) - inva(dc - hd)) / (2 * hd)
    um["2s"].update(r_e=re, c0=c0, alpha=math.pi**2 * re / (16 * c0), beta=3 * math.pi**2 * re**2 / (32 * c0))
    A2, S = um["2p"]["A2"], um["2p"]["S"]
    um["2p"].update(aY=9 * A2 / 5, b4=27 * A2**2 / (140 * S), a3=A2 / (4 * S))
    out["umbral"] = um
    print(json.dumps(um, indent=1))

def nivel(est, d, R):
    l, n = EST[est]
    um = out["umbral"]
    if est == "2p":
        A2, S = um["2p"]["A2"], um["2p"]["S"]
        p = 1.5 * A2 / R**3 * (1 + 1.8 * A2 / R) + S * (d - um["2p"]["delta_c"])
    else:
        p = math.pi**2 / (8 * R * R) - um["2s"]["c0"] * (um["2s"]["delta_c"] - d) / R
    return rt.nivel_caja(l, d, R, n, pista=p)

if etapa == "niveles":
    um = out["umbral"]
    filas = {}
    for est in ("2p", "2s"):
        dc = um[est]["delta_c"]
        fl = []
        for R in (25, 50, 100, 200, 400, 800, 1600, 3200, 6400):
            E = nivel(est, dc, R)
            f = dict(R=R, E=E, y=2 * R * R * E / math.pi**2)
            if est == "2p":
                f["Y"] = 2 * R**3 * E / (3 * um["2p"]["A2"]); f["Ym1_R"] = (f["Y"] - 1) * R
            fl.append(f); print(est, f, flush=True)
        filas[est] = fl
    out["niveles_umbral"] = filas

def cruces(est, var, Rs):
    um = out["umbral"]; dc = um[est]["delta_c"]
    A2 = um["2p"]["A2"]
    X = (lambda E, R: 2 * R**3 * E / (3 * A2)) if var == "Y" else (lambda E, R: 2 * R * R * E / math.pi**2)
    pred = {("2p", "Y"): lambda R: um["2p"]["b4"] / R**4, ("2p", "y"): lambda R: um["2p"]["a3"] / R**3,
            ("2s", "y"): lambda R: um["2s"]["alpha"] / R**2 + um["2s"]["beta"] / R**3}[(est, var)]
    clave = f"cruces_{est}_{var}"
    fl = out.get(clave, [])
    hechos = {f["R"] for f in fl}
    for R in Rs:
        if R in hechos: continue
        D = lambda d: X(nivel(est, d, R), R) - X(nivel(est, d, 2 * R), 2 * R)
        g = pred(R)
        lo, hi = dc + 0.3 * g, dc + 3 * g
        while D(lo) * D(hi) > 0:
            lo, hi = dc + (lo - dc) / 3, dc + (hi - dc) * 3
        ds = brentq(D, lo, hi, xtol=1e-16, rtol=8.9e-16)
        fl.append(dict(R=R, cruce=ds, dif=ds - dc, pred=g, rel_pred=(ds - dc) / g - 1, coef=(ds - dc) * R**{"Y": 4, "y": 3}[var] if est == "2p" else (ds - dc) * R**2))
        fl.sort(key=lambda f: f["R"])
        for i in range(1, len(fl)):
            fl[i]["exponente_local"] = -math.log2(fl[i]["dif"] / fl[i - 1]["dif"])
        out[clave] = fl; guardar()
        print(est, var, fl[[f["R"] for f in fl].index(R)], f"{time.time() - t0:.0f}s", flush=True)

RS = [25, 50, 100, 200, 400, 800, 1600]
if etapa == "cruces2pY": cruces("2p", "Y", RS)
if etapa == "cruces2py": cruces("2p", "y", RS)
if etapa == "cruces2s": cruces("2s", "y", RS)
out.setdefault("tiempos", {})[etapa] = time.time() - t0
guardar()
print("t", time.time() - t0)
