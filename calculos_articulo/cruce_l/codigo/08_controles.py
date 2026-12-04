"""08_controles.py -- tabla de controles (control, criterio, resultado, pasa/no pasa) -> ../controles.md y
resultados/08_controles.json. Lee solo los JSON de resultados/. Los criterios estan escritos aqui; la columna
"fijado" dice si el umbral numerico se fijo antes de ver el resultado ("antes") o despues de una primera corrida
exploratoria del 2p ("despues": se dice para no presentar como prediccion lo que ya se habia visto).
"""
import json, math, os
import cl_comun as c

K = c.cargar("01_constantes")["estados"]
AN = c.cargar("04_analisis")["estados"]
AR = c.cargar("05_artefacto")
FD = c.cargar("06_fd")
filas = []


def add(cid, texto, criterio, resultado, pasa, fijado="antes"):
    # los cruces de 2p, 3d y 2s (03_cruces) se vieron antes de escribir esta tabla: sus tolerancias son posteriores
    if cid.startswith(("C6", "C7", "C9", "C10-2p")):
        fijado = "despues"
    filas.append(dict(id=cid, control=texto, criterio=criterio, resultado=resultado, pasa=bool(pasa), fijado=fijado))


def fila(st, nb, R):
    return [f for f in AN[st]["cruces"][nb]["filas"] if f["R"] == R][0]


# ---- constantes
for st in K:
    add(f"C1-{st}", f"δ_c({st}) por energía cero (código propio) frente a E4", "|dif| ≤ 1e-12", f"{K[st]['dif_E4']:+.1e}", abs(K[st]["dif_E4"]) <= 1e-12)
for st in ("2p", "3d"):
    add(f"C2-{st}", f"r_ℓ medido del corrimiento de fase frente a −2[(2ℓ−1)!!]²/A² ({st})", "|rel| ≤ 1e-8", f"{K[st]['rel_r']:+.1e}", abs(K[st]["rel_r"]) <= 1e-8)
for st in K:
    add(f"C3-{st}", f"c = dK(0)/dδ frente a −r_ℓS (ℓ ≥ 1) o 2Σ (ℓ = 0) ({st})", "|rel| ≤ 1e-6", f"{K[st]['rel_c']:+.1e}", abs(K[st]["rel_c"]) <= 1e-6)
try:
    e2 = json.load(open(os.path.join(c.E2, "resultados", "02_disparo.json")))["umbral"]["r_e"]
    add("C4", "r_e(1s) propio (pendiente de K(E)) frente a E2 (integral de Bethe)", "|dif| ≤ 1e-4", f"{K['1s']['r_e']:.6f} frente a {e2:.6f}", abs(K["1s"]["r_e"] - e2) <= 1e-4)
    e2c = json.load(open(os.path.join(c.E2, "resultados", "05_cruces.json")))["fuentes"]["disparo"]["y"]["pares"]
    difs = []
    for p in e2c:
        f = fila("1s", "y", p["R"]) if p["R"] in (50, 100, 200, 400, 800, 1600) else None
        if f and f["ok"]:
            difs.append(abs(K["1s"]["delta_c"] + f["d"] - p["delta"]))
    add("C5", "cruces de y del 1s (raíz directa) frente a los de E2 (interpolados), pares 50/100 a 1600/3200", "máx |dif| ≤ 1e-9", f"máx {max(difs):.1e} en {len(difs)} pares", max(difs) <= 1e-9)
except Exception as ex:
    add("C4-C5", "comparación con E2", "leer JSON de E2", f"no se pudo: {ex}", False)

