"""Coeficiente de la primera correccion del cruce de Y (l=1): prediccion analitica 99 A^2/70 frente a
(a) mis cruces en doble precision y (b) los cruces en precision arbitraria de la revision del proyecto (solo lectura)."""
import json, numpy as np
from fractions import Fraction as F
# --- derivacion (ver informe): caja exacta fuera del alcance  K(E) = k^3 y1(x)/j1(x) = -(3/R^3)(1 + 3x^2/5 + beta x^4 + ...)
# serie de x^3 y1/j1 = -3 (cos x + x sin x)/( (3/x^3)(sin x - x cos x) )
import sympy as sp
x, e, w, Y = sp.symbols("x e w Y")
ser = sp.series((sp.cos(x) + x * sp.sin(x)) / (3 * (sp.sin(x) - x * sp.cos(x)) / x**3), x, 0, 8).removeO()
b2, b4, b6 = [sp.nsimplify(ser.coeff(x, n)) for n in (2, 4, 6)]
print("serie: 1 +", b2, "x^2 +", b4, "x^4 +", b6, "x^6")
# con K = c d + r E (r=-2/A^2, c=2S/A^2), E = 3A^2 Y/(2R^3), x^2 = 3 e Y, e = A^2/R, w = -2 S d R^3/(3A^2):
#   w + Y = 1 + b2 (3eY) + b4 (3eY)^2 + ...
def Ysol(ee, ww, orden=3):
    y = 1 - ww
    for _ in range(orden + 2):
        y = sp.expand(sp.series(1 - ww + b2 * 3 * ee * y + b4 * (3 * ee * y)**2 + b6 * (3 * ee * y)**3, e, 0, orden + 1).removeO())
    return y
# cruce: Y(e,w) = Y(e/2, 8w), con w = e (w1 + w2 e)
w1, w2 = sp.symbols("w1 w2")
ww = e * w1 + e**2 * w2
dif = sp.expand(Ysol(e, ww) - Ysol(e / 2, 8 * ww))
s1 = sp.solve(dif.coeff(e, 1), w1)[0]
s2 = sp.solve(dif.coeff(e, 2).subs(w1, s1), w2)[0]
print("w* = e*(", s1, ") * (1 + e*(", sp.nsimplify(s2 / s1), ") + O(e^2))")
g1_sobre_A2 = sp.nsimplify(s2 / s1)
K = json.load(open("01_umbral.json"))["1"]; A2, S = K["A2"], K["S"]
g1 = float(g1_sobre_A2) * A2
alphaY = 27 * A2**2 / (140 * S)
print(f"alpha_Y = 27A^4/(140S) = {alphaY:.4f};  g1 = (99/70) A^2 = {g1:.4f}")
out = dict(g1_sobre_A2=str(g1_sobre_A2), g1=g1, alphaY=alphaY, mis_cruces=[], revision_mp=[])
print("\n(a) mis cruces (doble precision):  R, desv, desv*R, (desv - g1/R)*R^2")
for f in json.load(open("02_cruces_l1_25_6400.json"))["filas"]:
    R, dv = f["R"], f["desv_rel"]
    print(f"  {R:6.0f} {dv:+.5e} {dv*R:8.4f} {(dv-g1/R)*R*R:+9.2f}" + ("   (piso de doble precision)" if R >= 3200 else ""))
    out["mis_cruces"].append(dict(R=R, desv=dv, desvR=dv * R, resto_R2=(dv - g1 / R) * R * R))
# potencia local de la correccion
fl = [f for f in json.load(open("02_cruces_l1_25_6400.json"))["filas"] if 100 <= f["R"] <= 1600]
pot = [np.log2(a["desv_rel"] / b["desv_rel"]) for a, b in zip(fl[:-1], fl[1:])]
print("  potencia local de la desviacion (R=100..1600):", np.round(pot, 4)); out["potencia_local"] = pot
print("\n(b) cruces de la revision del proyecto en precision arbitraria (r02_cruces_2p.json)")
d = json.load(open("/mnt/project-files/articulo_final_v2/calculos/cruce_l/revision/resultados/r02_cruces_2p.json"))
print("  R, desv = d*/(alphaY/R^4) - 1, desv*R, (desv - g1/R)*R^2   [alphaY con MIS A^2 y S]")
for k, v in d["pares"].items():
    R = float(k[1:]); dv = float(v["Y"]["d"]) / (alphaY / R**4) - 1
    print(f"  {R:6.0f} {dv:+.6e} {dv*R:8.4f} {(dv-g1/R)*R*R:+9.2f}")
    out["revision_mp"].append(dict(R=R, d=float(v["Y"]["d"]), desv=dv, desvR=dv * R, resto_R2=(dv - g1 / R) * R * R))
mp_ = out["revision_mp"]; mm = {m["R"]: m for m in mp_}
for f in out["mis_cruces"]:
    if f["R"] in mm: f["mio_sobre_mp_menos_1"] = (1 + f["desv"]) / (1 + mm[f["R"]]["desv"]) - 1
print("  mis cruces / mp - 1:", {int(f["R"]): f"{f.get('mio_sobre_mp_menos_1', float('nan')):+.1e}" for f in out["mis_cruces"]})
json.dump(out, open("03_coef_l1.json", "w"), indent=1)
