"""C6: reproduce las dos ultimas columnas de la Tabla 3 para el 2p-Y y da el valor con la correccion 1/R."""
import json, numpy as np
K = json.load(open("01_umbral.json"))["1"]; A2, S = K["A2"], K["S"]
aY = 27 * A2**2 / (140 * S); g1 = 99 * A2 / 70
base = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/revision/resultados/"
out = {}
for est in ("1s", "2s", "2p", "3d"):
    d = json.load(open(base + f"r02_cruces_{est}.json"))
    out[est] = dict(pares=list(d["pares"].keys()), observables=sorted({k for v in d["pares"].values() for k in v}))
    print(est, "pares:", out[est]["pares"], "observables:", out[est]["observables"])
d = json.load(open(base + "r02_cruces_2p.json"))["pares"]
x = {int(k[1:]): float(v["Y"]["d"]) for k, v in d.items()}
print(f"exponente local = log2[d*(1600,3200)/d*(3200,6400)] = {np.log2(x[1600]/x[3200]):.4f}")
print(f"exponente local esperado con la correccion 1/R: 4 + g1/(2 R ln2) = {4 + g1/(2*1600*np.log(2)):.4f}")
m0 = x[3200] / (aY / 3200**4) - 1; m1 = x[3200] / (aY / 3200**4 * (1 + g1 / 3200)) - 1
print(f"medido/pred - 1 (par 3200/6400): solo termino dominante {m0:+.3e};  con [1 + 99A^2/(70R)]: {m1:+.2e}")
m1b = x[1600] / (aY / 1600**4 * (1 + g1 / 1600)) - 1
print(f"   idem par 1600/3200: {x[1600]/(aY/1600**4)-1:+.3e} -> {m1b:+.2e}")
out.update(exp_local=float(np.log2(x[1600] / x[3200])), med_dom=m0, med_nlo=m1, med_nlo_1600=m1b, g1=g1, alphaY=aY)
json.dump(out, open("06_tabla3.json", "w"), indent=1)
