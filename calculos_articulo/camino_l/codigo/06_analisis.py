"""06_analisis.py -- analisis de los cruces de la integral de camino (2p y 2s): comparacion con el disparo, ley en R,
extrapolacion R -> infinito, intervalo para delta_c y prueba de artefacto. Solo lee JSON de resultados/ (mas unas
curvas del disparo para las figuras). Salida: resultados/06_analisis.json.

Extrapolacion en R (forma fijada con el disparo en 02, ANTES de mirar los cruces de la transferencia):
    delta*(R) = delta_c + a/R^p + b/R^(p+1),   p = 3 (2p, y), 4 (2p, Y), 2 (2s, y)
  "ajuste3": solucion exacta con los tres pares mayores disponibles (delta_c es combinacion lineal de los tres cruces);
  "rich2":   Richardson con los dos pares mayores y solo el termino R^-p.
  Barra de delta_c = sum_i |w_i| err_i (errores de los cruces, tratados como sistematicos: suma lineal)
                     + |ajuste3 - rich2| (extrapolacion) + termino de tabla.
REVISION (ver revision/informe.md): el desfase constante de +5e-11 de la energia es el CORTE DE LA BANDA de T en
7 sqrt(eps) (clcomun.deficit_banda): E sube def(h, eps)/eps; por la receta, +4.95e-11, sin ajuste. Un desfase constante
c de la energia corre el cruce en c * u, con u = [g(R) - g(2R)] / (dD/d delta) (g = 2R^3/(3A^2) o 2R^2/pi^2; la derivada
se toma del disparo). El termino de tabla de la barra es ahora
    receta, corrida:               |sum_i w_i c_banda u_i| + sum_i |w_i| |dE_K5| |u_i|
    receta_banda, corrida_banda:   sum_i |w_i| |dE_K5| |u_i|        (variantes con el corte de la banda restado)
(antes: max(K5, desfase de Coulomb 2p de E4 / S) para 2p y solo K5, convertido con la pendiente de R = 50, para 2s).
"""
import math, time
import numpy as np
import clcomun as c

T0 = time.time()
c.Tee("06_analisis")
D2 = c.cargar("02_disparo_cruces")
K = c.cargar("05_controles")
A2, S = c.A2_2P, c.S_2P
import json
COUL = json.load(open(c.E4 + "/resultados/45_transferencia_l1.json"))["resumen_a"]["coulomb_dif"]
out = dict(script="06_analisis.py", fecha=c.ahora(), delta_c=c.DC, desfase_coulomb_2p_E4=COUL,
           desfase_coulomb_en_delta=abs(COUL) / S)

# ------------------------------------------------------------------ predicciones para la onda p
aY = 9 * A2 / 5                       # Y(delta_c, R) = 1 + (9 A^2/5)/R + ...
b4 = 27 * A2**2 / (140 * S)           # cruce de Y: delta* - delta_c = b4/R^4
a3 = A2 / (4 * S)                     # cruce de y: delta* - delta_c = a3/R^3
um = D2["umbral"]["2p_Y"]
out["pred_2p"] = dict(aY=aY, b4=b4, a3=a3,
                      Y_menos_1_por_R=[dict(R=x["R"], valor=(x["valor"] - 1) * x["R"]) for x in um],
                      b4_medido_disparo=D2["cruces"]["2p_Y_coef"][-1]["coef"],
                      a3_medido_disparo=D2["cruces"]["2p_y_coef"][-1]["coef"])
print(f"2p: 9A^2/5 = {aY:.4f}; (Y-1)R del disparo: " + ", ".join(f"{x['valor']:.4f}" for x in out['pred_2p']['Y_menos_1_por_R'][-3:]))
print(f"    27A^4/(140S) = {b4:.4f} (disparo, par mayor: {out['pred_2p']['b4_medido_disparo']:.4f}); "
      f"A^2/(4S) = {a3:.4f} ({out['pred_2p']['a3_medido_disparo']:.4f})")
um = D2["umbral"]["2s_y"]
out["umbral_2s_y"] = um
PRED = {("2p", "y"): lambda R: a3 / R**3, ("2p", "Y"): lambda R: b4 / R**4,
        ("2s", "y"): lambda R: D2["constantes"]["alpha_y_2s"] / R**2 + D2["constantes"]["beta_y_2s"] / R**3}
POT = {("2p", "y"): 3, ("2p", "Y"): 4, ("2s", "y"): 2}

