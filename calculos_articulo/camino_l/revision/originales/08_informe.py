"""08_informe.py -- escribe LEEME.md y controles.md con las cifras leidas de resultados/*.json (ninguna a mano)."""
import clcomun as c

A = c.cargar("06_analisis"); D2 = c.cargar("02_disparo_cruces"); K = c.cargar("05_controles"); T1 = c.cargar("01_tablas")
dc = c.DC
CR = A["cruces"]
J6, J2, J5, J4 = "`06_analisis.json`", "`02_disparo_cruces.json`", "`05_controles.json`", "`04_cruces_*.json`"


def sn(x, n=2):
    return f"{x:.{n}e}"


def tabla_cruces(k):
    r = CR[k]
    L = ["| par (R, 2R) | disparo δ*−δ_c | camino, receta F3 | barra | compatible | camino, pared corrida | barra | dif. con disparo |",
         "|---|---|---|---|---|---|---|---|"]
    for f in r["filas"]:
        L.append(f"| ({f['R']}, {2 * f['R']}) | {f['disparo']:+.6e} | {f['receta']:+.6e} | {sn(f['err_receta'], 1)} | "
                 f"{'sí' if f['comp_receta'] else 'no'} | {f['corrida']:+.6e} | {sn(f['err_corrida'], 1)} | {f['dif_corrida']:+.1e} |")
    return "\n".join(L)


def linea_ext(k, met):
    e = CR[k][f"extrapolacion_{met}"]
    return (f"δ_c = {e['ajuste3']:.10f} ± {sn(e['err'], 1)} (puntos {sn(e['err_puntos'], 1)}, extrapolación "
            f"{sn(e['err_extrapolacion'], 1)}, tabla {sn(e['err_tabla'], 1)}); diferencia con la referencia {e['dif_ref']:+.1e}; "
            f"{'la contiene' if e['contiene_ref'] else 'NO la contiene'}")


def expo(k, met):
    return ", ".join(f"{x:.3f}" for x in CR[k][f"exponente_local_{met}"])


cel = A["celdas"]
t_cel = sum(v["tiempo_s"] for v in cel.values())
t_cru = sum(f["t"] for k in CR for f in CR[k]["filas"])
p = A["pred_2p"]
art = A["artefacto_2p"]["filas"]
k1, k2, k3, k4, k5, k6 = (K[x] for x in ("K1", "K2", "K3", "K4", "K5", "K6"))
ep, eY, es = (CR[k]["extrapolacion_receta"] for k in ("2p_y", "2p_Y", "2s_y"))
cp, cY, cs = (CR[k]["extrapolacion_corrida"] for k in ("2p_y", "2p_Y", "2s_y"))
n2p = sum(v["n"] for k, v in cel.items() if k.startswith("2p")); c2p = sum(v["compatibles_receta"] for k, v in cel.items() if k.startswith("2p"))
n2s = sum(v["n"] for k, v in cel.items() if k.startswith("2s")); c2s = sum(v["compatibles_receta"] for k, v in cel.items() if k.startswith("2s"))

