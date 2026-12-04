# Informe de revisión adversarial independiente: cruce de cajas para ℓ ≥ 1 y estados excitados s

Revisor: Claude (IA), instancia distinta de la que hizo el cálculo. Fecha: 2026-11-23. Este informe lo genera `revision/r09_informe.py`; todas las cifras salen de `revision/resultados/*.json` y `resultados/*.json`.

## 1. Veredicto

**No pude refutar el trabajo.** Rehice la teoría por mi cuenta y recalculé con un método distinto y en precisión arbitraria: los 68 cruces comparables coinciden con los del autor (máx |dif| = 2.6e-14; en los cruces de y e Y de 2p y 3d, 1.1e-16), los umbrales coinciden a 1e-15 o mejor, y todas las fórmulas de `teoria.md` que comprobé son correctas. No encontré errores en el código de cálculo. Lo que sí cambié:

1. **La ley R⁻⁸ del cruce de Y del 3d, que el autor dejó «no confirmada como exponente medido», queda confirmada.** En precisión arbitraria y con un par más (3200/6400) los exponentes locales son 7.9642, 7.9911 y 7.9978. El retraso que veía el autor (7.85) tiene causa: una corrección R⁻² del término de forma que derivé (apartado 2), con coeficiente sin parámetros libres γ_Y = 5304.4; con ella medido/predicho − 1 = +8.3e-05 en 800/1600 y +1.3e-06 en 3200/6400.
2. **Los dos controles C12 que «no pasaban» eran un artefacto de la referencia, no del cálculo.** La referencia de E4 tiene 13 cifras; el δ_c real (40 cifras, apartado 3) difiere de ella en +2.7e-14 (2p) y -3.2e-14 (3d), que es justo el redondeo. Frente al δ_c de 40 cifras, la extrapolación de dos pasos del 2p (cruce de Y) tiene error real -7.6e-18 con barra 3.6e-15, y la del 3d (cruce de y) +5.2e-17 con barra 5.1e-15: ambas dentro. El piso de 1e-13 que el autor impuso a mano a la barra no hace falta y lo retiré.
3. Los controles pasan de 89 de 93 a 111 de 113 (se añaden C20 a C23, de la revisión; siguen sin pasar C6-3d-Y, C15-3d, con causa explicada).

Reservas que mantengo (apartado 7): no recalculé los cruces de ⟨r⟩/R, ni repetí las diferencias finitas, ni verifiqué la búsqueda bibliográfica; las tolerancias de varios controles se fijaron después de ver los datos (el autor lo declara y las mías también); el veredicto de dos cajas con la variable y da «ligado» para un Yukawa repulsivo (el autor lo dice en el LEEME; hay que decirlo también en el artículo).

## 2. Teoría rehecha

Rehice las deducciones sin mirar las del autor más que para comparar al final. Coinciden:

- Condición de caja K_ℓ(E) = k^{2ℓ+1} y_ℓ(kR)/j_ℓ(kR) y su desarrollo −(D_ℓ/R^{2ℓ+1})(1 + b_ℓx²), D_ℓ = (2ℓ+1)!!(2ℓ−1)!!, b_ℓ = (2ℓ+1)/[(2ℓ−1)(2ℓ+3)] (3/5 y 5/21).
- Energía cerca del umbral, ec. (8), con ν_ℓ = (2ℓ+1)b_ℓ = 9/5 y 25/21; comprobé también que ν_ℓ = 1/(2ℓ−1) + 1 − 1/(2ℓ+3) (norma del estado recortado).
- Cruce de y: w* = −(1 − q)/[3 − (4 − q)ε], α_y = (1 − q)(2ℓ+1)A²/(6S), g_y = (4 − q)ν_ℓA²/3; ley R^{−(2ℓ+1)}.
- Cruce de Y: w* = −(1 − q)ε/(s − 1), α_Y = (1 − q)ν_ℓ(2ℓ+1)A⁴/[2(s − 1)S] (27A⁴/(140S) y 125A⁴/(1488S)); ley R^{−4ℓ}.
- Borde del signo δ₀ − δ_c = −(2ℓ+1)A²/(2SR^{2ℓ+1}) y cociente de ventanas (1 − q)2^{2ℓ+1}/3 = 4/3 y 28/3: el cruce de y no mejora al signo para ℓ ≥ 1. Correcto.
- Onda s: x cot x = −c d R − (r_e/2R)x², de donde δ*_y − δ_c = π²r_e/(16cR²) y y* = 1/4 + 3r_e/(8R); puntos fijos ⟨r⟩/R = 1/2 − 2/π² y P_ext = 1/2 − 1/π (función cos(πr/2R), que se anula en la pared). Nada distingue al 2s salvo la rama: correcto.
- Testigo Π: κ₁ = 71/160 y κ₂ = 1.725074 (integrales hechas a mano); f₁′(0) lo calculé analíticamente (φ₁ = t/2 + t⁴/10 − 3t²/5) y da el factor 1 + κ₁ν₁/(3f₁′) = 4.9946, igual que el numérico del autor (4.9946).
- r_ℓ = −2[(2ℓ−1)!!]²/A² y c = −r_ℓS: en precisión arbitraria se cumplen a 5e-39 y 1e-36 (r_ℓ) y a 2e-19 y 2e-17 (c). Son identidades; las desviaciones que reporta el autor (+1.6e-12, -2.8e-11; c: -7.0e-12, -3.0e-08) son error de sus diferencias finitas en doble precisión, no de la fórmula.

