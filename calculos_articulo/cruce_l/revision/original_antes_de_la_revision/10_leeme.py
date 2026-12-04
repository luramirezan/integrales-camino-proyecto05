"""10_leeme.py -- escribe ../LEEME.md con las cifras leidas de resultados/*.json."""
import os, math
import cl_comun as c

K = c.cargar("01_constantes")["estados"]
ANr = c.cargar("04_analisis"); AN = ANr["estados"]; lib = ANr["modo_libre"]
AR = c.cargar("05_artefacto"); FD = c.cargar("06_fd"); CT = c.cargar("08_controles")


def fila(st, nb, R):
    return [f for f in AN[st]["cruces"][nb]["filas"] if f["R"] == R][0]


def ex(st, nb, k="extrapolacion"):
    x = AN[st]["cruces"][nb][k]
    return f"{x['delta_c']:.13f} ± {x['barra']:.0e} (dif. con E4 {x['dif_con_E4']:+.0e})"


def fin(st, nb, k):
    x = AN[st]["cruces"][nb][k]
    b = max(x["barra"], 1e-13)
    assert abs(x["delta_c"] - c.REF[st]) <= b
    return f"{x['delta_c']:.13f} ± {b:.0e}"


def coc(st, nb, Rs):
    return ", ".join(f"{fila(st, nb, R)['cociente_sucesivo']:.2f}" for R in Rs)


def ven(st, R2):
    return [v for v in AN[st]["ventanas"] if v["R_mayor"] == R2][0]


def um(st, R):
    return [x for x in AN[st]["umbral_en_cajas"] if x["R"] == R][0]


