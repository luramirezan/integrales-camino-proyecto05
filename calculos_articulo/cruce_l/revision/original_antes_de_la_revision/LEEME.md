# Cruce de cajas para ℓ ≥ 1 y para estados excitados s (aporte original, artículo final v2)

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
   corrimiento de fase: r₁ = -0.302564 y r₂ = -1.0847e-03; desviación relativa de la fórmula +2e-12 (2p) y -3e-11 (3d).
   La pista del encargo, E(R) ≈ −3/(r₁R³) en el umbral, es correcta; con la primera corrección,
   E = [S d + (2ℓ+1)A²/(2R^(2ℓ+1))]/(1 − ν_ℓA²/R^(2ℓ−1)), ν₁ = 9/5, ν₂ = 25/21 (1 − ν_ℓA²/R^(2ℓ−1) es la norma del estado recortado).
2. **Ley del cruce de y = 2R²E/π²: R^−(2ℓ+1)**, es decir R⁻³ (2p) y R⁻⁵ (3d), también para ℓ = 2. Cocientes sucesivos medidos
   (pares desde 200/400): 2p: 8.29, 8.14, 8.07 (teórico 8); 3d: 32.08, 32.01, 32.00 (teórico 32).
   Pendientes log-log: -3.029 y -5.001.
   Coeficiente con primera corrección frente a lo medido en el par 1600/3200: +6e-05 (2p) y +1e-06 (3d).
3. **Nueva variable: el cruce de Y ∝ R^(2ℓ+1)E converge como R^−4ℓ** (R⁻⁴ para 2p, R⁻⁸ para 3d) y no necesita conocer A².
   2p: cocientes 16.37, 16.19, 16.09 (teórico 16), medido/predicho − 1 = +5.9e-03 en 1600/3200.
   3d: cocientes 148.15, 230.66 (teórico 256; aún preasintótico) y medido/predicho − 1 = -3.2e-02 en 400/800;
   desde el par 800/1600 el cruce (6.4e-16) queda bajo el piso numérico (4e-16) y no se usa.
   El modelo de rango efectivo completo reproduce los cruces de Y a 7e-06 (2p, R ≥ 200) y 1e-04 (3d, pares 200/400 y 400/800).
4. **El cruce de y no mejora al signo cuando ℓ ≥ 1; el de Y sí.** Ventana de δ mal clasificada con cajas de hasta 1600:
   2p: signo 1.9e-08, cruce de y 2.6e-08, cruce de Y 1.7e-10;
   3d: signo 1.8e-11, y 1.7e-10, Y 6.4e-16 (este último bajo el piso numérico; con cajas de hasta 800: signo 5.7e-10, Y 1.5e-13).
   Predicción: ventana_y/ventana_signo = 4/3 (p) y 28/3 (d) a igual caja mayor. El signo falla solo del lado ligado y los cruces solo del no
   ligado, así que **δ₀(2R) < δ_c < δ*(R, 2R)** encierra el umbral sin extrapolar.
5. **2s: mismo punto fijo que el 1s y ley 1/R²** con las constantes del canal s en δ_c(2s): r_e = 12.7714 (1s: 1.7806) y c = 1.31696.
   Cocientes 4.21, 4.10, 4.05 (teórico 4); medido frente a π²r_e/(16cR²) + 3π²r_e²/(32cR³): +1.2e-04 en 1600/3200.
   Valor en el cruce 1600/3200: y* = 0.25302 (predicho 1/4 + 3r_e/(8R) = 0.25299); ⟨r⟩/R = 0.3016 (punto fijo 0.2974);
   P_ext = 0.1847 (punto fijo 1/2 − 1/π = 0.1817). Como r_e(2s) es 7.2 veces el del 1s, la serie tarda más: el par 25/50 no es asintótico.
6. **Valores de y:** en δ_c tiende a 0 para ℓ ≥ 1 (R = 1600: 1.27e-03 en 2p, 2.05e-06 en 3d); por encima del umbral tiende a
   (x_ℓ/π)² = 2.0457 (medido 2.0455 en R = 800, d = 0.02) y 3.3656 (medido 3.3656). En la variable τ = S(δ − δ_c)R² la función de
   escala es una línea quebrada (cruce evitado entre la resonancia E = S d y el modo libre): el umbral con barrera centrífuga se comporta
   como una transición de primer orden; el de onda s, como una continua.
7. **Testigo de localización para ℓ ≥ 1.** ⟨r⟩/R y P_ext (probabilidad en R/2 < r < R) tienden a 0 en el umbral y saltan al valor del modo
   libre (P_ext = 0.716 para p, 0.846 para d) en τ = x_ℓ²/2: son un escalón que se acerca a δ_c como R⁻², útil solo cualitativamente.
   El observable con punto fijo es **Π = R^(2ℓ−1) P_ext → κ_ℓA²** (κ₁ = 71/160, κ₂ = 1.72507): Π(δ_c, 1600)/(κ_ℓA²) = 1.00936 (2p, predicho 1.00930)
   y 1.00001 (3d). Su cruce converge como R^−(2ℓ+1) con coeficiente α_Π = α_y × 4.995 (2p) y × 3.539 (3d): medido/predicho − 1 =
   +3.5e-03 (2p, 1600/3200) y -1.2e-02 (3d, 800/1600). Es el segundo testigo (función de onda, no energía), no el mejor estimador.