**Añadido (no estaba): primera corrección del cruce de Y.** Como el cruce de Y lo fijan las correcciones, hay que ordenar todas. Con el término de forma, E(1 − ε + P_ℓE/r_ℓ) = (2ℓ+1)A²(1 − w)/(2R^{2ℓ+1}); con η = P_ℓ(2ℓ+1)A²/(2r_ℓR^{2ℓ+1}) (η/s en la caja 2R) la condición de cruce da w* = [−(1 − q)ε + (1 − 1/s)η]/(s − 1), es decir

  δ*_Y − δ_c = α_Y R^{−4ℓ}[1 − γ_Y/R² + O(R^{−(2ℓ−1)})],  γ_Y = P_ℓ(2ℓ+1)(s − 1)/[2r_ℓ s(1 − q)ν_ℓ].

Para ℓ = 1 queda por debajo del término 1/R (medido: (δ*/dom − 1)·R = 9.356 en 1600/3200 y 9.352 en 3200/6400, constante). Para ℓ = 2 es la corrección dominante: γ_Y predicho 5304.4; medido −(δ*/dom − 1)R² = 5202.8, 5251.8, 5277.9, 5291.1 (pares 400/800 a 3200/6400). Lo incorporé a `teoria.md` como ec. (12b).

## 3. Recálculo independiente

**Método** (`revision/rev_mp.py`): serie de Frobenius hasta r = 0.5 y después serie de Taylor local de orden 50 por tramos (h ≤ r/5), en aritmética de 220 bits (gmpy2). No comparte nada con `cl_comun.py`: no usa `solve_ivp`, no corta el potencial en 42/δ (lo integra hasta δr = 170), no empalma con funciones de Bessel (integra hasta la pared) y obtiene las integrales ∫u² y ∫e^{−δr}u² por identidades de Wronskiano (derivadas en E y en δ), sin cuadratura. Niveles por conteo de nodos propio y falsa posición con salvaguarda; cruces por secante en δ con tolerancia relativa 1e-22.

**Fallo propio, encontrado y corregido durante la revisión:** mi primer contador de nodos no miraba el signo en la pared y perdía el nodo recién entrado; con un intervalo inicial ancho eso me llevó al modo libre en vez de al nivel de umbral en varias celdas del 3d y produjo una discrepancia aparente con el autor. Era mi error, no suyo. Tras corregirlo, `r03` se repitió entero y los niveles coinciden. Los cruces de `r02` se habían calculado antes de la corrección y no se repitieron todos: comprobé después, con el contador corregido, que cada nivel usado en ellos es el n-ésimo (156 de 156, `r05_verifica_nodos.json`), y repetí 8 cruces desde semillas teóricas y con los niveles aislados desde cero: dan lo mismo a 3e-33 (`r06_semilla.json`).

### 3.1 Umbrales y constantes (`r01_constantes.json`)

| estado | δ_c (revisión, 25 cifras) | autor − revisión | E4 (13 cifras) − revisión | A² o Σ: autor/rev − 1 | r_ℓ: autor/rev − 1 | P_ℓ | c: autor/rev − 1 |
|---|---|---|---|---|---|---|---|
| 1s | 1.1906124210606177053427771 | +4.1e-18 | -1.8e-14 | +7.3e-12 | -4.2e-12 | -1.2e-08 | +6.7e-16 |
| 2s | 0.3102092827139369391101122 | -1.0e-15 | -3.7e-14 | +7.0e-13 | +1.6e-13 | -1.2e-08 | +1.3e-12 |
| 2p | 0.2202168066065730404050414 | -1.5e-16 | +2.7e-14 | +2.4e-13 | +1.4e-12 | -1.7e-08 | -5.4e-12 |
| 3d | 0.0913451207717321849277100 | +5.1e-17 | -3.2e-14 | +6.0e-13 | -2.8e-11 | +1.9e-08 | -3.1e-08 |

