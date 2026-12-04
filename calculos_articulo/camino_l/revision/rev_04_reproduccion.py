"""rev_04_reproduccion.py -- REVISION: se vuelven a correr con el codigo del autor una celda y un cruce de la integral
de camino y se comparan con sus JSON (reproducibilidad), y se compara su E_disparo con el disparo de Taylor propio.
Salida: resultados/rev_04.json"""
import json, os, sys, time, importlib, math
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "codigo"))
import clcomun as c
import rev_taylor as rt
out = {}; t0 = time.time()
# 1) celdas
cel = []
for est, R, off in (("2p", 50, "0"), ("2p", 100, "-1e-05"), ("2s", 50, "0"), ("2s", 100, "0.0002")):
    J = c.cargar(f"03_celdas_{est}_R{R}")["celdas"][off]
    n = c.celda(est, c.DC[est] + float(off), R, verbose=False)
    cel.append(dict(estado=est, R=R, off=off, E_json=J["E_mejor"], E_nuevo=n["E_mejor"], dif=n["E_mejor"] - J["E_mejor"],
                    err_json=J["err"], err_nuevo=n["err"], corrida_dif=n["corrida"]["E"] - J["corrida"]["E"]))
    print(cel[-1], flush=True)
out["celdas"] = cel
# 2) E_disparo del autor frente a Taylor propio, todas las celdas de 2 cajas por estado
dis = []
for est, Rs in (("2p", (25, 100, 400)), ("2s", (50, 400))):
    l, nivel = c.ESTADOS[est]["l"], c.ESTADOS[est]["nivel"]
    for R in Rs:
        C = c.cargar(f"03_celdas_{est}_R{R}")["celdas"]
        mx, mxr = 0.0, 0.0
        for k, x in C.items():
            E = rt.nivel_caja(l, x["delta"], R, nivel, pista=x["E_disparo"])
            mx = max(mx, abs(E - x["E_disparo"])); mxr = max(mxr, abs(E / x["E_disparo"] - 1))
        dis.append(dict(estado=est, R=R, n=len(C), max_dif_abs=mx, max_dif_rel=mxr)); print(dis[-1], flush=True)
out["disparo_autor_vs_taylor"] = dis
# 3) un cruce completo (2p, Y, par 25-50)
cr = importlib.import_module("04_cruces_camino")
J = c.cargar("04_cruces_2p_Y")["pares"]["25"]
X = {}
for h in c.HS:
    for e in c.EPSS:
        X[(h, e)] = cr.cruce_tr("2p", "Y", 25, h, e, J["disparo"], abs(J["disparo"] - c.DC["2p"]))["cruce"]
cb = c.combinar(X)
out["cruce_2p_Y_25"] = dict(json=J["receta"]["cruce"], nuevo=cb["mejor"], dif=cb["mejor"] - J["receta"]["cruce"],
                            max_dif_crudos=max(abs(X[(h, e)] - J["crudo"][f"h{h:g}_eps{e:g}"]["cruce"]) for h in c.HS for e in c.EPSS))
print(out["cruce_2p_Y_25"])
out["t"] = time.time() - t0
json.dump(out, open(os.path.join(AQUI, "resultados", "rev_04.json"), "w"), indent=1)
