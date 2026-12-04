"""(1) l=2: gamma_Y medido con mis cruces y con los de precision arbitraria del proyecto.
(2) Prueba de artefacto en onda p (camino_l/06_analisis.json): veredictos con la barra del codigo (9A^2/5R),
con la correccion correcta (99A^2/70R) y aplicando la correccion 1/R en vez de ponerla en la barra."""
import json, numpy as np
K = json.load(open("01_umbral.json")); out = {}
# ---------- (1) 3d
k = K["2"]; A2, S = k["A2"], k["S"]; alphaY = 125 * A2**2 / (1488 * S)
print(f"3d: alpha_Y = 125 A^4/(1488 S) = {alphaY:.5e}")
mios = {f["R"]: f for f in json.load(open("02_cruces_l2_50_1600.json"))["filas"]}
d = json.load(open("/mnt/project-files/articulo_final_v2/calculos/cruce_l/revision/resultados/r02_cruces_3d.json"))
out["3d"] = []
print("   R     desv (mio)     desv (mp proyecto)   -desv*R^2 (mp)   potencia local (mp)")
prev = None
for kk, v in d["pares"].items():
    R = float(kk[1:]); 
    if "Y" not in v or not v["Y"].get("ok"): continue
    dv = float(v["Y"]["d"]) / (alphaY / R**8) - 1
    m = mios.get(R, {}).get("desv_rel", float("nan"))
    pot = np.log2(prev / dv) if prev and prev * dv > 0 else float("nan")
    print(f" {R:6.0f}  {m:+.5e}   {dv:+.5e}   {-dv*R*R:10.1f}   {pot:6.3f}")
    out["3d"].append(dict(R=R, desv_mio=m, desv_mp=dv, gammaY_local=-dv * R * R, potencia=pot)); prev = dv
# extrapolacion de gamma_Y: gamma(R) = gamma + b/R  (pares mayores con R^2*desv fiable)
g = [(o["R"], o["gammaY_local"]) for o in out["3d"] if 400 <= o["R"] <= 3200]
for (R1, g1), (R2, g2) in zip(g[:-1], g[1:]):
    print(f"   gamma_Y extrapolado con {R1:.0f},{R2:.0f} (resto 1/R): {2*g2-g1:.1f}")
out["3d_gamma_extrap"] = 2 * g[-1][1] - g[-2][1]
# ---------- (2) artefacto onda p
k = K["1"]; A2, S = k["A2"], k["S"]; b4 = 27 * A2**2 / (140 * S)
aY, g1 = 9 * A2 / 5, 99 * A2 / 70
A = json.load(open("/mnt/project-files/articulo_final_v2/calculos/camino_l/resultados/06_analisis.json"))
mp = json.load(open("/mnt/project-files/articulo_final_v2/calculos/cruce_l/revision/resultados/r02_cruces_2p.json"))
filas = A["artefacto_2p"]["filas"]
def ver(o, c, e): return "ligado" if o < c - e else "no ligado" if o > c + e else "indeciso"
res = {}
for R in (25, 50):
    fc = [f for f in A["cruces"]["2p_Y"]["filas"] if f["R"] == R][0]
    cruce, e = fc["receta"], fc["err_receta"]           # cruce de la integral de camino menos delta_c, y su barra
    lead = b4 / R**4; real = float(mp["pares"][f"R{R}"]["Y"]["d"])
    var = {
     "A_codigo: corrige lider, barra+lider*9A2/(5R)": (cruce - lead, e + lead * aY / R),
     "B: corrige lider, barra+lider*99A2/(70R)": (cruce - lead, e + lead * g1 / R),
     "C: corrige lider*(1+99A2/70R), barra+lider*(99A2/70R)^2": (cruce - lead * (1 + g1 / R), e + lead * (g1 / R)**2),
     "D: sin resto en la barra (solo receta)": (cruce - lead, e)}
    print(f"\npar ({R},{2*R}): cruce camino - dc = {cruce:.4e} +- {e:.1e}; lider {lead:.4e}; cruce exacto (mp) {real:.4e}; "
          f"resto real del lider {real-lead:.3e}; estimado codigo {lead*aY/R:.3e}; con 99/70: {lead*g1/R:.3e}; "
          f"resto real tras 1/R: {real-lead*(1+g1/R):+.3e}; estimado (g1/R)^2: {lead*(g1/R)**2:.3e}")
    res[R] = dict(cruce=cruce, err=e, lider=lead, exacto=real, resto_real=real - lead, est_codigo=lead * aY / R, est_9970=lead * g1 / R,
                  resto_tras_1R=real - lead * (1 + g1 / R), variantes={})
    for nom, (c, ee) in var.items():
        vs = [ver(f["desplazamiento"], c, ee) for f in filas]
        ok = sum(v == ("ligado" if f["desplazamiento"] < 0 else "no ligado") for v, f in zip(vs, filas))
        mal = sum(v != "indeciso" and v != ("ligado" if f["desplazamiento"] < 0 else "no ligado") for v, f in zip(vs, filas))
        cubre = abs(c) <= ee    # el cruce corregido debe ser compatible con 0 (=delta_c) dentro de la barra
        print(f"   {nom:58s}: corregido {c:+.3e} +- {ee:.2e}  aciertos {ok}/8, erroneos {mal}, indecisos {8-ok-mal}; dc dentro de la barra: {cubre}")
        res[R]["variantes"][nom] = dict(corregido=c, barra=ee, aciertos=ok, erroneos=mal, indecisos=8 - ok - mal, dc_dentro=bool(cubre))
out["artefacto"] = res
out["desplazamientos"] = [f["desplazamiento"] for f in filas]
json.dump(out, open("04_l2_y_artefacto.json", "w"), indent=1)
