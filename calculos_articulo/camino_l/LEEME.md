# Cruce de cajas con la integral de camino fuera del estado base: onda p (2p) y estado excitado 2s

Proyecto 05 (Yukawa), artículo final v2, carpeta `calculos/camino_l/`. Cálculo y redacción: Claude (IA), por encargo
del flujo de trabajo del artículo; pendiente de revisión de los autores. Unidades ħ = m = g = 1, V = −e^(−δr)/r.
Este archivo lo escribe `codigo/08_informe.py`: todas las cifras salen de `resultados/*.json` (se indica cuál) y de
`revision/resultados/rev_0*.json`. **Revisado por un revisor independiente (IA)**: el informe, con lo que se comprobó, lo
que se corrigió y lo que queda abierto, está en `revision/informe.md`; los párrafos cambiados llevan la marca [rev].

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
δ* = δ_c + a/R^p + b/R^(p+1); `06_analisis.json`, `cruces.*.extrapolacion_receta`):

| estado | variable | ley | δ_c (camino, receta F3) | barra | referencia (disparo, E4) | diferencia |
|---|---|---|---|---|---|---|
| 2p | Y = 2R³E/(3A²) | R⁻⁴ | 0.2202168059 | 8.6e-09 | 0.2202168066066 | -7.1e-10 |
| 2p | y = 2R²E/π² | R⁻³ | 0.2202168070 | 1.3e-08 | 0.2202168066066 | +3.5e-10 |
| 2s | y = 2R²E₁/π² | R⁻² | 0.31020963 | 8.4e-06 | 0.3102092827139 | +3.5e-07 |

Intervalos: 2p (Y) [0.2202167973, 0.2202168145]; 2p (y) [0.2202167943,
0.2202168196]; 2s [0.31020121, 0.31021806]. Los tres contienen la referencia.
Desglose de las barras: 2p (Y): puntos 6.5e-09 (Trotter + malla + pared de cada cruce, propagados con suma
lineal), extrapolación en R 1.6e-09, tabla 4.9e-10. 2p (y): 2.8e-09,
9.3e-09, 5.2e-10. 2s: 5.3e-06, 3.0e-06, 9.2e-08.

Con la variante de **pared corrida** (abajo): 2p (Y) 0.2202168059 ± 2.4e-09; 2p (y) 0.2202168070 ±
1.0e-08; 2s 0.31020966 ± 3.4e-06. En esta variante la barra la domina la extrapolación en R, que
es la misma que tiene el disparo con esos mismos pares (1.7e-09,
9.6e-09 y 3.1e-06).

[rev] El término "tabla" de la barra es ahora el efecto del corte de la banda (punto 3 de los hallazgos) más el cambio al
afinar la tabla, ambos llevados a δ par a par; antes, en 2s, estaba subestimado. Variante con el **corte de la banda
restado** (corrección analítica, no usa el disparo salvo para la derivada dD/dδ): receta F3, 2p (Y) 0.2202168063 ±
8.2e-09 (diferencia -3.3e-10); 2p (y) 0.2202168073 ± 1.2e-08 (+7.4e-10); 2s 0.31020969 ±
8.4e-06 (+4.1e-07). Con pared corrida y banda restada la extrapolación coincide con la del disparo con los
mismos pares: diferencias con la referencia -3.13e-10 (2p, Y) frente a -3.15e-10 del disparo, y
+7.79e-10 frente a +7.78e-10 (2p, y). El resultado principal sigue siendo el de la tabla (receta F3 sin tocar).

**Ley de convergencia en R** (exponentes locales −log₂[(δ*(2R)−δ_c)/(δ*(R)−δ_c)]; `06_analisis.json`):

- 2p con y: camino (receta F3) 3.375, 3.210, 3.103, 3.052; disparo 3.390, 3.217, 3.106, 3.052. Tiende a 3, como se esperaba.
- 2p con Y: camino 3.999, 4.095, 4.072; disparo 4.013, 4.099, 4.062. **Tiende a 4, no a 3**: con la variable que
  tiene punto fijo el cruce converge una potencia más rápido. En el disparo hasta el par (1600, 3200) el exponente llega
  a 4.008 (Y) y 3.013 (y) (`02_disparo_cruces.json`).
- 2s con y: camino 2.338, 2.150, 2.073; disparo 2.346, 2.153, 2.073. Tiende a 2, igual que el 1s de E2.

**Coeficientes sin ajuste** (derivación corta abajo; `06_analisis.json` `pred_2p`, `02_disparo_cruces.json` `constantes`):