### 3.2 Cruces (`r02_cruces_*.json`, `r04_comparacion.json`)

d* = δ*(R, 2R) − δ_c, referido al δ_c de 40 cifras. «error real» = valor al que extrapola Richardson (debería ser 0).

**2p, cruce de y** (exponente teórico 3, cociente 8; máx |autor − revisión| = 1.0e-16)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | +1.476050632e-03 | -6.0e-17 | 5.3e-16 | 10.481 | 3.3898 | 1.758710 | 1.1308181 | -5.0e-05 | +3.3e-07 |
| 50/100 | +1.408246563e-04 | -7.6e-17 | 8.9e-16 | 9.297 | 3.2168 | 1.342337 | 1.0506485 | -2.8e-06 | +2.4e-08 |
| 100/200 | +1.514695743e-05 | -9.3e-17 | 7.7e-16 | 8.608 | 3.1058 | 1.155043 | 1.0142514 | -1.5e-07 | +7.8e-10 |
| 200/400 | +1.759536728e-06 | -8.3e-17 | 7.5e-16 | 8.291 | 3.0516 | 1.073399 | 1.0037331 | -8.8e-09 | +2.4e-11 |
| 400/800 | +2.122155438e-07 | -5.7e-17 | 8.3e-16 | 8.142 | 3.0254 | 1.035691 | 1.0009540 | -5.3e-10 | +7.3e-13 |
| 800/1600 | +2.606351657e-08 | -8.8e-17 | 7.3e-16 | 8.070 | 3.0126 | 1.017597 | 1.0002411 | -3.2e-11 | +2.3e-14 |
| 1600/3200 | +3.229573353e-09 | -1.0e-16 | 7.5e-16 | 8.035 | 3.0063 | 1.008737 | 1.0000606 | -2.0e-12 | — |
| 3200/6400 | +4.019422736e-10 | — | — | — | — | 1.004353 | 1.0000152 | — | — |

**2p, cruce de Y** (exponente teórico 4, cociente 16; máx |autor − revisión| = 1.1e-16)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | +2.021686648e-04 | -7.8e-17 | 5.3e-16 | 16.142 | 4.0127 | 1.180969 | — | -1.2e-07 | -5.4e-08 |
| 50/100 | +1.252443134e-05 | -8.1e-17 | 7.9e-16 | 17.141 | 4.0994 | 1.170584 | — | -5.6e-08 | -3.1e-10 |
| 100/200 | +7.306527622e-07 | -7.5e-17 | 7.5e-16 | 16.700 | 4.0618 | 1.092636 | — | -2.0e-09 | -1.4e-12 |
| 200/400 | +4.375120900e-08 | -1.1e-16 | 7.8e-16 | 16.366 | 4.0326 | 1.046826 | — | -6.5e-11 | -3.5e-15 |
| 400/800 | +2.673319099e-09 | -9.4e-17 | 7.5e-16 | 16.185 | 4.0166 | 1.023423 | — | -2.0e-12 | +6.4e-17 |
| 800/1600 | +1.651688720e-10 | -9.8e-17 | 7.7e-16 | 16.093 | 4.0084 | 1.011702 | — | -6.4e-14 | +1.8e-18 |
| 1600/3200 | +1.026331354e-11 | -7.4e-17 | 7.8e-16 | 16.047 | 4.0042 | 1.005847 | — | -2.0e-15 | — |
| 3200/6400 | +6.395918583e-13 | — | — | — | — | 1.002923 | — | — | — |

**2p, cruce de Pi** (exponente teórico 3, cociente 8; máx |autor − revisión| = 1.5e-15)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | +2.983709220e-03 | -1.5e-15 | 1.1e-14 | 5.436 | 2.4427 | — | — | +2.0e-04 | -1.3e-05 |
| 50/100 | +5.488327332e-04 | -1.0e-16 | 1.0e-15 | 7.987 | 2.9977 | — | — | +1.2e-07 | -2.3e-07 |
| 100/200 | +6.871169619e-05 | -1.2e-16 | 5.9e-16 | 8.172 | 3.0307 | — | — | -2.1e-07 | -2.5e-09 |
| 200/400 | +8.407961921e-06 | -9.8e-17 | 5.8e-16 | 8.103 | 3.0185 | — | — | -1.5e-08 | -5.1e-11 |
| 400/800 | +1.037625140e-06 | -2.4e-16 | 2.1e-15 | 8.054 | 3.0098 | — | — | -1.0e-09 | -1.3e-12 |
| 800/1600 | +1.288256300e-07 | -1.2e-16 | 5.8e-15 | 8.028 | 3.0050 | — | — | -6.4e-11 | -3.5e-14 |
| 1600/3200 | +1.604732502e-08 | -1.3e-16 | 1.2e-15 | 8.014 | 3.0025 | — | — | -4.0e-12 | — |
| 3200/6400 | +2.002394735e-09 | — | — | — | — | — | — | — | — |

