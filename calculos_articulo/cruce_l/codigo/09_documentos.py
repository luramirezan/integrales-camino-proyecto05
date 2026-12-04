"""09_documentos.py -- escribe ../teoria.md (a partir de teoria_plantilla.md), ../tablas.md y ../LEEME.md con TODAS las
cifras leidas de resultados/*.json (ninguna cifra se escribe a mano)."""
import os, math
import cl_comun as c

K = c.cargar("01_constantes")["estados"]
ANr = c.cargar("04_analisis")
AN = ANr["estados"]
AR = c.cargar("05_artefacto")
FD = c.cargar("06_fd")
CT = c.cargar("08_controles")
lib = ANr["modo_libre"]


def e(x, n=3):
    return f"{x:.{n}e}"


# ------------------------------------------------------------------ teoria.md
t = open(os.path.join(c.AQUI, "teoria_plantilla.md")).read()
filas = []
for st in ("1s", "2s", "2p", "3d"):
    k = K[st]
    if k["l"] == 0:
        filas.append(f"| {st} | {k['delta_c']:.13f} | — | Σ = {k['Sigma']:.6f} | r_e = {k['r']:.6f} | — | {k['c']:.6f} | {k['rel_c']:+.1e} |")
    else:
        filas.append(f"| {st} | {k['delta_c']:.13f} | {k['A2']:.6g} | S = {k['S']:.6f} | {k['r']:.6e} | {k['rel_r']:+.1e} | {k['c']:.6e} | {k['rel_c']:+.1e} |")
t = t.replace("CONSTANTES", "\n".join(filas))
t = t.replace("Y_MESETA_1", f"{K['2p']['y_meseta']:.4f}").replace("Y_MESETA_2", f"{K['3d']['y_meseta']:.4f}")
t = t.replace("KAPPA2", f"{K['3d']['cola']['kappa']:.6f}")
# [revision] correccion R^-2 del cruce de Y (l = 2) y exponentes medidos en precision arbitraria
_rv = {f["R"]: f for f in AN["3d"]["cruces"]["Y"]["revision_mp"]["filas"]}
t = t.replace("GAMMA_Y_2", f"{K['3d']['gamma_Y']:.5g}")
t = t.replace("PCT_400", f"{-100 * K['3d']['gamma_Y'] / 400**2:+.1f} %").replace("PCT_800", f"{-100 * K['3d']['gamma_Y'] / 800**2:+.2f} %")
t = t.replace("EXP_Y_3D_AUTOR", f"{[f for f in AN['3d']['cruces']['Y']['filas'] if f['R'] == 200][0]['exponente_local']:.2f}")
t = t.replace("EXP_Y_3D", ", ".join(f"{_rv[R]['exponente_local']:.3f}" for R in (400, 800, 1600)))
t = t.replace("NLO_Y_3D", f"{_rv[800]['med_sobre_nlo'] - 1:+.1e}")
t = t.replace("FACTOR_PI_1", f"{K['2p']['cola']['factor_Pi']:.4f}").replace("FACTOR_PI_2", f"{K['3d']['cola']['factor_Pi']:.4f}")
t = t.replace("(RHO_LIBRE y PEXT_LIBRE abajo)", f"(⟨r⟩/R = {lib['1']['rho']:.4f} y P_ext = {lib['1']['P_ext']:.4f} para ℓ = 1; {lib['2']['rho']:.4f} y {lib['2']['P_ext']:.4f} para ℓ = 2; 1/2 y 1/2 para ℓ = 0)")
tp = ["| estado | α_y | g_y | α_Y | α_Π | κ_ℓA² (punto fijo de Π) | α del signo | ν_ℓA² |", "|---|---|---|---|---|---|---|---|"]
for st in ("2p", "3d"):
    k = K[st]
    tp.append(f"| {st} | {k['alfa_y']:.6g} | {k['g_y']:.6g} | {k['alfa_Y']:.6g} | {k['alfa_Pi']:.6g} | {k['Pi_fijo']:.6g} | {k['alfa_signo']:.6g} | {k['g_Y_umbral']:.6g} |")
tp += ["", "(δ* − δ_c = α_y R^{−(2ℓ+1)}(1 + g_y R^{−(2ℓ−1)}), α_Y R^{−4ℓ}, α_Π R^{−(2ℓ+1)}; δ₀ − δ_c = α_signo R^{−(2ℓ+1)}.)", "",
       "| estado | r_e | c | α_y = π²r_e/(16c) | β_y = 3π²r_e²/(32c) | α_ρ |", "|---|---|---|---|---|---|"]
