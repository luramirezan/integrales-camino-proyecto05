"""r09_informe.py -- escribe revision/informe.md con todas las cifras leidas de revision/resultados/*.json y resultados/*.json."""
import json, os
B = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/"
J = lambda p: json.load(open(B + p))
K = J("revision/resultados/r01_constantes.json")["estados"]
KA = J("revision/original_antes_de_la_revision/01_constantes.json")["estados"]
C = J("revision/resultados/r04_comparacion.json")["estados"]
NV = J("revision/resultados/r03_niveles.json"); ND = J("revision/resultados/r05_verifica_nodos.json")
SM = J("revision/resultados/r06_semilla.json"); NG = J("revision/resultados/r08_negativos.json")
AN0 = J("revision/original_antes_de_la_revision/04_analisis.json")["estados"]
AN = J("resultados/04_analisis.json")["estados"]
CT0 = J("revision/original_antes_de_la_revision/08_controles.json"); CT = J("resultados/08_controles.json")
K1 = J("resultados/01_constantes.json")["estados"]


T2 = sum(x.get("t", 0.0) for st in ("1s", "2s", "2p", "3d") for fl in J("revision/resultados/r02_cruces_%s.json" % st)["pares"].values() for x in fl.values())


def fila(st, nb, R):
    return [f for f in C[st]["cruces"][nb]["filas"] if f["R"] == R][0]


L = []
A = L.append
A("# Informe de revisión adversarial independiente: cruce de cajas para ℓ ≥ 1 y estados excitados s\n")
A("Revisor: Claude (IA), instancia distinta de la que hizo el cálculo. Fecha: 2026-11-23. Este informe lo genera `revision/r09_informe.py`; "
  "todas las cifras salen de `revision/resultados/*.json` y `resultados/*.json`.\n")
A("## 1. Veredicto\n")
nfil = sum(1 for st in C for nb in C[st]["cruces"] for f in C[st]["cruces"][nb]["filas"] if f.get("dif_abs") is not None)
mx = max(abs(f["dif_abs"]) for st in C for nb in C[st]["cruces"] for f in C[st]["cruces"][nb]["filas"] if f.get("dif_abs") is not None)
mxE = max(abs(f["dif_abs"]) for st in ("2p", "3d") for nb in ("y", "Y") for f in C[st]["cruces"][nb]["filas"] if f.get("dif_abs") is not None)
A(f"**No pude refutar el trabajo.** Rehice la teoría por mi cuenta y recalculé con un método distinto y en precisión arbitraria: "
  f"los {nfil} cruces comparables coinciden con los del autor (máx |dif| = {mx:.1e}; en los cruces de y e Y de 2p y 3d, {mxE:.1e}), los umbrales coinciden a "
  f"{max(abs(C[st]['delta_c_autor_menos_rev']) for st in C):.0e} o mejor, y todas las fórmulas de `teoria.md` que comprobé son correctas. "
  "No encontré errores en el código de cálculo. Lo que sí cambié:\n")
A(f"1. **La ley R⁻⁸ del cruce de Y del 3d, que el autor dejó «no confirmada como exponente medido», queda confirmada.** En precisión arbitraria y con un par más "
  f"(3200/6400) los exponentes locales son {fila('3d','Y',400)['exponente_local']:.4f}, {fila('3d','Y',800)['exponente_local']:.4f} y {fila('3d','Y',1600)['exponente_local']:.4f}. "
  f"El retraso que veía el autor (7.85) tiene causa: una corrección R⁻² del término de forma que derivé (apartado 2), con coeficiente sin parámetros libres "
  f"γ_Y = {C['3d']['predicciones']['gamma_Y']:.5g}; con ella medido/predicho − 1 = {fila('3d','Y',800)['med_sobre_nlo']-1:+.1e} en 800/1600 y {fila('3d','Y',3200)['med_sobre_nlo']-1:+.1e} en 3200/6400.")