**3d, cruce de y** (exponente teórico 5, cociente 32; máx |autor − revisión| = 1.0e-16)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | +3.779150221e-03 | +9.1e-17 | 2.9e-16 | 21.723 | 4.4411 | 0.676880 | 0.2570714 | +5.8e-05 | -1.2e-07 |
| 50/100 | +1.739706423e-04 | +7.2e-17 | 3.8e-16 | 31.421 | 4.9737 | 0.997111 | 0.8280753 | +1.0e-07 | -2.6e-09 |
| 100/200 | +5.536728657e-06 | +7.4e-17 | 3.6e-16 | 32.403 | 5.0180 | 1.015478 | 0.9902116 | -2.2e-09 | -4.9e-12 |
| 200/400 | +1.708732200e-07 | +1.0e-16 | 3.4e-16 | 32.079 | 5.0036 | 1.002862 | 0.9996738 | -1.4e-11 | -5.1e-15 |
| 400/800 | +5.326614884e-09 | +4.7e-17 | 3.9e-16 | 32.011 | 5.0005 | 1.000388 | 0.9999895 | -5.8e-14 | -5.1e-18 |
| 800/1600 | +1.664003545e-10 | +5.7e-17 | 3.8e-16 | 32.001 | 5.0001 | 1.000050 | 0.9999997 | -2.3e-16 | -5.1e-21 |
| 1600/3200 | +5.199786002e-12 | +5.7e-17 | 3.7e-16 | 32.000 | 5.0000 | 1.000006 | 1.0000000 | -9.1e-19 | — |
| 3200/6400 | +1.624924285e-13 | — | — | — | — | 1.000001 | 1.0000000 | — | — |

**3d, cruce de Y** (exponente teórico 8, cociente 256; máx |autor − revisión| = 7.5e-17)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | -1.764616726e-04 | +7.0e-17 | 3.5e-16 | 280.838 | 8.1336 | -0.258322 | 0.0345024 | +6.1e-08 | — |
| 50/100 | -6.283397323e-07 | +6.8e-17 | 3.8e-16 | — | — | -0.235475 | 0.2099149 | — | — |
| 100/200 | +5.258874053e-09 | +7.5e-17 | 3.7e-16 | 148.149 | 7.2109 | 0.504526 | 1.0744690 | +1.5e-11 | +6.1e-16 |
| 200/400 | +3.549716652e-11 | +7.5e-17 | 3.7e-16 | 230.686 | 7.8498 | 0.871815 | 1.0051024 | +1.5e-14 | +2.5e-19 |
| 400/800 | +1.538764657e-13 | +7.1e-17 | 3.5e-16 | 249.725 | 7.9642 | 0.967482 | 1.0006567 | +1.5e-17 | +1.6e-22 |
| 800/1600 | +6.161843464e-16 | +7.0e-17 | 3.7e-16 | 254.424 | 7.9911 | 0.991794 | 1.0000828 | +1.5e-20 | +8.5e-26 |
| 1600/3200 | +2.421881692e-18 | +5.5e-17 | 3.7e-16 | 255.604 | 7.9978 | 0.997938 | 1.0000104 | +1.5e-23 | — |
| 3200/6400 | +9.475121704e-21 | — | — | — | — | 0.999483 | 1.0000013 | — | — |

**3d, cruce de Pi** (exponente teórico 5, cociente 32; máx |autor − revisión| = 2.6e-14)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | sin cruce (el autor tampoco lo tiene) | | | | | | | | |
| 50/100 | -1.031714591e-03 | -4.4e-16 | 7.1e-17 | 130.142 | 7.0239 | — | — | +2.5e-05 | — |
| 100/200 | -7.927631522e-06 | +1.2e-15 | 3.8e-16 | — | — | — | — | — | — |
| 200/400 | +4.733614401e-07 | +2.6e-14 | 3.7e-14 | 26.351 | 4.7198 | — | — | +3.3e-09 | — |
| 400/800 | +1.796396630e-08 | -7.6e-15 | 1.0e-14 | 30.870 | 4.9481 | — | — | +2.1e-11 | — |
| 800/1600 | +5.819198237e-10 | -1.0e-14 | 1.2e-13 | 31.717 | 4.9872 | — | — | +1.7e-13 | — |
| 1600/3200 | +1.834720395e-11 | -4.0e-16 | 4.0e-12 | 31.929 | 4.9968 | — | — | +1.3e-15 | — |
| 3200/6400 | +5.746247925e-13 | — | — | — | — | — | — | — | — |