- En el umbral 2p, Y(δ_c, R) = 1 + (9A²/5)/R + …, con 9A²/5 = 11.8983; el disparo da (Y−1)R =
  11.9342 (R = 3200) y 11.9163 (R = 6400).
  [rev] El disparo independiente del revisor da 11.9342 y 11.9159. En R = 6400 este número está
  en el límite de la doble precisión (cambia en 2×10⁻³ si δ_c cambia en 10⁻¹⁶): vale como tendencia, no como cuarta cifra.
- Cruce de Y: δ* − δ_c → 27A⁴/(140 S R⁴), coeficiente 66.871; disparo en el par mayor: 67.261.
- Cruce de y: δ* − δ_c → A²/(4 S R³), coeficiente 13.1138; disparo en el par mayor: 13.2283.
- 2s: δ* − δ_c → α/R² + β/R³ con α = π²r_e/(16c₀) = 5.9820 y β = 3π²r_e²/(32c₀) =
  114.60 (rango efectivo del umbral 2s r_e = 12.7714, c₀ = 1.316956); el disparo
  difiere de esta ley en +7.6e-03 (par 200, 400) y +1.2e-04 (par 1600, 3200).
  Son las fórmulas de E2 con las constantes del 2s: el criterio de cruce vale igual para el estado excitado.

### Cruces par a par (`04_cruces_*.json`, `06_analisis.json`)

2p, variable Y (ley R⁻⁴):

| par (R, 2R) | disparo δ*−δ_c | camino, receta F3 | barra | compatible | camino, pared corrida | barra | dif. con disparo |
|---|---|---|---|---|---|---|---|
| (25, 50) | +2.021687e-04 | +1.938562e-04 | 1.3e-05 | sí | +2.021575e-04 | 6.1e-09 | -1.1e-08 |
| (50, 100) | +1.252443e-05 | +1.212207e-05 | 6.2e-07 | sí | +1.252355e-05 | 4.2e-10 | -8.8e-10 |
| (100, 200) | +7.306528e-07 | +7.093254e-07 | 3.2e-08 | sí | +7.302531e-07 | 1.5e-10 | -4.0e-10 |
| (200, 400) | +4.375121e-08 | +4.217725e-08 | 1.7e-09 | sí | +4.336795e-08 | 1.5e-10 | -3.8e-10 |

2p, variable y (ley R⁻³):

| par (R, 2R) | disparo δ*−δ_c | camino, receta F3 | barra | compatible | camino, pared corrida | barra | dif. con disparo |
|---|---|---|---|---|---|---|---|
| (25, 50) | +1.476051e-03 | +1.447341e-03 | 4.4e-05 | sí | +1.476013e-03 | 2.1e-08 | -3.8e-08 |
| (50, 100) | +1.408247e-04 | +1.394874e-04 | 2.1e-06 | sí | +1.408225e-04 | 1.1e-09 | -2.1e-09 |
| (100, 200) | +1.514696e-05 | +1.507571e-05 | 1.1e-07 | sí | +1.514649e-05 | 1.9e-10 | -4.7e-10 |
| (200, 400) | +1.759537e-06 | +1.755058e-06 | 6.2e-09 | sí | +1.759147e-06 | 1.6e-10 | -3.9e-10 |
| (400, 800) | +2.122155e-07 | +2.115813e-07 | 3.2e-10 | no | +2.118274e-07 | 1.6e-10 | -3.9e-10 |

2s, variable y (ley R⁻²):

| par (R, 2R) | disparo δ*−δ_c | camino, receta F3 | barra | compatible | camino, pared corrida | barra | dif. con disparo |
|---|---|---|---|---|---|---|---|
| (50, 100) | +3.734994e-03 | +3.639373e-03 | 1.5e-04 | sí | +3.734860e-03 | 1.5e-07 | -1.3e-07 |
| (100, 200) | +7.344958e-04 | +7.199109e-04 | 2.2e-05 | sí | +7.344630e-04 | 9.4e-08 | -3.3e-08 |
| (200, 400) | +1.651193e-04 | +1.621533e-04 | 4.6e-06 | sí | +1.650907e-04 | 8.9e-08 | -2.9e-08 |
| (400, 800) | +3.925289e-05 | +3.854070e-05 | 1.1e-06 | sí | +3.920478e-05 | 9.5e-08 | -4.8e-08 |

### Energías en la rejilla de δ (`03_celdas_*.json`, resumen en `06_analisis.json` `celdas`)