for st in ("1s", "2s"):
    k = K[st]
    tp.append(f"| {st} | {k['r_e']:.6f} | {k['c']:.6f} | {k['alfa_y']:.5f} | {k['beta_y']:.4f} | {k['alfa_rho']:.4f} |")
t = t.replace("TABLA_PRED", "\n".join(tp))
t = t.replace("ℓ = 2: α_Y = (125/288)·(7/31)… = (1 − 1/8)(25/21)(5)A⁴/(62 S) = 125A⁴/(1488 S),", "ℓ = 2: α_Y = (7/8)(25/21)(5)A⁴/(62 S) = 125A⁴/(1488 S),")
t = t.replace("(la corrección relativa del segundo término es 6r_e/(4R)… = β/α = 3r_e/(2R))", "(la corrección relativa del segundo término es β_y/(α_yR) = 3r_e/(2R))")
t += "\n## 9. Comparación con lo medido\n\nLas tablas de cruces medidos frente a estas predicciones están en `tablas.md` (generado de `resultados/04_analisis.json`) y los controles en `controles.md`.\n"
open(os.path.join(c.BASE, "teoria.md"), "w").write(t)

# ------------------------------------------------------------------ tablas.md
L = ["# Tablas de resultados (generadas por `codigo/09_documentos.py` de `resultados/04_analisis.json`, `05_artefacto.json`, `06_fd.json`)", "",
     "d* = δ*(R, 2R) − δ_c(energía cero). «dom» = término dominante predicho; «nlo» = con la primera corrección; «modelo» = modelo ERE completo. "
     "«barra» = |d*(rtol 1e-13) − d*(rtol 1e-12)|. Un par es utilizable si barra ≤ 1 % de |d*|.", ""]
for st in ("1s", "2s", "2p", "3d"):
    for nb, res in AN[st]["cruces"].items():
        L += [f"## {st}: cruce de {nb} (exponente teórico {res['p_teorico']}, cociente {res['cociente_teorico']})", "",
              "| par | d* medido | barra | med/dom | med/nlo | modelo/med − 1 | cociente sucesivo | exponente local | valor en el cruce | utilizable |", "|---|---|---|---|---|---|---|---|---|---|"]
        for f in res["filas"]:
            if not f["ok"]:
                L.append(f"| {f['R']}/{2*f['R']} | sin cruce | | | | | | | | |"); continue
            g = lambda k, fmt: (format(f[k], fmt) if f.get(k) is not None else "—")
            L.append(f"| {f['R']}/{2*f['R']} | {f['d']:+.6e} | {g('barra_num', '.1e')} | {g('cociente_medido_sobre_dom', '.5f')} | {g('cociente_medido_sobre_nlo', '.5f')} | "
                     f"{g('dif_modelo_rel', '+.1e')} | {g('cociente_sucesivo', '.3f')} | {g('exponente_local', '.3f')} | {f['valor']:.6g} | {'sí' if f.get('utilizable', True) else 'no'} |")
        for clave, txt in (("extrapolacion", "Richardson de un paso"), ("extrapolacion2", "Richardson de dos pasos")):
            if clave in res:
                x = res[clave]
                L.append(f"\n{txt}: δ_c = {x['delta_c']:.16f} ± {x['barra']:.1e} (diferencia con el δ_c de 40 cifras de la revisión: {x['dif_con_ref40']:+.1e}; con E4, 13 cifras: {x['dif_con_E4']:+.1e}).")
        rv = res.get("revision_mp")
        if rv:        # [revision]
            g2 = lambda f, k, fmt: (format(f[k], fmt) if f.get(k) is not None else "—")
            L += ["", f"Recalculado en la revisión con precisión arbitraria (d* referido al δ_c de 40 cifras; «error real» = valor extrapolado de d*, que debería ser 0):", "",
                  "| par | d* (revisión) | autor − revisión | med/dom | med/nlo | cociente sucesivo | exponente local | error real Richardson 1 paso | 2 pasos |", "|---|---|---|---|---|---|---|---|---|"]
            for f in rv["filas"]:
                L.append(f"| {f['R']}/{2*f['R']} | {f['d_rev']:+.6e} | {g2(f, 'dif_abs', '+.1e')} | {g2(f, 'med_sobre_dom', '.6f')} | {g2(f, 'med_sobre_nlo', '.7f')} | "
                         f"{g2(f, 'cociente_sucesivo', '.3f')} | {g2(f, 'exponente_local', '.4f')} | {g2(f, 'richardson1_error_real', '+.1e')} | {g2(f, 'richardson2_error_real', '+.1e')} |")
        L.append("")
    L += [f"## {st}: borde del criterio de signo, d₀(R) = δ₀(R) − δ_c", "", "| R | d₀ | término dominante | cociente |", "|---|---|---|---|"]
    for s in AN[st]["signo"]:
        L.append(f"| {s['R']} | {s['d']:+.6e} | {s['pred_dom']:+.6e} | {s['cociente']:.5f} |")
    iv = AN[st]["intervalo_sin_extrapolar"]
    L += ["", f"Intervalo sin extrapolar: δ₀(3200) = {iv['inferior']:.13f} < δ_c < δ*_{iv['variable']}({iv['R_par']}) = {iv['superior']:.13f}; ancho {iv['ancho']:.1e}.", "",
          f"## {st}: ventana de δ mal clasificada usando cajas de hasta 2R", "", "| caja mayor 2R | signo |δ₀(2R) − δ_c| | " + " | ".join(f"cruce de {nb}" for nb in AN[st]["cruces"]) + " |",
          "|---|---|" + "---|" * len(AN[st]["cruces"])]
    for v in AN[st]["ventanas"]:
        L.append(f"| {v['R_mayor']} | {v['ventana_signo']:.3e} | " + " | ".join((f"{v['ventana_' + nb]:.3e}" if v['ventana_' + nb] is not None else "—") for nb in AN[st]["cruces"]) + " |")
    L += ["", f"## {st}: valores en δ_c", ""]
    um = AN[st]["umbral_en_cajas"]
    cols = list(um[0].keys())
    L += ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for f in um:
        L.append("| " + " | ".join((f"{f[k]:.6g}" if isinstance(f[k], float) else str(f[k])) for k in cols) + " |")
    L.append("")