leeme = f"""# Cruce de cajas con la integral de camino fuera del estado base: onda p (2p) y estado excitado 2s

Proyecto 05 (Yukawa), artículo final v2, carpeta `calculos/camino_l/`. Cálculo y redacción: Claude (IA), por encargo
del flujo de trabajo del artículo; pendiente de revisión de los autores. Unidades ħ = m = g = 1, V = −e^(−δr)/r.
Este archivo lo escribe `codigo/08_informe.py`: todas las cifras salen de `resultados/*.json` (se indica cuál).

## Qué se hizo

El criterio de cruce de cajas de E2 (estado 1s) se aplicó con la **integral de camino** (matriz de transferencia con la
acción de pares de Coulomb) a dos estados que no son el estado base:

1. **Onda p (2p)**: núcleo libre exacto K₁ y acción de pares de la onda p (código de E4, sin modificar), nivel más bajo de
   la onda p en cajas R = 25 a 800; cruces δ*(R, 2R) de y = 2R²E/π² y de Y = 2R³E/(3A²).
2. **Estado 2s**: el **segundo autovalor** de la matriz de transferencia de la onda s (código de las Fases 2 y 3), cajas
   R = 50 a 800; cruces de y = 2R²E₁/π² (punto fijo 1/4).
3. Referencia sin malla: disparo en la misma caja (integración numérica hasta 42/δ y solución libre exacta hasta R).

Receta de la integral de camino (la de la Fase 3): h = 0.04 y 0.02 con Richardson h⁴; ε = 0.2, 0.1, 0.05 con ley ε²;
barra = malla + Trotter + |pared|. Los cruces no se interpolan en δ: para cada (h, ε) se busca la raíz de
X(δ, R) − X(δ, 2R) por la secante y los seis cruces crudos se combinan con la misma receta.

## Resultados principales

**Umbrales por cruce de cajas con la integral de camino** (extrapolación R → ∞ con los tres pares mayores,
δ* = δ_c + a/R^p + b/R^(p+1); {J6}, `cruces.*.extrapolacion_receta`):

| estado | variable | ley | δ_c (camino, receta F3) | barra | referencia (disparo, E4) | diferencia |
|---|---|---|---|---|---|---|
| 2p | Y = 2R³E/(3A²) | R⁻⁴ | {eY['ajuste3']:.10f} | {sn(eY['err'], 1)} | {dc['2p']:.13f} | {eY['dif_ref']:+.1e} |
| 2p | y = 2R²E/π² | R⁻³ | {ep['ajuste3']:.10f} | {sn(ep['err'], 1)} | {dc['2p']:.13f} | {ep['dif_ref']:+.1e} |
| 2s | y = 2R²E₁/π² | R⁻² | {es['ajuste3']:.8f} | {sn(es['err'], 1)} | {dc['2s']:.13f} | {es['dif_ref']:+.1e} |

Intervalos: 2p (Y) [{eY['intervalo'][0]:.10f}, {eY['intervalo'][1]:.10f}]; 2p (y) [{ep['intervalo'][0]:.10f},
{ep['intervalo'][1]:.10f}]; 2s [{es['intervalo'][0]:.8f}, {es['intervalo'][1]:.8f}]. Los tres contienen la referencia.
Desglose de las barras: 2p (Y): puntos {sn(eY['err_puntos'], 1)} (Trotter + malla + pared de cada cruce, propagados con suma
lineal), extrapolación en R {sn(eY['err_extrapolacion'], 1)}, tabla {sn(eY['err_tabla'], 1)}. 2p (y): {sn(ep['err_puntos'], 1)},
{sn(ep['err_extrapolacion'], 1)}, {sn(ep['err_tabla'], 1)}. 2s: {sn(es['err_puntos'], 1)}, {sn(es['err_extrapolacion'], 1)}, {sn(es['err_tabla'], 1)}.

Con la variante de **pared corrida** (abajo): 2p (Y) {cY['ajuste3']:.10f} ± {sn(cY['err'], 1)}; 2p (y) {cp['ajuste3']:.10f} ±
{sn(cp['err'], 1)}; 2s {cs['ajuste3']:.8f} ± {sn(cs['err'], 1)}. En esta variante la barra la domina la extrapolación en R, que
es la misma que tiene el disparo con esos mismos pares ({sn(CR['2p_Y']['extrapolacion_disparo']['err'], 1)},
{sn(CR['2p_y']['extrapolacion_disparo']['err'], 1)} y {sn(CR['2s_y']['extrapolacion_disparo']['err'], 1)}).

**Ley de convergencia en R** (exponentes locales −log₂[(δ*(2R)−δ_c)/(δ*(R)−δ_c)]; {J6}):

- 2p con y: camino (receta F3) {expo('2p_y', 'receta')}; disparo {expo('2p_y', 'disparo')}. Tiende a 3, como se esperaba.
- 2p con Y: camino {expo('2p_Y', 'receta')}; disparo {expo('2p_Y', 'disparo')}. **Tiende a 4, no a 3**: con la variable que
  tiene punto fijo el cruce converge una potencia más rápido. En el disparo hasta el par (1600, 3200) el exponente llega
  a {D2['cruces']['2p_Y'][-1]['exponente_local']:.3f} (Y) y {D2['cruces']['2p_y'][-1]['exponente_local']:.3f} (y) ({J2}).
- 2s con y: camino {expo('2s_y', 'receta')}; disparo {expo('2s_y', 'disparo')}. Tiende a 2, igual que el 1s de E2.

**Coeficientes sin ajuste** (derivación corta abajo; {J6} `pred_2p`, {J2} `constantes`):

- En el umbral 2p, Y(δ_c, R) = 1 + (9A²/5)/R + …, con 9A²/5 = {p['aY']:.4f}; el disparo da (Y−1)R =
  {p['Y_menos_1_por_R'][-2]['valor']:.4f} (R = {p['Y_menos_1_por_R'][-2]['R']}) y {p['Y_menos_1_por_R'][-1]['valor']:.4f} (R = {p['Y_menos_1_por_R'][-1]['R']}).
- Cruce de Y: δ* − δ_c → 27A⁴/(140 S R⁴), coeficiente {p['b4']:.3f}; disparo en el par mayor: {p['b4_medido_disparo']:.3f}.
- Cruce de y: δ* − δ_c → A²/(4 S R³), coeficiente {p['a3']:.4f}; disparo en el par mayor: {p['a3_medido_disparo']:.4f}.
- 2s: δ* − δ_c → α/R² + β/R³ con α = π²r_e/(16c₀) = {D2['constantes']['alpha_y_2s']:.4f} y β = 3π²r_e²/(32c₀) =
  {D2['constantes']['beta_y_2s']:.2f} (rango efectivo del umbral 2s r_e = {D2['constantes']['r_e_2s']:.4f}, c₀ = {D2['constantes']['c0_2s']:.6f}); el disparo
  difiere de esta ley en {D2['cruces']['2s_y'][3]['rel_pred']:+.1e} (par 200, 400) y {D2['cruces']['2s_y'][-1]['rel_pred']:+.1e} (par 1600, 3200).
  Son las fórmulas de E2 con las constantes del 2s: el criterio de cruce vale igual para el estado excitado.

### Cruces par a par ({J4}, {J6})

2p, variable Y (ley R⁻⁴):

{tabla_cruces('2p_Y')}

2p, variable y (ley R⁻³):

{tabla_cruces('2p_y')}

2s, variable y (ley R⁻²):

{tabla_cruces('2s_y')}

### Energías en la rejilla de δ (`03_celdas_*.json`, resumen en {J6} `celdas`)

- 2p: {n2p} celdas (R = 25, 50, 100, 200, 400; 19 valores de δ entre δ_c − 3×10⁻³ y δ_c + 3×10⁻³). Con la receta F3,
  {c2p} son compatibles con el disparo dentro de 2 barras. Las {n2p - c2p} que no lo son están en R = 400 con δ ≤ δ_c − 10⁻³
  (estado ya bien ligado, barra pequeña): ahí queda a la vista un desfase constante de la energía, que se describe abajo.
- 2s: {n2s} celdas (R = 50, 100, 200, 400; 18 valores de δ); {c2s} compatibles con el disparo.
- Cerca del umbral la barra la domina la pared: el orden de Trotter aparente de la receta cae hasta
  {min(v['pTrot_receta'][0] for v in cel.values()):.2f} (ley ε^(1/2) de la pared, no ε²).

## Hallazgos sobre el método (honestos, con su control)

1. **La pared de la caja está corrida en la matriz de transferencia: R_ef = R + β√ε − h/2** (β = {k1['BETA']:.4f}). El término
   β√ε ya se conocía (Fase 2: la pared solo se vigila en los tiempos discretos). El término −h/2 es nuevo: la suma de
   Nyström termina en el último nodo. Medido en el umbral 2p con R = 50 ({J5}, K1): el orden en h es
   {k1['eps']['0.1']['orden_h'][1]:.2f} (no 4), dR_ef/dh = {k1['eps']['0.1']['coef_h']:+.3f} (esperado −0.5) y el corrimiento con h → 0 dividido
   por √ε vale {k1['eps']['0.2']['corrimiento_sobre_sqrt_eps']:.4f}, {k1['eps']['0.1']['corrimiento_sobre_sqrt_eps']:.4f} y {k1['eps']['0.05']['corrimiento_sobre_sqrt_eps']:.4f} para ε = 0.2, 0.1 y 0.05. Para el 2s (K2):
   dR_ef/dh = {k2['eps']['0.1']['coef_h']:+.3f} y {k2['eps']['0.05']['corrimiento_sobre_sqrt_eps']:.4f} (ε = 0.05).
   Lejos del umbral no importa; en el umbral y en cajas pequeñas es el error dominante (dE/dR ∝ E/R).
2. **Dos formas de tratarlo.** (i) *Receta F3* (resultado principal, coherente con E2): no se corrige y |pared| entra en la
   barra; todos los cruces son compatibles con el disparo salvo el par (400, 800) de 2p con y, que queda a
   {abs(CR['2p_y']['filas'][-1]['dif_receta']) / CR['2p_y']['filas'][-1]['err_receta']:.1f} barras (la barra de ese par es {sn(CR['2p_y']['filas'][-1]['err_receta'], 1)} y el desfase del punto 3 ya pesa).
   (ii) *Pared corrida*: a cada (h, ε) se le resta el corrimiento calculado por disparo entre las cajas R_ef y R, y luego
   se aplica la misma receta. El orden de Trotter vuelve a 2 (entre {min(f['pTrot_corrida'] for k in CR for f in CR[k]['filas']):.2f} y
   {max(f['pTrot_corrida'] for k in CR for f in CR[k]['filas']):.2f} en los cruces) y la diferencia con el disparo baja entre 2 y 4 órdenes de magnitud.
   Esta variante usa el disparo para la corrección, así que no es un resultado independiente: sirve de diagnóstico de
   que lo que separa la integral de camino del disparo es la pared y nada más.
3. **Desfase constante de +5×10⁻¹¹ en la energía.** Con la pared corrida, E(camino) − E(disparo) en las celdas ligadas con
   R ≥ 200 tiene mediana {A['desfase_E_2p']['mediana']:+.2e} (2p) y {A['desfase_E_2s']['mediana']:+.2e} (2s) ({J6}). Es el mismo desfase que E4 midió en
   Coulomb 2p ({A['desfase_coulomb_2p_E4']:+.2e}, hallazgo R4-02 de su revisión). Afinar las tablas de la acción de pares a
   h_tab = (0.005, 0.0025) cambia E en {k5['2p']['dE']:+.1e} (2p) y {k5['2s']['dE']:+.1e} (2s) (K5): explica solo una parte. **El origen
   del resto no se identificó.** Para 2p se suma a la barra de δ_c como |desfase|/S = {sn(A['desfase_coulomb_en_delta'], 1)}. Por eso
   los cruces de 2p con pared corrida quedan a {CR['2p_Y']['filas'][-1]['dif_corrida']:+.1e} del disparo (par 200, 400 de Y), fuera de su barra
   nominal (malla + Trotter) de {sn(CR['2p_Y']['filas'][-1]['err_corrida'], 1)}, y no se calculó el par (400, 800) de Y: allí δ* − δ_c = {D2['cruces']['2p_Y'][4]['dif']:.1e}, del tamaño del desfase.
4. **El 2s sale de diagonalizar, no de proyectar, y el peso sigue siendo positivo.** La matriz T es la misma del estado base:
   real, simétrica, con {k3['h']['0.04']['elementos_negativos']} elementos negativos (K3). El 2s es su segundo autovector: tiene un nodo
   ({k3['h']['0.04']['nodos_v1']} en K3) y es ortogonal al primero, que es de signo constante (Perron). Lo que cambia de signo es la
   función de onda, no el peso de los caminos; no hay problema de signo porque no se muestrea. La diagonalización densa
   completa (R = 50, N = {k3['h']['0.04']['N']} y {k3['h']['0.02']['N']}) confirma que el autovalor usado es el segundo (difiere en
   {k3['h']['0.04']['dif_denso']:+.0e}). La proyección en tiempo imaginario simple (aplicar T muchas veces) solo da el estado base
   (aquí el 1s, E₀ = {k3['h']['0.04']['E_primeros'][0]:.4f}); para el 2s hace falta un bloque de funciones de prueba y resolver
   el problema de autovalores en ese subespacio (K4, iteración de subespacio con 3 funciones): E₁(τ) converge al autovalor
   de la diagonalización, con diferencia {K['K4']['filas'][2]['dif_E1']:+.1e} en τ = {K['K4']['filas'][2]['tau']:.0f}, {K['K4']['filas'][3]['dif_E1']:+.1e} en τ = {K['K4']['filas'][3]['tau']:.0f}
   y {K['K4']['filas'][4]['dif_E1']:+.1e} en τ = {K['K4']['filas'][4]['tau']:.0f}. La escala la fija la brecha E₂ − E₁ ≈ π²/R² = {K['K4']['brecha_E2_E1_estimada']:.1e}: el tiempo de
   proyección crece como R². Dato menos limpio: T tiene autovalores muy pequeños negativos (mínimo
   {k3['h']['0.04']['autovalor_min']:.1e}) por el corte de la banda; están en el fondo del espectro y no afectan.
5. **Convergencia en ε** (K6, con un cuarto paso ε = 0.025 que la receta no usa; umbral 2p, R = 50): la diferencia cruda
   con el disparo cae con orden ≈ 1/2 (de {k6['energia']['0.2']['crudo_hRich']:.2e} a {k6['energia']['0.025']['crudo_hRich']:.2e}); con la pared corrida el
   orden entre pasos sucesivos es {k6['orden_resto'][0]:.2f}, {k6['orden_resto'][1]:.2f}, {k6['orden_resto'][2]:.2f}: ε² al principio y por debajo de 2 en el último
   paso, donde el resto ({k6['energia']['0.025']['resto_hRich']:.1e}) ya es del tamaño de lo que deja el modelo de la pared. En el cruce
   de Y del par (25, 50): órdenes {k6['orden_resto_cruce'][0]:.2f}, {k6['orden_resto_cruce'][1]:.2f}, {k6['orden_resto_cruce'][2]:.2f} (el último, inflado por un cambio de signo del resto).

## Prueba de artefacto (2p, cajas pequeñas; {J6} `artefacto_2p`)

Para δ = δ_c + desplazamiento, con R = 25, 50 y 100, la energía de la integral de camino es **positiva en las tres cajas
para todos los desplazamientos probados, de −5×10⁻⁵ a +2×10⁻⁴**: el signo de E no distingue ligado de no ligado (para
δ_c − 10⁻⁵ el signo solo cambia más allá de R ≈ {A['artefacto_2p']['Rc_signo']['-1e-05']:.0f}). El signo de D = Y(R) − Y(2R) sí:

| δ − δ_c | real | D(25, 50) | cruce crudo | cruce corregido | D(50, 100) | cruce crudo | cruce corregido |
|---|---|---|---|---|---|---|---|
""" + "\n".join(
    f"| {f['desplazamiento']:+.0e} | {'ligado' if f['ligado_real'] else 'no ligado'} | {f['D']['Y_25']['D']:+.3f} ± {f['D']['Y_25']['err']:.3f} | "
    f"{'ligado' if f['D']['Y_25']['dice_ligado'] else 'no ligado'}{'' if f['D']['Y_25']['acierta'] else ' (falla)'} | {f['D']['Y_25']['veredicto_corregido']} | "
    f"{f['D']['Y_50']['D']:+.3f} ± {f['D']['Y_50']['err']:.3f} | {'ligado' if f['D']['Y_50']['dice_ligado'] else 'no ligado'}{'' if f['D']['Y_50']['acierta'] else ' (falla)'} | "
    f"{f['D']['Y_50']['veredicto_corregido']} |" for f in art) + f"""

Lectura: todo δ por debajo del umbral se clasifica bien como ligado, con cajas donde E > 0. Por encima del umbral el
cruce crudo falla en la franja δ_c < δ < δ*(R, 2R), porque el cruce queda por encima de δ_c (igual que en E2): esa
franja mide {CR['2p_Y']['filas'][0]['receta']:.1e} para (25, 50) y {CR['2p_Y']['filas'][1]['receta']:.1e} para (50, 100). El cruce corregido con la ley sin ajuste,
δ* − 27A⁴/(140 S R⁴), la reduce a {art[0]['D']['Y_25']['cruce_corregido_menos_dc']:.1e} ± {art[0]['D']['Y_25']['err_cruce']:.1e} y {art[0]['D']['Y_50']['cruce_corregido_menos_dc']:.1e} ± {art[0]['D']['Y_50']['err_cruce']:.1e}; dentro de la
barra el veredicto es "indeciso", no un error. Con el par (50, 100) el criterio corregido acierta los ocho casos.

## Derivación corta de las leyes de la onda p

Fuera del alcance, la solución de energía E = k²/2 es u = A[φ₂ + c φ₁], con φ₂ = (cos kr + kr sen kr)/r → 1/r y
φ₁ = 3r²[sen(kr)/(kr) − cos kr]/(kr)² → r². El wronskiano con la solución de energía cero del umbral (u₀ → A/r, norma 1)
da c = −k²/(3A²) + O(k⁴). La pared u(R) = 0 con x = kR: (1 + x²/2 + …)/R = k²R²(1 − x²/10 + …)/(3A²), es decir
k² = (3A²/R³)(1 + 3x²/5 + …) con x² ≈ 3A²/R, o sea **Y(δ_c, R) = 1 + 9A²/(5R) + O(R⁻²)**. Cerca del umbral E se desplaza en
S(δ − δ_c) (Hellmann–Feynman, S = ⟨e^(−δr)⟩), así que Y ≈ 1 + 9A²/(5R) + 2R³S(δ − δ_c)/(3A²). Igualando en R y 2R:
**δ* − δ_c = 27A⁴/(140 S R⁴)** para Y y **A²/(4 S R³)** para y = (3A²/π²R)·Y. La segunda ya estaba en E4; la primera y el
término 9A²/5 son de este cálculo y están comprobados solo numéricamente (arriba), no revisados por un tercero.

## Limitaciones

- Cajas: 2p hasta el par (400, 800) con y, y hasta (200, 400) con Y; 2s hasta (400, 800). No se hizo R = 1600 con la
  integral de camino por tiempo de cómputo (el disparo sí llega a 3200).
- La variante de pared corrida depende del disparo. El resultado propio de la integral de camino es el de la receta F3.
- El desfase de +5×10⁻¹¹ de la energía no está explicado (punto 3).
- En 2s no se sumó ese desfase a la barra (solo el cambio al afinar la tabla, {sn(k5['2s']['d_delta'], 1)} en δ); frente a la barra
  de {sn(es['err'], 1)} no cambia nada.
- A², S, c₀ se tomaron de `E4/resultados/41_constantes_umbral.json`; r_e del 2s se calculó con la función de E2.
- No se hizo ℓ = 2 ni el criterio de ternas de la Fase 3 (F½, condición (c)) para estos estados.

## Cómo reproducir (desde `codigo/`, un proceso a la vez, `export OMP_NUM_THREADS=1`)

| paso | orden | tiempo medido |
|---|---|---|
| tablas U₁ (caché en `resultados/tablas/`, idénticas a las de E4: diferencia {max(v['dif_max_con_cache_E4'] for v in T1['eps'].values()):.0e}) | `python 01_tablas.py` | {T1['t_total']:.0f} s |
| disparo: cruces y leyes hasta R = 3200 | `python 02_disparo_cruces.py` | {D2['t_total']:.0f} s |
| celdas de la rejilla | `python 03_celdas.py 2p 25 50 100 200 400`; `python 03_celdas.py 2s 50 100 200 400` | {t_cel:.0f} s en total (se reanuda solo) |
| cruces con la integral de camino | `python 04_cruces_camino.py 2p Y 25 50 100 200`; `… 2p y 25 50 100 200 400`; `… 2s y 50 100 200 400` | {t_cru:.0f} s en total |
| controles | `python 05_controles.py K1 K2 K3 K4 K5 K6` | unos 3 min |
| análisis, figuras, informe | `python 06_analisis.py; python 07_figuras.py; python 08_informe.py` | {A['t_total']:.0f} s + segundos |

Tiempos con 4 núcleos compartidos con otros procesos; ningún comando pasó de 9 minutos. Todo es determinista.
`clcomun.py` importa sin modificar `fase2/codigo`, `fase3/codigo/comun3.py` y `E4/codigo` (`comun4.py`, `pares_l.py`);
las tablas de ℓ = 0 se leen de la caché de la Fase 2.

## Figuras (`figuras/`)

- `fig1_cruces_2p_2s.png`: curvas de escala de cada caja frente a δ, integral de camino (puntos) y disparo (líneas).
- `fig2_convergencia_R.png`: |δ*(R, 2R) − δ_c| frente a R; pendientes −2 (2s), −3 (2p, y) y −4 (2p, Y).
- `fig3_convergencia_eps.png`: convergencia en ε, cruda (ε^(1/2)) y con la pared corrida (ε²).
- `fig4_artefacto_2p.png`: prueba de artefacto, signo de E frente a signo de D.
"""
open(c.BASE_PUB + "/LEEME.md", "w").write(leeme)