# ---- ley de convergencia
for st, nb, Rr in (("2s", "y", 800), ("2p", "y", 800), ("3d", "y", 400), ("2p", "Y", 400), ("3d", "Y", 200), ("2p", "Pi", 800), ("3d", "Pi", 400),
                   ("2s", "rho", 800), ("1s", "y", 800)):
    f = fila(st, nb, Rr); p = AN[st]["cruces"][nb]["p_teorico"]
    ex = f.get("exponente_local", float("nan"))
    add(f"C6-{st}-{nb}", f"exponente local del cruce de {nb} ({st}) entre los pares {Rr}/{2*Rr} y {2*Rr}/{4*Rr}", f"|exp − {p}| ≤ 0.1",
        f"{ex:.3f} (cociente {f.get('cociente_sucesivo', float('nan')):.2f}, teórico {2**p})", abs(ex - p) <= 0.1,
        "despues" if (st, nb) in (("2p", "y"), ("2p", "Y"), ("2p", "Pi")) else "antes")
for st, Rr in (("2p", 200), ("2p", 1600), ("3d", 200), ("3d", 800)):
    f = fila(st, "y", Rr)
    add(f"C7-{st}-y-R{Rr}", f"cruce de y ({st}, par {Rr}/{2*Rr}) frente a α_y R^-(2ℓ+1)(1 + g_y/R^(2ℓ−1)), sin parámetros libres", "|med/pred − 1| ≤ 1 %",
        f"{f['cociente_medido_sobre_nlo'] - 1:+.2e}", abs(f["cociente_medido_sobre_nlo"] - 1) <= 0.01, "despues" if st == "2p" else "antes")
for st, Rr in (("2p", 400), ("2p", 1600), ("3d", 200), ("3d", 400)):
    f = fila(st, "Y", Rr)
    add(f"C7-{st}-Y-R{Rr}", f"cruce de Y ({st}, par {Rr}/{2*Rr}) frente a α_Y R^-4ℓ", "|med/pred − 1| ≤ 5 % (2p), 15 % (3d)",
        f"{f['cociente_medido_sobre_dom'] - 1:+.2e}", abs(f["cociente_medido_sobre_dom"] - 1) <= (0.05 if st == "2p" else 0.15), "despues" if st == "2p" else "antes")
for st, Rr in (("2p", 1600), ("3d", 800)):
    f = fila(st, "Pi", Rr)
    add(f"C7-{st}-Pi-R{Rr}", f"cruce de Π ({st}, par {Rr}/{2*Rr}) frente a α_Π R^-(2ℓ+1)", "|med/pred − 1| ≤ 5 %",
        f"{f['cociente_medido_sobre_dom'] - 1:+.2e}", abs(f["cociente_medido_sobre_dom"] - 1) <= 0.05, "despues" if st == "2p" else "antes")
for st, Rr in (("2s", 400), ("2s", 1600)):
    f = fila(st, "y", Rr)
    add(f"C7-{st}-y-R{Rr}", f"cruce de y (2s, par {Rr}/{2*Rr}) frente a π²r_e/(16cR²) + 3π²r_e²/(32cR³) con r_e y c de δ_c(2s)", "|med/pred − 1| ≤ 1 %",
        f"{f['cociente_medido_sobre_nlo'] - 1:+.2e}", abs(f["cociente_medido_sobre_nlo"] - 1) <= 0.01)
for st, nb in (("2s", "y"), ("2p", "y"), ("2p", "Y"), ("3d", "y"), ("3d", "Y")):
    ff = [f for f in AN[st]["cruces"][nb]["filas"] if f["ok"] and f["R"] >= 200 and f.get("utilizable", True) and f.get("pred_modelo")]
    mx = max(abs(f["dif_modelo_rel"]) for f in ff) if ff else float("nan")
    add(f"C8-{st}-{nb}", f"modelo ERE completo (K con c, c₂, r, r′, P) frente al cruce medido de {nb} ({st}), pares utilizables con R ≥ 200", "máx |rel| ≤ 1e-3",
        f"máx {mx:.1e} en {len(ff)} pares", mx <= 1e-3)