e2p = AN["2p"]["cruces"]["Y"]["extrapolacion2"]; e3d = AN["3d"]["cruces"]["y"]["extrapolacion2"]
A(f"2. **Los dos controles C12 que «no pasaban» eran un artefacto de la referencia, no del cálculo.** La referencia de E4 tiene 13 cifras; el δ_c real "
  f"(40 cifras, apartado 3) difiere de ella en {C['2p']['delta_c_E4_menos_rev']:+.1e} (2p) y {C['3d']['delta_c_E4_menos_rev']:+.1e} (3d), que es justo el redondeo. Frente al δ_c de 40 cifras, "
  f"la extrapolación de dos pasos del 2p (cruce de Y) tiene error real {e2p['dif_con_ref40']:+.1e} con barra {e2p['barra']:.1e}, y la del 3d (cruce de y) {e3d['dif_con_ref40']:+.1e} con barra {e3d['barra']:.1e}: "
  "ambas dentro. El piso de 1e-13 que el autor impuso a mano a la barra no hace falta y lo retiré.")
A(f"3. Los controles pasan de {CT0['pasan']} de {CT0['total']} a {CT['pasan']} de {CT['total']} (se añaden C20 a C23, de la revisión; siguen sin pasar "
  + ", ".join(f["id"] for f in CT["filas"] if not f["pasa"]) + ", con causa explicada).\n")
A("Reservas que mantengo (apartado 7): no recalculé los cruces de ⟨r⟩/R, ni repetí las diferencias finitas, ni verifiqué la búsqueda bibliográfica; "
  "las tolerancias de varios controles se fijaron después de ver los datos (el autor lo declara y las mías también); el veredicto de dos cajas con la variable y da "
  "«ligado» para un Yukawa repulsivo (el autor lo dice en el LEEME; hay que decirlo también en el artículo).\n")

A("## 2. Teoría rehecha\n")
A("Rehice las deducciones sin mirar las del autor más que para comparar al final. Coinciden:\n")
A("- Condición de caja K_ℓ(E) = k^{2ℓ+1} y_ℓ(kR)/j_ℓ(kR) y su desarrollo −(D_ℓ/R^{2ℓ+1})(1 + b_ℓx²), D_ℓ = (2ℓ+1)!!(2ℓ−1)!!, b_ℓ = (2ℓ+1)/[(2ℓ−1)(2ℓ+3)] (3/5 y 5/21).")
A("- Energía cerca del umbral, ec. (8), con ν_ℓ = (2ℓ+1)b_ℓ = 9/5 y 25/21; comprobé también que ν_ℓ = 1/(2ℓ−1) + 1 − 1/(2ℓ+3) (norma del estado recortado).")
A("- Cruce de y: w* = −(1 − q)/[3 − (4 − q)ε], α_y = (1 − q)(2ℓ+1)A²/(6S), g_y = (4 − q)ν_ℓA²/3; ley R^{−(2ℓ+1)}.")
A("- Cruce de Y: w* = −(1 − q)ε/(s − 1), α_Y = (1 − q)ν_ℓ(2ℓ+1)A⁴/[2(s − 1)S] (27A⁴/(140S) y 125A⁴/(1488S)); ley R^{−4ℓ}.")
A("- Borde del signo δ₀ − δ_c = −(2ℓ+1)A²/(2SR^{2ℓ+1}) y cociente de ventanas (1 − q)2^{2ℓ+1}/3 = 4/3 y 28/3: el cruce de y no mejora al signo para ℓ ≥ 1. Correcto.")
A("- Onda s: x cot x = −c d R − (r_e/2R)x², de donde δ*_y − δ_c = π²r_e/(16cR²) y y* = 1/4 + 3r_e/(8R); puntos fijos ⟨r⟩/R = 1/2 − 2/π² y P_ext = 1/2 − 1/π "
  "(función cos(πr/2R), que se anula en la pared). Nada distingue al 2s salvo la rama: correcto.")
A("- Testigo Π: κ₁ = 71/160 y κ₂ = 1.725074 (integrales hechas a mano); f₁′(0) lo calculé analíticamente (φ₁ = t/2 + t⁴/10 − 3t²/5) y da el factor "
  f"1 + κ₁ν₁/(3f₁′) = 4.9946, igual que el numérico del autor ({K1['2p']['cola']['factor_Pi']:.4f}).")