- 2p: 95 celdas (R = 25, 50, 100, 200, 400; 19 valores de δ entre δ_c − 3×10⁻³ y δ_c + 3×10⁻³). Con la receta F3,
  92 son compatibles con el disparo dentro de 2 barras. Las 3 que no lo son están en R = 400 con δ ≤ δ_c − 10⁻³
  (estado ya bien ligado, barra pequeña): ahí queda a la vista un desfase constante de la energía, que se describe abajo.
  [rev] Restando el desfase predicho del corte de la banda (+4.95e-11) son compatibles 95 de 95.
- 2s: 72 celdas (R = 50, 100, 200, 400; 18 valores de δ); 72 compatibles con el disparo.
- Cerca del umbral la barra la domina la pared: el orden de Trotter aparente de la receta cae hasta
  0.49 (ley ε^(1/2) de la pared, no ε²).

## Hallazgos sobre el método (honestos, con su control)

1. **La pared de la caja está corrida en la matriz de transferencia: R_ef = R + β√ε − h/2** (β = 0.5826). El término
   β√ε ya se conocía (Fase 2: la pared solo se vigila en los tiempos discretos). El término −h/2 es nuevo: la suma de
   Nyström termina en el último nodo. Medido en el umbral 2p con R = 50 (`05_controles.json`, K1): el orden en h es
   0.98 (no 4), dR_ef/dh = -0.484 (esperado −0.5) y el corrimiento con h → 0 dividido
   por √ε vale 0.6103, 0.5899 y 0.5832 para ε = 0.2, 0.1 y 0.05. Para el 2s (K2):
   dR_ef/dh = -0.489 y 0.5805 (ε = 0.05).
   Lejos del umbral no importa; en el umbral y en cajas pequeñas es el error dominante (dE/dR ∝ E/R).
   [rev] Comprobado por el revisor sin usar el disparo, con la partícula libre en la caja (ℓ = 0 y 1, R = 50, exacto
   E = x²/(2R_ef²)): R_ef − R coincide con β√ε − h/2 con diferencia máxima 6.2e-04 (h = 0.04), 1.6e-04 (h = 0.02) y
   4.0e-05 (h = 0.01) (`revision/resultados/rev_02.json`).
2. **Dos formas de tratarlo.** (i) *Receta F3* (resultado principal, coherente con E2): no se corrige y |pared| entra en la
   barra; todos los cruces son compatibles con el disparo salvo el par (400, 800) de 2p con y, que queda a
   2.0 barras (la barra de ese par es 3.2e-10 y el desfase del punto 3 ya pesa;
   [rev] con el corte de la banda restado queda a 0.8 barras).
   (ii) *Pared corrida*: a cada (h, ε) se le resta el corrimiento calculado por disparo entre las cajas R_ef y R, y luego
   se aplica la misma receta. El orden de Trotter vuelve a 2 (entre 1.88 y
   2.00 en los cruces) y la diferencia con el disparo baja entre 2 y 4 órdenes de magnitud.
   Esta variante usa el disparo para la corrección, así que no es un resultado independiente: sirve de diagnóstico de
   que lo que separa la integral de camino del disparo es la pared y nada más.
3. **Desfase constante de +5×10⁻¹¹ en la energía: es el corte de la banda de T** [rev: identificado en la revisión; el
   autor lo había dejado sin explicar]. Con la pared corrida, E(camino) − E(disparo) en las celdas ligadas con R ≥ 200 tiene
   mediana +4.93e-11 (2p) y +3.94e-11 (2s) (`06_analisis.json`); E4 midió lo mismo en Coulomb 2p (+5.20e-11).
   La matriz T se corta en |r − r′| ≤ 7√ε: el peso gaussiano que queda fuera, def(h, ε) (de 1.49e-12 a 2.75e-12),
   baja todos los autovalores en el factor 1 − def, es decir sube la energía def/ε, y la receta (Richardson en h, ley ε²)
   lo amplifica a **+4.955e-11, sin ningún ajuste** (`06_analisis.json` `banda`). Prueba directa del revisor
   (`revision/rev_02_banda_pared.py`): rehaciendo T con la banda ampliada a 9.5√ε en la celda 2p (R = 200, δ_c − 10⁻³) la
   energía de la receta baja 4.873e-11 y la diferencia con el disparo (pared corrida) pasa de +4.89e-11 a
   +2.1e-13; en 2s (R = 200) baja 4.938e-11 y la diferencia pasa de +1.49e-11 a -3.45e-11
   (en 2s queda un resto negativo, de la tabla U₀ —afinarla cambia E en -2.0e-11, K5— y del modelo de la pared).
   Restado el corte de la banda, la mediana del desfase de 2p queda en -2.7e-13 y los cruces de 2p con pared corrida
   pasan de -3.8e-10 a +3.5e-14 del disparo (par 200, 400 de Y; barra nominal 1.5e-10) y de
   -3.9e-10 a +1.3e-12 (par 400, 800 de y). En δ el efecto es desfase × [g(R) − g(2R)]/(dD/dδ): 3.8e-10 en 2p
   (≈ desfase/S) y crece como R en 2s (7.8e-09 en el par (50, 100), 4.6e-08 en (400, 800)). La barra de δ_c lo
   incluye como término de tabla. No se calculó el par (400, 800) de Y: allí δ* − δ_c = 2.7e-09, del tamaño del desfase
   (con la banda restada ya sería calculable). Remedio para cálculos futuros: banda de 9.5√ε o restar def/ε.
