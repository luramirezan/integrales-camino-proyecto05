# Teoría: el cruce de cajas para ℓ ≥ 1 y para estados excitados s

*Proyecto 05 (Yukawa). Unidades ħ = m = g = 1, V(r) = −e^{−δr}/r. Esfera de pared dura de radio R: u(0) = u(R) = 0.
Notación: d = δ − δ_c (d < 0 es el lado ligado; Δ = −d es la variable de E4), x = kR, E = k²/2.
Todas las cifras de este archivo salen de `resultados/01_constantes.json` (constantes) y `resultados/04_analisis.json`
(comparación con lo medido); se dice cuál en cada caso. Los apartados 1 a 3 reutilizan resultados de E2 y E4 (se indica);
lo nuevo empieza en el apartado 4.*

## 1. La condición de caja fuera del alcance

Para r mayor que unas pocas veces 1/δ el potencial ya no cuenta y la solución regular de energía E > 0 de la onda ℓ es
exactamente

  u(r) ∝ kr [cos η_ℓ · j_ℓ(kr) − sen η_ℓ · y_ℓ(kr)],   (1)

con η_ℓ(k) el corrimiento de fase **del espacio libre**. La pared pide u(R) = 0:

  tan η_ℓ(k) = j_ℓ(kR)/y_ℓ(kR).   (2)

El desarrollo de rango efectivo de la onda ℓ es una serie en E (función entera para un potencial de alcance corto):

  K_ℓ(E; δ) ≡ k^{2ℓ+1} cot η_ℓ = −1/a_ℓ + r_ℓ E + P_ℓ E² + …   (r_ℓ E = r_ℓ k²/2).   (3)

Convención de signo: a_ℓ > 0 cuando hay un estado ligado poco profundo (la de E2). Con (2),

  **K_ℓ(E; δ) = k^{2ℓ+1} y_ℓ(kR)/j_ℓ(kR).**   (4)

El lado derecho solo depende de E y de R y es analítico en E (para E < 0 se continúa con k = iκ). Con las series de
j_ℓ y y_ℓ en x pequeño,

  k^{2ℓ+1} y_ℓ(x)/j_ℓ(x) = −(D_ℓ/R^{2ℓ+1}) [1 + b_ℓ x² + O(x⁴)],
  D_ℓ = (2ℓ+1)!!(2ℓ−1)!!,   b_ℓ = (2ℓ+1)/[(2ℓ−1)(2ℓ+3)].   (5)

Para ℓ = 1: D = 3, b = 3/5; para ℓ = 2: D = 45, b = 5/21. Para ℓ = 0 (D = 1, b = −1/3) la serie (5) es la de −k cot(kR) y **no** sirve cerca del
umbral, porque allí x → π/2 no es pequeño; ese caso es el de E2 (apartado 7).

## 2. Las constantes de energía cero

Sea u₀ la solución de energía cero en el umbral. Para ℓ ≥ 1 es normalizable; normalizada a ∫u₀² = 1 su cola es
u₀ → A r^{−ℓ} (A² es la constante `An2` de E4). Sea S = ⟨e^{−δ_c r}⟩ en ese estado (Hellmann–Feynman: E ≈ S d bajo el
umbral, E4).

**Rango efectivo.** Sean u_E y u₀ las soluciones regulares de energías E y 0 con la misma normalización en el origen. El
wronskiano W = u₀u_E′ − u_E u₀′ cumple W′ = −2E u₀u_E. Fuera del alcance u₀ = β₀ r^{−ℓ} y u_E = αF_E + βG_E, con
F_E → r^{ℓ+1} y G_E = r^{−ℓ}[1 + k²r²/(2(2ℓ−1)) + …] las dos soluciones libres enteras en E. A primer orden en E,

  (2ℓ+1) β₀ α + β₀² · 2E r^{1−2ℓ}/(2ℓ−1) = −2E ∫₀^r u₀² ds  ⟹  α/β₀ = −2E N/[(2ℓ+1)β₀²],

donde N = ∫₀^r u₀² + β₀² r^{1−2ℓ}/(2ℓ−1) es exactamente la norma completa (el segundo término es la integral de la cola).
Como K_ℓ = D_ℓ α/β y A² = β₀²/N:

  **r_ℓ = −2 [(2ℓ−1)!!]² / A²**  (en el umbral, ℓ ≥ 1).   (6)