A(f"- r_ℓ = −2[(2ℓ−1)!!]²/A² y c = −r_ℓS: en precisión arbitraria se cumplen a {abs(K['2p']['rel_r_formula']):.0e} y {abs(K['3d']['rel_r_formula']):.0e} (r_ℓ) y a "
  f"{abs(K['2p']['rel_c_formula']):.0e} y {abs(K['3d']['rel_c_formula']):.0e} (c). Son identidades; las desviaciones que reporta el autor ({KA['2p']['rel_r']:+.1e}, {KA['3d']['rel_r']:+.1e}; "
  f"c: {KA['2p']['rel_c']:+.1e}, {KA['3d']['rel_c']:+.1e}) son error de sus diferencias finitas en doble precisión, no de la fórmula.\n")
A("**Añadido (no estaba): primera corrección del cruce de Y.** Como el cruce de Y lo fijan las correcciones, hay que ordenar todas. Con el término de forma, "
  "E(1 − ε + P_ℓE/r_ℓ) = (2ℓ+1)A²(1 − w)/(2R^{2ℓ+1}); con η = P_ℓ(2ℓ+1)A²/(2r_ℓR^{2ℓ+1}) (η/s en la caja 2R) la condición de cruce da "
  "w* = [−(1 − q)ε + (1 − 1/s)η]/(s − 1), es decir\n")
A("  δ*_Y − δ_c = α_Y R^{−4ℓ}[1 − γ_Y/R² + O(R^{−(2ℓ−1)})],  γ_Y = P_ℓ(2ℓ+1)(s − 1)/[2r_ℓ s(1 − q)ν_ℓ].\n")
A(f"Para ℓ = 1 queda por debajo del término 1/R (medido: (δ*/dom − 1)·R = {fila('2p','Y',1600)['coef_1_sobre_R_medido']:.3f} en 1600/3200 y {fila('2p','Y',3200)['coef_1_sobre_R_medido']:.3f} en 3200/6400, constante). "
  f"Para ℓ = 2 es la corrección dominante: γ_Y predicho {C['3d']['predicciones']['gamma_Y']:.1f}; medido −(δ*/dom − 1)R² = "
  + ", ".join(f"{fila('3d','Y',R)['gamma_Y_medido']:.1f}" for R in (400, 800, 1600, 3200)) + " (pares 400/800 a 3200/6400). Lo incorporé a `teoria.md` como ec. (12b).\n")

A("## 3. Recálculo independiente\n")
A("**Método** (`revision/rev_mp.py`): serie de Frobenius hasta r = 0.5 y después serie de Taylor local de orden 50 por tramos (h ≤ r/5), en aritmética de 220 bits (gmpy2). "
  "No comparte nada con `cl_comun.py`: no usa `solve_ivp`, no corta el potencial en 42/δ (lo integra hasta δr = 170), no empalma con funciones de Bessel (integra hasta la pared) "
  "y obtiene las integrales ∫u² y ∫e^{−δr}u² por identidades de Wronskiano (derivadas en E y en δ), sin cuadratura. Niveles por conteo de nodos propio y falsa posición con salvaguarda; "
  "cruces por secante en δ con tolerancia relativa 1e-22.\n")
A("**Fallo propio, encontrado y corregido durante la revisión:** mi primer contador de nodos no miraba el signo en la pared y perdía el nodo recién entrado; "
  "con un intervalo inicial ancho eso me llevó al modo libre en vez de al nivel de umbral en varias celdas del 3d y produjo una discrepancia aparente con el autor. "
  f"Era mi error, no suyo. Tras corregirlo, `r03` se repitió entero y los niveles coinciden. Los cruces de `r02` se habían calculado antes de la corrección y no se repitieron todos: "
  f"comprobé después, con el contador corregido, que cada nivel usado en ellos es el n-ésimo ({ND['correctos']} de {ND['total']}, `r05_verifica_nodos.json`), "
  f"y repetí 8 cruces desde semillas teóricas y con los niveles aislados desde cero: dan lo mismo a {SM['max_dif_rel']:.0e} (`r06_semilla.json`).\n")
