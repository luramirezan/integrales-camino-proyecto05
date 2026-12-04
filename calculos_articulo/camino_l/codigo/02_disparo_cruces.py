"""02_disparo_cruces.py -- referencia sin malla (disparo) del criterio de cruce de cajas fuera del estado base.

Para cada par (R, 2R) busca por biseccion-secante (brentq en delta) el cruce delta*(R, 2R) de
  2p:  y = 2R^2 E/pi^2   y   Y = 2R^3 E/(3A^2)   (E = nivel mas bajo de la onda p en la caja)
  2s:  y = 2R^2 E1/pi^2                           (E1 = SEGUNDO nivel de la onda s en la caja)
y mide con que potencia de R converge el cruce a delta_c (exponente local entre pares consecutivos).
Predicciones sin ajuste:
  2p, y:  delta* - delta_c -> A^2/(4 S R^3)                (teoria de E4, apartado 5)
  2s, y:  delta* - delta_c -> alpha/R^2 + beta/R^3, alpha = pi^2 r_e/(16 c0), beta = 3 pi^2 r_e^2/(32 c0)
          (formulas de E2 con el rango efectivo r_e y la pendiente c0 del umbral 2s)
Tambien el valor del observable en el umbral (punto fijo): Y(delta_c, R) -> 1 (2p) e y(delta_c, R) -> 1/4 (2s).
Salida: resultados/02_disparo_cruces.json
"""
import math, sys, time
import numpy as np
from scipy.optimize import brentq
import clcomun as c

sys.path.insert(0, c.E2 + "/codigo")
import e2comun  # noqa: E402  (solo rango_efectivo_umbral; no escribe nada)

T0 = time.time()
c.Tee("02_disparo_cruces")
RS = (25, 50, 100, 200, 400, 800, 1600, 3200)
out = dict(script="02_disparo_cruces.py", fecha=c.ahora(), Rs=list(RS), delta_c=c.DC,
           constantes=dict(A2_2p=c.A2_2P, S_2p=c.S_2P, c0_2s=c.C0_2S))

re_2s, _ = e2comun.rango_efectivo_umbral(c.DC["2s"])
alpha = math.pi**2 * re_2s / (16 * c.C0_2S)
beta = 3 * math.pi**2 * re_2s**2 / (32 * c.C0_2S)
a3 = c.A2_2P / (4 * c.S_2P)
out["constantes"].update(r_e_2s=re_2s, alpha_y_2s=alpha, beta_y_2s=beta, a3_y_2p=a3)
print(f"2s: r_e = {re_2s:.6f}, alpha = {alpha:.6f}, beta = {beta:.6f};  2p: A^2/(4S) = {a3:.6f}")

FUN = {"y": c.y_de, "Y": c.Y_de}


def cruce(estado, var, R, ancho0):
    l, nivel = c.ESTADOS[estado]["l"], c.ESTADOS[estado]["nivel"]
    dc = c.DC[estado]
    f = FUN[var]
    D = lambda d: f(c.disparo_caja(l, d, R, nivel), R) - f(c.disparo_caja(l, d, 2 * R, nivel), 2 * R)
    lo, hi = dc - 0.02 * ancho0, dc + ancho0
    flo, fhi = D(lo), D(hi)
    k = 0
    while flo * fhi > 0 and k < 30:
        k += 1
        lo, hi = dc - (hi - dc), dc + 2 * (hi - dc)
        flo, fhi = D(lo), D(hi)
    ds = brentq(D, lo, hi, xtol=1e-15, rtol=8.9e-16)
    E = c.disparo_caja(l, ds, R, nivel)
    return ds, f(E, R)


out["umbral"] = {}
for estado, var in (("2p", "Y"), ("2p", "y"), ("2s", "y")):
    l, nivel = c.ESTADOS[estado]["l"], c.ESTADOS[estado]["nivel"]
    filas = []
    for R in RS + (6400,):
        E = c.disparo_caja(l, c.DC[estado], R, nivel)
        filas.append(dict(R=R, E=E, valor=FUN[var](E, R)))
    out["umbral"][f"{estado}_{var}"] = filas
    print(f"{estado} {var} en delta_c:", ", ".join(f"R={f['R']}: {f['valor']:.6f}" for f in filas))
c.guardar("02_disparo_cruces", out)

out["cruces"] = {}
for estado, var, pred in (("2p", "y", lambda R: a3 / R**3), ("2p", "Y", None),
                          ("2s", "y", lambda R: alpha / R**2 + beta / R**3)):
    filas = []
    for R in RS[:-1]:
        t = time.time()
        guess = pred(R) if pred else a3 / R**3
        ds, val = cruce(estado, var, R, 2 * abs(guess))
        fila = dict(R=R, cruce=ds, dif=ds - c.DC[estado], valor=val, t=time.time() - t)
        if pred:
            fila["pred"] = pred(R)
            fila["rel_pred"] = fila["dif"] / pred(R) - 1
        filas.append(fila)
        print(f"{estado} {var} ({R},{2 * R}): delta* - delta_c = {fila['dif']:+.6e}"
              + (f" (pred {pred(R):+.4e}, rel {fila['rel_pred']:+.2e})" if pred else "")
              + f"  valor = {val:.6f}  ({fila['t']:.0f} s)", flush=True)
    for i in range(1, len(filas)):
        filas[i]["exponente_local"] = -math.log2(abs(filas[i]["dif"] / filas[i - 1]["dif"]))
    out["cruces"][f"{estado}_{var}"] = filas
    print("   exponentes locales:", [round(f.get("exponente_local", float("nan")), 3) for f in filas[1:]])
    c.guardar("02_disparo_cruces", out)

# coeficientes efectivos: dif * R^p y ajuste de la primera correccion
for clave, p in (("2p_y", 3), ("2p_Y", 4), ("2s_y", 2)):
    f = out["cruces"][clave]
    out["cruces"][clave + "_coef"] = [dict(R=x["R"], coef=x["dif"] * x["R"]**p) for x in f]
    print(clave, f"dif*R^{p}:", [f"{x['dif'] * x['R']**p:.4f}" for x in f])
out["t_total"] = time.time() - T0
c.guardar("02_disparo_cruces", out)
print(f"Tiempo total {out['t_total']:.0f} s")
