"""r03_niveles.py -- REVISION: niveles de caja y P_ext del autor (02_rejilla_*, 05_artefacto) frente al integrador de
Taylor en precision arbitraria, con el MISMO delta en doble precision que uso el autor (delta = float(dc + d)).
Muestra fijada antes de comparar: rejilla R = 25, 200, 1600 y d = -4e-3, -1e-5, 0, 1e-5, 2e-2 (4 estados); las celdas
de 3d con nodo espurio (control C15-3d); artefacto eps = 1e-4 y 1e-6, ambos lados, pares 50/100 y 800/1600.
Salida: revision/resultados/r03_niveles.json
"""
import json, sys, os, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rev_mp as r
from gmpy2 import mpfr
BASE = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/"
OUT = BASE + "revision/resultados/"
EST = {"1s": (0, 1), "2s": (0, 2), "2p": (1, 1), "3d": (2, 1)}
XL = {0: math.pi, 1: 4.493409457909064, 2: 5.763459196894550}
res = dict(script="r03_niveles.py", rejilla=[], artefacto=[])
T0 = time.time()


def mide(l, n, delta, R, con_pext=True):
    """nivel n por conteo de nodos SIN usar la energia del autor: arranque en el modo libre y biseccion."""
    el = mpfr(XL[l] ** 2 if l else math.pi ** 2 / 4) / (2 * R * R)
    E = r.nivel(l, mpfr(delta), R, n, el / 2, el / 2)
    nn = r.Nnod(l, mpfr(delta), E * (1 - mpfr(10) ** -25) if E > 0 else E * (1 + mpfr(10) ** -25), R)[0]
    pe = None
    if con_pext:
        (m, t), _ = r.norma_parcial(l, mpfr(delta), E, [mpfr(R) / 2, R])
        pe = float(1 - m / t)
    return E, nn, pe


for st, (l, n) in EST.items():
    G = json.load(open(BASE + "resultados/02_rejilla_%s.json" % st))
    claves = ["R%d_d%g" % (R, d) for R in (25, 200, 1600) for d in (-4e-3, -1e-5, 0.0, 1e-5, 2e-2)]
    claves += [k for k, x in G["celdas"].items() if x["nodos"] != n - 1 and k not in claves]
    for k in claves:
        x = G["celdas"][k]
        R = int(k.split("_")[0][1:]); d = float(k.split("_d")[1])
        E, nn, pe = mide(l, n, G["delta_c"] + d, R)
        res["rejilla"].append(dict(estado=st, celda=k, E_autor=x["E"], E_rev="{0:.25e}".format(E), dif_E=float(mpfr(x["E"]) - E),
                                   dif_rel_E=float(mpfr(x["E"]) / E - 1), nodos_rev_bajo_E=nn, nodos_autor=x["nodos"],
                                   P_ext_autor=x["P_ext"], P_ext_rev=pe, dif_P_ext=x["P_ext"] - pe))
        print(st, k, res["rejilla"][-1], f"{time.time()-T0:.0f}s", flush=True)
    json.dump(res, open(OUT + "r03_niveles.json", "w"), indent=1)
AR = json.load(open(BASE + "resultados/05_artefacto.json"))["A"]
for st in ("2p", "3d", "2s"):
    l, n = EST[st]
    for eps in ("0.0001", "1e-06"):
        for lado in ("ligado", "no_ligado"):
            cs = AR[st]["casos"]["eps%s_%s" % (eps, lado)]
            for R in (50, 800):
                f = [q for q in cs["filas"] if q["R"] == R][0]
                Ea, _, pa = mide(l, n, cs["delta"], R)
                Eb, _, pb = mide(l, n, cs["delta"], 2 * R)
                v = dict(signo="ligado" if Eb < 0 else "no_ligado", y="ligado" if 4 * Eb < Ea else "no_ligado")
                if l >= 1:
                    v["Y"] = "ligado" if 2 ** (2 * l + 1) * Eb < Ea else "no_ligado"
                    v["Pi"] = "ligado" if 2 ** (2 * l - 1) * pb < pa else "no_ligado"
                else:
                    v["Pext"] = "ligado" if pb < pa else "no_ligado"
                iguales = all(v[k] == f[k] for k in v)
                res["artefacto"].append(dict(estado=st, eps=eps, lado=lado, R=R, veredictos_rev=v, veredictos_autor={k: f[k] for k in v},
                                             iguales=iguales, dif_rel_E_R=float(mpfr(f["E_R"]) / Ea - 1), dif_rel_E_2R=float(mpfr(f["E_2R"]) / Eb - 1),
                                             dif_P_ext_R=f["P_ext_R"] - pa, dif_P_ext_2R=f["P_ext_2R"] - pb))
                print(st, eps, lado, R, res["artefacto"][-1], f"{time.time()-T0:.0f}s", flush=True)
    json.dump(res, open(OUT + "r03_niveles.json", "w"), indent=1)
res["tiempo_s"] = time.time() - T0
json.dump(res, open(OUT + "r03_niveles.json", "w"), indent=1)
print("fin")
