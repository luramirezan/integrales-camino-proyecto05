"""r04_comparacion.py -- REVISION: compara los cruces y bordes de signo del autor (03_cruces_*, 04_analisis) con los
recalculados en precision arbitraria (r02_cruces_*), y rehace leyes de convergencia y extrapolaciones con los datos propios.
Todo se refiere al delta_c propio de 40 cifras (r01_constantes.json), asi que el "error real" de una extrapolacion es
simplemente el valor extrapolado de d = delta* - delta_c.
Predicciones con constantes propias (r01): ver informe.md, apartado de teoria.
Salida: revision/resultados/r04_comparacion.json
"""
import json, math
from mpmath import mp, mpf
mp.dps = 40
BASE = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/"
OUT = BASE + "revision/resultados/"
K = json.load(open(OUT + "r01_constantes.json"))["estados"]
AN = json.load(open(BASE + "resultados/04_analisis.json"))["estados"]
res = dict(script="r04_comparacion.py", estados={})
RS = [25, 50, 100, 200, 400, 800, 1600, 3200]
for st in ("1s", "2s", "2p", "3d"):
    k = K[st]; l = k["l"]
    dc = mpf(k["delta_c"])
    V = json.load(open(OUT + "r02_cruces_%s.json" % st))
    AU = json.load(open(BASE + "resultados/03_cruces_%s.json" % st))
    dca = mpf(AU["delta_c"])
    e = dict(l=l, delta_c_rev=k["delta_c"], delta_c_autor_menos_rev=float(dca - dc), delta_c_E4_menos_rev=float(mpf(AN[st]["delta_c_E4"]) - dc), cruces={})
    r_, c_, P_ = mpf(k["r"]), mpf(k["c"]), mpf(k["P"])
    if l >= 1:
        A2, S = mpf(k["A2"]), mpf(k["S"])
        q, s = mpf(2) ** (1 - 2 * l), mpf(2) ** (2 * l + 1)
        nu = mpf((2 * l + 1) ** 2) / ((2 * l - 1) * (2 * l + 3))
        C = (2 * l + 1) * A2 / 2
        pred = dict(alfa_y=(1 - q) * C / (3 * S), g_y=(4 - q) * nu * A2 / 3, alfa_Y=(1 - q) * nu * C * A2 / ((s - 1) * S),
                    gamma_Y=P_ * (2 * l + 1) * (s - 1) / (2 * r_ * s * (1 - q) * nu), alfa_signo=-C / S)
    else:
        pred = dict(alfa_y=mp.pi ** 2 * r_ / (16 * c_), beta_y=3 * mp.pi ** 2 * r_ ** 2 / (32 * c_), alfa_signo=-1 / c_)
    e["predicciones"] = {a: float(b) for a, b in pred.items()}
    for nb in (["y", "Y", "Pi"] if l >= 1 else ["y", "Pext"]):
        p = 2 if l == 0 else (4 * l if nb == "Y" else 2 * l + 1)
        if l == 0 or l == 1:
            p2 = p + 1
        else:
            p2 = p + 3 if nb == "y" else (p + 2 if nb == "Y" else None)
        filas = []
        for R in RS:
            x = V["pares"].get("R%d" % R, {}).get(nb)
            if not x or not x.get("ok"):
                filas.append(dict(R=R, ok=False, detalle=(x or {}).get("error", "no calculado"))); continue
            d = mpf(x["d"])
            f = dict(R=R, ok=True, d_rev=float(d), d_rev_txt=x["d"], residuo_en_d=x["residuo_en_d"])
            a = [q_ for q_ in AN[st]["cruces"][nb]["filas"] if q_["R"] == R] if nb in AN[st]["cruces"] else []
            if a and a[0]["ok"]:
                da = mpf(a[0]["d"]) + dca - dc
                f.update(d_autor=float(da), dif_abs=float(da - d), dif_rel=float(da / d - 1), barra_num_autor=a[0].get("barra_num"),
                         utilizable_autor=a[0].get("utilizable"))
                if a[0].get("barra_num"):
                    f["dif_sobre_barra_autor"] = abs(float(da - d)) / a[0]["barra_num"]
            if nb == "y":
                dom = pred["alfa_y"] / mpf(R) ** p
                nlo = dom * (1 + pred["g_y"] / mpf(R) ** (2 * l - 1)) if l >= 1 else dom + pred["beta_y"] / mpf(R) ** 3
                f.update(med_sobre_dom=float(d / dom), med_sobre_nlo=float(d / nlo))
            if nb == "Y":
                dom = pred["alfa_Y"] / mpf(R) ** p
                f.update(med_sobre_dom=float(d / dom))
                if l == 2:
                    f.update(med_sobre_nlo=float(d / (dom * (1 - pred["gamma_Y"] / mpf(R) ** 2))),
                             gamma_Y_medido=float(-(d / dom - 1) * R * R))
                else:
                    f.update(coef_1_sobre_R_medido=float((d / dom - 1) * R))
            f["_d"] = d
            filas.append(f)
        for i in range(len(filas) - 1):
            a, b = filas[i], filas[i + 1]
            if a["ok"] and b["ok"] and a["_d"] * b["_d"] > 0:
                a["cociente_sucesivo"] = float(a["_d"] / b["_d"])
                a["exponente_local"] = float(mp.log(a["_d"] / b["_d"], 2))
                a["_T1"] = (2 ** p * b["_d"] - a["_d"]) / (2 ** p - 1)
                a["richardson1_error_real"] = float(a["_T1"])
        if p2:
            for i in range(len(filas) - 2):
                if "_T1" in filas[i] and "_T1" in filas[i + 1]:
                    filas[i]["richardson2_error_real"] = float((2 ** p2 * filas[i + 1]["_T1"] - filas[i]["_T1"]) / (2 ** p2 - 1))
        for f in filas:
            f.pop("_d", None); f.pop("_T1", None)
        cmp_ = [f for f in filas if f.get("dif_abs") is not None]
        e["cruces"][nb] = dict(p=p, p2=p2, cociente_teorico=2 ** p, filas=filas,
                               max_dif_abs_con_autor=max(abs(f["dif_abs"]) for f in cmp_) if cmp_ else None,
                               max_dif_rel_con_autor_utilizables=max([abs(f["dif_rel"]) for f in cmp_ if f.get("utilizable_autor", True)] or [None]))
    sg = []
    for R in RS + [6400]:
        x = V["delta_cero"].get("R%d" % R)
        if not x or "d" not in x:
            continue
        d0 = mpf(x["d"])
        pr = pred["alfa_signo"] / mpf(R) ** (2 * l + 1) if l >= 1 else pred["alfa_signo"] / R
        f = dict(R=R, d0_rev=float(d0), cociente_con_dominante=float(d0 / pr), nodos_ok=x["ok"])
        a = AU["delta_cero"].get("R%d" % R)
        if a and "d" in a:
            f.update(d0_autor=a["d"], dif_abs=float(mpf(a["d"]) + dca - dc - d0))
        sg.append(f)
    e["signo"] = sg
    res["estados"][st] = e
    print("=====", st, "dc_autor - dc_rev = %.1e;  dc_E4 - dc_rev = %.1e" % (e["delta_c_autor_menos_rev"], e["delta_c_E4_menos_rev"]))
    for nb, x in e["cruces"].items():
        print(" cruce", nb, "p =", x["p"], " max|dif abs| con autor =", x["max_dif_abs_con_autor"])
        for f in x["filas"]:
            if f["ok"]:
                print("   R=%-5d d=%.6e dif_autor=%s coc=%s exp=%s med/dom=%s med/nlo=%s R1=%s R2=%s" % (
                    f["R"], f["d_rev"], ("%.1e" % f["dif_abs"]) if "dif_abs" in f else "-", ("%.3f" % f["cociente_sucesivo"]) if "cociente_sucesivo" in f else "-",
                    ("%.4f" % f["exponente_local"]) if "exponente_local" in f else "-", ("%.6f" % f["med_sobre_dom"]) if "med_sobre_dom" in f else "-",
                    ("%.7f" % f["med_sobre_nlo"]) if "med_sobre_nlo" in f else "-", ("%.1e" % f["richardson1_error_real"]) if "richardson1_error_real" in f else "-",
                    ("%.1e" % f["richardson2_error_real"]) if "richardson2_error_real" in f else "-"))
            else:
                print("   R=%-5d sin cruce:" % f["R"], f["detalle"])
    for f in sg:
        print("   signo R=%-5d d0=%.6e coc=%.6f dif_autor=%s" % (f["R"], f["d0_rev"], f["cociente_con_dominante"], ("%.1e" % f["dif_abs"]) if "dif_abs" in f else "-"))
json.dump(res, open(OUT + "r04_comparacion.json", "w"), indent=1)