# ------------------------------------------------------------------ controles.md
F = []


def ctl(nombre, criterio, valor, pasa, fuente):
    F.append((nombre, criterio, valor, "pasa" if pasa is True else "NO pasa" if pasa is False else "medido", fuente))


ctl("Peso positivo en las tablas U₁", "0 elementos ρ₁ ≤ 0", str(sum(sum(v['n_no_positivos']) for v in T1['eps'].values())), T1["T5_pasa"], "01_tablas")
ctl("Tablas U₁ iguales a las de E4", "diferencia < 1e-12", f"{max(v['dif_max_con_cache_E4'] for v in T1['eps'].values()):.0e}", T1["TC_pasa"], "01_tablas")
ctl("T ≥ 0 elemento a elemento (todas las celdas)", "mínimo ≥ 0", f"{min(v['min_T'] for v in cel.values()):.1e}", min(v['min_T'] for v in cel.values()) >= 0, "06_analisis")
ctl("2p: autovector sin nodos (Perron) en todas las celdas", "0 nodos; mínimo/máximo ≥ −1e-12", f"{min(v['perron_min'] for k, v in cel.items() if k.startswith('2p')):.1e}",
    all(v['nodos_ok'] for k, v in cel.items() if k.startswith('2p')) and min(v['perron_min'] for k, v in cel.items() if k.startswith('2p')) >= -1e-12, "06_analisis")
