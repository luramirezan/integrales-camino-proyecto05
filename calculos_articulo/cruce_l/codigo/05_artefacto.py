"""05_artefacto.py [parte] -- prueba de artefacto y controles negativos del criterio de cruce para l >= 1 y 2s.

Parte A (clasificacion; criterios fijados antes de correr, ver controles.md):
  para 2p, 3d y 2s se toman delta = delta_c (1 -/+ eps), eps = 1e-2, 1e-3, 1e-4, 1e-5, 1e-6 (ligado debil / no ligado)
  y cajas R = 25 ... 800 (pares (R, 2R)). Veredictos:
    signo:   "ligado" si E(2R) < 0   (criterio de una sola caja, la mayor del par);
    y:       "ligado" si y(2R) < y(R)            (y = 2R^2E/pi^2);
    Y:       "ligado" si Y(2R) < Y(R)            (Y ~ R^{2l+1} E; solo l >= 1);
    Pi:      "ligado" si Pi(2R) < Pi(R)          (Pi = R^{2l-1} P_ext; l >= 1);   rho/P_ext para l = 0.
Parte B (controles negativos): Yukawa repulsivo (g = -1) y Yukawa atractivo con delta >= 2 delta_c:
  las diferencias Y(2R) - Y(R) e y(2R) - y(R) no deben cambiar de signo en todo el barrido (ningun cruce).
Salida: resultados/05_artefacto.json (incremental).   ~4 min.
"""
import math, sys, time
import numpy as np
import cl_comun as c

T0 = time.time()
K = c.cargar("01_constantes")["estados"]
try:
    out = c.cargar("05_artefacto")
except Exception:
    out = dict(script="05_artefacto.py", A={}, B={})
out["fecha"] = c.ahora()
partes = sys.argv[1:] or ["A2p", "A3d", "A2s", "B"]
RS = [25, 50, 100, 200, 400, 800, 1600]
EPS = [1e-2, 1e-3, 1e-4, 1e-5, 1e-6]

for st in ("2p", "3d", "2s"):
    if "A" + st not in partes:
        continue
    l, n = c.ESTADOS[st]["l"], c.ESTADOS[st]["n"]
    cons = K[st]
    dc = cons["delta_c"]
    res = {}
    for eps in EPS:
        for lado, sg in (("ligado", -1), ("no_ligado", +1)):
            d = sg * eps * dc
            niv = {}
            for R in RS:
                Eg, w = c.E_guess_l(l, n, dc + d, R, cons)
                x = c.nivel(l, dc + d, R, n, Eg, w)
                niv[R] = x
            filas = []
            for R in RS[:-1]:
                a, b = niv[R], niv[2 * R]
                v = dict(R=R, E_R=a["E"], E_2R=b["E"], signo="ligado" if b["E"] < 0 else "no_ligado",
                         signo_R="ligado" if a["E"] < 0 else "no_ligado",
                         y="ligado" if 4 * b["E"] < a["E"] else "no_ligado")
                if l >= 1:
                    v["Y"] = "ligado" if 2**(2 * l + 1) * b["E"] < a["E"] else "no_ligado"
                    v["Pi"] = "ligado" if 2**(2 * l - 1) * b["P_ext"] < a["P_ext"] else "no_ligado"
                else:
                    v["rho"] = "ligado" if b["r_sobre_R"] < a["r_sobre_R"] else "no_ligado"
                    v["Pext"] = "ligado" if b["P_ext"] < a["P_ext"] else "no_ligado"
                v["P_ext_R"], v["P_ext_2R"] = a["P_ext"], b["P_ext"]
                filas.append(v)
            res[f"eps{eps:g}_{lado}"] = dict(eps=eps, lado=lado, delta=dc + d, filas=filas)
            print(st, eps, lado, [(f["R"], f["signo"][0], f["y"][0], f.get("Y", "-")[0], f.get("Pi", f.get("rho"))[0]) for f in filas], flush=True)
    # radio minimo (caja menor del par) a partir del cual cada criterio acierta y sigue acertando
    resumen = {}
    for eps in EPS:
        for lado in ("ligado", "no_ligado"):
            fl = res[f"eps{eps:g}_{lado}"]["filas"]
            fila = {}
            for crit in ("signo", "y", "Y", "Pi", "rho", "Pext"):
                if crit not in fl[0]:
                    continue
                ok = [f[crit] == lado for f in fl]
                Rmin = None
                for i in range(len(fl)):
                    if all(ok[i:]):
                        Rmin = fl[i]["R"] if crit != "signo" else 2 * fl[i]["R"]
                        break
                fila[crit] = Rmin        # para "signo": radio de la unica caja usada; para cruces: caja menor del par
            resumen[f"eps{eps:g}_{lado}"] = fila
    out["A"][st] = dict(casos=res, R_min_correcto=resumen)
    out["tiempo_s"] = time.time() - T0
    c.guardar("05_artefacto", out)

if "B" in partes:
    B = {}
    for nombre, l, g, deltas in (
            ("repulsivo_l1", 1, -1.0, [0.05, 0.1, 0.15, 0.22, 0.3, 0.5, 1.0]),
            ("repulsivo_l2", 2, -1.0, [0.05, 0.0913, 0.15, 0.3, 0.5, 1.0]),
            ("repulsivo_l0", 0, -1.0, [0.1, 0.31, 0.6, 1.19, 2.0]),
            ("atractivo_lejos_l1", 1, 1.0, [K["2p"]["delta_c"] * f for f in (2, 3, 5, 10)]),
            ("atractivo_lejos_l2", 2, 1.0, [K["3d"]["delta_c"] * f for f in (2, 3, 5, 10)])):
        filas = []
        for dl in deltas:
            E = {}
            for R in (50, 100, 200, 400):
                Eg = c.X_L[l]**2 / (2 * R * R)
                E[R] = c.nivel(l, dl, R, 1, Eg, 0.05 * Eg, g=g, obs=False)["E"]
            f = dict(delta=dl, E={str(R): E[R] for R in E})
            f["y"] = {str(R): 2 * R * R * E[R] / math.pi**2 for R in E}
            f["dif_y"] = {str(R): 2 * (4 * R * R * E[2 * R] - R * R * E[R]) / math.pi**2 for R in (50, 100, 200)}
            f["dif_RpE"] = {str(R): (2 * R)**(2 * l + 1) * E[2 * R] - R**(2 * l + 1) * E[R] for R in (50, 100, 200)}
            filas.append(f)
        sy = {R: sorted(set(int(np.sign(f["dif_y"][R])) for f in filas)) for R in ("50", "100", "200")}
        sY = {R: sorted(set(int(np.sign(f["dif_RpE"][R])) for f in filas)) for R in ("50", "100", "200")}
        B[nombre] = dict(l=l, g=g, filas=filas, signos_dif_y=sy, signos_dif_Y=sY,
                         y_min=min(min(f["y"].values()) for f in filas), y_max=max(max(f["y"].values()) for f in filas),
                         sin_cruce_y=all(len(v) == 1 for v in sy.values()), sin_cruce_Y=all(len(v) == 1 for v in sY.values()),
                         todos_E_positivos=all(e > 0 for f in filas for e in f["E"].values()))
        print(nombre, "signos dif y", sy, "signos dif Y", sY, "y en", B[nombre]["y_min"], B[nombre]["y_max"], flush=True)
    out["B"] = B
out["tiempo_s"] = time.time() - T0
c.guardar("05_artefacto", out)
print("fin", time.time() - T0)
