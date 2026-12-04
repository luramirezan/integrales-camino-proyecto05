"""Cruces delta*_Y(R,2R) de R^(2l+1) E (variable Y) con disparo propio; comparacion con alpha_Y R^(-4l)."""
import numpy as np, json, sys, time
import comun as c
K = json.load(open("01_umbral.json"))
l = int(sys.argv[1]); Rs = [float(x) for x in sys.argv[2:]]
k = K[str(l)]; A2, S, dcr = k["A2"], k["S"], k["d_c"]
q, s = 2.0**(1 - 2 * l), 2.0**(2 * l + 1); nu = (2 * l + 1)**2 / ((2 * l - 1) * (2 * l + 3))
alphaY = (1 - q) * nu * (2 * l + 1) * A2**2 / (2 * (s - 1) * S)
def Yv(d, R, Y0=None):
    e0 = (2 * l + 1) * A2 / (2 * R**(2 * l + 1))
    E = c.E_caja(l, d, R, A2) if Y0 is None else c.E_caja_rapido(l, d, R, A2, Y0)
    return E / e0
res = []
for R in Rs:
    t0 = time.time()
    # Y en el umbral propio
    Yc1, Yc2 = Yv(dcr, R), Yv(dcr, 2 * R)
    D = lambda d, a, b: Yv(d, R, a) - Yv(d, 2 * R, b)
    # secante en x = d - d_c, semilla la ley dominante
    x0 = 0.0; D0 = Yc1 - Yc2
    x1 = alphaY / R**(4 * l) if l == 1 else 0.6 * alphaY / R**(4 * l)
    Ya, Yb = Yc1, Yc2
    for it in range(30):
        Ya, Yb = Yv(dcr + x1, R, Ya), Yv(dcr + x1, 2 * R, Yb); D1 = Ya - Yb
        if D1 == D0: break
        x2 = x1 - D1 * (x1 - x0) / (D1 - D0)
        x0, D0, x1 = x1, D1, x2
        if abs(x1 - x0) < 1e-9 * abs(x1): break
    lead = alphaY / R**(4 * l)
    res.append(dict(R=R, cruce_menos_dc=x1, ley_dominante=lead, desv_rel=x1 / lead - 1, Y_umbral_R=Yc1, Y_umbral_2R=Yc2,
                    Y_cruce=Ya))
    print(f"l={l} R={R:6.0f}: d*-dc = {x1:.6e}  ley = {lead:.6e}  desv = {x1/lead-1:+.5e}  (desv*R = {(x1/lead-1)*R:+.4f}, "
          f"desv*R^2 = {(x1/lead-1)*R*R:+.1f})  Y(dc,R)-1 = {Yc1-1:+.4e}  [{time.time()-t0:.0f} s]", flush=True)
json.dump(dict(l=l, A2=A2, S=S, alphaY=alphaY, filas=res), open(f"02_cruces_l{l}_{int(Rs[0])}_{int(Rs[-1])}.json", "w"), indent=1)