8. **Umbrales a partir de los cruces** (sin usar la condición de energía cero; Richardson con los exponentes teóricos; barra = diferencia
   entre las dos últimas extrapolaciones o piso numérico):

   | estado | variable | un paso | dos pasos | intervalo sin extrapolar [δ₀(3200), δ*] |
   |---|---|---|---|---|
   | 2s | y | 0.3102092442617 ± 3e-07 (dif. con E4 -4e-08) | 0.3102092840865 ± 2e-08 (dif. con E4 +1e-09) | [0.3099715557, 0.3102116477] |
   | 2p | Y | 0.2202168066065 ± 2e-12 (dif. con E4 -9e-14) | 0.2202168066066 ± 4e-15 (dif. con E4 -3e-14) | [0.2202168042054, 0.2202168066168] |
   | 2p | y | 0.2202168065742 ± 5e-10 (dif. con E4 -3e-11) | 0.2202168066073 ± 2e-11 (dif. con E4 +7e-13) | |
   | 3d | y | 0.0913451207717 ± 6e-14 (dif. con E4 +3e-14) | 0.0913451207717 ± 5e-15 (dif. con E4 +3e-14) | [0.0913451207712, 0.0913451207719] |
   | 3d | Y | 0.0913451207717 ± 1e-11 (dif. con E4 +5e-14) | — | |
   | 1s | y | 1.1906124197693 ± 9e-09 (dif. con E4 -1e-09) | 1.1906124210638 ± 5e-11 (dif. con E4 +3e-12) | [1.1901906990, 1.1906130009] |

   **Barra honesta:** por debajo de ~1e-13 las barras de la tabla no son creíbles como error absoluto: los cruces y el umbral de energía cero
   comparten integrador, y nuestro δ_c de energía cero difiere del de E4 en -2.7e-14 (2p) y +3.2e-14 (3d) (la referencia está dada
   a 13 cifras). Por eso los dos controles C12 de «dos pasos» con barra de 1e-15 **no pasan**. Con un piso de 1e-13 impuesto a mano
   a la barra (decisión nuestra, para revisar), lo que se puede afirmar es: δ_c(2s) = 0.3102092840865 ± 2e-08, δ_c(2p) = 0.2202168066065 ± 2e-12,
   δ_c(3d) = 0.0913451207717 ± 1e-13; los tres contienen el valor de E4.
9. **Prueba de artefacto** (δ = δ_c(1 ∓ 1e-4), cajas 50 y 100): el signo de E(100) da «no ligado» en los dos lados (falla en el ligado) para 2p y 3d;
   el cruce de Y clasifica bien los dos; el cruce de y falla del lado no ligado. Caja menor del par a partir de la cual Y acierta siempre, para
   ε = 1e-6: 2p ligado 25, no ligado 200; 3d ligado 100, no ligado 25; el signo necesita una caja de
   800 (2p) y 400 (3d) para el lado ligado. Para el 2s con ε = 1e-3 el signo no acierta el lado ligado con ninguna caja hasta 1600 y el cruce de y acierta
   desde el par 25/50 (tabla completa en `tablas.md`). Controles negativos (Yukawa repulsivo en ℓ = 0, 1, 2; atractivo con δ entre 2δ_c y 10δ_c en ℓ = 1, 2): ningún cruce; para ℓ ≥ 1,
   R^(2ℓ+1)E crece siempre con R (veredicto «no ligado» correcto), mientras que en el repulsivo y baja con R sin cambiar de signo en δ (como en E2).
10. **Diferencias finitas:** 12 niveles con |dif| máxima 4e-11; cruce de y del par 50/100: dif -4e-09 (2s), -7e-11 (2p), +5e-13 (3d).
    Los cruces del 1s coinciden con los de E2 a máx 1.1e-11 en 6 pares.
11. **Costo:** los 84 cruces (4 estados, 7 pares, 3 observables) tomaron 422 s en un núcleo, igual para R = 25 que para R = 1600.

## Controles

89 de 93 pasan (`controles.md`). No pasan:

- **C6-3d-Y** — exponente local del cruce de Y (3d) entre los pares 200/400 y 400/800: 7.850 (cociente 230.66, teórico 256) (criterio: |exp − 8| ≤ 0.1).
- **C12-2p-Y-2** — δ_c(2p) extrapolado de los cruces de Y (Richardson de dos pasos, exponentes teóricos) frente a la referencia de E4: 0.2202168066066 ± 3.6e-15 (dif -2.7e-14) (criterio: |dif| ≤ barra propia).
- **C12-3d-y-2** — δ_c(3d) extrapolado de los cruces de y (Richardson de dos pasos, exponentes teóricos) frente a la referencia de E4: 0.0913451207717 ± 5.1e-15 (dif +3.2e-14) (criterio: |dif| ≤ barra propia).
- **C15-3d** — número de nodos interiores del nivel en las 210 celdas de la rejilla (3d): 3 celdas distintas (criterio: = 0 en todas).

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
- El cruce de Π del 3d en 1600/3200 tiene barra numérica de 4e-12 (P_ext ~ 7e-06) y no se usa.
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
