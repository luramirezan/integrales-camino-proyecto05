"""r05_verifica_nodos.py -- REVISION: comprueba, con el conteo de nodos propio (rev_mp.Nnod, signo en la pared incluido),
que cada nivel usado en los cruces de r02 es el n-esimo: N(E(1-1e-12)) = n-1 y N(E(1+1e-12)) = n en las dos cajas.
Salida: revision/resultados/r05_verifica_nodos.json"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rev_mp as r
from gmpy2 import mpfr
OUT = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/revision/resultados/"
K = json.load(open(OUT + "r01_constantes.json"))["estados"]
res = dict(script="r05_verifica_nodos.py", casos=[], total=0, correctos=0)
for st in ("1s", "2s", "2p", "3d"):
    l, n = K[st]["l"], K[st]["n"]; dc = mpfr(K[st]["delta_c"])
    V = json.load(open(OUT + "r02_cruces_%s.json" % st))
    for kR, fila in V["pares"].items():
        R = int(kR[1:])
        for nb, x in fila.items():
            if not x.get("ok"):
                continue
            d = mpfr(x["d"])
            for Rr, Es in ((R, x["E_R"]), (2 * R, x["E_2R"])):
                E = mpfr(Es); e = abs(E) * mpfr(10) ** -12
                na, nb_ = r.Nnod(l, dc + d, E - e, Rr)[0], r.Nnod(l, dc + d, E + e, Rr)[0]
                ok = (na == n - 1 and nb_ == n)
                res["total"] += 1; res["correctos"] += int(ok)
                if not ok:
                    res["casos"].append(dict(estado=st, par=kR, obs=nb, R=Rr, N_debajo=na, N_encima=nb_))
    print(st, res["total"], res["correctos"], flush=True)
json.dump(res, open(OUT + "r05_verifica_nodos.json", "w"), indent=1)
print(res["casos"])