Es negativo, como exige la cota de causalidad de Wigner. Para ℓ = 1, r₁ = −2/A²; para ℓ = 2, r₂ = −18/A².

**Pendiente en δ.** El mismo wronskiano entre δ y δ_c a energía cero, con ∂V/∂δ = e^{−δr}, da K_ℓ(0; δ) = c·d con

  **c = −r_ℓ S = 2[(2ℓ−1)!!]² S/A²**  (ℓ ≥ 1),   c = 2Σ (ℓ = 0, E4).   (7)

El polo de la matriz S en k = iκ pide K_ℓ(−κ²/2) = (−1)^{ℓ+1}κ^{2ℓ+1}; para ℓ ≥ 1 el lado derecho es de orden superior
y queda c d + r_ℓE = 0, es decir E = S d: la ley lineal de E4 es la relación E = 1/(a_ℓ r_ℓ) de la teoría de rango
efectivo. Del lado no ligado (d > 0) el mismo polo es una **resonancia** estrecha de energía E_res = S d > 0, sostenida
por la barrera centrífuga; para ℓ = 0 no existe (estado virtual).

**Comprobación numérica** (`01_constantes.json`; r_ℓ y c se miden de K_ℓ(E; δ) calculada con el corrimiento de fase, sin
usar (6) ni (7)):

| estado | δ_c (energía cero) | A² | S o Σ | r_ℓ medido | r_ℓ/(−2[(2ℓ−1)!!]²/A²) − 1 | c medido | c/(−r_ℓS) − 1 o c/(2Σ) − 1 |
|---|---|---|---|---|---|---|---|
| 1s | 1.1906124210606 | — | Σ = 0.370596 | r_e = 1.780632 | — | 0.741192 | -7.3e-12 |
| 2s | 0.3102092827139 | — | Σ = 0.658478 | r_e = 12.771413 | — | 1.316956 | +5.9e-13 |
| 2p | 0.2202168066066 | 6.61017 | S = 0.126016 | -3.025642e-01 | +1.6e-12 | 3.812790e-02 | -7.0e-12 |
| 3d | 0.0913451207717 | 16593.8 | S = 0.221917 | -1.084742e-03 | -2.8e-11 | 2.407225e-04 | -3.0e-08 |

## 3. La energía del nivel de la caja cerca del umbral (ℓ ≥ 1)

Con (3), (5), (6) y (7) en (4), a primer orden en E y en d:

  c d + r_ℓ E = −(D_ℓ/R^{2ℓ+1})(1 + 2 b_ℓ E R²)

  **E(δ, R) = [S d + (2ℓ+1)A²/(2R^{2ℓ+1})] / [1 − ε_ℓ(R)],   ε_ℓ(R) = ν_ℓ A²/R^{2ℓ−1},
  ν_ℓ = (2ℓ+1) b_ℓ = (2ℓ+1)²/[(2ℓ−1)(2ℓ+3)].**   (8)

ν₁ = 9/5, ν₂ = 25/21. Lectura: el numerador es la energía de E4 (ligadura S d más el costo (2ℓ+1)A²/(2R^{2ℓ+1}) de
cortar la cola, ec. (11) de E4), y 1 − ε_ℓ es **la norma del estado recortado** u = u₀ − A r^{ℓ+1}/R^{2ℓ+1} dentro de la
caja: 1 − A²R^{1−2ℓ}[1/(2ℓ−1) + 1 − 1/(2ℓ+3)], y la suma del corchete es exactamente ν_ℓ. Es decir, (8) es el valor
esperado del hamiltoniano en el estado de umbral recortado. La pista del encargo queda **confirmada**: en el umbral
E(R) ≈ −3/(r₁R³) = 3A²/(2R³) para ℓ = 1, y en general E(R) ≈ −D_ℓ/(r_ℓR^{2ℓ+1}); con la corrección, la variable de E4

  Y ≡ 2R^{2ℓ+1}E/[(2ℓ+1)A²] = 1 + ν_ℓA²/R^{2ℓ−1} + …  en δ_c   (9)

(ℓ = 1: 1 + 9A²/(5R), que es lo que halló la revisión R4 de E4; ℓ = 2: 1 + 25A²/(21R³), nuevo).