ctl("2s: autovector con exactamente 1 nodo en todas las celdas", "1 nodo", "sí" if all(v['nodos_ok'] for k, v in cel.items() if k.startswith('2s')) else "no",
    all(v['nodos_ok'] for k, v in cel.items() if k.startswith('2s')), "06_analisis")
ctl("Residuo del autovector", "< 1e-10", f"{max(v['residuo_max'] for v in cel.values()):.1e}", max(v['residuo_max'] for v in cel.values()) < 1e-10, "06_analisis")
ctl("2p: E(camino, receta F3) compatible con el disparo (2 barras)", "todas las celdas", f"{c2p} de {n2p}", c2p == n2p, "06_analisis")
ctl("2s: E₁(camino, receta F3) compatible con el disparo (2 barras)", "todas las celdas", f"{c2s} de {n2s}", c2s == n2s, "06_analisis")
nc = sum(v['compatibles_corrida_2err'] for v in cel.values()); nt = n2p + n2s
ctl("E con pared corrida dentro de 2 barras (malla + Trotter) del disparo", "todas las celdas", f"{nc} de {nt}", nc == nt, "06_analisis")
ctl("Desfase constante de E con pared corrida (2p, R ≥ 200, ligado)", "sin criterio previo", f"{A['desfase_E_2p']['mediana']:+.2e}", None, "06_analisis")
ctl("Desfase constante de E con pared corrida (2s)", "sin criterio previo", f"{A['desfase_E_2s']['mediana']:+.2e}", None, "06_analisis")
ctl("K1: orden en h en el umbral 2p (R = 50, ε = 0.1)", "se esperaba 4 (receta F3)", f"{k1['eps']['0.1']['orden_h'][1]:.2f}", False, "05_controles")
ctl("K1: dR_ef/dh (2p)", "−0.5 ± 0.05", f"{k1['eps']['0.1']['coef_h']:+.3f}", abs(k1['eps']['0.1']['coef_h'] + 0.5) < 0.05, "05_controles")
ctl("K1: corrimiento/√ε con h → 0 (2p, ε = 0.05)", f"β = {k1['BETA']:.4f} ± 0.01", f"{k1['eps']['0.05']['corrimiento_sobre_sqrt_eps']:.4f}", abs(k1['eps']['0.05']['corrimiento_sobre_sqrt_eps'] - k1['BETA']) < 0.01, "05_controles")
ctl("K1: corrimiento/√ε con h → 0 (2p, ε = 0.2)", f"β = {k1['BETA']:.4f} ± 0.01", f"{k1['eps']['0.2']['corrimiento_sobre_sqrt_eps']:.4f}", abs(k1['eps']['0.2']['corrimiento_sobre_sqrt_eps'] - k1['BETA']) < 0.01, "05_controles")
ctl("K2: dR_ef/dh (2s)", "−0.5 ± 0.05", f"{k2['eps']['0.1']['coef_h']:+.3f}", abs(k2['eps']['0.1']['coef_h'] + 0.5) < 0.05, "05_controles")
ctl("K2: corrimiento/√ε con h → 0 (2s, ε = 0.05)", f"β ± 0.01", f"{k2['eps']['0.05']['corrimiento_sobre_sqrt_eps']:.4f}", abs(k2['eps']['0.05']['corrimiento_sobre_sqrt_eps'] - k1['BETA']) < 0.01, "05_controles")
for h in ("0.04", "0.02"):
    x = k3["h"][h]
    ctl(f"K3 (h = {h}): el autovalor usado para 2s es el segundo del espectro denso", "índice 1, |dif| < 1e-12", f"índice {x['indice_del_usado']}, dif {x['dif_denso']:+.0e}",
        x['indice_del_usado'] == 1 and abs(x['dif_denso']) < 1e-12, "05_controles")
    ctl(f"K3 (h = {h}): T simétrica y sin elementos negativos", "asimetría < 1e-15; 0 negativos", f"{x['asimetria']:.0e}; {x['elementos_negativos']}", x['asimetria'] < 1e-15 and x['elementos_negativos'] == 0, "05_controles")
    ctl(f"K3 (h = {h}): nodos de los autovectores 2.º y 3.º", "1 y 2", f"{x['nodos_v1']} y {x['nodos_v2']}", x['nodos_v1'] == 1 and x['nodos_v2'] == 2, "05_controles")
    ctl(f"K3 (h = {h}): T definida positiva", "ningún autovalor ≤ 0", f"{x['autovalores_no_positivos']} no positivos; mínimo {x['autovalor_min']:.1e}", x['autovalores_no_positivos'] == 0, "05_controles")