# ---- puntos fijos
f = fila("2s", "y", 1600); ypred = 0.25 + 3 * K["2s"]["r_e"] / (8 * 1600)
ymed = 2 * f["valor"] / math.pi**2
add("C9-2s-y", "valor de y en el cruce 1600/3200 del 2s frente a 1/4 + 3r_e/(8R)", "|dif| ≤ 2e-4", f"{ymed:.6f} frente a {ypred:.6f}", abs(ymed - ypred) <= 2e-4)
f = fila("2s", "rho", 1600)
add("C9-2s-rho", "⟨r⟩/R en su cruce 1600/3200 (2s) frente a 1/2 − 2/π²", "|dif| ≤ 0.01", f"{f['valor']:.5f} frente a {K['2s']['rho_fijo']:.5f}", abs(f["valor"] - K["2s"]["rho_fijo"]) <= 0.01)
f = fila("2s", "Pext", 1600)
add("C9-2s-Pext", "P_ext en su cruce 1600/3200 (2s) frente a 1/2 − 1/π", "|dif| ≤ 0.01", f"{f['valor']:.5f} frente a {K['2s']['Pext_fijo']:.5f}", abs(f["valor"] - K["2s"]["Pext_fijo"]) <= 0.01)
for st in ("2p", "3d"):
    l = K[st]["l"]
    u = [x for x in AN[st]["umbral_en_cajas"] if x["R"] == 800][0]
    add(f"C10-{st}-Y", f"Y(δ_c, R = 800) frente a 1 + ν_ℓA²/R^(2ℓ−1) ({st})", "|dif| ≤ 1e-3", f"{u['Y']:.6f} frente a {u['Y_pred']:.6f}", abs(u["Y"] - u["Y_pred"]) <= 1e-3)
    add(f"C10-{st}-Pi", f"Π(δ_c, R = 800)/(κ_ℓA²) frente a 1 + g_Π/R^(2ℓ−1) ({st})", "|dif| ≤ 2e-3", f"{u['Pi_sobre_fijo']:.6f} frente a {u['Pi_pred_rel']:.6f}",
        abs(u["Pi_sobre_fijo"] - u["Pi_pred_rel"]) <= 2e-3)
    add(f"C10-{st}-meseta", f"y por encima del umbral (d = 0.02, R = 800) frente a (x_ℓ/π)² ({st})", "|rel| ≤ 1 %", f"{u['y_meseta']:.5f} frente a {K[st]['y_meseta']:.5f}",
        abs(u["y_meseta"] / K[st]["y_meseta"] - 1) <= 0.01)
    f = fila(st, "y", 800)
    Yc = 2 * f["valor"] / ((2 * l + 1) * K[st]["A2"]) * 800**(2 * l - 1)
    add(f"C10-{st}-Ycruce", f"Y en el cruce de y (par 800/1600) frente a 1 + (1 − q)/3 ({st})", "|rel| ≤ 2 %", f"{Yc:.5f} frente a {K[st]['Y_en_cruce_y']:.5f}", abs(Yc / K[st]["Y_en_cruce_y"] - 1) <= 0.02)
# ---- signo
for st in ("2p", "3d", "2s"):
    s = [x for x in AN[st]["signo"] if x["R"] == 800][0]
    add(f"C11-{st}", f"borde del signo δ₀(800) − δ_c frente al término dominante ({st})", "|coc − 1| ≤ 2 % (ℓ ≥ 1), 5 % (ℓ = 0)", f"cociente {s['cociente']:.5f}",
        abs(s["cociente"] - 1) <= (0.05 if st == "2s" else 0.02))