A("### 3.1 Umbrales y constantes (`r01_constantes.json`)\n")
A("| estado | δ_c (revisión, 25 cifras) | autor − revisión | E4 (13 cifras) − revisión | A² o Σ: autor/rev − 1 | r_ℓ: autor/rev − 1 | P_ℓ | c: autor/rev − 1 |")
A("|---|---|---|---|---|---|---|---|")
for st in ("1s", "2s", "2p", "3d"):
    k, a = K[st], KA[st]
    amp = a["A2"] / float(k["A2"]) - 1 if "A2" in k else a["Sigma"] / float(k["Sigma"]) - 1
    A(f"| {st} | {k['delta_c'][:27]} | {C[st]['delta_c_autor_menos_rev']:+.1e} | {C[st]['delta_c_E4_menos_rev']:+.1e} | {amp:+.1e} | {a['r']/float(k['r'])-1:+.1e} | {a['P']/float(k['P'])-1:+.1e} | {a['c']/float(k['c'])-1:+.1e} |")
A("")
A("### 3.2 Cruces (`r02_cruces_*.json`, `r04_comparacion.json`)\n")
A("d* = δ*(R, 2R) − δ_c, referido al δ_c de 40 cifras. «error real» = valor al que extrapola Richardson (debería ser 0).\n")
for st in ("2p", "3d", "2s", "1s"):
    for nb, res in C[st]["cruces"].items():
        A(f"**{st}, cruce de {nb}** (exponente teórico {res['p']}, cociente {res['cociente_teorico']}; máx |autor − revisión| = {res['max_dif_abs_con_autor']:.1e})\n")
        A("| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |")
        A("|---|---|---|---|---|---|---|---|---|---|")
        g = lambda f, k, fmt: (format(f[k], fmt) if f.get(k) is not None else "—")
        for f in res["filas"]:
            if not f["ok"]:
                A(f"| {f['R']}/{2*f['R']} | sin cruce (el autor tampoco lo tiene) | | | | | | | | |"); continue
            A(f"| {f['R']}/{2*f['R']} | {f['d_rev']:+.9e} | {g(f,'dif_abs','+.1e')} | {g(f,'barra_num_autor','.1e')} | {g(f,'cociente_sucesivo','.3f')} | {g(f,'exponente_local','.4f')} | "
              f"{g(f,'med_sobre_dom','.6f')} | {g(f,'med_sobre_nlo','.7f')} | {g(f,'richardson1_error_real','+.1e')} | {g(f,'richardson2_error_real','+.1e')} |")
        A("")
A("Lectura: (i) todas las leyes R^{−2}, R^{−3}, R^{−5}, R^{−4} y R^{−8} salen con cocientes que tienden al teórico; (ii) los coeficientes sin parámetros libres aciertan "
  f"(y del 2p con primera corrección: {fila('2p','y',3200)['med_sobre_nlo']-1:+.1e} en 3200/6400; y del 3d: {fila('3d','y',1600)['med_sobre_nlo']-1:+.1e} en 1600/3200; "
  f"y del 2s: {fila('2s','y',3200)['med_sobre_nlo']-1:+.1e}); (iii) el cruce de Y del 3d en 1600/3200, que el autor excluyó por estar bajo el piso de la doble precisión "
  f"({[f for f in AN0['3d']['cruces']['Y']['filas'] if f['R']==1600][0]['d']:.2e}), vale en realidad {fila('3d','Y',1600)['d_rev']:.4e}: hizo bien en excluirlo; el de 800/1600 "
  f"({[f for f in AN0['3d']['cruces']['Y']['filas'] if f['R']==800][0]['d']:.3e} frente a {fila('3d','Y',800)['d_rev']:.4e}) también; (iv) el cruce de Π del 3d en 1600/3200, que el autor excluyó por su barra de "
  f"{fila('3d','Pi',1600)['barra_num_autor']:.0e}, resultó correcto a {abs(fila('3d','Pi',1600)['dif_abs']):.0e}: su barra era conservadora.\n")