Los términos despreciados en (8) son: O(x⁴) de (5), relativo ε_ℓ²; el parámetro de forma P_ℓE², relativo
P_ℓE/r_ℓ ~ R^{−(2ℓ+1)}; y la curvatura en d de K (constantes c₂ y r′ = dr_ℓ/dδ), relativa ~ d. Para ℓ = 2 los tres son
numéricamente grandes en cajas pequeñas porque r₂ es muy pequeño (A² es enorme: la escala de longitud natural es
(A²)^{1/3}); por eso el régimen asintótico del 3d empieza en R ≳ 100. El "modelo ERE" de `codigo/modelo.py` resuelve (4)
con K = c d + c₂d² + (r_ℓ + r′d)E + P_ℓE² y el lado derecho exacto, sin desarrollar.

**Tres regímenes de y = 2R²E/π² a R grande.** Multiplicando (4) por j_ℓ(x) y usando la variable de escala
τ = S d R²:

  (x²/2 − τ) j_ℓ(x) = x^{2ℓ+1} y_ℓ(x) / (r_ℓ R^{2ℓ−1}) → 0  (R → ∞).

O bien x²/2 = τ (el nivel sigue al estado ligado o a la resonancia, y = 2τ/π²), o bien j_ℓ(x) = 0 (nivel libre de la
caja). El nivel más bajo es

  y → mín{ 2τ/π², (x_ℓ/π)² },   x_ℓ = primer cero de j_ℓ:  (x₁/π)² = 2.0457,  (x₂/π)² = 3.3656,   (10)

con un cruce evitado en τ = x_ℓ²/2 cuya anchura se cierra como R^{−(2ℓ−1)/2}. En δ_c, y → 0 como (2ℓ+1)A²/(π²R^{2ℓ−1});
por encima del umbral, a δ fijo, y → (x_ℓ/π)²; por debajo, y → −∞. **La función de escala de ℓ ≥ 1 es una línea quebrada:
el umbral con barrera centrífuga se comporta como una transición de primer orden (cruce de niveles, estado de tamaño
finito, E lineal), mientras que el de onda s es continuo (tamaño divergente, E cuadrática, función de escala suave F(R/a)
con punto fijo 1/4).**

## 4. Dónde se cruzan dos cajas (ℓ ≥ 1): resultado nuevo

Sean q = 2^{1−2ℓ} y s = 2^{2ℓ+1} (qs = 4), y w = −c d R^{2ℓ+1}/D_ℓ = −2S d R^{2ℓ+1}/[(2ℓ+1)A²]. La ecuación (8) es
E = (2ℓ+1)A²(1 − w)/[2R^{2ℓ+1}(1 − ε)]. Pasar de R a 2R cambia w → s w y ε → q ε.

**(a) Cruce de y (o de R²E).** R²E(R) = (2R)²E(2R) ⟺ (1 − w)(1 − qε) = q(1 − s w)(1 − ε), de donde
w* = −(1 − q)/[3 − (4 − q)ε] y

  **δ*_y(R, 2R) − δ_c = α_y R^{−(2ℓ+1)} [1 + g_y R^{−(2ℓ−1)} + …],
  α_y = (1 − q)(2ℓ+1)A²/(6S),   g_y = (4 − q)ν_ℓA²/3.**   (11)

ℓ = 1: α_y = A²/(4S), g_y = 21A²/10. ℓ = 2: α_y = 35A²/(48S), g_y = (155/126)A². El término dominante coincide con la
ec. (13) de E4; la corrección es nueva. El cruce cae del lado no ligado y converge como **R^{−3} (p) y R^{−5} (d)**: la
pista del encargo es correcta, también para ℓ = 2 (bajo el umbral E es lineal en ambos casos y la ley sale de comparar
S d con el costo de la cola, R^{−(2ℓ+1)}). Lo que cambia con ℓ es la corrección relativa: 1/R para ℓ = 1 y 1/R³ para ℓ = 2.
En el cruce, Y* = 1 − w* → 1 + (1 − q)/3 (7/6 para p, 31/24 para d) y y* → 0.