ctl("K4: E₁ por proyección de subespacio converge a la diagonalización", "|dif| < 1e-12 en τ ≥ 1000", f"{max(abs(f['dif_E1']) for f in K['K4']['filas'] if f['tau'] >= 1000):.1e}",
    max(abs(f['dif_E1']) for f in K['K4']['filas'] if f['tau'] >= 1000) < 1e-12, "05_controles")
ctl("K5: cambio de E al afinar la tabla U₁ (2p)", "sin criterio previo", f"{k5['2p']['dE']:+.2e}", None, "05_controles")
ctl("K5: cambio de E₁ al afinar la tabla U₀ (2s)", "sin criterio previo", f"{k5['2s']['dE']:+.2e}", None, "05_controles")
ctl("K5: el afinado de la tabla explica el desfase de 2p", "|dE| ≥ mitad del desfase", f"{abs(k5['2p']['dE']):.1e} frente a {abs(A['desfase_E_2p']['mediana']):.1e}", abs(k5['2p']['dE']) >= 0.5 * abs(A['desfase_E_2p']['mediana']), "05_controles, 06_analisis")
ctl("K6: orden en ε de la energía con pared corrida (ε = 0.2 → 0.025)", "entre 1.8 y 2.2 en los tres pasos", ", ".join(f"{x:.2f}" for x in k6['orden_resto']), all(1.8 < x < 2.2 for x in k6['orden_resto']), "05_controles")
ctl("K6: orden en ε del cruce de Y (25, 50) con pared corrida", "entre 1.8 y 2.2 en los tres pasos", ", ".join(f"{x:.2f}" for x in k6['orden_resto_cruce']), all(1.8 < x < 2.2 for x in k6['orden_resto_cruce']), "05_controles")
for k, nom in (("2p_Y", "2p, Y"), ("2p_y", "2p, y"), ("2s_y", "2s, y")):
    f = CR[k]["filas"]
    ctl(f"Cruces {nom}: receta F3 compatible con el disparo (2 barras)", "todos los pares", f"{sum(x['comp_receta'] for x in f)} de {len(f)}", all(x['comp_receta'] for x in f), "06_analisis")
    ctl(f"Cruces {nom}: pared corrida dentro de 2 barras (malla + Trotter)", "todos los pares", f"{sum(x['comp_corrida'] for x in f)} de {len(f)}", all(x['comp_corrida'] for x in f), "06_analisis")
    pe = CR[k]["potencia"]
    ex = CR[k]["exponente_local_receta"][-1]
    ctl(f"Cruces {nom}: exponente local del último par (camino, receta F3)", f"{pe} ± 0.15", f"{ex:.3f}", abs(ex - pe) < 0.15, "06_analisis")
    e = CR[k]["extrapolacion_receta"]
    ctl(f"δ_c ({nom}) por cruce con la integral de camino: el intervalo contiene la referencia", "|dif| ≤ barra", f"dif {e['dif_ref']:+.1e}, barra {e['err']:.1e}", e["contiene_ref"], "06_analisis")
    e = CR[k]["extrapolacion_corrida"]
    ctl(f"δ_c ({nom}), pared corrida: el intervalo contiene la referencia", "|dif| ≤ barra", f"dif {e['dif_ref']:+.1e}, barra {e['err']:.1e}", e["contiene_ref"], "06_analisis")
    e = CR[k]["extrapolacion_disparo"]
    ctl(f"δ_c ({nom}), misma extrapolación con el disparo", "|dif| ≤ barra", f"dif {e['dif_ref']:+.1e}, barra {e['err']:.1e}", e["contiene_ref"], "06_analisis")