# ------------------------------------------------------------------ corte de la banda (revision)
out["banda"] = {}
for estado in ("2p", "2s"):
    l = c.ESTADOS[estado]["l"]
    dfc = {(h, e): c.deficit_banda(l, h, e) for h in c.HS for e in c.EPSS}
    off = c.combinar({k: v / k[1] for k, v in dfc.items()})["mejor"]
    out["banda"][estado] = dict(deficit={f"h{h:g}_eps{e:g}": v for (h, e), v in dfc.items()},
                                dE={f"h{h:g}_eps{e:g}": v / e for (h, e), v in dfc.items()}, desfase_receta=off)
    print(f"corte de la banda, {estado}: desfase predicho de la energia con la receta = {off:+.3e}")
OFFB = {k: v["desfase_receta"] for k, v in out["banda"].items()}

# ------------------------------------------------------------------ celdas
out["celdas"] = {}
for estado, Rs in (("2p", (25, 50, 100, 200, 400)), ("2s", (50, 100, 200, 400))):
    for R in Rs:
        if not c.existe(f"03_celdas_{estado}_R{R}"):
            continue
        C = c.cargar(f"03_celdas_{estado}_R{R}")["celdas"]
        v = list(C.values())
        out["celdas"][f"{estado}_R{R}"] = dict(
            n=len(v), compatibles_receta=sum(x["compatible"] for x in v),
            max_dif_sobre_err_receta=max(abs(x["dif"]) / x["err"] for x in v),
            max_dif_rel_receta=max(abs(x["dif"] / x["E_disparo"]) for x in v),
            max_dif_sobre_err_corrida=max(abs(x["corrida"]["dif"]) / x["corrida"]["err"] for x in v),
            compatibles_corrida_2err=sum(abs(x["corrida"]["dif"]) <= 2 * x["corrida"]["err"] for x in v),
            compatibles_receta_banda=sum(abs(x["dif"] - OFFB[estado]) <= 2 * x["err"] for x in v),
            compatibles_corrida_banda_2err=sum(abs(x["corrida"]["dif"] - OFFB[estado]) <= 2 * x["corrida"]["err"] for x in v),
            max_dif_abs_corrida_banda=max(abs(x["corrida"]["dif"] - OFFB[estado]) for x in v),
            max_dif_abs_corrida=max(abs(x["corrida"]["dif"]) for x in v),
            max_dif_rel_corrida=max(abs(x["corrida"]["dif"] / x["E_disparo"]) for x in v),
            pTrot_receta=[min(x["orden_trotter"] for x in v), max(x["orden_trotter"] for x in v)],
            pTrot_corrida=[min(x["corrida"]["orden_trotter"] for x in v), max(x["corrida"]["orden_trotter"] for x in v)],
            nodos_ok=all(n == c.ESTADOS[estado]["nivel"] for x in v for n in x["nodos"]),
            min_T=min(x["min_T"] for x in v), residuo_max=max(x["residuo_max"] for x in v),
            perron_min=min(x["perron_min"] for x in v) if estado == "2p" else None,
            tiempo_s=sum(x["t"] for x in v))
        z = out["celdas"][f"{estado}_R{R}"]
        print(f"celdas {estado} R={R}: {z['n']} celdas, compatibles (receta F3) {z['compatibles_receta']}, max |dif|/err "
              f"{z['max_dif_sobre_err_receta']:.2f}; pared corrida: max |dif| {z['max_dif_abs_corrida']:.1e} "
              f"(rel {z['max_dif_rel_corrida']:.1e}), dentro de 2 err {z['compatibles_corrida_2err']}; pTrot "
              f"{z['pTrot_receta'][0]:.2f}-{z['pTrot_receta'][1]:.2f} / {z['pTrot_corrida'][0]:.2f}-{z['pTrot_corrida'][1]:.2f}")


# desfase constante de la energia con la pared corrida (celdas ligadas, donde la pared no pesa): mediana
for estado, Rs in (("2p", (200, 400)), ("2s", (200, 400))):
    v = []
    for R in Rs:
        C = c.cargar(f"03_celdas_{estado}_R{R}")["celdas"]
        v += [x["corrida"]["dif"] for k, x in C.items() if float(k) < 0]
    out[f"desfase_E_{estado}"] = dict(mediana=float(np.median(v)), minimo=float(min(v)), maximo=float(max(v)), n=len(v),
                                      predicho_banda=OFFB[estado], mediana_menos_banda=float(np.median(v)) - OFFB[estado])
    print(f"desfase E(camino, pared corrida) - E(disparo), {estado}, R >= 200, delta < delta_c: mediana "
          f"{np.median(v):+.2e} (de {min(v):+.2e} a {max(v):+.2e}); Coulomb 2p de E4: {COUL:+.2e}")