A("### 3.3 Borde del criterio de signo\n")
A("| estado | R | δ₀(R) − δ_c (revisión) | cociente con el término dominante | autor − revisión |")
A("|---|---|---|---|---|")
for st in ("2p", "3d", "2s", "1s"):
    for f in C[st]["signo"]:
        if f["R"] in (100, 800, 3200, 6400):
            A(f"| {st} | {f['R']} | {f['d0_rev']:+.9e} | {f['cociente_con_dominante']:.6f} | " + (f"{f['dif_abs']:+.1e}" if "dif_abs" in f else "—") + " |")
A("")
A("### 3.4 Niveles, P_ext, veredictos y controles negativos\n")
R_ = NV["rejilla"]
A(f"- Niveles de la rejilla ({len(R_)} celdas: 4 estados, R = 25, 200, 1600, d = −4e-3 … 2e-2, más las 3 celdas del 3d con nodo espurio), con el nivel aislado desde cero: "
  f"máx |E_autor − E_rev| = {max(abs(x['dif_E']) for x in R_):.1e} (es el límite que impone redondear δ a doble precisión, ~S·1e-16). "
  f"P_ext (cuadratura del autor frente a Wronskiano): máx |dif| = {max(abs(x['dif_P_ext']) for x in R_):.1e}.")
esp = [x for x in R_ if x["nodos_autor"] != x["nodos_rev_bajo_E"]]
A(f"- Las {len(esp)} celdas del control C15-3d: mi conteo da el número correcto de nodos (0) y la misma energía (máx dif. relativa {max(abs(x['dif_rel_E']) for x in esp):.0e}); "
  "P_ext vale " + ", ".join(f"{x['P_ext_rev']:.1e} (autor {x['P_ext_autor']:.1e})" for x in esp) + ": cero a todos los efectos, como dice el autor; el nodo espurio es solo de su reconstrucción de la cola.")
ar = NV["artefacto"]
A(f"- Prueba de artefacto: {sum(x['iguales'] for x in ar)} de {len(ar)} veredictos recalculados iguales (2p, 3d, 2s; ε = 1e-4 y 1e-6; pares 50/100 y 800/1600); máx dif. relativa de E {max(max(abs(x['dif_rel_E_R']), abs(x['dif_rel_E_2R'])) for x in ar):.0e} "
  "(en niveles con E ~ 1e-9, es decir ~1e-18 absoluto).")
A(f"- Controles negativos (`r08_negativos.json`, primer y último δ de cada caso): energías iguales a {NG['max_dif_rel_E']:.0e}, signos iguales: {NG['todos_iguales']}. "
  "Ojo: en el Yukawa repulsivo y(2R) < y(R) siempre, es decir, la regla «ligado si y(2R) < y(R)» de `05_artefacto.py` daría «ligado». No hay cruce (eso es lo que el control comprueba) "
  "y el LEEME lo dice, pero la regla de dos cajas con y solo vale cerca de un umbral; la de Y sí da «no ligado» en los cinco controles.\n")

A("## 4. Revisión del código\n")
A("Leí `cl_comun.py`, `modelo.py`, `01`, `02`, `03`, `04`, `05`, `06` y `08` completos, y de `07`, `09` y `10` las partes que tocan los resultados. Busqué en concreto:\n")
A("- **Unidades y factores 2:** la ecuación es u″ = [ℓ(ℓ+1)/r² + 2V − 2E]u con V = −g e^{−δr}/r (correcta para ħ = m = 1); y = 2R²E/π²; Y = 2R^{2ℓ+1}E/((2ℓ+1)A²); "
  "K_ℓ = D_ℓ α/β con F → r^{ℓ+1}, G → r^{−ℓ}. Todo consistente, y la prueba definitiva es que mi integrador, escrito aparte, da los mismos números.")
A("- **Frobenius:** la recurrencia a_k k(k+2ℓ+1) = Σ v_j a_{k−2−j} coincide con la que escribí por mi cuenta. **Corte del potencial en 42/δ:** mi integrador no corta y los cruces coinciden igual (apartado 3.2); el corte es inocuo.")
A("- **Aislamiento del nivel:** el autor cuenta nodos incluyendo el signo en la pared (yo me equivoqué justo ahí). Correcto.")
A("- **Extrapolaciones:** T = (2^p d_{i+1} − d_i)/(2^p − 1) con p teórico; segundo paso con p₂ = p+1 (ℓ = 0, 1) y p+3 (y de ℓ = 2): los exponentes de corrección son los correctos. "
  "Añadí p₂ = p+2 para la Y de ℓ = 2 (antes no se hacía segundo paso).")