**2s, cruce de y** (exponente teórico 2, cociente 4; máx |autor − revisión| = 6.7e-15)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | +3.287126194e-02 | +6.7e-15 | 4.3e-14 | 8.801 | 3.1376 | 3.434384 | 1.9444112 | -6.0e-03 | +5.5e-04 |
| 50/100 | +3.734993947e-03 | -4.8e-16 | 6.9e-15 | 5.085 | 2.3463 | 1.560926 | 1.1285361 | -2.7e-04 | +9.8e-06 |
| 100/200 | +7.344958373e-04 | -8.9e-16 | 8.7e-15 | 4.448 | 2.1532 | 1.227840 | 1.0304378 | -2.5e-05 | +4.4e-07 |
| 200/400 | +1.651193064e-04 | -8.9e-16 | 7.9e-15 | 4.207 | 2.0726 | 1.104105 | 1.0075920 | -2.7e-06 | +2.4e-08 |
| 400/800 | +3.925288658e-05 | -1.0e-15 | 7.5e-15 | 4.099 | 2.0354 | 1.049891 | 1.0019065 | -3.2e-07 | +1.4e-09 |
| 800/1600 | +9.575302247e-06 | -9.7e-16 | 7.4e-15 | 4.049 | 2.0175 | 1.024436 | 1.0004783 | -3.8e-08 | +8.3e-11 |
| 1600/3200 | +2.364986374e-06 | -9.2e-16 | 7.2e-15 | 4.024 | 2.0087 | 1.012094 | 1.0001198 | -4.7e-09 | — |
| 3200/6400 | +5.876961144e-07 | — | — | — | — | 1.006017 | 1.0000300 | — | — |

**2s, cruce de Pext** (exponente teórico 2, cociente 4; máx |autor − revisión| = 1.3e-15)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | sin cruce (el autor tampoco lo tiene) | | | | | | | | |
| 50/100 | +1.593808972e-02 | -1.1e-15 | 4.1e-15 | 5.695 | 2.5096 | — | — | -1.6e-03 | +9.5e-05 |
| 100/200 | +2.798769099e-03 | -9.4e-16 | 7.2e-15 | 4.561 | 2.1893 | — | — | -1.1e-04 | +3.0e-06 |
| 200/400 | +6.136494816e-04 | -1.3e-15 | 7.8e-15 | 4.243 | 2.0851 | — | — | -1.2e-05 | +1.5e-07 |
| 400/800 | +1.446250003e-04 | -9.6e-16 | 7.6e-15 | 4.114 | 2.0406 | — | — | -1.3e-06 | +8.2e-09 |
| 800/1600 | +3.515378697e-05 | -8.4e-16 | 7.4e-15 | 4.055 | 2.0198 | — | — | -1.6e-07 | +4.8e-10 |
| 1600/3200 | +8.668503978e-06 | -1.0e-15 | 7.0e-15 | 4.027 | 2.0098 | — | — | -2.0e-08 | — |
| 3200/6400 | +2.152451107e-06 | — | — | — | — | — | — | — | — |

**1s, cruce de y** (exponente teórico 2, cociente 4; máx |autor − revisión| = 1.1e-15)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | +2.634643351e-03 | -1.7e-17 | 7.1e-15 | 4.215 | 2.0754 | 1.111165 | 1.0039094 | -4.5e-05 | +1.6e-07 |
| 50/100 | +6.251286538e-04 | -1.4e-17 | 6.9e-15 | 4.107 | 2.0382 | 1.054596 | 1.0011173 | -5.4e-06 | +1.2e-08 |
| 100/200 | +1.521947326e-04 | -1.1e-15 | 3.1e-15 | 4.054 | 2.0192 | 1.027014 | 1.0002965 | -6.7e-07 | +7.9e-10 |
| 200/400 | +3.754550404e-05 | -5.8e-16 | 2.2e-15 | 4.027 | 2.0096 | 1.013432 | 1.0000762 | -8.3e-08 | +5.1e-11 |
| 400/800 | +9.323995059e-06 | -6.0e-16 | 1.8e-15 | 4.013 | 2.0048 | 1.006697 | 1.0000193 | -1.0e-08 | +3.2e-12 |
| 800/1600 | +2.323234324e-06 | +2.1e-16 | 1.1e-15 | 4.007 | 2.0024 | 1.003344 | 1.0000049 | -1.3e-09 | +2.0e-13 |
| 1600/3200 | +5.798401263e-07 | -1.1e-15 | 6.7e-16 | 4.003 | 2.0012 | 1.001671 | 1.0000012 | -1.6e-10 | — |
| 3200/6400 | +1.448391068e-07 | — | — | — | — | 1.000835 | 1.0000003 | — | — |