L += ["## Prueba de artefacto: caja menor R del par (R, 2R) a partir de la cual cada criterio acierta y sigue acertando", "",
      "Para «signo» es el radio de la única caja usada. «—» = no acierta de forma estable con cajas de hasta 1600. ε = |δ − δ_c|/δ_c.", ""]
for st in ("2p", "3d", "2s"):
    rm = AR["A"][st]["R_min_correcto"]
    crit = list(next(iter(rm.values())).keys())
    L += [f"### {st}", "", "| ε | lado | " + " | ".join(crit) + " |", "|---|---|" + "---|" * len(crit)]
    for k, v in rm.items():
        eps, lado = k.replace("eps", "").split("_", 1)
        L.append(f"| {eps} | {lado.replace('_', ' ')} | " + " | ".join(str(v[x]) if v[x] is not None else "—" for x in crit) + " |")
    L.append("")
L += ["## Controles negativos", "", "| caso | signos de Y(2R) − Y(R) (pares 50, 100, 200) | signos de y(2R) − y(R) | intervalo de y | E > 0 siempre |", "|---|---|---|---|---|"]
for nombre, b in AR["B"].items():
    L.append(f"| {nombre} | {b['signos_dif_Y']} | {b['signos_dif_y']} | [{b['y_min']:.4f}, {b['y_max']:.4f}] | {b['todos_E_positivos']} |")
L += ["", "## Diferencias finitas frente a disparo", "", "| estado | R | d | E disparo | E FD (Richardson) | diferencia |", "|---|---|---|---|---|---|"]
for x in FD["niveles"]:
    L.append(f"| {x['estado']} | {x['R']} | {x['d']:+g} | {x['E_disparo']:+.12e} | {x['E_fd']:+.12e} | {x['dif']:+.1e} |")
L += ["", "| estado | cruce de y 50/100, disparo | FD | diferencia |", "|---|---|---|---|"]
for st, x in FD["cruces"].items():
    L.append(f"| {st} | {x['d_disparo']:+.9e} | {x['d_fd']:+.9e} | {x['dif']:+.1e} |")
open(os.path.join(c.BASE, "tablas.md"), "w").write("\n".join(L) + "\n")

# ------------------------------------------------------------------ cifras clave para LEEME
def fila(st, nb, R):
    return [f for f in AN[st]["cruces"][nb]["filas"] if f["R"] == R][0]


cl = {}
for st in ("1s", "2s", "2p", "3d"):
    d = dict(delta_c=K[st]["delta_c"])
    for nb, res in AN[st]["cruces"].items():
        d[nb] = dict(ex1=res.get("extrapolacion"), ex2=res.get("extrapolacion2"), pend=res.get("pendiente_loglog_ultimos"), Rfit=res.get("R_ajuste"))
    d["intervalo"] = AN[st]["intervalo_sin_extrapolar"]
    cl[st] = d
c.guardar("09_cifras_clave", dict(script="09_documentos.py", fecha=c.ahora(), estados=cl))
print("teoria.md y tablas.md escritos")
for st in cl:
    for nb in AN[st]["cruces"]:
        print(st, nb, "pendiente log-log", cl[st][nb]["pend"], cl[st][nb]["Rfit"])