bars = []
for st, nb in (("2p", "Y"), ("2p", "y"), ("3d", "y"), ("2s", "y"), ("1s", "y")):
    for kx in ("extrapolacion", "extrapolacion2"):
        x = AN[st]["cruces"][nb].get(kx)
        if x:
            bars.append((st, nb, kx, x["barra"] / max(abs(x["dif_con_ref40"]), 1e-300)))
A("- **Barras:** barra = máx(|T_últ − T_penúlt|, 2 × barra numérica). Frente al δ_c de 40 cifras todas contienen el error real; son conservadoras: cociente barra/|error real| entre "
  f"{min(b[3] for b in bars):.0f} y {max(b[3] for b in bars):.0f} en las 10 extrapolaciones principales. No hay ninguna barra optimista.")
A("- **Cifras del LEEME:** copié `codigo/` y `resultados/*.json`, volví a correr `08`, `09` y `10` y comparé con `diff`: `LEEME.md`, `teoria.md` y `tablas.md` salen idénticos y `controles.md` solo cambia en la fecha. "
  "Toda cifra del LEEME sale de un JSON; las fracciones tecleadas (9/5, 25/21, 71/160, 4/3, 28/3, 7/6, 31/24, 27/140, 125/1488, 21/10, 155/126) las verifiqué a mano.")
A("- Observaciones menores, sin efecto en resultados: Σ del 1s tiene error relativo "
  f"{KA['1s']['Sigma']/float(K['1s']['Sigma'])-1:+.0e} (inicio de la integral en r₀); c₂ del 3d, {KA['3d']['c2']/float(K['3d']['c2'])-1:+.0e} (diferencias finitas); "
  "los nombres `05_artefacto_A2p_salida.txt` y similares son de corridas parciales (el autor lo dice).\n")

A("## 5. Registro de correcciones aplicadas\n")
A("Los archivos previos están en `revision/original_antes_de_la_revision/`. Todo cambio en código lleva la marca `[revision]`.\n")
A("| archivo | cambio | motivo |")
A("|---|---|---|")
A("| `codigo/01_constantes.py`, `resultados/01_constantes.json` | añade `gamma_Y`; el resto del JSON sale idéntico (comprobado clave a clave) | corrección R⁻² del cruce de Y |")
A("| `codigo/04_analisis.py`, `resultados/04_analisis.json` | predicción con primera corrección para la Y de ℓ = 2; `dif_con_ref40` y `dentro_de_la_barra_ref40` en cada extrapolación; bloque `revision_mp` por cruce (valores en precisión arbitraria, par 3200/6400 incluido); `delta_c_ref40` | referencia de 13 cifras insuficiente; ley R⁻⁸ sin confirmar |")
A("| `codigo/08_controles.py`, `resultados/08_controles.json`, `controles.md` | C12 se evalúa contra el δ_c de 40 cifras (se sigue informando la diferencia con E4); controles nuevos C20 (δ_c), C21 (cruces), C22 (exponentes y coeficiente en precisión arbitraria), C23 (niveles, P_ext, veredictos) | los C12 de dos pasos fallaban por el redondeo de E4 |")
A("| `codigo/teoria_plantilla.md`, `codigo/09_documentos.py`, `teoria.md`, `tablas.md`, `resultados/09_cifras_clave.json` | ec. (12b) y su comprobación; tabla de leyes (fila de la Y del 3d); tablas con los cruces de la revisión; extrapolaciones con 16 cifras y error real | teoría incompleta para el cruce de Y de ℓ = 2 |")
A("| `codigo/10_leeme.py`, `LEEME.md` | punto 3 (ley R⁻⁸ confirmada y γ_Y), punto 8 (barras frente a 40 cifras, sin piso de 1e-13; valores finales con 16 cifras), causas de los controles que no pasan, sección «Revisión independiente», cómo reproducir | lo anterior |")
A("| `codigo/07_figuras.py`, `figuras/fig_b_convergencia.png` | panel derecho: cruces en precisión arbitraria (×) hasta el par 3200/6400, líneas predichas prolongadas, eje hasta 1e-21 | mostrar la ley R⁻⁸ medida |")
A("")
A("No toqué `cl_comun.py`, `modelo.py`, `02`, `03`, `05`, `06` ni sus JSON: no encontré nada que corregir. Las figuras a y c no cambian.\n")