**(b) Cruce de Y (o de R^{2ℓ+1}E; no hace falta conocer A²).** A orden dominante todas las curvas Y(δ; R) = 1 − w pasan
por (δ_c, 1): el cruce lo fijan las correcciones. (1 − w)(1 − qε) = (1 − s w)(1 − ε) da w* = −(1 − q)ε/(s − 1) y

  **δ*_Y(R, 2R) − δ_c = α_Y R^{−4ℓ} [1 + …],   α_Y = (1 − q) ν_ℓ (2ℓ+1) A⁴ / [2 (s − 1) S].**   (12)

ℓ = 1: α_Y = 27A⁴/(140 S), ley **R^{−4}**. ℓ = 2: α_Y = (7/8)(25/21)(5)A⁴/(62 S) = 125A⁴/(1488 S),
ley **R^{−8}**. La variable Y converge una potencia R^{2ℓ−1} más rápido que y: el cociente de las dos ventanas es
3ν_ℓA²/[(s − 1)R^{2ℓ−1}]. El valor en el cruce da además la amplitud de la cola: R^{2ℓ+1}E* → (2ℓ+1)A²/2.

*Primera corrección del cruce de Y (añadida en la revisión independiente; `revision/informe.md`).* Como el cruce de Y lo
fijan las correcciones, hay que comparar todas las que entran en (8). Con el término de forma, (8) pasa a
E(1 − ε + P_ℓE/r_ℓ) = (2ℓ+1)A²(1 − w)/(2R^{2ℓ+1}); llamando η = P_ℓ(2ℓ+1)A²/(2r_ℓR^{2ℓ+1}) (que pasa a η/s en la caja 2R),
Y = (1 − w)[1 + ε − η(1 − w)] y la condición de cruce a primer orden da w* = [−(1 − q)ε + (1 − 1/s)η]/(s − 1), es decir

  δ*_Y − δ_c = α_Y R^{−4ℓ} [1 − γ_Y R^{−2} + O(R^{−(2ℓ−1)})],   γ_Y = P_ℓ (2ℓ+1)(s − 1) / [2 r_ℓ s (1 − q) ν_ℓ].   (12b)

Para ℓ = 1 este término (R^{−2}) queda por debajo del de orden ε² (R^{−1}) y la corrección dominante es 1/R. Para ℓ = 2
es **la corrección dominante** (R^{−2} frente a R^{−3}) y es grande porque P₂/r₂ lo es: γ_Y = 5304.4, o sea -3.3 % en
R = 400 y -0.83 % en R = 800. Por eso el exponente local del cruce de Y del 3d medido con cajas de hasta 800 queda en 7.85:
no es un fallo de la ley R^{−8}, es esta corrección. Con los cruces recalculados en precisión arbitraria (pares hasta
3200/6400) los exponentes locales son 7.964, 7.991, 7.998 y la fórmula (12b) acierta a +8.3e-05 en el par 800/1600.

**(c) Borde del criterio de signo.** El nivel de la caja vale E = 0 cuando w = 1 (el nodo de la solución de energía cero
cae en R). En (4) con E = 0 el lado derecho es exactamente −D_ℓ/R^{2ℓ+1}, sin corrección ε:

  δ₀(R) − δ_c = −(2ℓ+1)A²/(2S R^{2ℓ+1}) [1 + O(d)]   (ℓ ≥ 1);   δ₀(R) − δ_c ≈ −1/(cR)   (ℓ = 0).   (13)

δ₀(R) < δ_c siempre (la caja solo sube la energía): entre δ₀(R) y δ_c el estado está ligado pero la caja da E > 0.

**Comparación honesta con el signo.** Para ℓ ≥ 1 el signo y el cruce de y convergen con **la misma potencia**
R^{−(2ℓ+1)}. A igual R el cruce de y gana un factor 3/(1 − q) (6 para p, 24/7 para d), pero el par (R, 2R) usa la caja 2R,
y con esa caja el signo ya tiene la ventana α_signo/(2R)^{2ℓ+1}. A igual caja mayor,

  ventana del cruce de y / ventana del signo = (1 − q) 2^{2ℓ+1}/3 = 4/3 (ℓ = 1), 28/3 (ℓ = 2):

