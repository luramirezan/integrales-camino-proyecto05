# Controles del cálculo «cruce de cajas para ℓ ≥ 1 y estados excitados»

Generado por `codigo/08_controles.py` (2026-11-23 15:26:59) a partir de `resultados/*.json`. **111 de 113 pasan.**

La columna «fijado» dice si la tolerancia numérica del criterio se escribió antes de ver ese resultado. En los marcados «despues» (exponentes, coeficientes y puntos fijos de los cruces) la **predicción** sí es anterior: las fórmulas y coeficientes están en `01_constantes.json`, calculado antes de la primera corrida de cruces, y cada cruce guarda en `03_cruces_*.json` la semilla predicha; lo que se escribió después de ver los cruces es la tolerancia.

| id | control | criterio | resultado | fijado | ¿pasa? |
|---|---|---|---|---|---|
| C1-1s | δ_c(1s) por energía cero (código propio) frente a E4 | |dif| ≤ 1e-12 | +1.8e-14 | antes | pasa |
| C1-2s | δ_c(2s) por energía cero (código propio) frente a E4 | |dif| ≤ 1e-12 | +3.6e-14 | antes | pasa |
| C1-2p | δ_c(2p) por energía cero (código propio) frente a E4 | |dif| ≤ 1e-12 | -2.7e-14 | antes | pasa |
| C1-3d | δ_c(3d) por energía cero (código propio) frente a E4 | |dif| ≤ 1e-12 | +3.2e-14 | antes | pasa |
| C2-2p | r_ℓ medido del corrimiento de fase frente a −2[(2ℓ−1)!!]²/A² (2p) | |rel| ≤ 1e-8 | +1.6e-12 | antes | pasa |
| C2-3d | r_ℓ medido del corrimiento de fase frente a −2[(2ℓ−1)!!]²/A² (3d) | |rel| ≤ 1e-8 | -2.8e-11 | antes | pasa |
| C3-1s | c = dK(0)/dδ frente a −r_ℓS (ℓ ≥ 1) o 2Σ (ℓ = 0) (1s) | |rel| ≤ 1e-6 | -7.3e-12 | antes | pasa |
| C3-2s | c = dK(0)/dδ frente a −r_ℓS (ℓ ≥ 1) o 2Σ (ℓ = 0) (2s) | |rel| ≤ 1e-6 | +5.9e-13 | antes | pasa |
| C3-2p | c = dK(0)/dδ frente a −r_ℓS (ℓ ≥ 1) o 2Σ (ℓ = 0) (2p) | |rel| ≤ 1e-6 | -7.0e-12 | antes | pasa |
| C3-3d | c = dK(0)/dδ frente a −r_ℓS (ℓ ≥ 1) o 2Σ (ℓ = 0) (3d) | |rel| ≤ 1e-6 | -3.0e-08 | antes | pasa |
| C4 | r_e(1s) propio (pendiente de K(E)) frente a E2 (integral de Bethe) | |dif| ≤ 1e-4 | 1.780632 frente a 1.780632 | antes | pasa |
| C5 | cruces de y del 1s (raíz directa) frente a los de E2 (interpolados), pares 50/100 a 1600/3200 | máx |dif| ≤ 1e-9 | máx 1.1e-11 en 6 pares | antes | pasa |
| C6-2s-y | exponente local del cruce de y (2s) entre los pares 800/1600 y 1600/3200 | |exp − 2| ≤ 0.1 | 2.017 (cociente 4.05, teórico 4) | despues | pasa |
| C6-2p-y | exponente local del cruce de y (2p) entre los pares 800/1600 y 1600/3200 | |exp − 3| ≤ 0.1 | 3.013 (cociente 8.07, teórico 8) | despues | pasa |
| C6-3d-y | exponente local del cruce de y (3d) entre los pares 400/800 y 800/1600 | |exp − 5| ≤ 0.1 | 5.000 (cociente 32.01, teórico 32) | despues | pasa |
| C6-2p-Y | exponente local del cruce de Y (2p) entre los pares 400/800 y 800/1600 | |exp − 4| ≤ 0.1 | 4.017 (cociente 16.19, teórico 16) | despues | pasa |
| C6-3d-Y | exponente local del cruce de Y (3d) entre los pares 200/400 y 400/800 | |exp − 8| ≤ 0.1 | 7.850 (cociente 230.66, teórico 256) | despues | **no pasa** |
| C6-2p-Pi | exponente local del cruce de Pi (2p) entre los pares 800/1600 y 1600/3200 | |exp − 3| ≤ 0.1 | 3.005 (cociente 8.03, teórico 8) | despues | pasa |
| C6-3d-Pi | exponente local del cruce de Pi (3d) entre los pares 400/800 y 800/1600 | |exp − 5| ≤ 0.1 | 4.948 (cociente 30.87, teórico 32) | despues | pasa |
| C6-2s-rho | exponente local del cruce de rho (2s) entre los pares 800/1600 y 1600/3200 | |exp − 2| ≤ 0.1 | 2.011 (cociente 4.03, teórico 4) | despues | pasa |
| C6-1s-y | exponente local del cruce de y (1s) entre los pares 800/1600 y 1600/3200 | |exp − 2| ≤ 0.1 | 2.002 (cociente 4.01, teórico 4) | despues | pasa |
| C7-2p-y-R200 | cruce de y (2p, par 200/400) frente a α_y R^-(2ℓ+1)(1 + g_y/R^(2ℓ−1)), sin parámetros libres | |med/pred − 1| ≤ 1 % | +3.73e-03 | despues | pasa |
| C7-2p-y-R1600 | cruce de y (2p, par 1600/3200) frente a α_y R^-(2ℓ+1)(1 + g_y/R^(2ℓ−1)), sin parámetros libres | |med/pred − 1| ≤ 1 % | +6.06e-05 | despues | pasa |
| C7-3d-y-R200 | cruce de y (3d, par 200/400) frente a α_y R^-(2ℓ+1)(1 + g_y/R^(2ℓ−1)), sin parámetros libres | |med/pred − 1| ≤ 1 % | -3.26e-04 | despues | pasa |
| C7-3d-y-R800 | cruce de y (3d, par 800/1600) frente a α_y R^-(2ℓ+1)(1 + g_y/R^(2ℓ−1)), sin parámetros libres | |med/pred − 1| ≤ 1 % | -2.91e-07 | despues | pasa |
| C7-2p-Y-R400 | cruce de Y (2p, par 400/800) frente a α_Y R^-4ℓ | |med/pred − 1| ≤ 5 % (2p), 15 % (3d) | +2.34e-02 | despues | pasa |
| C7-2p-Y-R1600 | cruce de Y (2p, par 1600/3200) frente a α_Y R^-4ℓ | |med/pred − 1| ≤ 5 % (2p), 15 % (3d) | +5.85e-03 | despues | pasa |
| C7-3d-Y-R200 | cruce de Y (3d, par 200/400) frente a α_Y R^-4ℓ | |med/pred − 1| ≤ 5 % (2p), 15 % (3d) | -1.28e-01 | despues | pasa |
| C7-3d-Y-R400 | cruce de Y (3d, par 400/800) frente a α_Y R^-4ℓ | |med/pred − 1| ≤ 5 % (2p), 15 % (3d) | -3.24e-02 | despues | pasa |
| C7-2p-Pi-R1600 | cruce de Π (2p, par 1600/3200) frente a α_Π R^-(2ℓ+1) | |med/pred − 1| ≤ 5 % | +3.53e-03 | despues | pasa |
| C7-3d-Pi-R800 | cruce de Π (3d, par 800/1600) frente a α_Π R^-(2ℓ+1) | |med/pred − 1| ≤ 5 % | -1.18e-02 | despues | pasa |
| C7-2s-y-R400 | cruce de y (2s, par 400/800) frente a π²r_e/(16cR²) + 3π²r_e²/(32cR³) con r_e y c de δ_c(2s) | |med/pred − 1| ≤ 1 % | +1.91e-03 | despues | pasa |
| C7-2s-y-R1600 | cruce de y (2s, par 1600/3200) frente a π²r_e/(16cR²) + 3π²r_e²/(32cR³) con r_e y c de δ_c(2s) | |med/pred − 1| ≤ 1 % | +1.20e-04 | despues | pasa |
| C8-2s-y | modelo ERE completo (K con c, c₂, r, r′, P) frente al cruce medido de y (2s), pares utilizables con R ≥ 200 | máx |rel| ≤ 1e-3 | máx 4.4e-06 en 4 pares | antes | pasa |
| C8-2p-y | modelo ERE completo (K con c, c₂, r, r′, P) frente al cruce medido de y (2p), pares utilizables con R ≥ 200 | máx |rel| ≤ 1e-3 | máx 1.5e-08 en 4 pares | antes | pasa |
| C8-2p-Y | modelo ERE completo (K con c, c₂, r, r′, P) frente al cruce medido de Y (2p), pares utilizables con R ≥ 200 | máx |rel| ≤ 1e-3 | máx 7.4e-06 en 4 pares | antes | pasa |
| C8-3d-y | modelo ERE completo (K con c, c₂, r, r′, P) frente al cruce medido de y (3d), pares utilizables con R ≥ 200 | máx |rel| ≤ 1e-3 | máx 1.2e-06 en 4 pares | antes | pasa |
| C8-3d-Y | modelo ERE completo (K con c, c₂, r, r′, P) frente al cruce medido de Y (3d), pares utilizables con R ≥ 200 | máx |rel| ≤ 1e-3 | máx 1.3e-04 en 2 pares | antes | pasa |
| C9-2s-y | valor de y en el cruce 1600/3200 del 2s frente a 1/4 + 3r_e/(8R) | |dif| ≤ 2e-4 | 0.253020 frente a 0.252993 | despues | pasa |
| C9-2s-rho | ⟨r⟩/R en su cruce 1600/3200 (2s) frente a 1/2 − 2/π² | |dif| ≤ 0.01 | 0.30155 frente a 0.29736 | despues | pasa |
| C9-2s-Pext | P_ext en su cruce 1600/3200 (2s) frente a 1/2 − 1/π | |dif| ≤ 0.01 | 0.18471 frente a 0.18169 | despues | pasa |
| C10-2p-Y | Y(δ_c, R = 800) frente a 1 + ν_ℓA²/R^(2ℓ−1) (2p) | |dif| ≤ 1e-3 | 1.015053 frente a 1.014873 | despues | pasa |
| C10-2p-Pi | Π(δ_c, R = 800)/(κ_ℓA²) frente a 1 + g_Π/R^(2ℓ−1) (2p) | |dif| ≤ 2e-3 | 1.018853 frente a 1.018596 | despues | pasa |
| C10-2p-meseta | y por encima del umbral (d = 0.02, R = 800) frente a (x_ℓ/π)² (2p) | |rel| ≤ 1 % | 2.04551 frente a 2.04575 | despues | pasa |
| C10-2p-Ycruce | Y en el cruce de y (par 800/1600) frente a 1 + (1 − q)/3 (2p) | |rel| ≤ 2 % | 1.18720 frente a 1.16667 | despues | pasa |
| C10-3d-Y | Y(δ_c, R = 800) frente a 1 + ν_ℓA²/R^(2ℓ−1) (3d) | |dif| ≤ 1e-3 | 1.000038 frente a 1.000039 | antes | pasa |
| C10-3d-Pi | Π(δ_c, R = 800)/(κ_ℓA²) frente a 1 + g_Π/R^(2ℓ−1) (3d) | |dif| ≤ 2e-3 | 1.000053 frente a 1.000054 | antes | pasa |
| C10-3d-meseta | y por encima del umbral (d = 0.02, R = 800) frente a (x_ℓ/π)² (3d) | |rel| ≤ 1 % | 3.36562 frente a 3.36563 | antes | pasa |
| C10-3d-Ycruce | Y en el cruce de y (par 800/1600) frente a 1 + (1 − q)/3 (3d) | |rel| ≤ 2 % | 1.29173 frente a 1.29167 | antes | pasa |
| C11-2p | borde del signo δ₀(800) − δ_c frente al término dominante (2p) | |coc − 1| ≤ 2 % (ℓ ≥ 1), 5 % (ℓ = 0) | cociente 1.00000 | antes | pasa |
| C11-3d | borde del signo δ₀(800) − δ_c frente al término dominante (3d) | |coc − 1| ≤ 2 % (ℓ ≥ 1), 5 % (ℓ = 0) | cociente 1.00000 | antes | pasa |
| C11-2s | borde del signo δ₀(800) − δ_c frente al término dominante (2s) | |coc − 1| ≤ 2 % (ℓ ≥ 1), 5 % (ℓ = 0) | cociente 1.00741 | antes | pasa |
| C12-1s-y-1 | δ_c(1s) extrapolado de los cruces de y (Richardson de un paso, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 1.1906124197693431 ± 9.1e-09 (dif -1.3e-09; con E4, que tiene 13 cifras, -1.3e-09) | antes | pasa |
| C12-1s-y-2 | δ_c(1s) extrapolado de los cruces de y (Richardson de dos pasos, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 1.1906124210638163 ± 4.7e-11 (dif +3.2e-12; con E4, que tiene 13 cifras, +3.2e-12) | antes | pasa |
| C13-1s | intervalo sin extrapolar δ₀(3200) < δ_c < δ*(1600/3200) de y (1s) | contiene la referencia de E4 | [1.1901906989825, 1.1906130009007], ancho 4.2e-04 | antes | pasa |
| C12-2s-y-1 | δ_c(2s) extrapolado de los cruces de y (Richardson de un paso, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 0.3102092442616851 ± 2.8e-07 (dif -3.8e-08; con E4, que tiene 13 cifras, -3.8e-08) | antes | pasa |
| C12-2s-y-2 | δ_c(2s) extrapolado de los cruces de y (Richardson de dos pasos, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 0.3102092840864869 ± 2.2e-08 (dif +1.4e-09; con E4, que tiene 13 cifras, +1.4e-09) | antes | pasa |
| C13-2s | intervalo sin extrapolar δ₀(3200) < δ_c < δ*(1600/3200) de y (2s) | contiene la referencia de E4 | [0.3099715557488, 0.3102116477003], ancho 2.4e-04 | antes | pasa |
| C12-2p-y-1 | δ_c(2p) extrapolado de los cruces de y (Richardson de un paso, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 0.2202168065741544 ± 5.0e-10 (dif -3.2e-11; con E4, que tiene 13 cifras, -3.2e-11) | antes | pasa |
| C12-2p-y-2 | δ_c(2p) extrapolado de los cruces de y (Richardson de dos pasos, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 0.2202168066073018 ± 2.3e-11 (dif +7.3e-13; con E4, que tiene 13 cifras, +7.0e-13) | antes | pasa |
| C12-2p-Y-1 | δ_c(2p) extrapolado de los cruces de Y (Richardson de un paso, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 0.2202168066065092 ± 2.0e-12 (dif -6.4e-14; con E4, que tiene 13 cifras, -9.1e-14) | antes | pasa |
| C12-2p-Y-2 | δ_c(2p) extrapolado de los cruces de Y (Richardson de dos pasos, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 0.2202168066065730 ± 3.6e-15 (dif -7.6e-18; con E4, que tiene 13 cifras, -2.7e-14) | antes | pasa |
| C13-2p | intervalo sin extrapolar δ₀(3200) < δ_c < δ*(1600/3200) de Y (2p) | contiene la referencia de E4 | [0.2202168042054, 0.2202168066168], ancho 2.4e-09 | antes | pasa |
| C12-3d-y-1 | δ_c(3d) extrapolado de los cruces de y (Richardson de un paso, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 0.0913451207717320 ± 5.8e-14 (dif -1.8e-16; con E4, que tiene 13 cifras, +3.2e-14) | antes | pasa |
| C12-3d-y-2 | δ_c(3d) extrapolado de los cruces de y (Richardson de dos pasos, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 0.0913451207717322 ± 5.1e-15 (dif +5.2e-17; con E4, que tiene 13 cifras, +3.2e-14) | antes | pasa |
| C12-3d-Y-1 | δ_c(3d) extrapolado de los cruces de Y (Richardson de un paso, exponentes teóricos) frente al δ_c de 40 cifras de la revisión | |dif| ≤ barra propia | 0.0913451207717475 ± 1.5e-11 (dif +1.5e-14; con E4, que tiene 13 cifras, +4.8e-14) | antes | pasa |
| C13-3d | intervalo sin extrapolar δ₀(3200) < δ_c < δ*(400/800) de Y (3d) | contiene la referencia de E4 | [0.0913451207712, 0.0913451207719], ancho 7.1e-13 | antes | pasa |
| C14-2p-y | cruce de y (2p, par 1600/3200): rtol 1e-13 frente a 1e-12 | |dif| ≤ 1e-12 | 7.5e-16 (cruce 3.230e-09) | antes | pasa |
| C14-3d-y | cruce de y (3d, par 800/1600): rtol 1e-13 frente a 1e-12 | |dif| ≤ 1e-12 | 3.8e-16 (cruce 1.664e-10) | antes | pasa |
| C14-2s-y | cruce de y (2s, par 1600/3200): rtol 1e-13 frente a 1e-12 | |dif| ≤ 1e-11 | 7.2e-15 (cruce 2.365e-06) | antes | pasa |
| C14-2p-Y | cruce de Y (2p, par 800/1600): rtol 1e-13 frente a 1e-12 | |dif| ≤ 1e-12 | 7.7e-16 (cruce 1.652e-10) | antes | pasa |
| C15-1s | número de nodos interiores del nivel en las 210 celdas de la rejilla (1s) | = 0 en todas | 0 celdas distintas | antes | pasa |
| C15-2s | número de nodos interiores del nivel en las 210 celdas de la rejilla (2s) | = 1 en todas | 0 celdas distintas | antes | pasa |
| C15-2p | número de nodos interiores del nivel en las 210 celdas de la rejilla (2p) | = 0 en todas | 0 celdas distintas | antes | pasa |
| C15-3d | número de nodos interiores del nivel en las 210 celdas de la rejilla (3d) | = 0 en todas | 3 celdas distintas | antes | **no pasa** |
| C16 | niveles: disparo con exterior exacto frente a diferencias finitas con Richardson (12 casos: 2s, 2p, 3d; R = 50, 100; d = ±1e-3) | máx |dif| ≤ 1e-8 | máx 4.3e-11 | antes | pasa |
| C17-2s | cruce de y del par 50/100 (2s): diferencias finitas frente a disparo | |dif| ≤ 1e-6 | -3.8e-09 (cruce 3.7350e-03) | antes | pasa |
| C17-2p | cruce de y del par 50/100 (2p): diferencias finitas frente a disparo | |dif| ≤ 1e-6 | -7.5e-11 (cruce 1.4082e-04) | antes | pasa |
| C17-3d | cruce de y del par 50/100 (3d): diferencias finitas frente a disparo | |dif| ≤ 1e-6 | +5.4e-13 (cruce 1.7397e-04) | antes | pasa |
| C18-2p-ligado-Y | 2p, δ = δ_c(1 − 1e-4), cajas 50 y 100: veredicto del cruce de Y | = ligado | ligado | antes | pasa |
| C18-2p-signo | 2p, mismo δ ligado: el signo de E en R = 100 falla (predicho: ventana del signo > 1e-4 δ_c) | E(100) > 0 (veredicto de signo equivocado) | E(100) = +8.08e-06 | antes | pasa |
| C18-2p-no_ligado-Y | 2p, δ = δ_c(1 + 1e-4), cajas 50 y 100: veredicto del cruce de Y | = no_ligado | no_ligado | antes | pasa |
| C18-2p-y | 2p, δ no ligado, cajas 50 y 100: el cruce de y lo clasifica mal (predicho para 2p: ventana de y > 1e-4 δ_c; 3d: no predicho) | informativo | ligado | antes | pasa |
| C18-3d-ligado-Y | 3d, δ = δ_c(1 − 1e-4), cajas 50 y 100: veredicto del cruce de Y | = ligado | ligado | antes | pasa |
| C18-3d-signo | 3d, mismo δ ligado: el signo de E en R = 100 falla (predicho: ventana del signo > 1e-4 δ_c) | E(100) > 0 (veredicto de signo equivocado) | E(100) = +2.13e-06 | antes | pasa |
| C18-3d-no_ligado-Y | 3d, δ = δ_c(1 + 1e-4), cajas 50 y 100: veredicto del cruce de Y | = no_ligado | no_ligado | antes | pasa |
| C18-3d-y | 3d, δ no ligado, cajas 50 y 100: el cruce de y lo clasifica mal (predicho para 2p: ventana de y > 1e-4 δ_c; 3d: no predicho) | informativo | ligado | antes | pasa |
| C18-2s | 2s, δ = δ_c(1 − 1e-3), cajas 200 y 400: veredicto del cruce de y, y signo de E(400) | y: ligado; E(400) > 0 | y: ligado; E(400) = +6.89e-06 | antes | pasa |
| C19-repulsivo_l1 | control negativo repulsivo_l1: Y(2R) − Y(R) e y(2R) − y(R) sin cambio de signo en todo el barrido (ℓ = 0: solo y) | ningún cruce; E > 0 siempre | signos dif Y {'50': [1], '100': [1], '200': [1]}; dif y {'50': [-1], '100': [-1], '200': [-1]}; y en [2.046, 5.557] | antes | pasa |
| C19-repulsivo_l2 | control negativo repulsivo_l2: Y(2R) − Y(R) e y(2R) − y(R) sin cambio de signo en todo el barrido (ℓ = 0: solo y) | ningún cruce; E > 0 siempre | signos dif Y {'50': [1], '100': [1], '200': [1]}; dif y {'50': [-1], '100': [-1], '200': [-1]}; y en [3.366, 6.428] | antes | pasa |
| C19-repulsivo_l0 | control negativo repulsivo_l0: Y(2R) − Y(R) e y(2R) − y(R) sin cambio de signo en todo el barrido (ℓ = 0: solo y) | ningún cruce; E > 0 siempre | signos dif Y {'50': [-1], '100': [-1], '200': [-1]}; dif y {'50': [-1], '100': [-1], '200': [-1]}; y en [1.002, 2.640] | antes | pasa |
| C19-atractivo_lejos_l1 | control negativo atractivo_lejos_l1: Y(2R) − Y(R) e y(2R) − y(R) sin cambio de signo en todo el barrido (ℓ = 0: solo y) | ningún cruce; E > 0 siempre | signos dif Y {'50': [1], '100': [1], '200': [1]}; dif y {'50': [1], '100': [1], '200': [1]}; y en [2.017, 2.046] | antes | pasa |
| C19-atractivo_lejos_l2 | control negativo atractivo_lejos_l2: Y(2R) − Y(R) e y(2R) − y(R) sin cambio de signo en todo el barrido (ℓ = 0: solo y) | ningún cruce; E > 0 siempre | signos dif Y {'50': [1], '100': [1], '200': [1]}; dif y {'50': [1], '100': [1], '200': [1]}; y en [3.169, 3.366] | antes | pasa |
| C20-1s | δ_c(1s) por energía cero (doble precisión) frente al de 40 cifras de la revisión | |dif| ≤ 2e-15 | +4.1e-18 (E4, 13 cifras: -1.8e-14) | despues | pasa |
| C21-1s-y | cruces de y (1s), 7 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 1.1e-15; peor caso par 1600/3200: -1.1e-15 (barra 6.7e-16) | despues | pasa |
| C21-1s-Pext | cruces de Pext (1s), 7 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 1.7e-14; peor caso par 50/100: -5.0e-15 (barra 3.1e-15) | despues | pasa |
| C20-2s | δ_c(2s) por energía cero (doble precisión) frente al de 40 cifras de la revisión | |dif| ≤ 2e-15 | -1.0e-15 (E4, 13 cifras: -3.7e-14) | despues | pasa |
| C21-2s-y | cruces de y (2s), 7 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 6.7e-15; peor caso par 25/50: +6.7e-15 (barra 4.3e-14) | despues | pasa |
| C21-2s-Pext | cruces de Pext (2s), 6 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 1.3e-15; peor caso par 50/100: -1.1e-15 (barra 4.1e-15) | despues | pasa |
| C20-2p | δ_c(2p) por energía cero (doble precisión) frente al de 40 cifras de la revisión | |dif| ≤ 2e-15 | -1.5e-16 (E4, 13 cifras: +2.7e-14) | despues | pasa |
| C21-2p-y | cruces de y (2p), 7 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 1.0e-16; peor caso par 1600/3200: -1.0e-16 (barra 7.5e-16) | despues | pasa |
| C21-2p-Y | cruces de Y (2p), 7 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 1.1e-16; peor caso par 200/400: -1.1e-16 (barra 7.8e-16) | despues | pasa |
| C21-2p-Pi | cruces de Pi (2p), 7 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 1.5e-15; peor caso par 100/200: -1.2e-16 (barra 5.9e-16) | despues | pasa |
| C20-3d | δ_c(3d) por energía cero (doble precisión) frente al de 40 cifras de la revisión | |dif| ≤ 2e-15 | +5.1e-17 (E4, 13 cifras: -3.2e-14) | despues | pasa |
| C21-3d-y | cruces de y (3d), 7 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 1.0e-16; peor caso par 200/400: +1.0e-16 (barra 3.4e-16) | despues | pasa |
| C21-3d-Y | cruces de Y (3d), 7 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 7.5e-17; peor caso par 200/400: +7.5e-17 (barra 3.7e-16) | despues | pasa |
| C21-3d-Pi | cruces de Pi (3d), 6 pares: disparo en doble precisión frente a precisión arbitraria | |dif| ≤ máx(3 × barra numérica, 2e-15) en todos | máx |dif| 2.6e-14; peor caso par 100/200: +1.2e-15 (barra 3.8e-16) | despues | pasa |
| C22-3d-Y-exp | exponente local del cruce de Y (3d) en precisión arbitraria entre los pares 800/1600 y 1600/3200 (y entre 1600/3200 y 3200/6400) | |exp − 8| ≤ 0.1 | 7.9911 y 7.9978 (cocientes 254.42 y 255.60, teórico 256) | despues | pasa |
| C22-3d-Y-nlo | cruce de Y (3d, par 800/1600, precisión arbitraria) frente a α_Y R⁻⁸(1 − γ_Y/R²), sin parámetros libres | |med/pred − 1| ≤ 1e-3 | +8.3e-05 (solo término dominante: -8.2e-03) | despues | pasa |
| C22-2p-Y-exp | exponente local del cruce de Y (2p) en precisión arbitraria entre los pares 1600/3200 y 3200/6400 | |exp − 4| ≤ 0.02 | 4.0042 (cociente 16.047, teórico 16) | despues | pasa |
| C23-niveles | niveles de la rejilla (63 celdas de los 4 estados, R = 25, 200, 1600): disparo frente a precisión arbitraria, con el nivel aislado de forma independiente | máx |dif E| ≤ 1e-15 | máx |dif E| 1.2e-16 | despues | pasa |
| C23-Pext | P_ext de las mismas celdas (cuadratura del autor frente a identidad de Wronskiano) | máx |dif| ≤ 1e-9 | máx |dif| 1.1e-13 | despues | pasa |
| C23-artefacto | veredictos de la prueba de artefacto recalculados (24 casos: 2p, 3d, 2s; ε = 1e-4 y 1e-6; pares 50/100 y 800/1600) | todos iguales a los del autor | 24 de 24 iguales | despues | pasa |