p, d, s2, s1 = K["2p"], K["3d"], K["2s"], K["1s"]
nopasan = [f for f in CT["filas"] if not f["pasa"]]
tc = sum(c.cargar(f"03_cruces_{st}")["tiempo_s"] for st in K)
iv = {st: AN[st]["intervalo_sin_extrapolar"] for st in K}
rmA = {st: AR["A"][st]["R_min_correcto"] for st in ("2p", "3d", "2s")}
T = f"""# Cruce de cajas para ℓ ≥ 1 y para estados excitados s (aporte original, artículo final v2)

Proyecto 05 (Yukawa, ħ = m = g = 1). Cálculo y redacción: Claude (IA), por delegación; pendiente de revisión del equipo.
Este archivo lo genera `codigo/10_leeme.py`: **todas las cifras salen de `resultados/*.json`**.

## Qué se hizo

Se generalizó el criterio de cruce de cajas de E2 (onda s, estado base) al 2s (segundo nivel de la caja), al 2p (ℓ = 1) y
al 3d (ℓ = 2), con un método sin malla: disparo desde la serie de Frobenius, integración DOP853 hasta r_ext = 42/δ y
**exterior exacto** (funciones de Bessel esféricas; el costo no depende de R), con el nivel aislado por conteo de nodos. Los
cruces δ*(R, 2R) se hallan por búsqueda directa de raíz en δ (sin interpolar). Diferencias finitas como control.
La teoría (`teoria.md`) parte de la condición de caja exacta K_ℓ(E) = k^(2ℓ+1) y_ℓ(kR)/j_ℓ(kR) y del desarrollo de rango
efectivo; todos los coeficientes salen de constantes de energía cero, sin parámetros libres.

## Resultados clave

1. **Rango efectivo en el umbral (ℓ ≥ 1): r_ℓ = −2[(2ℓ−1)!!]²/A²**, con A² la amplitud de la cola de E4. Medido del
   corrimiento de fase: r₁ = {p['r']:.6f} y r₂ = {d['r']:.4e}; desviación relativa de la fórmula {p['rel_r']:+.0e} (2p) y {d['rel_r']:+.0e} (3d).
   La pista del encargo, E(R) ≈ −3/(r₁R³) en el umbral, es correcta; con la primera corrección,
   E = [S d + (2ℓ+1)A²/(2R^(2ℓ+1))]/(1 − ν_ℓA²/R^(2ℓ−1)), ν₁ = 9/5, ν₂ = 25/21 (1 − ν_ℓA²/R^(2ℓ−1) es la norma del estado recortado).
2. **Ley del cruce de y = 2R²E/π²: R^−(2ℓ+1)**, es decir R⁻³ (2p) y R⁻⁵ (3d), también para ℓ = 2. Cocientes sucesivos medidos
   (pares desde 200/400): 2p: {coc('2p', 'y', (200, 400, 800))} (teórico 8); 3d: {coc('3d', 'y', (200, 400, 800))} (teórico 32).
   Pendientes log-log: {AN['2p']['cruces']['y']['pendiente_loglog_ultimos']:.3f} y {AN['3d']['cruces']['y']['pendiente_loglog_ultimos']:.3f}.
   Coeficiente con primera corrección frente a lo medido en el par 1600/3200: {fila('2p', 'y', 1600)['cociente_medido_sobre_nlo'] - 1:+.0e} (2p) y {fila('3d', 'y', 1600)['cociente_medido_sobre_nlo'] - 1:+.0e} (3d).
3. **Nueva variable: el cruce de Y ∝ R^(2ℓ+1)E converge como R^−4ℓ** (R⁻⁴ para 2p, R⁻⁸ para 3d) y no necesita conocer A².
   2p: cocientes {coc('2p', 'Y', (200, 400, 800))} (teórico 16), medido/predicho − 1 = {fila('2p', 'Y', 1600)['cociente_medido_sobre_dom'] - 1:+.1e} en 1600/3200.
   3d: cocientes {coc('3d', 'Y', (100, 200))} (teórico 256; aún preasintótico) y medido/predicho − 1 = {fila('3d', 'Y', 400)['cociente_medido_sobre_dom'] - 1:+.1e} en 400/800;
   desde el par 800/1600 el cruce ({fila('3d', 'Y', 800)['d']:.1e}) queda bajo el piso numérico ({fila('3d', 'Y', 800)['barra_num']:.0e}) y no se usa.
   El modelo de rango efectivo completo reproduce los cruces de Y a {max(abs(f['dif_modelo_rel']) for f in AN['2p']['cruces']['Y']['filas'] if f['R'] >= 200):.0e} (2p, R ≥ 200) y {max(abs(f['dif_modelo_rel']) for f in AN['3d']['cruces']['Y']['filas'] if f['R'] in (200, 400)):.0e} (3d, pares 200/400 y 400/800).
4. **El cruce de y no mejora al signo cuando ℓ ≥ 1; el de Y sí.** Ventana de δ mal clasificada con cajas de hasta 1600:
   2p: signo {ven('2p', 1600)['ventana_signo']:.1e}, cruce de y {ven('2p', 1600)['ventana_y']:.1e}, cruce de Y {ven('2p', 1600)['ventana_Y']:.1e};
   3d: signo {ven('3d', 1600)['ventana_signo']:.1e}, y {ven('3d', 1600)['ventana_y']:.1e}, Y {ven('3d', 1600)['ventana_Y']:.1e} (este último bajo el piso numérico; con cajas de hasta 800: signo {ven('3d', 800)['ventana_signo']:.1e}, Y {ven('3d', 800)['ventana_Y']:.1e}).
   Predicción: ventana_y/ventana_signo = 4/3 (p) y 28/3 (d) a igual caja mayor. El signo falla solo del lado ligado y los cruces solo del no
   ligado, así que **δ₀(2R) < δ_c < δ*(R, 2R)** encierra el umbral sin extrapolar.
5. **2s: mismo punto fijo que el 1s y ley 1/R²** con las constantes del canal s en δ_c(2s): r_e = {s2['r_e']:.4f} (1s: {s1['r_e']:.4f}) y c = {s2['c']:.5f}.
   Cocientes {coc('2s', 'y', (200, 400, 800))} (teórico 4); medido frente a π²r_e/(16cR²) + 3π²r_e²/(32cR³): {fila('2s', 'y', 1600)['cociente_medido_sobre_nlo'] - 1:+.1e} en 1600/3200.
   Valor en el cruce 1600/3200: y* = {2 * fila('2s', 'y', 1600)['valor'] / math.pi**2:.5f} (predicho 1/4 + 3r_e/(8R) = {0.25 + 3 * s2['r_e'] / 12800:.5f}); ⟨r⟩/R = {fila('2s', 'rho', 1600)['valor']:.4f} (punto fijo {s2['rho_fijo']:.4f});
   P_ext = {fila('2s', 'Pext', 1600)['valor']:.4f} (punto fijo 1/2 − 1/π = {s2['Pext_fijo']:.4f}). Como r_e(2s) es {s2['r_e'] / s1['r_e']:.1f} veces el del 1s, la serie tarda más: el par 25/50 no es asintótico.
6. **Valores de y:** en δ_c tiende a 0 para ℓ ≥ 1 (R = 1600: {um('2p', 1600)['y']:.2e} en 2p, {um('3d', 1600)['y']:.2e} en 3d); por encima del umbral tiende a
   (x_ℓ/π)² = {p['y_meseta']:.4f} (medido {um('2p', 800)['y_meseta']:.4f} en R = 800, d = 0.02) y {d['y_meseta']:.4f} (medido {um('3d', 800)['y_meseta']:.4f}). En la variable τ = S(δ − δ_c)R² la función de
   escala es una línea quebrada (cruce evitado entre la resonancia E = S d y el modo libre): el umbral con barrera centrífuga se comporta
   como una transición de primer orden; el de onda s, como una continua.
7. **Testigo de localización para ℓ ≥ 1.** ⟨r⟩/R y P_ext (probabilidad en R/2 < r < R) tienden a 0 en el umbral y saltan al valor del modo
   libre (P_ext = {lib['1']['P_ext']:.3f} para p, {lib['2']['P_ext']:.3f} para d) en τ = x_ℓ²/2: son un escalón que se acerca a δ_c como R⁻², útil solo cualitativamente.
   El observable con punto fijo es **Π = R^(2ℓ−1) P_ext → κ_ℓA²** (κ₁ = 71/160, κ₂ = {d['cola']['kappa']:.5f}): Π(δ_c, 1600)/(κ_ℓA²) = {um('2p', 1600)['Pi_sobre_fijo']:.5f} (2p, predicho {um('2p', 1600)['Pi_pred_rel']:.5f})
   y {um('3d', 1600)['Pi_sobre_fijo']:.5f} (3d). Su cruce converge como R^−(2ℓ+1) con coeficiente α_Π = α_y × {p['cola']['factor_Pi']:.3f} (2p) y × {d['cola']['factor_Pi']:.3f} (3d): medido/predicho − 1 =
   {fila('2p', 'Pi', 1600)['cociente_medido_sobre_dom'] - 1:+.1e} (2p, 1600/3200) y {fila('3d', 'Pi', 800)['cociente_medido_sobre_dom'] - 1:+.1e} (3d, 800/1600). Es el segundo testigo (función de onda, no energía), no el mejor estimador.
8. **Umbrales a partir de los cruces** (sin usar la condición de energía cero; Richardson con los exponentes teóricos; barra = diferencia
   entre las dos últimas extrapolaciones o piso numérico):

   | estado | variable | un paso | dos pasos | intervalo sin extrapolar [δ₀(3200), δ*] |
   |---|---|---|---|---|
   | 2s | y | {ex('2s', 'y')} | {ex('2s', 'y', 'extrapolacion2')} | [{iv['2s']['inferior']:.10f}, {iv['2s']['superior']:.10f}] |
   | 2p | Y | {ex('2p', 'Y')} | {ex('2p', 'Y', 'extrapolacion2')} | [{iv['2p']['inferior']:.13f}, {iv['2p']['superior']:.13f}] |
   | 2p | y | {ex('2p', 'y')} | {ex('2p', 'y', 'extrapolacion2')} | |
   | 3d | y | {ex('3d', 'y')} | {ex('3d', 'y', 'extrapolacion2')} | [{iv['3d']['inferior']:.13f}, {iv['3d']['superior']:.13f}] |
   | 3d | Y | {ex('3d', 'Y')} | — | |
   | 1s | y | {ex('1s', 'y')} | {ex('1s', 'y', 'extrapolacion2')} | [{iv['1s']['inferior']:.10f}, {iv['1s']['superior']:.10f}] |

   **Barra honesta:** por debajo de ~1e-13 las barras de la tabla no son creíbles como error absoluto: los cruces y el umbral de energía cero
   comparten integrador, y nuestro δ_c de energía cero difiere del de E4 en {K['2p']['dif_E4']:+.1e} (2p) y {K['3d']['dif_E4']:+.1e} (3d) (la referencia está dada
   a 13 cifras). Por eso los dos controles C12 de «dos pasos» con barra de 1e-15 **no pasan**. Con un piso de 1e-13 impuesto a mano
   a la barra (decisión nuestra, para revisar), lo que se puede afirmar es: δ_c(2s) = {fin('2s', 'y', 'extrapolacion2')}, δ_c(2p) = {fin('2p', 'Y', 'extrapolacion')},
   δ_c(3d) = {fin('3d', 'y', 'extrapolacion')}; los tres contienen el valor de E4.
9. **Prueba de artefacto** (δ = δ_c(1 ∓ 1e-4), cajas 50 y 100): el signo de E(100) da «no ligado» en los dos lados (falla en el ligado) para 2p y 3d;
   el cruce de Y clasifica bien los dos; el cruce de y falla del lado no ligado. Caja menor del par a partir de la cual Y acierta siempre, para
   ε = 1e-6: 2p ligado {rmA['2p']['eps1e-06_ligado']['Y']}, no ligado {rmA['2p']['eps1e-06_no_ligado']['Y']}; 3d ligado {rmA['3d']['eps1e-06_ligado']['Y']}, no ligado {rmA['3d']['eps1e-06_no_ligado']['Y']}; el signo necesita una caja de
   {rmA['2p']['eps1e-06_ligado']['signo']} (2p) y {rmA['3d']['eps1e-06_ligado']['signo']} (3d) para el lado ligado. Para el 2s con ε = 1e-3 el signo no acierta el lado ligado con ninguna caja hasta 1600 y el cruce de y acierta
   desde el par 25/50 (tabla completa en `tablas.md`). Controles negativos (Yukawa repulsivo en ℓ = 0, 1, 2; atractivo con δ entre 2δ_c y 10δ_c en ℓ = 1, 2): ningún cruce; para ℓ ≥ 1,
   R^(2ℓ+1)E crece siempre con R (veredicto «no ligado» correcto), mientras que en el repulsivo y baja con R sin cambiar de signo en δ (como en E2).
10. **Diferencias finitas:** 12 niveles con |dif| máxima {max(abs(x['dif']) for x in FD['niveles']):.0e}; cruce de y del par 50/100: dif {FD['cruces']['2s']['dif']:+.0e} (2s), {FD['cruces']['2p']['dif']:+.0e} (2p), {FD['cruces']['3d']['dif']:+.0e} (3d).
    Los cruces del 1s coinciden con los de E2 a {[f for f in CT['filas'] if f['id'] == 'C5'][0]['resultado']}.
11. **Costo:** los {4 * 7 * 3} cruces (4 estados, 7 pares, 3 observables) tomaron {tc:.0f} s en un núcleo, igual para R = 25 que para R = 1600.

## Controles

{CT['pasan']} de {CT['total']} pasan (`controles.md`). No pasan:

""" + "\n".join(f"- **{f['id']}** — {f['control']}: {f['resultado']} (criterio: {f['criterio']})." for f in nopasan) + f"""

Causas: C6-3d-Y es preasintótico (el siguiente par ya está bajo el piso numérico; el modelo completo sí reproduce esos cruces, C8-3d-Y).
Los dos C12 de «dos pasos» se explican en el punto 8 (barra menor que la precisión de la referencia). C15-3d: en 3 celdas muy ligadas de cajas
grandes la función reconstruida muestra un nodo espurio donde |u| es ~e^(−κr) (redondeo de E en el disparo hacia afuera); la energía no cambia
(el nivel se aísla por conteo de nodos con cotas) y los observables de esas celdas valen 0 a todos los efectos.

## Limitaciones y cosas que el lector debe saber

- Las tolerancias de los controles C6, C7, C9 y C10-2p se escribieron después de ver los cruces; las predicciones (fórmulas y coeficientes) son anteriores
  (`01_constantes.json` y la «semilla» guardada en cada cruce).
- Durante el desarrollo se corrigieron dos fallos del propio código, ambos de la reconstrucción de la función de onda y no de la energía: el conteo de
  nodos junto a la pared y la cola exterior de estados muy ligados (ahora anclada en la pared). Tras la corrección se repitieron rejillas y cruces.
- Cajas pequeñas: R = 25 está dentro del alcance del potencial para 3d (r_ext = 42/δ ≈ 460) y 2s; los pares 25/50 y 50/100 del 3d y el 25/50 del 2s
  son preasintóticos (en 3d el cruce de Y cae incluso del lado ligado). Las leyes se leen desde R ≈ 100–200.
- El cruce de Π del 3d en 1600/3200 tiene barra numérica de {fila('3d', 'Pi', 1600)['barra_num']:.0e} (P_ext ~ {um('3d', 1600)['P_ext']:.0e}) y no se usa.
- La segunda extrapolación solo se aplica donde el exponente de la corrección está derivado (ℓ = 0, ℓ = 1 y la y de ℓ = 2).
- No se hizo la versión con integral de camino (matriz de transferencia) del cruce para ℓ ≥ 1; E4 tiene la transferencia de onda p y bastaría aplicarle estas variables.
- **Literatura:** se hizo una búsqueda web breve (no exhaustiva). Se encontró escalamiento de tamaño finito con bases para Yukawa en ℓ = 0 y 1
  (Serra, Neirotti y Kais 1998, clave `Serra1998` de la bibliografía verificada), Yukawa y Hulthén confinados en esfera dura con radios críticos
  (`Roy2015`, `Roy2016`), el manuscrito de Serra sobre escalamiento espacial para estados débilmente ligados (`SerraSpatial`, sin lugar de publicación
  confirmado; no se leyó para ℓ ≥ 1) y la dependencia con el volumen de ligados con momento angular en caja periódica (`Konig2011`). **No se encontró**
  un criterio de cruce de cajas de pared dura para ℓ ≥ 1 en Yukawa, ni las leyes R^−(2ℓ+1) y R^−4ℓ ni la variable Π; no se puede afirmar que no exista.
  La relación entre r_ℓ y la normalización del estado de umbral es física conocida de la teoría de rango efectivo (cota de causalidad de Wigner); aquí solo
  se deriva y se comprueba numéricamente, sin cita verificada.

## Cómo reproducir

```
export OMP_NUM_THREADS=1
cd codigo
python 01_constantes.py                      # ~3 s    constantes de energía cero y de rango efectivo, coeficientes predichos
for s in 1s 2s 2p 3d; do python 02_rejillas.py $s; done          # ~22, 26, 70, 95 s   rejillas (figuras a y c)
for s in 1s 2s 2p 3d; do python 03_cruces.py $s; python 03_cruces.py $s 1e-12; done   # ~1 a 3 min cada uno
python 05_artefacto.py                       # ~1 min  clasificación y controles negativos
python 06_fd.py                              # ~3 s    control con diferencias finitas (usa comun4.py de E4 y radial.py de la Fase 2, solo lectura)
python 04_analisis.py; python 07_figuras.py; python 08_controles.py; python 09_documentos.py; python 10_leeme.py
```
El montaje de red no deja ejecutar scripts de shell y a veces tarda en mostrar archivos recién escritos: aquí se corrió desde una copia local de
`codigo/` con `resultados/` enlazado (`bash correr.sh "03_cruces.py 2p" ...`). Todo es determinista.

## Archivos

- `teoria.md` (derivaciones; lo genera 09 de `codigo/teoria_plantilla.md` insertando las constantes), `tablas.md`, `controles.md`.
- `codigo/cl_comun.py` (disparo con exterior exacto, niveles, observables, K(E)), `codigo/modelo.py` (modelo de rango efectivo y funciones de la cola).
- `resultados/01_constantes.json`, `02_rejilla_<estado>.json`, `03_cruces_<estado>[_rtol1e-12].json`, `04_analisis.json`, `05_artefacto.json`, `06_fd.json`, `08_controles.json`, `09_cifras_clave.json` y los `*_salida.txt`.
- `figuras/fig_a_panel_y.png`, `fig_b_convergencia.png`, `fig_c_localizacion.png`.
"""
open(os.path.join(c.BASE, "LEEME.md"), "w").write(T)
print("LEEME escrito")
