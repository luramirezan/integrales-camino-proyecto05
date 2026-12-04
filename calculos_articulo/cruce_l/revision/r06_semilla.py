"""r06_semilla.py -- REVISION: independencia de la semilla. r02 arranca la secante en el valor del autor; aqui se repiten
8 cruces arrancando en la prediccion teorica dominante (constantes propias) por 0.7 y 1.3, y con los niveles aislados
desde cero por conteo de nodos. Debe dar la misma raiz. Salida: revision/resultados/r06_semilla.json"""
import json, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rev_mp as r
from gmpy2 import mpfr
OUT = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/revision/resultados/"
K = json.load(open(OUT + "r01_constantes.json"))["estados"]
XL = {0: math.pi / 2, 1: 4.493409457909064, 2: 5.763459196894550}
res = dict(script="r06_semilla.py", casos=[])
for st, nb, R in (("2p", "y", 100), ("2p", "Y", 200), ("2p", "Y", 1600), ("3d", "y", 200), ("3d", "Y", 400), ("3d", "Y", 1600), ("2s", "y", 400), ("1s", "y", 100)):
    k = K[st]; l, n = k["l"], k["n"]; dc = mpfr(k["delta_c"])
    if l >= 1:
        A2, S = mpfr(k["A2"]), mpfr(k["S"]); q = mpfr(2) ** (1 - 2 * l); s = mpfr(2) ** (2 * l + 1)
        nu = mpfr((2 * l + 1) ** 2) / ((2 * l - 1) * (2 * l + 3)); C = (2 * l + 1) * A2 / 2
        seed = (1 - q) * C / (3 * S) / mpfr(R) ** (2 * l + 1) if nb == "y" else (1 - q) * nu * C * A2 / ((s - 1) * S) / mpfr(R) ** (4 * l)
    else:
        seed = mpfr(math.pi ** 2) * mpfr(k["r"]) / (16 * mpfr(k["c"])) / mpfr(R) ** 2
    p = 2 if nb == "y" else 2 * l + 1
    memo = {}

    def niv(d, Rr):
        if (d, Rr) not in memo:
            el = mpfr(XL[l] ** 2) / (2 * Rr * Rr)
            memo[(d, Rr)] = r.nivel(l, dc + d, Rr, n, el / 2, el / 2)      # sin usar ninguna energia previa
        return memo[(d, Rr)]
    g = lambda d: mpfr(R) ** p * niv(d, R) - mpfr(2 * R) ** p * niv(d, 2 * R)
    d = r.secante(g, seed * mpfr("0.7"), seed * mpfr("1.3"), tolrel=mpfr(10) ** -20)
    ref = mpfr(json.load(open(OUT + "r02_cruces_%s.json" % st))["pares"]["R%d" % R][nb]["d"])
    res["casos"].append(dict(estado=st, obs=nb, R=R, semilla="{0:.6e}".format(seed), d="{0:.25e}".format(d), d_r02="{0:.25e}".format(ref), dif_rel=float(d / ref - 1)))
    print(res["casos"][-1], flush=True)
res["max_dif_rel"] = max(abs(x["dif_rel"]) for x in res["casos"])
json.dump(res, open(OUT + "r06_semilla.json", "w"), indent=1)