# ---- extrapolacion e intervalos
for st in ("1s", "2s", "2p", "3d"):
    mejor = "y" if K[st]["l"] == 0 else "Y"
    for nb in dict.fromkeys(["y", mejor]):
        for clave, txt in (("extrapolacion", "Richardson de un paso"), ("extrapolacion2", "Richardson de dos pasos")):
            x = AN[st]["cruces"][nb].get(clave)
            if x:
                # [revision] la referencia de E4 tiene 13 cifras (redondeo de hasta 5e-14); el control se hace contra el delta_c de
                # 40 cifras de revision/resultados/r01_constantes.json. La diferencia con E4 se sigue informando.
                add(f"C12-{st}-{nb}-{clave[-1] if clave[-1] == '2' else '1'}", f"δ_c({st}) extrapolado de los cruces de {nb} ({txt}, exponentes teóricos) frente al δ_c de 40 cifras de la revisión", "|dif| ≤ barra propia",
                    f"{x['delta_c']:.16f} ± {x['barra']:.1e} (dif {x['dif_con_ref40']:+.1e}; con E4, que tiene 13 cifras, {x['dif_con_E4']:+.1e})", x["dentro_de_la_barra_ref40"])
    iv = AN[st].get("intervalo_sin_extrapolar")
    if iv:
        add(f"C13-{st}", f"intervalo sin extrapolar δ₀(3200) < δ_c < δ*({iv['R_par']}) de {iv['variable']} ({st})", "contiene la referencia de E4", f"[{iv['inferior']:.13f}, {iv['superior']:.13f}], ancho {iv['ancho']:.1e}", iv["contiene_E4"])
# ---- barra numerica
for st, nb, Rr, tol in (("2p", "y", 1600, 1e-12), ("3d", "y", 800, 1e-12), ("2s", "y", 1600, 1e-11), ("2p", "Y", 800, 1e-12)):
    f = fila(st, nb, Rr)
    bn = f.get("barra_num", float("nan"))
    add(f"C14-{st}-{nb}", f"cruce de {nb} ({st}, par {Rr}/{2*Rr}): rtol 1e-13 frente a 1e-12", f"|dif| ≤ {tol:g}", f"{bn:.1e} (cruce {f['d']:.3e})", bn <= tol)
# ---- nodos
for st in ("1s", "2s", "2p", "3d"):
    G = c.cargar(f"02_rejilla_{st}")
    mal = [k for k, x in G["celdas"].items() if x["nodos"] != c.ESTADOS[st]["n"] - 1]
    add(f"C15-{st}", f"número de nodos interiores del nivel en las {len(G['celdas'])} celdas de la rejilla ({st})", f"= {c.ESTADOS[st]['n'] - 1} en todas", f"{len(mal)} celdas distintas", len(mal) == 0)
# ---- FD
mx = max(abs(x["dif"]) for x in FD["niveles"])
add("C16", "niveles: disparo con exterior exacto frente a diferencias finitas con Richardson (12 casos: 2s, 2p, 3d; R = 50, 100; d = ±1e-3)", "máx |dif| ≤ 1e-8", f"máx {mx:.1e}", mx <= 1e-8)
for st, x in FD["cruces"].items():
    add(f"C17-{st}", f"cruce de y del par 50/100 ({st}): diferencias finitas frente a disparo", "|dif| ≤ 1e-6", f"{x['dif']:+.1e} (cruce {x['d_disparo']:.4e})", abs(x["dif"]) <= 1e-6)
# ---- artefacto
for st in ("2p", "3d"):
    cs = AR["A"][st]["casos"]
    for lado in ("ligado", "no_ligado"):
        f = [q for q in cs[f"eps0.0001_{lado}"]["filas"] if q["R"] == 50][0]
        add(f"C18-{st}-{lado}-Y", f"{st}, δ = δ_c(1 {'−' if lado == 'ligado' else '+'} 1e-4), cajas 50 y 100: veredicto del cruce de Y", f"= {lado}", f["Y"], f["Y"] == lado)
        if lado == "ligado":
            add(f"C18-{st}-signo", f"{st}, mismo δ ligado: el signo de E en R = 100 falla (predicho: ventana del signo > 1e-4 δ_c)", "E(100) > 0 (veredicto de signo equivocado)",
                f"E(100) = {f['E_2R']:+.2e}", f["E_2R"] > 0)
        else:
            add(f"C18-{st}-y", f"{st}, δ no ligado, cajas 50 y 100: el cruce de y lo clasifica mal (predicho para 2p: ventana de y > 1e-4 δ_c; 3d: no predicho)", "informativo", f["y"], True)