ctl("Disparo: (Y−1)R → 9A²/5 en el umbral 2p", "diferencia relativa < 0.5 % en R = 6400", f"{p['Y_menos_1_por_R'][-1]['valor'] / p['aY'] - 1:+.2e}", abs(p['Y_menos_1_por_R'][-1]['valor'] / p['aY'] - 1) < 5e-3, "06_analisis")
ctl("Disparo: coeficiente del cruce de Y frente a 27A⁴/(140S)", "< 1 % en el par (1600, 3200)", f"{p['b4_medido_disparo'] / p['b4'] - 1:+.2e}", abs(p['b4_medido_disparo'] / p['b4'] - 1) < 1e-2, "06_analisis")
ctl("Disparo: coeficiente del cruce de y frente a A²/(4S)", "< 1 % en el par (1600, 3200)", f"{p['a3_medido_disparo'] / p['a3'] - 1:+.2e}", abs(p['a3_medido_disparo'] / p['a3'] - 1) < 1e-2, "06_analisis")
ctl("Disparo: cruce 2s frente a α/R² + β/R³ (r_e del 2s)", "< 1 % desde el par (200, 400)", f"{D2['cruces']['2s_y'][3]['rel_pred']:+.1e}", abs(D2['cruces']['2s_y'][3]['rel_pred']) < 1e-2, "02_disparo_cruces")
ctl("Disparo: y(δ_c(2s), R) → 1/4", "|y − 1/4| < 1e-3 en R = 6400", f"{A['umbral_2s_y'][-1]['valor'] - 0.25:+.1e}", abs(A['umbral_2s_y'][-1]['valor'] - 0.25) < 1e-3, "06_analisis")
ctl("Artefacto 2p: E > 0 en R = 25, 50, 100 en los 8 desplazamientos (el signo no distingue)", "todos +", "sí" if all(v['signo'] == '+' for f in art for v in f['E'].values()) else "no",
    all(v['signo'] == '+' for f in art for v in f['E'].values()), "06_analisis")