**el cruce de la variable y de la Fase 2 no mejora al signo cuando ℓ ≥ 1** (para ℓ = 0 sí: R^{−2} frente a R^{−1}). Lo que
aporta es que falla del otro lado (clasifica bien todo el lado ligado y se equivoca en una franja del no ligado), y por
eso las dos cajas dan un intervalo: **δ₀(2R) < δ_c < δ*(R, 2R)**; la cota inferior es rigurosa y la superior es
asintótica (en ℓ = 0 exige r_e > 0). La ganancia real para ℓ ≥ 1 es la de Y: R^{−4ℓ} frente a R^{−(2ℓ+1)}, es decir un
factor R^{2ℓ−1} en la ventana a igual costo.

## 5. El testigo de localización para ℓ ≥ 1

**Por qué ⟨r⟩/R no sirve como punto fijo.** Para ℓ = 0 el estado de umbral es u₀ → constante y llena la caja:
⟨r⟩/R → 1/2 − 2/π² (E2) y la probabilidad en la mitad exterior P_ext = ∫_{R/2}^{R}u² → 1/2 − 1/π. Para ℓ ≥ 1 el estado de
umbral es normalizable: ⟨r⟩ = A² ln R + cte (ℓ = 1; el logaritmo de E4) o ⟨r⟩ → ⟨r⟩₀ finito (ℓ = 2), así que ⟨r⟩/R → 0
en el umbral para todo ℓ ≥ 1, igual que en todo el lado ligado. Por encima del umbral el nivel es el modo libre x_ℓ y
⟨r⟩/R y P_ext toman los valores del modo libre (⟨r⟩/R = 0.5917 y P_ext = 0.7158 para ℓ = 1; 0.6475 y 0.8456 para ℓ = 2; 1/2 y 1/2 para ℓ = 0). En la variable τ = S d R² ambos son un
**escalón** en τ = x_ℓ²/2, es decir en δ_esc(R) = δ_c + x_ℓ²/(2SR²): el escalón se acerca a δ_c solo como R^{−2} y el
cruce de dos curvas ⟨r⟩/R o P_ext sigue al escalón de la caja grande. Sirven como testigo cualitativo (¿el estado está
dentro o llena la caja?), no como estimador fino.

**El observable con punto fijo: Π = R^{2ℓ−1} P_ext.** Mientras kR ≪ 1 la cola del estado en la caja es
u = A R^{−ℓ} φ(t; x²), t = r/R, con φ la solución libre que se anula en t = 1 y tiene coeficiente 1 en t^{−ℓ}
(φ = t^{−ℓ} − t^{ℓ+1} a energía cero). Entonces

  Π = R^{2ℓ−1} ∫_{R/2}^{R} u² dr / ∫₀^R u² dr = A² f_ℓ(x²) / (1 − ε_ℓ),   f_ℓ(x²) = ∫_{1/2}^{1} φ² dt.   (14)

En el umbral y R → ∞: **Π → κ_ℓ A²**, con κ_ℓ = f_ℓ(0) = ∫_{1/2}^{1}(t^{−ℓ} − t^{ℓ+1})² dt: κ₁ = 71/160 y κ₂ = 1.725074.
Del lado ligado Π baja con R (la cola se vuelve exponencial) y del no ligado sube (hasta el escalón): las curvas Π(δ; R)
se cruzan cerca de δ_c. Con x² = (2ℓ+1)A²(1 − w)/R^{2ℓ−1} de (8) y f_ℓ ≈ κ_ℓ + f_ℓ′x²,

  Π/A² = κ_ℓ + [(2ℓ+1) f_ℓ′ (1 − w) + κ_ℓν_ℓ] A²/R^{2ℓ−1},

y el cruce entre R y 2R da w*_Π = −[(1 − q)/3]·[1 + κ_ℓν_ℓ/((2ℓ+1)f_ℓ′)]:

  **δ*_Π − δ_c = α_Π R^{−(2ℓ+1)},   α_Π = α_y · [1 + κ_ℓ ν_ℓ/((2ℓ+1) f_ℓ′(0))].**   (15)

f_ℓ′(0) se calcula numéricamente (`modelo.constantes_cola`): el factor vale 4.9946 (ℓ = 1) y 3.5389 (ℓ = 2).
Π converge con la misma potencia que y, con un coeficiente unas 5 y 3.5 veces mayor: es el **segundo testigo** (mide la
función de onda y no la energía, y su valor en el cruce da A² por otro camino), no el mejor estimador. El orden de
calidad para ℓ ≥ 1 es Y (R^{−4ℓ}) > y (R^{−(2ℓ+1)}) > Π (misma potencia, peor coeficiente) > escalón de ⟨r⟩/R o P_ext (R^{−2}).

