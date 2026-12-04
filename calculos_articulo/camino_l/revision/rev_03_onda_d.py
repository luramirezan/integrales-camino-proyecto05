"""rev_03_onda_d.py -- REVISION: la ley general en l que deduce el revisor,
   Y_l(delta_c, R) = 1 + a_l/R^(2l-1),  a_l = (2l+1) A^2 [1/(2(2l-1)) + 1/(2(2l+3))],
   cruce de Y: delta* - delta_c = a_l (2l+1) A^2 (1 - 2^-(2l-1)) / (2 S (2^(2l+1) - 1)) R^-(4l),
   cruce de y: delta* - delta_c = (2l+1) A^2 (1 - 2^-(2l-1)) / (2 S (4 - 1)) ... R^-(2l+1)   [y = 2R^2E/pi^2]
comprobada para l = 2 (3d) con el disparo de Taylor propio. Salida: resultados/rev_03.json"""
import json, math, os, time
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
import rev_taylor as rt
AQUI = os.path.dirname(os.path.abspath(__file__))
l, REF = 2, 0.0913451207717
t0 = time.time()
g = lambda d: (lambda u, up, n: (60 / d) * up + l * u)(*rt.integrar(l, d, 0.0, 60 / d))
dc = brentq(g, REF - 1e-3, REF + 1e-3, xtol=1e-17, rtol=8.9e-16)
nn = rt.integrar(l, dc, 0.0, 60 / dc, nodos=True)[2]
def rhs(r, y):
    e = math.exp(-dc * r)
    return [y[1], (l * (l + 1) / r**2 - 2 * e / r) * y[0], y[0]**2, y[0]**2 * e]
r0 = 1e-3
s = solve_ivp(rhs, [r0, 60 / dc], [r0**3 * (1 - r0 / 3), 3 * r0**2 * (1 - 4 * r0 / 9), r0**7 / 7, r0**7 / 7], method="DOP853", rtol=1e-13, atol=1e-300)
rm = s.t[-1]; A2r = (s.y[0, -1] * rm**2)**2
norma = s.y[2, -1] + A2r / (3 * rm**3)
A2, S = A2r / norma, s.y[3, -1] / norma
q = 2 * l - 1
aL = (2 * l + 1) * A2 * (1 / (2 * (2 * l - 1)) + 1 / (2 * (2 * l + 3)))
bY = aL * (2 * l + 1) * A2 * (1 - 2.0**-q) / (2 * S * (2**(2 * l + 1) - 1))
by = (2 * l + 1) * A2 * (1 - 2.0**-q) / (2 * S * 3)
out = dict(l=l, delta_c=dc, dif_ref=dc - REF, nodos=nn, A2=A2, S=S, a_l=aL, coef_cruce_Y=bY, coef_cruce_y=by, umbral=[], cruces_Y=[], cruces_y=[])
print(out)
def nivel(d, R):
    p = (2 * l + 1) * A2 / (2 * R**(2 * l + 1)) * (1 + aL / R**q) + S * (d - dc)
    return rt.nivel_caja(l, d, R, 0, pista=p)
for R in (50, 100, 200, 400, 600):
    E = nivel(dc, R); Y = 2 * R**5 * E / (5 * A2)
    out["umbral"].append(dict(R=R, E=E, Y=Y, Ym1_R3=(Y - 1) * R**3, pred=aL)); print(out["umbral"][-1], flush=True)
for var, p, coef, Rs in (("Y", 8, bY, (100, 150, 200, 300, 400)), ("y", 5, by, (50, 100, 200, 400, 800))):
    X = (lambda E, R: 2 * R**5 * E / (5 * A2)) if var == "Y" else (lambda E, R: 2 * R * R * E / math.pi**2)
    fl = out["cruces_" + var]
    for R in Rs:
        D = lambda d: X(nivel(d, R), R) - X(nivel(d, 2 * R), 2 * R)
        gs = coef / R**p
        lo, hi = dc + 0.2 * gs, dc + 5 * gs
        if D(lo) * D(hi) > 0:
            lo, hi = dc - 5 * gs, dc + 50 * gs
        ds = brentq(D, lo, hi, xtol=1e-18, rtol=8.9e-16)
        fl.append(dict(R=R, dif=ds - dc, pred=gs, rel_pred=(ds - dc) / gs - 1))
        if len(fl) > 1:
            fl[-1]["exponente_local"] = -math.log(abs(fl[-1]["dif"] / fl[-2]["dif"])) / math.log(fl[-1]["R"] / fl[-2]["R"])
        print(var, fl[-1], flush=True)
out["t"] = time.time() - t0
json.dump(out, open(os.path.join(AQUI, "resultados", "rev_03.json"), "w"), indent=1)