4. **El 2s sale de diagonalizar, no de proyectar, y el peso sigue siendo positivo.** La matriz T es la misma del estado base:
   real, simétrica, con 0 elementos negativos (K3). El 2s es su segundo autovector: tiene un nodo
   (1 en K3) y es ortogonal al primero, que es de signo constante (Perron). Lo que cambia de signo es la
   función de onda, no el peso de los caminos; no hay problema de signo porque no se muestrea. La diagonalización densa
   completa (R = 50, N = 1249 y 2499) confirma que el autovalor usado es el segundo (difiere en
   +2e-15). La proyección en tiempo imaginario simple (aplicar T muchas veces) solo da el estado base
   (aquí el 1s, E₀ = -0.2512); para el 2s hace falta un bloque de funciones de prueba y resolver
   el problema de autovalores en ese subespacio (K4, iteración de subespacio con 3 funciones): E₁(τ) converge al autovalor
   de la diagonalización, con diferencia +1.8e-05 en τ = 100, +4.7e-08 en τ = 300
   y -1.6e-14 en τ = 1000. La escala la fija la brecha E₂ − E₁ ≈ π²/R² = 3.9e-03: el tiempo de
   proyección crece como R². Dato menos limpio: T tiene autovalores muy pequeños negativos (mínimo
   -1.5e-12) por el corte de la banda; están en el fondo del espectro y no afectan.
5. **Convergencia en ε** (K6, con un cuarto paso ε = 0.025 que la receta no usa; umbral 2p, R = 50): la diferencia cruda
   con el disparo cae con orden ≈ 1/2 (de -1.75e-06 a -5.50e-07); con la pared corrida el
   orden entre pasos sucesivos es 1.97, 1.87, 1.42: ε² al principio y por debajo de 2 en el último
   paso, donde el resto (-2.7e-09) ya es del tamaño de lo que deja el modelo de la pared. En el cruce
   de Y del par (25, 50): órdenes 2.05, 2.36, 2.63 (el último, inflado por un cambio de signo del resto).

## Prueba de artefacto (2p, cajas pequeñas; `06_analisis.json` `artefacto_2p`)

Para δ = δ_c + desplazamiento, con R = 25, 50 y 100, la energía de la integral de camino es **positiva en las tres cajas
para todos los desplazamientos probados, de −5×10⁻⁵ a +2×10⁻⁴**: el signo de E no distingue ligado de no ligado (para
δ_c − 10⁻⁵ el signo solo cambia más allá de R ≈ 199). El signo de D = Y(R) − Y(2R) sí:

| δ − δ_c | real | D(25, 50) | cruce crudo | cruce corregido [rev] | D(50, 100) | cruce crudo | cruce corregido [rev] |
|---|---|---|---|---|---|---|---|
| -5e-05 | ligado | +0.415 ± 0.048 | ligado | indeciso | +0.766 ± 0.019 | ligado | ligado |
| -2e-05 | ligado | +0.363 ± 0.048 | ligado | indeciso | +0.396 ± 0.019 | ligado | ligado |
| -1e-05 | ligado | +0.346 ± 0.048 | ligado | indeciso | +0.272 ± 0.019 | ligado | ligado |
| +1e-05 | no ligado | +0.312 ± 0.048 | ligado (falla) | indeciso | +0.026 ± 0.019 | ligado (falla) | no ligado |
| +2e-05 | no ligado | +0.295 ± 0.048 | ligado (falla) | indeciso | -0.097 ± 0.019 | no ligado | no ligado |
| +5e-05 | no ligado | +0.244 ± 0.048 | ligado (falla) | indeciso | -0.465 ± 0.019 | no ligado | no ligado |
| +1e-04 | no ligado | +0.159 ± 0.049 | ligado (falla) | indeciso | -1.077 ± 0.019 | no ligado | no ligado |
| +2e-04 | no ligado | -0.010 ± 0.049 | no ligado | no ligado | -2.295 ± 0.020 | no ligado | no ligado |