**1s, cruce de Pext** (exponente teórico 2, cociente 4; máx |autor − revisión| = 1.7e-14)

| par | d* (revisión) | autor − revisión | barra numérica del autor | cociente sucesivo | exponente local | med/dom | med/nlo | error real Richardson 1 paso | 2 pasos |
|---|---|---|---|---|---|---|---|---|---|
| 25/50 | +9.749414525e-03 | -1.7e-14 | 3.1e-14 | 4.235 | 2.0824 | — | — | -1.8e-04 | +2.9e-07 |
| 50/100 | +2.302049187e-03 | -5.0e-15 | 3.1e-15 | 4.120 | 2.0425 | — | — | -2.2e-05 | +3.9e-08 |
| 100/200 | +5.587874946e-04 | -1.1e-15 | 2.9e-15 | 4.060 | 2.0215 | — | — | -2.8e-06 | +2.9e-09 |
| 200/400 | +1.376316512e-04 | +3.1e-16 | 2.7e-15 | 4.030 | 2.0108 | — | — | -3.4e-07 | +2.0e-10 |
| 400/800 | +3.415169491e-05 | -6.5e-16 | 1.1e-15 | 4.015 | 2.0054 | — | — | -4.3e-08 | +1.3e-11 |
| 800/1600 | +8.506027145e-06 | -5.0e-16 | 6.7e-16 | 4.007 | 2.0027 | — | — | -5.3e-09 | +8.2e-13 |
| 1600/3200 | +2.122528165e-06 | +8.4e-17 | 2.9e-15 | 4.004 | 2.0014 | — | — | -6.6e-10 | — |
| 3200/6400 | +5.301352507e-07 | — | — | — | — | — | — | — | — |

Lectura: (i) todas las leyes R^{−2}, R^{−3}, R^{−5}, R^{−4} y R^{−8} salen con cocientes que tienden al teórico; (ii) los coeficientes sin parámetros libres aciertan (y del 2p con primera corrección: +1.5e-05 en 3200/6400; y del 3d: -1.0e-08 en 1600/3200; y del 2s: +3.0e-05); (iii) el cruce de Y del 3d en 1600/3200, que el autor excluyó por estar bajo el piso de la doble precisión (7.28e-18), vale en realidad 2.4219e-18: hizo bien en excluirlo; el de 800/1600 (6.358e-16 frente a 6.1618e-16) también; (iv) el cruce de Π del 3d en 1600/3200, que el autor excluyó por su barra de 4e-12, resultó correcto a 4e-16: su barra era conservadora.

### 3.3 Borde del criterio de signo

| estado | R | δ₀(R) − δ_c (revisión) | cociente con el término dominante | autor − revisión |
|---|---|---|---|---|
| 2p | 100 | -7.862311473e-05 | 0.999245 | -9.2e-17 |
| 2p | 800 | -1.536766236e-07 | 0.999999 | -1.5e-16 |
| 2p | 3200 | -2.401200724e-09 | 1.000000 | -2.5e-17 |
| 2p | 6400 | -3.001500966e-10 | 1.000000 | — |
| 3d | 100 | -1.853904764e-05 | 0.991726 | +6.9e-17 |
| 3d | 800 | -5.704871096e-10 | 1.000000 | +5.8e-17 |
| 3d | 3200 | -5.571164639e-13 | 1.000000 | +8.5e-17 |
| 3d | 6400 | -1.740988950e-14 | 1.000000 | — |
| 2s | 100 | -8.067852378e-03 | 1.062500 | +3.5e-15 |
| 2s | 800 | -9.561940280e-04 | 1.007412 | -6.7e-16 |
| 2s | 3200 | -2.377269651e-04 | 1.001843 | -9.4e-16 |
| 2s | 6400 | -1.187540631e-04 | 1.000921 | — |
| 1s | 100 | -1.359941815e-02 | 1.007978 | +3.1e-15 |
| 1s | 800 | -1.688135862e-03 | 1.000986 | +6.2e-16 |
| 1s | 3200 | -4.217220781e-04 | 1.000246 | -1.5e-16 |
| 1s | 6400 | -2.108350852e-04 | 1.000123 | — |

### 3.4 Niveles, P_ext, veredictos y controles negativos

