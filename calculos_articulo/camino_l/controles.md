# Controles de `calculos/camino_l` (cruce de cajas con la integral de camino, 2p y 2s)

Tabla escrita por `codigo/08_informe.py` a partir de `resultados/*.json`. 71 controles: 52 pasan, 15 no pasan y 4
se midieron sin criterio. Aviso: los umbrales de esta tabla se escribieron en `08_informe.py` después de ver los
resultados (no hubo un archivo de criterios previo; los marcados [rev] los añadió el revisor, también después); lo único fijado antes de correr la integral de camino fue la
receta (h, ε, barra), las rejillas de δ y la forma de la extrapolación en R, que se eligió con el disparo.

| # | control | criterio | valor | resultado | JSON |
|---|---|---|---|---|---|
| 1 | Peso positivo en las tablas U₁ | 0 elementos ρ₁ ≤ 0 | 0 | pasa | `01_tablas.json` |
| 2 | Tablas U₁ iguales a las de E4 | diferencia < 1e-12 | 0e+00 | pasa | `01_tablas.json` |
| 3 | T ≥ 0 elemento a elemento (todas las celdas) | mínimo ≥ 0 | 2.9e-14 | pasa | `06_analisis.json` |
| 4 | 2p: autovector sin nodos (Perron) en todas las celdas | 0 nodos; mínimo/máximo ≥ −1e-12 | 2.1e-08 | pasa | `06_analisis.json` |
| 5 | 2s: autovector con exactamente 1 nodo en todas las celdas | 1 nodo | sí | pasa | `06_analisis.json` |
| 6 | Residuo del autovector | < 1e-10 | 8.5e-16 | pasa | `06_analisis.json` |
| 7 | 2p: E(camino, receta F3) compatible con el disparo (2 barras) | todas las celdas | 92 de 95 | NO pasa | `06_analisis.json` |
| 8 | 2s: E₁(camino, receta F3) compatible con el disparo (2 barras) | todas las celdas | 72 de 72 | pasa | `06_analisis.json` |
| 9 | E con pared corrida dentro de 2 barras (malla + Trotter) del disparo | todas las celdas | 134 de 167 | NO pasa | `06_analisis.json` |
| 10 | Desfase constante de E con pared corrida (2p, R ≥ 200, ligado) | sin criterio previo | +4.93e-11 | medido | `06_analisis.json` |
| 11 | Desfase constante de E con pared corrida (2s) | sin criterio previo | +3.94e-11 | medido | `06_analisis.json` |
| 12 | K1: orden en h en el umbral 2p (R = 50, ε = 0.1) | se esperaba 4 (receta F3) | 0.98 | NO pasa | `05_controles.json` |
| 13 | K1: dR_ef/dh (2p) | −0.5 ± 0.05 | -0.484 | pasa | `05_controles.json` |
| 14 | K1: corrimiento/√ε con h → 0 (2p, ε = 0.05) | β = 0.5826 ± 0.01 | 0.5832 | pasa | `05_controles.json` |
| 15 | K1: corrimiento/√ε con h → 0 (2p, ε = 0.2) | β = 0.5826 ± 0.01 | 0.6103 | NO pasa | `05_controles.json` |
| 16 | K2: dR_ef/dh (2s) | −0.5 ± 0.05 | -0.489 | pasa | `05_controles.json` |
| 17 | K2: corrimiento/√ε con h → 0 (2s, ε = 0.05) | β ± 0.01 | 0.5805 | pasa | `05_controles.json` |
| 18 | K3 (h = 0.04): el autovalor usado para 2s es el segundo del espectro denso | índice 1, |dif| < 1e-12 | índice 1, dif +2e-15 | pasa | `05_controles.json` |
| 19 | K3 (h = 0.04): T simétrica y sin elementos negativos | asimetría < 1e-15; 0 negativos | 0e+00; 0 | pasa | `05_controles.json` |
| 20 | K3 (h = 0.04): nodos de los autovectores 2.º y 3.º | 1 y 2 | 1 y 2 | pasa | `05_controles.json` |
| 21 | K3 (h = 0.04): T definida positiva | ningún autovalor ≤ 0 | 431 no positivos; mínimo -1.5e-12 | NO pasa | `05_controles.json` |
| 22 | K3 (h = 0.02): el autovalor usado para 2s es el segundo del espectro denso | índice 1, |dif| < 1e-12 | índice 1, dif -1e-15 | pasa | `05_controles.json` |
| 23 | K3 (h = 0.02): T simétrica y sin elementos negativos | asimetría < 1e-15; 0 negativos | 0e+00; 0 | pasa | `05_controles.json` |
| 24 | K3 (h = 0.02): nodos de los autovectores 2.º y 3.º | 1 y 2 | 1 y 2 | pasa | `05_controles.json` |
| 25 | K3 (h = 0.02): T definida positiva | ningún autovalor ≤ 0 | 1055 no positivos; mínimo -1.8e-12 | NO pasa | `05_controles.json` |
| 26 | K4: E₁ por proyección de subespacio converge a la diagonalización | |dif| < 1e-12 en τ ≥ 1000 | 2.0e-14 | pasa | `05_controles.json` |
| 27 | K5: cambio de E al afinar la tabla U₁ (2p) | sin criterio previo | -1.12e-11 | medido | `05_controles.json` |
| 28 | K5: cambio de E₁ al afinar la tabla U₀ (2s) | sin criterio previo | -2.02e-11 | medido | `05_controles.json` |
| 29 | K5: el afinado de la tabla explica el desfase de 2p | |dE| ≥ mitad del desfase | 1.1e-11 frente a 4.9e-11 | NO pasa | `05_controles.json`, `06_analisis.json` |
| 30 | [rev] El corte de la banda explica el desfase de 2p (predicción sin ajuste) | |mediana − predicho| < 10 % del desfase | +4.928e-11 frente a +4.955e-11 | pasa | `06_analisis.json` |
| 31 | [rev] Banda ampliada a 9.5√ε: la energía baja lo predicho (2p y 2s, R = 200) | |medido − predicho| < 5 % | 4.873e-11 y 4.938e-11 frente a 4.955e-11 | pasa | `revision/resultados/rev_02.json` |
| 32 | [rev] 2p: celdas compatibles (receta F3) con la banda restada | todas las celdas | 95 de 95 | pasa | `06_analisis.json` |
| 33 | [rev] Pared efectiva con la partícula libre (sin disparo), h = 0.02 | |R_ef − R − (β√ε − h/2)| < 5e-4 | 1.6e-04 | pasa | `revision/resultados/rev_02.json` |
| 34 | [rev] Disparo independiente (Taylor): umbrales 2p y 2s | |dif| < 1e-12 | 4e-14 | pasa | `revision/resultados/rev_01.json` |
| 35 | [rev] Disparo independiente: los 21 cruces de 02 | |dif| < 1e-13 en δ* | 6e-15 | pasa | `revision/resultados/rev_01.json` |
| 36 | [rev] ℓ = 2: exponente del cruce de y (disparo) | 5 ± 0.05 | 5.000 | pasa | `revision/resultados/rev_03.json` |
| 37 | [rev] ℓ = 2: exponente del cruce de Y (disparo) | 8 ± 0.15 | 7.91 | pasa | `revision/resultados/rev_03.json` |
| 38 | [rev] Cruces 2p, Y: pared corrida y banda restada dentro de 2 barras (malla + Trotter) | todos los pares | 4 de 4 | pasa | `06_analisis.json` |
| 39 | [rev] Cruces 2p, y: pared corrida y banda restada dentro de 2 barras (malla + Trotter) | todos los pares | 5 de 5 | pasa | `06_analisis.json` |
| 40 | [rev] Cruces 2s, y: pared corrida y banda restada dentro de 2 barras (malla + Trotter) | todos los pares | 4 de 4 | pasa | `06_analisis.json` |
| 41 | K6: orden en ε de la energía con pared corrida (ε = 0.2 → 0.025) | entre 1.8 y 2.2 en los tres pasos | 1.97, 1.87, 1.42 | NO pasa | `05_controles.json` |
| 42 | K6: orden en ε del cruce de Y (25, 50) con pared corrida | entre 1.8 y 2.2 en los tres pasos | 2.05, 2.36, 2.63 | NO pasa | `05_controles.json` |
| 43 | Cruces 2p, Y: receta F3 compatible con el disparo (2 barras) | todos los pares | 4 de 4 | pasa | `06_analisis.json` |
| 44 | Cruces 2p, Y: pared corrida dentro de 2 barras (malla + Trotter) | todos los pares | 1 de 4 | NO pasa | `06_analisis.json` |
| 45 | Cruces 2p, Y: exponente local del último par (camino, receta F3) | 4 ± 0.15 | 4.072 | pasa | `06_analisis.json` |
| 46 | δ_c (2p, Y) por cruce con la integral de camino: el intervalo contiene la referencia | |dif| ≤ barra | dif -7.1e-10, barra 8.6e-09 | pasa | `06_analisis.json` |
| 47 | δ_c (2p, Y), pared corrida: el intervalo contiene la referencia | |dif| ≤ barra | dif -7.0e-10, barra 2.4e-09 | pasa | `06_analisis.json` |
| 48 | δ_c (2p, Y), misma extrapolación con el disparo | |dif| ≤ barra | dif -3.1e-10, barra 1.7e-09 | pasa | `06_analisis.json` |
| 49 | Cruces 2p, y: receta F3 compatible con el disparo (2 barras) | todos los pares | 4 de 5 | NO pasa | `06_analisis.json` |
| 50 | Cruces 2p, y: pared corrida dentro de 2 barras (malla + Trotter) | todos los pares | 2 de 5 | NO pasa | `06_analisis.json` |
| 51 | Cruces 2p, y: exponente local del último par (camino, receta F3) | 3 ± 0.15 | 3.052 | pasa | `06_analisis.json` |
| 52 | δ_c (2p, y) por cruce con la integral de camino: el intervalo contiene la referencia | |dif| ≤ barra | dif +3.5e-10, barra 1.3e-08 | pasa | `06_analisis.json` |
| 53 | δ_c (2p, y), pared corrida: el intervalo contiene la referencia | |dif| ≤ barra | dif +3.9e-10, barra 1.0e-08 | pasa | `06_analisis.json` |
| 54 | δ_c (2p, y), misma extrapolación con el disparo | |dif| ≤ barra | dif +7.8e-10, barra 9.6e-09 | pasa | `06_analisis.json` |
| 55 | Cruces 2s, y: receta F3 compatible con el disparo (2 barras) | todos los pares | 4 de 4 | pasa | `06_analisis.json` |
| 56 | Cruces 2s, y: pared corrida dentro de 2 barras (malla + Trotter) | todos los pares | 4 de 4 | pasa | `06_analisis.json` |
| 57 | Cruces 2s, y: exponente local del último par (camino, receta F3) | 2 ± 0.15 | 2.073 | pasa | `06_analisis.json` |
| 58 | δ_c (2s, y) por cruce con la integral de camino: el intervalo contiene la referencia | |dif| ≤ barra | dif +3.5e-07, barra 8.4e-06 | pasa | `06_analisis.json` |
| 59 | δ_c (2s, y), pared corrida: el intervalo contiene la referencia | |dif| ≤ barra | dif +3.8e-07, barra 3.4e-06 | pasa | `06_analisis.json` |
| 60 | δ_c (2s, y), misma extrapolación con el disparo | |dif| ≤ barra | dif +4.4e-07, barra 3.1e-06 | pasa | `06_analisis.json` |
| 61 | Disparo: (Y−1)R → 9A²/5 en el umbral 2p | diferencia relativa < 0.5 % en R = 6400 | +1.51e-03 | pasa | `06_analisis.json` |
| 62 | Disparo: coeficiente del cruce de Y frente a 27A⁴/(140S) | < 1 % en el par (1600, 3200) | +5.85e-03 | pasa | `06_analisis.json` |
| 63 | Disparo: coeficiente del cruce de y frente a A²/(4S) | < 1 % en el par (1600, 3200) | +8.74e-03 | pasa | `06_analisis.json` |
| 64 | Disparo: cruce 2s frente a α/R² + β/R³ (r_e del 2s) | < 1 % desde el par (200, 400) | +7.6e-03 | pasa | `02_disparo_cruces.json` |
| 65 | Disparo: y(δ_c(2s), R) → 1/4 | |y − 1/4| < 1e-3 en R = 6400 | +5.0e-04 | pasa | `06_analisis.json` |
| 66 | Artefacto 2p: E > 0 en R = 25, 50, 100 en los 8 desplazamientos (el signo no distingue) | todos + | sí | pasa | `06_analisis.json` |
| 67 | Artefacto 2p: el signo de D clasifica como ligados los 3 casos ligados (ambos pares) | 6 de 6 | 6 de 6 | pasa | `06_analisis.json` |
| 68 | Artefacto 2p: cruce crudo, par (25, 50), acierta los 8 casos | 8 de 8 | 4 de 8 | NO pasa | `06_analisis.json` |
| 69 | Artefacto 2p: cruce corregido (barra con el resto de la ley, [rev]), par (25, 50), acierta los 8 casos | 8 de 8 | 1 de 8 (7 indecisos, 0 errores) | NO pasa | `06_analisis.json` |
| 70 | Artefacto 2p: cruce crudo, par (50, 100), acierta los 8 casos | 8 de 8 | 7 de 8 | NO pasa | `06_analisis.json` |
| 71 | Artefacto 2p: cruce corregido (barra con el resto de la ley, [rev]), par (50, 100), acierta los 8 casos | 8 de 8 | 8 de 8 (0 indecisos, 0 errores) | pasa | `06_analisis.json` |