Lectura: todo δ por debajo del umbral se clasifica bien como ligado, con cajas donde E > 0. Por encima del umbral el
cruce crudo falla en la franja δ_c < δ < δ*(R, 2R), porque el cruce queda por encima de δ_c (igual que en E2): esa
franja mide 1.9e-04 para (25, 50) y 1.2e-05 para (50, 100). El cruce corregido con la ley sin ajuste,
δ* − 27A⁴/(140 S R⁴), la reduce a 2.3e-05 ± 1.3e-05 y 1.4e-06 ± 6.2e-07 (barra de la receta).

[rev] Esa barra no incluía el **resto de la ley asintótica** (27A⁴/(140 S R⁴) es solo el primer término): con el disparo,
δ* − δ_c − 27A⁴/(140 S R⁴) vale 3.1e-05 en (25, 50) y 1.8e-06 en (50, 100), más que la barra de la receta; el cruce
corregido del par (50, 100) queda a 2.3 barras de δ_c. En la versión anterior el caso +1×10⁻⁵ del par (25, 50) salía
"indeciso" y no "ligado (falla)" por un margen de 1.1e-07. Ahora el veredicto de la tabla suma a la barra una
estimación a priori del resto, (término principal) × (9A²/5)/R = 8.1e-05 y 2.5e-06 (no usa el disparo y cubre
el resto real). Con esa barra el par (25, 50) solo decide 1 de 8 casos (los demás, indecisos; antes se contaban
6) y el par (50, 100) decide y acierta 8 de 8. Ningún veredicto es erróneo. Conclusión honesta: con cajas de
R = 25 y 50 el criterio no resuelve |δ − δ_c| ≲ 10⁻⁴; con R = 50 y 100 resuelve 10⁻⁵. Nota: el punto de cruce de Y no
depende de A² (es el cruce de R³E); A² y S solo hacen falta para el valor 1 del punto fijo y para la corrección.
El radio a partir del cual E < 0 para δ_c − 10⁻⁵ se calcula ahora con el disparo (199; la fórmula asintótica da
203; la versión anterior decía 211 por un factor fijado a mano).

## Derivación corta de las leyes de la onda p

Fuera del alcance, la solución de energía E = k²/2 es u = A[φ₂ + c φ₁], con φ₂ = (cos kr + kr sen kr)/r → 1/r y
φ₁ = 3r²[sen(kr)/(kr) − cos kr]/(kr)² → r². El wronskiano con la solución de energía cero del umbral (u₀ → A/r, norma 1)
da c = −k²/(3A²) + O(k⁴). La pared u(R) = 0 con x = kR: (1 + x²/2 + …)/R = k²R²(1 − x²/10 + …)/(3A²), es decir
k² = (3A²/R³)(1 + 3x²/5 + …) con x² ≈ 3A²/R, o sea **Y(δ_c, R) = 1 + 9A²/(5R) + O(R⁻²)**. Cerca del umbral E se desplaza en
S(δ − δ_c) (Hellmann–Feynman, S = ⟨e^(−δr)⟩), así que Y ≈ 1 + 9A²/(5R) + 2R³S(δ − δ_c)/(3A²). Igualando en R y 2R:
**δ* − δ_c = 27A⁴/(140 S R⁴)** para Y y **A²/(4 S R³)** para y = (3A²/π²R)·Y. La segunda ya estaba en E4; la primera y el
término 9A²/5 son de este cálculo.