ctl("Artefacto 2p: el signo de D clasifica como ligados los 3 casos ligados (ambos pares)", "6 de 6", f"{sum(f['D'][k]['acierta'] for f in art if f['ligado_real'] for k in ('Y_25', 'Y_50'))} de 6",
    all(f['D'][k]['acierta'] for f in art if f['ligado_real'] for k in ('Y_25', 'Y_50')), "06_analisis")
for R in (25, 50):
    n = sum(f['D'][f'Y_{R}']['acierta'] for f in art)
    ctl(f"Artefacto 2p: cruce crudo, par ({R}, {2 * R}), acierta los 8 casos", "8 de 8", f"{n} de 8", n == 8, "06_analisis")
    n = sum(f['D'][f'Y_{R}']['corregido_acierta'] for f in art); ni = sum(f['D'][f'Y_{R}']['veredicto_corregido'] == 'indeciso' for f in art)
    ctl(f"Artefacto 2p: cruce corregido, par ({R}, {2 * R}), acierta los 8 casos", "8 de 8", f"{n} de 8 ({ni} indecisos, 0 errores)" if n + ni == 8 else f"{n} de 8", n == 8, "06_analisis")

np_ = sum(x[3] == "pasa" for x in F); nn = sum(x[3] == "NO pasa" for x in F); nm = sum(x[3] == "medido" for x in F)
ctr = f"""# Controles de `calculos/camino_l` (cruce de cajas con la integral de camino, 2p y 2s)

Tabla escrita por `codigo/08_informe.py` a partir de `resultados/*.json`. {len(F)} controles: {np_} pasan, {nn} no pasan y {nm}
se midieron sin criterio. Aviso: los umbrales de esta tabla se escribieron en `08_informe.py` después de ver los
resultados (no hubo un archivo de criterios previo); lo único fijado antes de correr la integral de camino fue la
receta (h, ε, barra), las rejillas de δ y la forma de la extrapolación en R, que se eligió con el disparo.

| # | control | criterio | valor | resultado | JSON |
|---|---|---|---|---|---|
""" + "\n".join(f"| {i + 1} | {a} | {b} | {v} | {r} | `{s}.json` |".replace(", 06_analisis.json", ".json`, `06_analisis.json") for i, (a, b, v, r, s) in enumerate(F)) + f"""

## Por qué no pasan los que no pasan

- **Orden en h = 4** (K1): cerca del umbral el error de malla es de orden 1 porque la malla corre la pared h/2. No es
  un fallo del cálculo sino de la hipótesis de la receta; la barra de la receta F3 lo cubre porque incluye |pared|, y la
  variante de pared corrida lo corrige.
- **Corrimiento/√ε con ε = 0.2 (2p)**: se aparta de β más de 0.01; a ε grande hay términos de orden superior en √ε/R.
  Con ε = 0.05 pasa.
- **Celdas 2p de R = 400 no compatibles, pared corrida fuera de 2 barras, cruces de 2p con pared corrida fuera de 2
  barras, par (400, 800) de y con la receta F3**: todos son el mismo efecto, el desfase constante de {A['desfase_E_2p']['mediana']:+.1e} en E
  ({CR['2p_y']['filas'][-1]['dif_corrida']:+.1e} en el cruce), mayor que las barras nominales de esos casos. La barra final de δ_c lo incluye como
  término de tabla.
- **El afinado de la tabla no explica el desfase** (K5): explica {abs(k5['2p']['dE']) / abs(A['desfase_E_2p']['mediana']):.0%} del desfase. Origen no identificado.
- **T definida positiva** (K3): hay autovalores negativos de orden 10⁻¹² por el corte de la banda; no afectan a los
  autovalores cercanos a 1 que se usan.
- **Orden en ε con pared corrida** (K6): 2 en los dos primeros pasos; el paso a ε = 0.025 se sale porque el resto ya
  es del tamaño de lo que deja el modelo R_ef (energía) o cambia de signo (cruce).
- **Cruce crudo en la prueba de artefacto**: falla solo en la franja δ_c < δ < δ*(R, 2R), que es su resolución
  (el cruce es una cota superior de δ_c). El cruce corregido no comete errores; en el par (25, 50) deja casos indecisos.
"""
open(c.BASE_PUB + "/controles.md", "w").write(ctr)
c.guardar("08_informe", dict(controles=[dict(n=i + 1, control=a, criterio=b, valor=v, resultado=r, json=s) for i, (a, b, v, r, s) in enumerate(F)],
                             pasan=np_, no_pasan=nn, medidos=nm))
print(f"LEEME.md y controles.md escritos; {len(F)} controles: {np_} pasan, {nn} no pasan, {nm} medidos")
for x in F:
    if x[3] != "pasa":
        print("  ", x[3], "|", x[0], "|", x[2])