- Niveles de la rejilla (63 celdas: 4 estados, R = 25, 200, 1600, d = −4e-3 … 2e-2, más las 3 celdas del 3d con nodo espurio), con el nivel aislado desde cero: máx |E_autor − E_rev| = 1.2e-16 (es el límite que impone redondear δ a doble precisión, ~S·1e-16). P_ext (cuadratura del autor frente a Wronskiano): máx |dif| = 1.1e-13.
- Las 3 celdas del control C15-3d: mi conteo da el número correcto de nodos (0) y la misma energía (máx dif. relativa 3e-14); P_ext vale 3.2e-07 (autor 3.2e-07), 4.8e-15 (autor 3.3e-14), 2.1e-28 (autor 8.7e-26): cero a todos los efectos, como dice el autor; el nodo espurio es solo de su reconstrucción de la cola.
- Prueba de artefacto: 24 de 24 veredictos recalculados iguales (2p, 3d, 2s; ε = 1e-4 y 1e-6; pares 50/100 y 800/1600); máx dif. relativa de E 1e-09 (en niveles con E ~ 1e-9, es decir ~1e-18 absoluto).
- Controles negativos (`r08_negativos.json`, primer y último δ de cada caso): energías iguales a 4e-15, signos iguales: True. Ojo: en el Yukawa repulsivo y(2R) < y(R) siempre, es decir, la regla «ligado si y(2R) < y(R)» de `05_artefacto.py` daría «ligado». No hay cruce (eso es lo que el control comprueba) y el LEEME lo dice, pero la regla de dos cajas con y solo vale cerca de un umbral; la de Y sí da «no ligado» en los cinco controles.

## 4. Revisión del código

Leí `cl_comun.py`, `modelo.py`, `01`, `02`, `03`, `04`, `05`, `06` y `08` completos, y de `07`, `09` y `10` las partes que tocan los resultados. Busqué en concreto:

- **Unidades y factores 2:** la ecuación es u″ = [ℓ(ℓ+1)/r² + 2V − 2E]u con V = −g e^{−δr}/r (correcta para ħ = m = 1); y = 2R²E/π²; Y = 2R^{2ℓ+1}E/((2ℓ+1)A²); K_ℓ = D_ℓ α/β con F → r^{ℓ+1}, G → r^{−ℓ}. Todo consistente, y la prueba definitiva es que mi integrador, escrito aparte, da los mismos números.
- **Frobenius:** la recurrencia a_k k(k+2ℓ+1) = Σ v_j a_{k−2−j} coincide con la que escribí por mi cuenta. **Corte del potencial en 42/δ:** mi integrador no corta y los cruces coinciden igual (apartado 3.2); el corte es inocuo.
- **Aislamiento del nivel:** el autor cuenta nodos incluyendo el signo en la pared (yo me equivoqué justo ahí). Correcto.
- **Extrapolaciones:** T = (2^p d_{i+1} − d_i)/(2^p − 1) con p teórico; segundo paso con p₂ = p+1 (ℓ = 0, 1) y p+3 (y de ℓ = 2): los exponentes de corrección son los correctos. Añadí p₂ = p+2 para la Y de ℓ = 2 (antes no se hacía segundo paso).
- **Barras:** barra = máx(|T_últ − T_penúlt|, 2 × barra numérica). Frente al δ_c de 40 cifras todas contienen el error real; son conservadoras: cociente barra/|error real| entre 7 y 480 en las 10 extrapolaciones principales. No hay ninguna barra optimista.
- **Cifras del LEEME:** copié `codigo/` y `resultados/*.json`, volví a correr `08`, `09` y `10` y comparé con `diff`: `LEEME.md`, `teoria.md` y `tablas.md` salen idénticos y `controles.md` solo cambia en la fecha. Toda cifra del LEEME sale de un JSON; las fracciones tecleadas (9/5, 25/21, 71/160, 4/3, 28/3, 7/6, 31/24, 27/140, 125/1488, 21/10, 155/126) las verifiqué a mano.
- Observaciones menores, sin efecto en resultados: Σ del 1s tiene error relativo +7e-12 (inicio de la integral en r₀); c₂ del 3d, +9e-05 (diferencias finitas); los nombres `05_artefacto_A2p_salida.txt` y similares son de corridas parciales (el autor lo dice).

## 5. Registro de correcciones aplicadas

Los archivos previos están en `revision/original_antes_de_la_revision/`. Todo cambio en código lleva la marca `[revision]`.