## Por qué no pasan los que no pasan

- **Orden en h = 4** (K1): cerca del umbral el error de malla es de orden 1 porque la malla corre la pared h/2. No es
  un fallo del cálculo sino de la hipótesis de la receta; la barra de la receta F3 lo cubre porque incluye |pared|, y la
  variante de pared corrida lo corrige.
- **Corrimiento/√ε con ε = 0.2 (2p)**: se aparta de β más de 0.01; a ε grande hay términos de orden superior en √ε/R.
  Con ε = 0.05 pasa.
- **Celdas 2p de R = 400 no compatibles, pared corrida fuera de 2 barras, cruces de 2p con pared corrida fuera de 2
  barras, par (400, 800) de y con la receta F3**: todos son el mismo efecto, el desfase constante de +4.9e-11 en E
  (-3.9e-10 en el cruce), mayor que las barras nominales de esos casos. La barra final de δ_c lo incluye como
  término de tabla. [rev] Es el corte de la banda: restado, pasan los controles marcados [rev] de celdas y cruces.
- **El afinado de la tabla no explica el desfase** (K5): explica 23% del desfase. [rev] El origen es el corte de la banda
  de T en 7√ε (predicho +4.955e-11), no la tabla.
- **T definida positiva** (K3): hay autovalores negativos de orden 10⁻¹² por el corte de la banda; no afectan a los
  autovalores cercanos a 1 que se usan.
- **Orden en ε con pared corrida** (K6): 2 en los dos primeros pasos; el paso a ε = 0.025 se sale porque el resto ya
  es del tamaño de lo que deja el modelo R_ef (energía) o cambia de signo (cruce).
- **Cruce crudo en la prueba de artefacto**: falla solo en la franja δ_c < δ < δ*(R, 2R), que es su resolución
  (el cruce es una cota superior de δ_c). El cruce corregido no comete errores; [rev] con la barra que incluye el resto
  de la ley asintótica, el par (25, 50) deja indecisos casi todos los casos y el (50, 100) los decide todos.