f = [q for q in AR["A"]["2s"]["casos"]["eps0.001_ligado"]["filas"] if q["R"] == 200][0]
add("C18-2s", "2s, δ = δ_c(1 − 1e-3), cajas 200 y 400: veredicto del cruce de y, y signo de E(400)", "y: ligado; E(400) > 0", f"y: {f['y']}; E(400) = {f['E_2R']:+.2e}", f["y"] == "ligado" and f["E_2R"] > 0)
for nombre, b in AR["B"].items():
    add(f"C19-{nombre}", f"control negativo {nombre}: Y(2R) − Y(R) e y(2R) − y(R) sin cambio de signo en todo el barrido (ℓ = 0: solo y)",
        "ningún cruce; E > 0 siempre", f"signos dif Y {b['signos_dif_Y']}; dif y {b['signos_dif_y']}; y en [{b['y_min']:.3f}, {b['y_max']:.3f}]",
        b["sin_cruce_y"] and (b["sin_cruce_Y"] or b["l"] == 0) and b["todos_E_positivos"])

# ---- [revision] controles de la revision independiente (integrador de Taylor en precision arbitraria, revision/rev_mp.py).
# Sus tolerancias se escribieron despues de ver los resultados: "despues".
for st in ("1s", "2s", "2p", "3d"):
    add(f"C20-{st}", f"δ_c({st}) por energía cero (doble precisión) frente al de 40 cifras de la revisión", "|dif| ≤ 2e-15",
        f"{AN[st]['dif_energia_cero_ref40']:+.1e} (E4, 13 cifras: {AN[st]['dif_E4_ref40']:+.1e})", abs(AN[st]["dif_energia_cero_ref40"]) <= 2e-15, "despues")
    for nb, res in AN[st]["cruces"].items():
        rv = res.get("revision_mp")
        if not rv:
            continue
        ff = [f for f in rv["filas"] if f.get("dif_abs") is not None]
        peor = max(ff, key=lambda f: abs(f["dif_abs"]) / max(3 * (f["barra_num_autor"] or 0.0), 2e-15))
        add(f"C21-{st}-{nb}", f"cruces de {nb} ({st}), {len(ff)} pares: disparo en doble precisión frente a precisión arbitraria", "|dif| ≤ máx(3 × barra numérica, 2e-15) en todos",
            f"máx |dif| {rv['max_dif_abs_con_autor']:.1e}; peor caso par {peor['R']}/{2*peor['R']}: {peor['dif_abs']:+.1e} (barra {peor['barra_num_autor']:.1e})",
            all(abs(f["dif_abs"]) <= max(3 * (f["barra_num_autor"] or 0.0), 2e-15) for f in ff), "despues")
rv = {f["R"]: f for f in AN["3d"]["cruces"]["Y"]["revision_mp"]["filas"]}
add("C22-3d-Y-exp", "exponente local del cruce de Y (3d) en precisión arbitraria entre los pares 800/1600 y 1600/3200 (y entre 1600/3200 y 3200/6400)", "|exp − 8| ≤ 0.1",
    f"{rv[800]['exponente_local']:.4f} y {rv[1600]['exponente_local']:.4f} (cocientes {rv[800]['cociente_sucesivo']:.2f} y {rv[1600]['cociente_sucesivo']:.2f}, teórico 256)",
    abs(rv[800]["exponente_local"] - 8) <= 0.1 and abs(rv[1600]["exponente_local"] - 8) <= 0.1, "despues")