| archivo | cambio | motivo |
|---|---|---|
| `codigo/01_constantes.py`, `resultados/01_constantes.json` | añade `gamma_Y`; el resto del JSON sale idéntico (comprobado clave a clave) | corrección R⁻² del cruce de Y |
| `codigo/04_analisis.py`, `resultados/04_analisis.json` | predicción con primera corrección para la Y de ℓ = 2; `dif_con_ref40` y `dentro_de_la_barra_ref40` en cada extrapolación; bloque `revision_mp` por cruce (valores en precisión arbitraria, par 3200/6400 incluido); `delta_c_ref40` | referencia de 13 cifras insuficiente; ley R⁻⁸ sin confirmar |
| `codigo/08_controles.py`, `resultados/08_controles.json`, `controles.md` | C12 se evalúa contra el δ_c de 40 cifras (se sigue informando la diferencia con E4); controles nuevos C20 (δ_c), C21 (cruces), C22 (exponentes y coeficiente en precisión arbitraria), C23 (niveles, P_ext, veredictos) | los C12 de dos pasos fallaban por el redondeo de E4 |
| `codigo/teoria_plantilla.md`, `codigo/09_documentos.py`, `teoria.md`, `tablas.md`, `resultados/09_cifras_clave.json` | ec. (12b) y su comprobación; tabla de leyes (fila de la Y del 3d); tablas con los cruces de la revisión; extrapolaciones con 16 cifras y error real | teoría incompleta para el cruce de Y de ℓ = 2 |
| `codigo/10_leeme.py`, `LEEME.md` | punto 3 (ley R⁻⁸ confirmada y γ_Y), punto 8 (barras frente a 40 cifras, sin piso de 1e-13; valores finales con 16 cifras), causas de los controles que no pasan, sección «Revisión independiente», cómo reproducir | lo anterior |
| `codigo/07_figuras.py`, `figuras/fig_b_convergencia.png` | panel derecho: cruces en precisión arbitraria (×) hasta el par 3200/6400, líneas predichas prolongadas, eje hasta 1e-21 | mostrar la ley R⁻⁸ medida |

No toqué `cl_comun.py`, `modelo.py`, `02`, `03`, `05`, `06` ni sus JSON: no encontré nada que corregir. Las figuras a y c no cambian.

## 6. Qué cambia en el resumen del autor

- «La ley R⁻⁸ del 3d no queda confirmada como exponente medido» → **confirmada** (precisión arbitraria), con la corrección γ_Y/R² como explicación del 7.85.
- «δ_c(3d) = 0.0913451207717 ± 1e-13 con un piso que impuse yo» → δ_c(3d) = 0.0913451207717322 ± 5e-15 (error real +5e-17); δ_c(2p) = 0.2202168066065730 ± 4e-15 (error real -8e-18); el 2s no cambia.
- «89 de 93 controles» → 111 de 113.
- «Tampoco hubo revisión adversarial independiente» → ya la hay (este informe).
- Todo lo demás del resumen queda como estaba; lo comprobé cifra por cifra donde pude recalcular.

## 7. Lo que no revisé o sigue abierto

- No recalculé los cruces de ⟨r⟩/R (mi método no da ∫r u² sin cuadratura) ni el coeficiente α_ρ; sí los de P_ext de la onda s.
- No repetí el control de diferencias finitas (`06_fd.py`) ni corrí de nuevo `02`, `03` y `05`; los comparé con mis valores.
- No verifiqué la búsqueda bibliográfica ni la afirmación de novedad; el autor ya la presenta como «no encontré», no como «no existe». La fórmula r_ℓ ↔ A² es estándar y sigue sin cita verificada.
- Las tolerancias de C6, C7, C9 y C10-2p (autor) y de C20 a C23 (mías) se fijaron después de ver los resultados; las predicciones son anteriores.
- C6-3d-Y (doble precisión, cajas hasta 800) sigue sin pasar: es correcto que no pase; el exponente asintótico solo se ve con cajas mayores, que en doble precisión caen bajo el piso. Para el artículo: la ley R⁻⁸ se puede afirmar, pero diciendo que su verificación numérica necesitó precisión arbitraria.
- La lectura «umbral tipo primer orden para ℓ ≥ 1» es una interpretación (cruce evitado resonancia/modo libre); los números que la sostienen son correctos, la etiqueta es opinable.
- Los paneles inferiores de la figura c (Π) muestran el punto fijo pero no un cruce nítido; no los cambié.
- Sigue sin hacerse la versión con integral de camino (matriz de transferencia) del cruce para ℓ ≥ 1.
- Dependencia nueva: `04_analisis.py` lee ahora `revision/resultados/r01_constantes.json` y `r04_comparacion.json`; la revisión necesita `gmpy2`.

## 8. Archivos de la revisión

`rev_mp.py` (integrador), `r01_constantes.py`, `r02_cruces.py <estado> [observables]`, `r03_niveles.py`, `r04_comparacion.py`, `r05_verifica_nodos.py`, `r06_semilla.py`, `r08_negativos.py`, `r09_informe.py`; resultados en `revision/resultados/`. Tiempo de los cruces de `r02`: 1108 s en total en un núcleo (suma de los tiempos guardados por cruce); `r03`: 164 s. Se corrió desde una copia local por la misma razón que el autor (el montaje de red).