A("## 6. Qué cambia en el resumen del autor\n")
A("- «La ley R⁻⁸ del 3d no queda confirmada como exponente medido» → **confirmada** (precisión arbitraria), con la corrección γ_Y/R² como explicación del 7.85.")
A(f"- «δ_c(3d) = 0.0913451207717 ± 1e-13 con un piso que impuse yo» → δ_c(3d) = {e3d['delta_c']:.16f} ± {e3d['barra']:.0e} (error real {e3d['dif_con_ref40']:+.0e}); "
  f"δ_c(2p) = {e2p['delta_c']:.16f} ± {e2p['barra']:.0e} (error real {e2p['dif_con_ref40']:+.0e}); el 2s no cambia.")
A("- «89 de 93 controles» → " + f"{CT['pasan']} de {CT['total']}.")
A("- «Tampoco hubo revisión adversarial independiente» → ya la hay (este informe).")
A("- Todo lo demás del resumen queda como estaba; lo comprobé cifra por cifra donde pude recalcular.\n")

A("## 7. Lo que no revisé o sigue abierto\n")
A("- No recalculé los cruces de ⟨r⟩/R (mi método no da ∫r u² sin cuadratura) ni el coeficiente α_ρ; sí los de P_ext de la onda s.")
A("- No repetí el control de diferencias finitas (`06_fd.py`) ni corrí de nuevo `02`, `03` y `05`; los comparé con mis valores.")
A("- No verifiqué la búsqueda bibliográfica ni la afirmación de novedad; el autor ya la presenta como «no encontré», no como «no existe». La fórmula r_ℓ ↔ A² es estándar y sigue sin cita verificada.")
A("- Las tolerancias de C6, C7, C9 y C10-2p (autor) y de C20 a C23 (mías) se fijaron después de ver los resultados; las predicciones son anteriores.")
A("- C6-3d-Y (doble precisión, cajas hasta 800) sigue sin pasar: es correcto que no pase; el exponente asintótico solo se ve con cajas mayores, que en doble precisión caen bajo el piso. "
  "Para el artículo: la ley R⁻⁸ se puede afirmar, pero diciendo que su verificación numérica necesitó precisión arbitraria.")
A("- La lectura «umbral tipo primer orden para ℓ ≥ 1» es una interpretación (cruce evitado resonancia/modo libre); los números que la sostienen son correctos, la etiqueta es opinable.")
A("- Los paneles inferiores de la figura c (Π) muestran el punto fijo pero no un cruce nítido; no los cambié.")
A("- Sigue sin hacerse la versión con integral de camino (matriz de transferencia) del cruce para ℓ ≥ 1.")
A("- Dependencia nueva: `04_analisis.py` lee ahora `revision/resultados/r01_constantes.json` y `r04_comparacion.json`; la revisión necesita `gmpy2`.\n")
A("## 8. Archivos de la revisión\n")
A("`rev_mp.py` (integrador), `r01_constantes.py`, `r02_cruces.py <estado> [observables]`, `r03_niveles.py`, `r04_comparacion.py`, `r05_verifica_nodos.py`, `r06_semilla.py`, `r08_negativos.py`, `r09_informe.py`; "
  f"resultados en `revision/resultados/`. Tiempo de los cruces de `r02`: {T2:.0f} s en total en un núcleo (suma de los tiempos guardados por cruce); `r03`: {NV['tiempo_s']:.0f} s. "
  "Se corrió desde una copia local por la misma razón que el autor (el montaje de red).")
open(B + "revision/informe.md", "w").write("\n".join(L) + "\n")
print("informe escrito", len("\n".join(L)))