add("C22-3d-Y-nlo", "cruce de Y (3d, par 800/1600, precisión arbitraria) frente a α_Y R⁻⁸(1 − γ_Y/R²), sin parámetros libres", "|med/pred − 1| ≤ 1e-3",
    f"{rv[800]['med_sobre_nlo'] - 1:+.1e} (solo término dominante: {rv[800]['med_sobre_dom'] - 1:+.1e})", abs(rv[800]["med_sobre_nlo"] - 1) <= 1e-3, "despues")
rv = {f["R"]: f for f in AN["2p"]["cruces"]["Y"]["revision_mp"]["filas"]}
add("C22-2p-Y-exp", "exponente local del cruce de Y (2p) en precisión arbitraria entre los pares 1600/3200 y 3200/6400", "|exp − 4| ≤ 0.02",
    f"{rv[1600]['exponente_local']:.4f} (cociente {rv[1600]['cociente_sucesivo']:.3f}, teórico 16)", abs(rv[1600]["exponente_local"] - 4) <= 0.02, "despues")
try:
    NV = json.load(open(os.path.join(c.BASE, "revision", "resultados", "r03_niveles.json")))
    mE = max(abs(x["dif_E"]) for x in NV["rejilla"]); mP = max(abs(x["dif_P_ext"]) for x in NV["rejilla"])
    add("C23-niveles", f"niveles de la rejilla ({len(NV['rejilla'])} celdas de los 4 estados, R = 25, 200, 1600): disparo frente a precisión arbitraria, con el nivel aislado de forma independiente", "máx |dif E| ≤ 1e-15",
        f"máx |dif E| {mE:.1e}", mE <= 1e-15, "despues")
    add("C23-Pext", "P_ext de las mismas celdas (cuadratura del autor frente a identidad de Wronskiano)", "máx |dif| ≤ 1e-9", f"máx |dif| {mP:.1e}", mP <= 1e-9, "despues")
    ig = sum(x["iguales"] for x in NV["artefacto"])
    add("C23-artefacto", f"veredictos de la prueba de artefacto recalculados ({len(NV['artefacto'])} casos: 2p, 3d, 2s; ε = 1e-4 y 1e-6; pares 50/100 y 800/1600)", "todos iguales a los del autor",
        f"{ig} de {len(NV['artefacto'])} iguales", ig == len(NV["artefacto"]), "despues")
except Exception as ex:
    add("C23", "niveles y veredictos recalculados en la revisión", "leer revision/resultados/r03_niveles.json", f"no se pudo: {ex!r}", False, "despues")

n_ok = sum(f["pasa"] for f in filas)
c.guardar("08_controles", dict(script="08_controles.py", fecha=c.ahora(), total=len(filas), pasan=n_ok, filas=filas))
with open(os.path.join(c.BASE, "controles.md"), "w") as f:
    f.write("# Controles del cálculo «cruce de cajas para ℓ ≥ 1 y estados excitados»\n\n")
    f.write(f"Generado por `codigo/08_controles.py` ({c.ahora()}) a partir de `resultados/*.json`. **{n_ok} de {len(filas)} pasan.**\n\n")
    f.write("La columna «fijado» dice si la tolerancia numérica del criterio se escribió antes de ver ese resultado. En los marcados «despues» "
            "(exponentes, coeficientes y puntos fijos de los cruces) la **predicción** sí es anterior: las fórmulas y coeficientes están en "
            "`01_constantes.json`, calculado antes de la primera corrida de cruces, y cada cruce guarda en `03_cruces_*.json` la semilla predicha; "
            "lo que se escribió después de ver los cruces es la tolerancia.\n\n")
    f.write("| id | control | criterio | resultado | fijado | ¿pasa? |\n|---|---|---|---|---|---|\n")
    for x in filas:
        f.write(f"| {x['id']} | {x['control']} | {x['criterio']} | {x['resultado']} | {x['fijado']} | {'pasa' if x['pasa'] else '**no pasa**'} |\n")
print(n_ok, "de", len(filas))
for x in filas:
    if not x["pasa"]:
        print("NO PASA:", x)