# ------------------------------------------------------------------ cruces y extrapolacion
def pesos3(Rs, p):
    M = np.array([[1.0, R**-p, R**-(p + 1)] for R in Rs])
    return np.linalg.inv(M)[0]


def extrapolar(Rs, val, err, p, sesgo=None, tab=None):
    Rs, val, err = Rs[-3:], val[-3:], err[-3:]
    w = pesos3(Rs, p)
    e_banda = abs(float(w @ np.array(sesgo[-3:]))) if sesgo is not None else 0.0
    e_k5 = float(np.abs(w) @ np.array(tab[-3:])) if tab is not None else 0.0
    tabla = e_banda + e_k5
    fit = float(w @ np.array(val))
    f = 2.0**p
    rich = (f * val[-1] - val[-2]) / (f - 1)
    e_puntos = float(np.abs(w) @ np.array(err))
    e_ext = abs(fit - rich)
    return dict(pares=list(Rs), pesos=[float(x) for x in w], ajuste3=fit, rich2=float(rich), err_puntos=e_puntos,
                err_extrapolacion=e_ext, err_tabla=tabla, err_tabla_banda=e_banda, err_tabla_K5=e_k5,
                err=e_puntos + e_ext + tabla)


out["cruces"] = {}
for estado, var in (("2p", "y"), ("2p", "Y"), ("2s", "y")):
    nombre = f"04_cruces_{estado}_{var}"
    if not c.existe(nombre):
        continue
    P = c.cargar(nombre)["pares"]
    Rs = sorted(int(k) for k in P)
    dc = c.DC[estado]
    p = POT[(estado, var)]
    l_, nivel_ = c.ESTADOS[estado]["l"], c.ESTADOS[estado]["nivel"]
    fX = c.Y_de if var == "Y" else c.y_de
    dE_K5 = abs(K["K5"][estado]["dE"])
    dis = {x["R"]: x["cruce"] for x in D2["cruces"][f"{estado}_{var}"]}
    res = dict(pares=Rs, potencia=p, filas=[], desfase_banda_E=OFFB[estado], dE_K5=dE_K5)
    for R in Rs:
        x = P[str(R)]
        # corrimiento del cruce por unidad de desfase constante de la energia (derivada dD/d delta del disparo)
        dd = 1e-5
        Dd = lambda d: fX(c.disparo_caja(l_, d, R, nivel_), R) - fX(c.disparo_caja(l_, d, 2 * R, nivel_), 2 * R)
        uni = (fX(1.0, R) - fX(1.0, 2 * R)) / ((Dd(x["disparo"] + dd) - Dd(x["disparo"] - dd)) / (2 * dd))
        cb_ = OFFB[estado] * uni          # lo que hay que SUMAR al cruce de la integral de camino
        res["filas"].append(dict(
            unidad_desfase=uni, corr_banda=cb_, tabla_K5=dE_K5 * abs(uni),
            receta_banda=x["receta"]["cruce"] - dc + cb_, dif_receta_banda=x["receta"]["dif_disparo"] + cb_,
            comp_receta_banda=bool(abs(x["receta"]["dif_disparo"] + cb_) <= 2 * x["receta"]["err"]),
            corrida_banda=x["corrida"]["cruce"] - dc + cb_, dif_corrida_banda=x["corrida"]["dif_disparo"] + cb_,
            comp_corrida_banda=bool(abs(x["corrida"]["dif_disparo"] + cb_) <= 2 * x["corrida"]["err"]),
            R=R, disparo=x["disparo"] - dc, pred=PRED[(estado, var)](R),
            receta=x["receta"]["cruce"] - dc, err_receta=x["receta"]["err"], dif_receta=x["receta"]["dif_disparo"],
            comp_receta=x["receta"]["compatible"], pTrot_receta=x["receta"]["orden_trotter"],
            corrida=x["corrida"]["cruce"] - dc, err_corrida=x["corrida"]["err"], dif_corrida=x["corrida"]["dif_disparo"],
            comp_corrida=x["corrida"]["compatible"], pTrot_corrida=x["corrida"]["orden_trotter"],
            valor_cruce=x["crudo"]["h0.02_eps0.05"]["valor"], t=x["t"]))
    for met in ("receta", "corrida", "receta_banda", "corrida_banda", "disparo"):
        v = [f[met] for f in res["filas"]]
        res[f"exponente_local_{met}"] = [-math.log2(abs(v[i + 1] / v[i])) for i in range(len(v) - 1)]
        res[f"exponente_sin_referencia_{met}"] = [math.log2(abs((v[i] - v[i + 1]) / (v[i + 1] - v[i + 2])))
                                                  for i in range(len(v) - 2)]
        e = [f.get(f"err_{met.replace('_banda', '')}", 0.0) for f in res["filas"]]
        ex = extrapolar(Rs, [x + dc for x in v], e, p,
                        sesgo=[f["corr_banda"] for f in res["filas"]] if met in ("receta", "corrida") else None,
                        tab=[f["tabla_K5"] for f in res["filas"]] if met != "disparo" else None)
        ex["dif_ref"] = ex["ajuste3"] - dc
        ex["contiene_ref"] = bool(abs(ex["dif_ref"]) <= ex["err"])
        ex["intervalo"] = [ex["ajuste3"] - ex["err"], ex["ajuste3"] + ex["err"]]
        res[f"extrapolacion_{met}"] = ex
    # cruce del par mayor corregido con la ley predicha, sin ajuste
    f = res["filas"][-1]
    res["par_mayor_menos_prediccion"] = {m: dict(delta_c=f[m] - f["pred"] + dc, dif_ref=f[m] - f["pred"],
                                                 err=f.get(f"err_{m}", 0.0))
                                         for m in ("receta", "corrida", "disparo")}
    out["cruces"][f"{estado}_{var}"] = res
    print(f"\n{estado}, variable {var}, ley R^-{p}:")
    for f in res["filas"]:
        print(f"  ({f['R']},{2 * f['R']}): disparo {f['disparo']:+.6e} | receta F3 {f['receta']:+.6e} +- {f['err_receta']:.1e} "
              f"(comp {f['comp_receta']}) | pared corrida {f['corrida']:+.6e} +- {f['err_corrida']:.1e} (dif "
              f"{f['dif_corrida']:+.1e}, comp {f['comp_corrida']})")
    for met in ("receta", "corrida", "receta_banda", "corrida_banda", "disparo"):
        ex = res[f"extrapolacion_{met}"]
        print(f"  {met:8s}: exponentes locales {[round(x, 3) for x in res[f'exponente_local_{met}']]}; delta_c = "
              f"{ex['ajuste3']:.10f} +- {ex['err']:.1e} (puntos {ex['err_puntos']:.1e}, extrap. {ex['err_extrapolacion']:.1e}, "
              f"tabla {ex['err_tabla']:.1e}); dif con la referencia {ex['dif_ref']:+.1e}; la contiene: {ex['contiene_ref']}")

