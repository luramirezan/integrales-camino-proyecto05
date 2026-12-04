"""r08_negativos.py -- REVISION: controles negativos del autor (05_artefacto.json, parte B) recalculados en precision
arbitraria: primer y ultimo delta de cada caso, R = 50, 100, 200, 400. Se comparan las energias y los signos de
y(2R) - y(R) y de R^{2l+1}E(2R) - R^{2l+1}E(R). Salida: revision/resultados/r08_negativos.json"""
import json, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rev_mp as r
from gmpy2 import mpfr
BASE = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/"
B = json.load(open(BASE + "resultados/05_artefacto.json"))["B"]
XL = {0: math.pi, 1: 4.493409457909064, 2: 5.763459196894550}
res = dict(script="r08_negativos.py", casos=[])
for nombre, b in B.items():
    l, g = b["l"], int(b["g"])
    for f in (b["filas"][0], b["filas"][-1]):
        E = {}
        for R in (50, 100, 200, 400):
            el = mpfr(XL[l] ** 2) / (2 * R * R)
            E[R] = r.nivel(l, mpfr(f["delta"]), R, 1, el, el / 4, g=g)
        difE = max(abs(float(mpfr(f["E"][str(R)]) / E[R] - 1)) for R in E)
        sy = [int(4 * E[2 * R] > E[R]) * 2 - 1 for R in (50, 100, 200)]
        sY = [int(2 ** (2 * l + 1) * E[2 * R] > E[R]) * 2 - 1 for R in (50, 100, 200)]
        sya = [int(math.copysign(1, f["dif_y"][str(R)])) for R in (50, 100, 200)]
        sYa = [int(math.copysign(1, f["dif_RpE"][str(R)])) for R in (50, 100, 200)]
        res["casos"].append(dict(caso=nombre, delta=f["delta"], max_dif_rel_E=difE, signos_dif_y=sy, signos_dif_Y=sY, iguales_al_autor=bool(sy == sya and sY == sYa),
                                 todos_E_positivos=all(e > 0 for e in E.values())))
        print(res["casos"][-1], flush=True)
res["max_dif_rel_E"] = max(x["max_dif_rel_E"] for x in res["casos"])
res["todos_iguales"] = all(x["iguales_al_autor"] for x in res["casos"])
json.dump(res, open(BASE + "revision/resultados/r08_negativos.json", "w"), indent=1)