## 6. Coeficientes predichos (sin parámetros libres)

| estado | α_y | g_y | α_Y | α_Π | κ_ℓA² (punto fijo de Π) | α del signo | ν_ℓA² |
|---|---|---|---|---|---|---|---|
| 2p | 13.1138 | 13.8814 | 66.8706 | 65.4985 | 2.93326 | -78.6825 | 11.8983 |
| 3d | 54523.4 | 25516.3 | 1.04234e+08 | 192955 | 28625.6 | -186937 | 19754.5 |

(δ* − δ_c = α_y R^{−(2ℓ+1)}(1 + g_y R^{−(2ℓ−1)}), α_Y R^{−4ℓ}, α_Π R^{−(2ℓ+1)}; δ₀ − δ_c = α_signo R^{−(2ℓ+1)}.)

| estado | r_e | c | α_y = π²r_e/(16c) | β_y = 3π²r_e²/(32c) | α_ρ |
|---|---|---|---|---|---|
| 1s | 1.780632 | 0.741192 | 1.48192 | 3.9581 | 9.6478 |
| 2s | 12.771413 | 1.316956 | 5.98202 | 114.5982 | 38.9450 |

## 7. El 2s: el segundo nivel de la caja de onda s

Para ℓ = 0 la solución exterior es sen(kr + η₀) y (4) se reduce a x cot x = z − (r_e/2R)x², z = R/a (E2). Nada en esa
deducción distingue al 1s del 2s: η₀ está definido módulo π, y al cruzar δ_c(2s) lo que cambia es la rama. Con el 1s
profundamente ligado (teorema de Levinson: η₀(0) = π), el nivel de la caja que nace en el umbral del 2s es el **segundo**
(un nodo, dentro del alcance) y su x recorre la misma rama (0, π). Por tanto:

- el punto fijo es el mismo: y → 1/4, ⟨r⟩/R → 1/2 − 2/π², P_ext → 1/2 − 1/π;
- el cruce converge como 1/R²: δ*_y − δ_c = π²r_e/(16cR²) + 3π²r_e²/(32cR³), y* = 1/4 + 3r_e/(8R);
- las constantes son las del canal s **en δ_c(2s)**: r_e y c de la tabla del apartado 2. El rango efectivo del 2s es unas
  siete veces mayor que el del 1s (el alcance 1/δ_c es mayor), así que el coeficiente del cruce es mayor y la serie en
  r_e/R tarda más en asentarse (la corrección relativa del segundo término es β_y/(α_yR) = 3r_e/(2R)).

## 8. Resumen de leyes

| onda | nivel | variable | punto fijo | ley del cruce δ* − δ_c | cociente entre pares sucesivos |
|---|---|---|---|---|---|
| s (1s, 2s) | 1.º, 2.º | y = 2R²E/π² | 1/4 | π²r_e/(16c) R^{−2} | 4 |
| s | | ⟨r⟩/R | 1/2 − 2/π² | α_ρ R^{−2} | 4 |
| p (2p) | 1.º | y | 0 (meseta (x₁/π)² arriba) | α_y R^{−3}(1 + g_y/R) | 8 |
| p | | Y ∝ R³E | 1 | α_Y R^{−4} | 16 |
| p | | Π = R P_ext | κ₁A² | α_Π R^{−3} | 8 |
| d (3d) | 1.º | y | 0 (meseta (x₂/π)² arriba) | α_y R^{−5}(1 + g_y/R³) | 32 |
| d | | Y ∝ R⁵E | 1 | α_Y R^{−8}(1 − γ_Y/R²) | 256 |
| d | | Π = R³ P_ext | κ₂A² | α_Π R^{−5} | 32 |
| todas | | signo de E (una caja) | — | −1/(cR) (s); −(2ℓ+1)A²/(2S) R^{−(2ℓ+1)} (ℓ ≥ 1) | 2; 8; 32 |

## 9. Comparación con lo medido

Las tablas de cruces medidos frente a estas predicciones están en `tablas.md` (generado de `resultados/04_analisis.json`) y los controles en `controles.md`.