# ------------------------------------------------------------------ prueba de artefacto (2p)
art = dict(filas=[], nota="ligado de verdad si desplazamiento < 0")
C = {R: c.cargar(f"03_celdas_2p_R{R}")["celdas"] for R in (25, 50, 100) if c.existe(f"03_celdas_2p_R{R}")}
if len(C) == 3:
    for off in ("-5e-05", "-2e-05", "-1e-05", "1e-05", "2e-05", "5e-05", "0.0001", "0.0002"):
        fila = dict(desplazamiento=float(off), ligado_real=float(off) < 0, E={}, D={})
        for R in (25, 50, 100):
            x = C[R][off]
            fila["E"][str(R)] = dict(E=x["E_mejor"], err=x["err"], E_disparo=x["E_disparo"],
                                     signo=("+" if x["E_mejor"] - x["err"] > 0 else "-" if x["E_mejor"] + x["err"] < 0 else "0"))
        fila["criterio_signo_dice_ligado"] = bool(fila["E"]["100"]["signo"] == "-")
        for R in (25, 50):
            a, b = C[R][off], C[2 * R][off]
            for var, f in (("Y", c.Y_de), ("y", c.y_de)):
                Dv = f(a["E_mejor"], R) - f(b["E_mejor"], 2 * R)
                eD = f(a["err"], R) + f(b["err"], 2 * R)
                Dd = f(a["E_disparo"], R) - f(b["E_disparo"], 2 * R)
                fila["D"][f"{var}_{R}"] = dict(D=Dv, err=eD, D_disparo=Dd, significancia=abs(Dv) / eD,
                                               dice_ligado=bool(Dv > 0), acierta=bool((Dv > 0) == (float(off) < 0)))
        if "2p_Y" in out["cruces"]:
            for R in (25, 50):
                fc = [f for f in out["cruces"]["2p_Y"]["filas"] if f["R"] == R][0]
                corr, e = fc["receta"] - b4 / R**4, fc["err_receta"]
                o = float(off)
                ver = "ligado" if o < corr - e else "no ligado" if o > corr + e else "indeciso"
                fila["D"][f"Y_{R}"].update(cruce_corregido_menos_dc=corr, err_cruce=e, veredicto_corregido=ver,
                                           corregido_acierta=bool(ver == ("ligado" if o < 0 else "no ligado")))
                # REVISION: la ley 27A^4/(140 S R^4) es el primer termino de una serie; su resto no esta en la barra
                # del cruce. Estimacion a priori (sin disparo): termino principal por la correccion relativa
                # conocida de Y, (9A^2/5)/R. Residuo real (disparo) guardado para comparar.
                trunc = (b4 / R**4) * (aY / R)
                e2 = e + trunc
                ver2 = "ligado" if o < corr - e2 else "no ligado" if o > corr + e2 else "indeciso"
                fila["D"][f"Y_{R}"].update(truncamiento_estimado=trunc, residuo_truncamiento_disparo=fc["disparo"] - b4 / R**4,
                                           err_con_truncamiento=e2, veredicto_con_truncamiento=ver2,
                                           con_truncamiento_acierta=bool(ver2 == ("ligado" if o < 0 else "no ligado")),
                                           margen_veredicto_original=abs(o - (corr - e)) if ver == "indeciso" else None)
        art["filas"].append(fila)
        print(f"artefacto off={off:>7}: signo E(25,50,100) = {[fila['E'][str(R)]['signo'] for R in (25, 50, 100)]}; "
              + "; ".join(f"D_{k} = {v['D']:+.3f}+-{v['err']:.3f} ({'ligado' if v['dice_ligado'] else 'no ligado'}, "
                          f"{'bien' if v['acierta'] else 'MAL'}; corregido: {v.get('veredicto_corregido')})"
                          for k, v in fila["D"].items() if k.startswith("Y")))
    art["umbral_del_cruce_Y"] = {str(R): dict(cruce_menos_dc=[f for f in out["cruces"]["2p_Y"]["filas"] if f["R"] == R][0]["receta"],
                                              corregido=[f for f in out["cruces"]["2p_Y"]["filas"] if f["R"] == R][0]["receta"] - b4 / R**4)
                                 for R in (25, 50) if "2p_Y" in out["cruces"]}
    # REVISION: antes se usaba (1 + aY/60) fijo; ahora R_c se resuelve con el disparo (E(R_c) = 0) y se guarda tambien
    # la estimacion asintotica E = 3A^2/(2R^3)(1 + aY/R) - S|off| = 0 resuelta por punto fijo.
    from scipy.optimize import brentq as _bq
    art["Rc_signo"], art["Rc_signo_asintotico"] = {}, {}
    for off in ("-5e-05", "-2e-05", "-1e-05"):
        Rc = (3 * A2 / (2 * S * abs(float(off))))**(1 / 3)
        for _ in range(50):
            Rc = (3 * A2 * (1 + aY / Rc) / (2 * S * abs(float(off))))**(1 / 3)
        art["Rc_signo_asintotico"][off] = Rc
        art["Rc_signo"][off] = float(_bq(lambda R: c.disparo_caja(1, c.DC["2p"] + float(off), R, 0), 0.8 * Rc, 1.25 * Rc, xtol=1e-6))
out["artefacto_2p"] = art

# ------------------------------------------------------------------ curvas del disparo para las figuras
cur = {}
for estado, var, Rs, offs in (("2p", "Y", (25, 50, 100, 200), np.linspace(-6e-5, 2.6e-4, 33)),
                              ("2s", "y", (50, 100, 200, 400), np.linspace(-1.2e-3, 5e-3, 32))):
    l, nivel = c.ESTADOS[estado]["l"], c.ESTADOS[estado]["nivel"]
    f = c.Y_de if var == "Y" else c.y_de
    cur[estado] = dict(var=var, off=list(offs),
                       curvas={str(R): [f(c.disparo_caja(l, c.DC[estado] + o, R, nivel), R) for o in offs] for R in Rs})
out["curvas_disparo"] = cur
out["t_total"] = time.time() - T0
c.guardar("06_analisis", out)
print(f"\nTiempo {out['t_total']:.0f} s")