[rev] El revisor rehízo la derivación (el wronskiano entre r²·(…) y 1/r vale 3; el término A²k²/r de ambos lados se
cancela, así que c = −k²/(3A²) no tiene corrección en 1/R) y la comprobó con un disparo propio por series de Taylor
(`revision/rev_01_independiente.py`, sin código del autor): δ_c(2p) y δ_c(2s) difieren de la referencia en menos de
4e-14; A² = 6.610168, S = 0.126016, r_e(2s) = 12.7714, c₀ = 1.316956; los 21 cruces del disparo (tres series hasta el
par (1600, 3200)) se reproducen con diferencia máxima 6e-15 en δ*. **Ley general en ℓ** (deducida en la revisión, misma cuenta):
Y_ℓ(δ_c, R) = 1 + a_ℓ/R^(2ℓ−1), a_ℓ = (2ℓ+1)A²[1/(2(2ℓ−1)) + 1/(2(2ℓ+3))]; el cruce de Y converge como R^(−4ℓ) y el de
y como R^(−(2ℓ+1)): la variable de punto fijo gana 2ℓ − 1 potencias (una sola para ℓ = 1). Comprobado para ℓ = 2 (3d) con
el disparo (`revision/resultados/rev_03.json`): exponentes locales 5.000 (y, esperado 5) y 7.91 (Y, esperado 8, par
(400, 800)); coeficientes sin ajuste dentro de 5e-05 (y) y 3e-02 (Y); (Y−1)R³ = 19505 en R = 600
frente a a₂ = 19755. Para ℓ = 2 solo hay disparo: no se hizo la integral de camino.

## Limitaciones

- Cajas: 2p hasta el par (400, 800) con y, y hasta (200, 400) con Y; 2s hasta (400, 800). No se hizo R = 1600 con la
  integral de camino por tiempo de cómputo (el disparo sí llega a 3200).
- La variante de pared corrida depende del disparo. El resultado propio de la integral de camino es el de la receta F3.
- [rev] El desfase de +5×10⁻¹¹ de la energía es el corte de la banda (punto 3). El resultado principal NO lo resta (se
  mantuvo la receta F3 tal cual); entra en la barra como término de tabla, también en 2s (9.2e-08; antes 6.7e-10).
- [rev] Con el corte de la banda restado, la variante de pared corrida deja a la vista un resto del modelo R_ef de orden
  10⁻¹⁰ en E en R = 100 (celdas 2p dentro de 2 barras nominales: 4 de 19 en R = 100, 17 de 19 en R = 200,
  16 de 19 en R = 400): la barra nominal (malla + Trotter) de esa variante no cubre su propio modelo de pared.
- [rev] La prueba de artefacto con el par (25, 50) no resuelve |δ − δ_c| ≲ 10⁻⁴ (ver arriba).
- A², S, c₀ se tomaron de `E4/resultados/41_constantes_umbral.json`; r_e del 2s se calculó con la función de E2.
- No se hizo ℓ = 2 ni el criterio de ternas de la Fase 3 (F½, condición (c)) para estos estados.

## Cómo reproducir (desde `codigo/`, un proceso a la vez, `export OMP_NUM_THREADS=1`)

| paso | orden | tiempo medido |
|---|---|---|
| tablas U₁ (caché en `resultados/tablas/`, idénticas a las de E4: diferencia 0e+00) | `python 01_tablas.py` | 18 s |
| disparo: cruces y leyes hasta R = 3200 | `python 02_disparo_cruces.py` | 159 s |
| celdas de la rejilla | `python 03_celdas.py 2p 25 50 100 200 400`; `python 03_celdas.py 2s 50 100 200 400` | 798 s en total (se reanuda solo) |
| cruces con la integral de camino | `python 04_cruces_camino.py 2p Y 25 50 100 200`; `… 2p y 25 50 100 200 400`; `… 2s y 50 100 200 400` | 1019 s en total |
| controles | `python 05_controles.py K1 K2 K3 K4 K5 K6` | unos 3 min |
| análisis, figuras, informe | `python 06_analisis.py; python 07_figuras.py; python 08_informe.py` | 106 s + segundos |

Tiempos con 4 núcleos compartidos con otros procesos; ningún comando pasó de 9 minutos. Todo es determinista.
`clcomun.py` importa sin modificar `fase2/codigo`, `fase3/codigo/comun3.py` y `E4/codigo` (`comun4.py`, `pares_l.py`);
las tablas de ℓ = 0 se leen de la caché de la Fase 2.

## Figuras (`figuras/`)

- `fig1_cruces_2p_2s.png`: curvas de escala de cada caja frente a δ, integral de camino (puntos) y disparo (líneas).
- `fig2_convergencia_R.png`: |δ*(R, 2R) − δ_c| frente a R; pendientes −2 (2s), −3 (2p, y) y −4 (2p, Y).
- `fig3_convergencia_eps.png`: convergencia en ε, cruda (ε^(1/2)) y con la pared corrida (ε²).
- `fig4_artefacto_2p.png`: prueba de artefacto, signo de E frente a signo de D.
