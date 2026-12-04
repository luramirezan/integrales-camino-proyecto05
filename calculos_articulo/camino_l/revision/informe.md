# Informe de revisión adversarial de `calculos/camino_l/`

Proyecto 05 (Yukawa), artículo final v2. Revisor: Claude (IA), independiente del autor del cálculo. Unidades ħ = m = g = 1.
Todo el código del revisor está en `revision/` y sus cifras en `revision/resultados/rev_0*.json`; las cifras que se citan
de la carpeta revisada salen de `resultados/*.json`. Los archivos tal como los dejó el autor están en `revision/originales/`.

## Veredicto

**No se refutó ningún resultado principal.** Los tres umbrales por cruce de cajas, las leyes R⁻² (2s), R⁻³ (2p con y)
y R⁻⁴ (2p con Y) y los coeficientes sin ajuste se reprodujeron con teoría rehecha y con un método numérico distinto.
Se encontraron y corrigieron cuatro cosas, ninguna cambia las conclusiones:

| # | hallazgo | gravedad | qué se hizo |
|---|---|---|---|
| R1 | El "desfase constante de +5×10⁻¹¹ sin explicar" **es el corte de la banda de T en 7√ε** | media (era el único cabo suelto del método) | identificado, predicho sin ajuste, comprobado, documentado; barra recalculada |
| R2 | La prueba de artefacto "corregida" no incluía el resto de la ley asintótica; "0 errores" se sostenía por un margen de 1.1×10⁻⁷ | media (afecta a lo que se puede afirmar con cajas pequeñas) | veredicto rehecho con una barra que incluye el resto; texto y controles cambiados |
| R3 | Término "tabla" de la barra de δ_c(2s) subestimado (6.7×10⁻¹⁰ en vez de 9.2×10⁻⁸) | baja (la barra total pasa de 8.3×10⁻⁶ a 8.4×10⁻⁶) | corregido en `06_analisis.py` |
| R4 | Radio donde E cambia de signo (δ_c − 10⁻⁵): 211 salía de un factor puesto a mano (1 + a/60) | baja | ahora se calcula con el disparo: 199 |

Además: una ley general en ℓ que el trabajo no tenía (R5) y varias advertencias que no son errores (más abajo).

## 1. Teoría rehecha

**Onda p.** Fuera del alcance u = A[φ₂ + cφ₁], φ₂ → 1/r, φ₁ → r². Con (u₀u_E′ − u₀′u_E)′ = −2E u₀u_E y W(1/r, r²) = 3:
A²[k²/r + 3c] = −k²(1 − A²/r) (el segundo miembro, la norma de u₀ hasta r), es decir c = −k²/(3A²) exacto a este orden:
los términos A²k²/r se cancelan. La pared da k² = (3A²/R³)(1 + x²/2 + x²/10), x² = 3A²/R, o sea Y(δ_c, R) = 1 + 9A²/(5R).
Con dE/dδ = S: cruce de Y en δ* − δ_c = 27A⁴/(140 S R⁴); cruce de y en A²/(4 S R³). **Coincide con el autor.**
El cruce de Y converge como R⁻⁴ y no R⁻³: confirmado.

**Onda s, 2s.** k cot δ₀ = −1/a + r_e k²/2 y sen(kR + δ₀) = 0 con kR = π/2 + η: y = 1/4 + η/π, η = −2R/(πa) + πr_e/(4R).
Igualando en R y 2R: 1/a = −π²r_e/(16R²), δ* − δ_c = π²r_e/(16 c₀ R²). Coincide (α). El punto fijo 1/4 es el del primer
nivel de caja por encima del 1s ligado: correcto.

**R5. Ley general en ℓ (nueva, de la revisión).** Con φ₂ = r^(−ℓ)[1 + x²/(2(2ℓ−1)) + …], φ₁ = r^(ℓ+1)[1 − x²/(2(2ℓ+3)) + …]:

- Y_ℓ(δ_c, R) = 1 + a_ℓ/R^(2ℓ−1), a_ℓ = (2ℓ+1)A²[1/(2(2ℓ−1)) + 1/(2(2ℓ+3))] (ℓ = 1: 9A²/5; ℓ = 2: 25A²/21);
- cruce de Y: δ* − δ_c = a_ℓ(2ℓ+1)A²(1 − 2^(−(2ℓ−1)))/(2S(2^(2ℓ+1) − 1)) · R^(−4ℓ);
- cruce de y: δ* − δ_c = (2ℓ+1)A²(1 − 2^(−(2ℓ−1)))/(6S) · R^(−(2ℓ+1)).

La variable de punto fijo gana 2ℓ − 1 potencias, no "una": la frase del LEEME ("una potencia más rápido") solo vale para
ℓ = 1. Comprobado para ℓ = 2 (3d) con disparo (`rev_03_onda_d.py`, `rev_03.json`): δ_c(3d) difiere de la referencia en
3×10⁻¹⁴; cruce de y, exponentes locales 4.974, 5.018, 5.004, 5.000 y coeficiente dentro de 5×10⁻⁵ en el par (800, 1600);
cruce de Y, exponentes 6.95, 7.58, 7.81, 7.91 (R = 100 a 400) y coeficiente dentro de 3 %; (Y − 1)R³ = 19505 en R = 600
frente a a₂ = 19755 (1.3 %, acercándose). Para la onda d el cruce de Y baja de 10⁻¹² ya en R = 300: en doble precisión
no se puede seguir más lejos. No hay integral de camino para ℓ = 2.

## 2. Recálculo independiente

Método: disparo propio por **series de Taylor** de orden 44 con recurrencia exacta de coeficientes (`rev_taylor.py`):
arranque de Frobenius en r = 0, pasos de Taylor hasta la pared, sin empalme con funciones de Bessel, sin `solve_ivp` y sin
ninguna función del autor, de E2 o de E4. El nivel se identifica contando nodos. Constantes del umbral con cuadraturas
propias. Resultados (`rev_01.json`):

| cantidad | revisor | autor / referencia | diferencia |
|---|---|---|---|
| δ_c(2p) | 0.22021680660657 | 0.2202168066066 | −2.7×10⁻¹⁴ |
| δ_c(2s) | 0.31020928271394 | 0.3102092827139 | +3.7×10⁻¹⁴ |
| A²(2p), S(2p) | 6.610168, 0.126016 | (de E4) 9A²/5 = 11.8983 | 9A²/5 = 11.8983, 27A⁴/(140S) = 66.8706, A²/(4S) = 13.1138: iguales |
| r_e(2s), c₀ | 12.7714, 1.316956 | 12.7714, 1.316956 | α = 5.9820, β = 114.60: iguales |
| niveles de caja (93 celdas de `03_celdas_*`: 2p R = 25, 100, 400; 2s R = 50, 400) | — | E_disparo del autor | máx. 2.6×10⁻¹⁶ absoluto (`rev_04.json`) |
| 21 cruces δ*(R, 2R) (2p Y, 2p y, 2s y; R = 25 a 1600) | — | `02_disparo_cruces.json` | máx. 6×10⁻¹⁵ |
| exponentes locales hasta (1600, 3200) | 4.008 (Y), 3.013 (y), 2.017 (2s) | 4.008, 3.013, 2.017 | iguales |
| (Y − 1)R en R = 3200, 6400 | 11.9342, 11.9159 | 11.9342, 11.9163 | ver advertencia A1 |
| y(δ_c(2s), R = 6400) | 0.250500 | 0.2505 | igual |

**Integral de camino.** No se escribió una segunda integral de camino desde cero (la acción de pares es de E4/Fase 2, ya
revisadas). Lo que sí se hizo: (a) repetir con el código del autor 4 celdas y un cruce completo (2p, Y, par 25–50, seis
(h, ε)): **idénticos bit a bit** a los JSON (`rev_04.json`); (b) regenerar `LEEME.md` y `controles.md` con `08_informe.py`
desde los JSON: salieron del mismo tamaño byte a byte que los entregados, es decir el LEEME era la salida del generador
(aviso: esa comprobación sobrescribió los dos archivos con el mismo contenido; no se guardó un diff previo); (c) dos
pruebas nuevas de la matriz T, apartados 3 y 4; (d) convergencia de la secante de los cruces: último paso ≤ 3.4×10⁻¹²,
muy por debajo de todas las barras (el par 2s (200, 400) agotó las 8 evaluaciones, con último paso 1.5×10⁻¹³).

## 3. R1: el desfase de +5×10⁻¹¹ es el corte de la banda

`matriz_T` y `matriz_T_l` anulan los elementos con |r − r′| > 7√ε. El peso gaussiano que queda fuera,
def(h, ε) = 1 − h Σ_{|d| ≤ nb} g(dh), vale entre 1.49×10⁻¹² y 2.75×10⁻¹² según (h, ε) (depende del redondeo de nb). Todos los
autovalores bajan en el factor (1 − def): la energía sube def/ε, igual para todo δ, R, ℓ y nivel. Pasado por la receta
(Richardson h⁴ y ley ε²) da **+4.955×10⁻¹¹ sin ningún parámetro**. Lo medido por el autor: mediana +4.93×10⁻¹¹ (2p);
E4 en Coulomb 2p: +5.20×10⁻¹¹.

Prueba directa (`rev_02_banda_pared.py`, `rev_02.json` → `A_banda`): se rehízo T con la banda ampliada a 9.5√ε (fuera de la
banda tabulada se usa `pares.U_extremos`; la copia con la banda original reproduce la T del autor con diferencia 0).

| celda | def/ε predicho por (h, ε) | medido | receta: predicho | medido | E − disparo (pared corrida), banda 7 → 9.5 |
|---|---|---|---|---|---|
| 2p, R = 200, δ_c − 10⁻³ | 1.08×10⁻¹¹ a 4.33×10⁻¹¹ | 1.01×10⁻¹¹ a 4.24×10⁻¹¹ | 4.955×10⁻¹¹ | 4.873×10⁻¹¹ | +4.89×10⁻¹¹ → +2.1×10⁻¹³ |
| 2s, R = 200, δ_c − 10⁻³ | igual | 1.07×10⁻¹¹ a 4.31×10⁻¹¹ | 4.955×10⁻¹¹ | 4.938×10⁻¹¹ | +1.49×10⁻¹¹ → −3.45×10⁻¹¹ |

En 2p el desfase desaparece. En 2s queda un resto negativo de unos −3×10⁻¹¹ (tabla U₀: afinarla cambia E en −2.0×10⁻¹¹, K5
del autor; más el resto del modelo de pared): por eso la mediana del autor en 2s era +3.9×10⁻¹¹ y no +5×10⁻¹¹.

Consecuencias, ya en `06_analisis.json` (bloque `banda` y campos `*_banda`):

- celdas 2p compatibles con la receta F3: 92 de 95 → **95 de 95** con el corte restado;
- cruces 2p con pared corrida: diferencia con el disparo de −3.8×10⁻¹⁰ → +3.5×10⁻¹⁴ (Y, par 200–400) y de −3.9×10⁻¹⁰ →
  +1.3×10⁻¹² (y, par 400–800); el par (400, 800) de y con la receta F3 pasa de 2.0 a 0.8 barras;
- en δ el corrimiento es desfase × [g(R) − g(2R)]/(dD/dδ): ≈ desfase/S = 3.8×10⁻¹⁰ en 2p; en 2s crece como R (7.8×10⁻⁹ en
  el par (50, 100), 4.6×10⁻⁸ en (400, 800)) porque en el umbral s dE/dδ ≈ c₀/R;
- δ_c con el corte restado: 2p (Y) 0.2202168063 ± 8.2×10⁻⁹ (diferencia −3.3×10⁻¹⁰), 2p (y) 0.2202168073 ± 1.2×10⁻⁸
  (+7.4×10⁻¹⁰), 2s 0.31020969 ± 8.4×10⁻⁶ (+4.1×10⁻⁷). Con pared corrida y banda restada la extrapolación coincide con la
  del disparo con los mismos pares (−3.13×10⁻¹⁰ frente a −3.15×10⁻¹⁰ en 2p Y): lo que queda es solo el error de
  extrapolar en R con tres pares.

Decisión del revisor: **el resultado principal no se tocó** (sigue siendo la receta F3 sin restar nada); el corte de la
banda entra en la barra. La variante restada se da aparte. Remedio para cálculos futuros: banda de 9.5√ε o restar def/ε
(`clcomun.deficit_banda`). El mismo desfase afecta a E2, E4 y a la Fase 3 (misma T); no se tocó nada fuera de esta carpeta.

## 4. Pared efectiva R_ef = R + β√ε − h/2: confirmada sin el disparo

El autor midió el corrimiento contra su propio disparo. Prueba independiente (`rev_02.json` → `B_pared_libre`): partícula
libre en la caja, ℓ = 0 y ℓ = 1, R = 50, exacto E = x²/(2R_ef²) (x = π y 4.493409). R_ef − R coincide con β√ε − h/2 con
diferencia máxima 6.2×10⁻⁴ (h = 0.04), 1.6×10⁻⁴ (h = 0.02) y 4.0×10⁻⁵ (h = 0.01), igual para las dos ondas: hay un resto
que escala como h². El hallazgo del autor es correcto y vale también para el 1s de E2 y la Fase 3 (la receta "orden 4 en
h" no se cumple cerca del umbral; la barra lo cubre porque incluye |pared|).

Advertencia A2: con el corte de la banda restado, la variante de pared corrida deja ver ese resto del modelo: en R = 100
solo 4 de 19 celdas 2p quedan dentro de 2 barras nominales (antes 19, porque el desfase de +5×10⁻¹¹ lo compensaba en
parte), 17 de 19 en R = 200 y 16 de 19 en R = 400. La barra nominal (malla + Trotter) de la variante de pared corrida no
cubre su propio modelo. Es una variante de diagnóstico; no afecta al resultado principal.

## 5. R2: prueba de artefacto

El "cruce corregido" resta 27A⁴/(140 S R⁴) al cruce y usa como barra la de la receta. Pero esa ley es el primer término
de una serie: con el disparo el resto vale 3.1×10⁻⁵ en (25, 50) y 1.8×10⁻⁶ en (50, 100), más que la barra de la receta
(1.3×10⁻⁵ y 6.2×10⁻⁷). El cruce corregido del par (50, 100) queda a 2.3 barras de δ_c, y en el par (25, 50) el caso
δ_c + 10⁻⁵ salía "indeciso" en vez de "ligado (falla)" por un margen de 1.1×10⁻⁷ (corregido − barra = 9.885×10⁻⁶).
"6 de 8 con 0 errores" no era robusto.

Corrección: el veredicto suma a la barra una estimación a priori del resto, (término principal) × (9A²/5)/R = 8.1×10⁻⁵ y
2.5×10⁻⁶, que no usa el disparo y cubre el resto real. Resultado: par (25, 50), **1 de 8 decidido, 7 indecisos, 0 errores**;
par (50, 100), **8 de 8 decididos y correctos**. Lo que se puede afirmar: con cajas de R = 25 y 50 el criterio no
resuelve |δ − δ_c| ≲ 10⁻⁴; con R = 50 y 100 resuelve 10⁻⁵. Lo demás de la prueba se mantiene: E > 0 en las tres cajas para
los 8 desplazamientos, y el signo de D clasifica bien los 3 casos ligados con los dos pares.

Nota para el artículo: el punto de cruce de Y no depende de A² (es el cruce de R³E). A² y S solo hacen falta para el
valor 1 del punto fijo y para la corrección, y ambos son constantes del umbral: quien no conozca δ_c no las tiene.

## 6. Revisión del código

Sin errores en: unidades (−u″/2 + ℓ(ℓ+1)u/(2r²) − e^(−δr)u/r = Eu; el disparo de Taylor usa u″ = [ℓ(ℓ+1)/r² − 2e^(−δr)/r − 2E]u
y da lo mismo a 10⁻¹⁶), soluciones libres de ℓ = 1 (límites r² y 1/r, wronskiano 3), y = 2R²E/π², Y = 2R³E/(3A²),
Richardson (16X₀.₀₂ − X₀.₀₄)/15, ley ε² (X₀.₀₅ + (X₀.₀₅ − X₀.₁)/3), pesos de la extrapolación en R (suman 1), selección
del autovalor por nodos. Observaciones:

- La raíz del cruce de la integral de camino se busca partiendo del cruce del disparo y el autovalor se localiza con la
  energía del disparo como desplazamiento. No sesga el resultado (la secante converge y el nivel se verifica por nodos),
  pero el cálculo no es "ciego" al disparo: conviene decirlo.
- El término de tabla de 2s se convertía a δ con la pendiente de R = 50; el efecto real crece con R (R3, corregido).
- `Rc_signo` usaba (1 + a/60) fijo (R4, corregido).
- El campo `tiempo_s` de `03_celdas_*.json` está mal acumulado (ya lo avisaba el autor); no se corrigió porque el LEEME
  usa la suma de t por celda.

## 7. ¿Cada cifra del LEEME sale de un JSON?

Sí para las cifras: el LEEME y `controles.md` son plantillas de `08_informe.py` rellenadas con los JSON, y se regeneraron
con el mismo tamaño byte a byte. Quedan a mano frases cualitativas ("entre 2 y 4 órdenes de magnitud", "δ ≤ δ_c − 10⁻³",
"unos 3 min") que el autor ya declaró; se comprobaron contra los JSON y son correctas. En el texto añadido en la
revisión quedan dos cifras a mano, declaradas aquí: "211" (valor anterior de `Rc_signo`, en
`originales/06_analisis.json`) y la sensibilidad "2×10⁻³ por 10⁻¹⁶ en δ_c" (cuenta directa, d[(Y−1)R]/dδ = 2R⁴S/(3A²)).

## 8. Advertencias que no son errores

- **A1.** (Y − 1)R en R = 6400: autor 11.9163, revisor 11.9159. Ahí el número cambia en 2×10⁻³ si δ_c cambia en 10⁻¹⁶:
  vale como tendencia hacia 11.8983 (12.04, 11.97, 11.934, 11.916 en R = 800 a 6400), no como cuarta cifra.
- **A2.** La barra nominal de la variante de pared corrida no cubre su modelo (apartado 4).
- **A3.** La extrapolación en R con tres pares tiene su propio sesgo, visible ya en el disparo: −3.1×10⁻¹⁰ (Y), +7.8×10⁻¹⁰
  (y), +4.4×10⁻⁷ (2s), dentro de las barras de extrapolación (1.7×10⁻⁹, 9.6×10⁻⁹, 3.1×10⁻⁶). La barra de la integral de
  camino en 2p (y) y en 2s es sobre todo extrapolación y pared, no la integral de camino en sí.
- **A4.** Los umbrales de `controles.md` se fijaron después de ver los resultados (lo declara el autor); los 11 controles
  añadidos por el revisor, marcados [rev], también.
- **A5.** δ_c(2s) por cruce tiene una barra de 8.4×10⁻⁶, tres órdenes peor que 2p: la domina la pared (ley R⁻² lenta y
  dE/dδ pequeño en el umbral s). Es un resultado válido pero poco preciso; el artículo no debería presentarlo al nivel del 2p.

## 9. Registro de correcciones

| archivo | cambio |
|---|---|
| `codigo/clcomun.py` | añadida `deficit_banda(l, h, eps)`; nada más |
| `codigo/06_analisis.py` | bloque `banda` (desfase predicho); campos `*_banda` en celdas y cruces; extrapolaciones `receta_banda` y `corrida_banda`; término de tabla = corte de banda + K5, par a par (R1, R3); veredicto de artefacto con el resto de la ley (R2); `Rc_signo` por disparo (R4) |
| `codigo/08_informe.py` | párrafos [rev] en el LEEME (punto 3 reescrito, artefacto, derivación y ley general en ℓ, limitaciones); 11 controles [rev]; el control del cruce corregido usa la barra nueva |
| `resultados/06_analisis.json`, `08_informe.json`, `06_analisis_salida.txt` | regenerados |
| `LEEME.md`, `controles.md` | regenerados (71 controles: 52 pasan, 15 no pasan, 4 medidos sin criterio) |
| `figuras/fig1…fig4` | regeneradas con `07_figuras.py`; el contenido no cambia |
| sin tocar | `01`–`05`, `07`, todos los JSON `01`–`05` y `07`, las tablas |

Cifras principales que cambian: barra de δ_c(2p, Y) 8.5×10⁻⁹ → 8.6×10⁻⁹; barra de δ_c(2s) 8.3×10⁻⁶ → 8.4×10⁻⁶; término de
tabla 4.1×10⁻¹⁰ → 4.9×10⁻¹⁰ (2p Y), 5.2×10⁻¹⁰ (2p y), 9.2×10⁻⁸ (2s); pared corrida 2p (Y) ± 2.3×10⁻⁹ → 2.4×10⁻⁹, 2s ± 3.3×10⁻⁶ →
3.4×10⁻⁶. Los valores centrales y las diferencias con la referencia no cambian.

## 10. Lo que no se hizo

- No hay una segunda implementación de la acción de pares ni de la matriz T: la integral de camino se comprobó por
  reproducción, por las dos pruebas nuevas y contra dos disparos independientes entre sí, no contra otra integral de camino.
- No se rehízo ningún cálculo de `03`/`04` con la banda ampliada (salvo las dos celdas de la prueba): el corte se resta
  por la fórmula.
- No se hizo ℓ = 2 con la integral de camino ni R = 1600.
- No se revisaron E2, E4 ni las fases anteriores, aunque R1 y el apartado 4 les afectan.

## Tiempos del revisor

`rev_01` 62 s en total (cinco etapas); `rev_02` 40 s; `rev_03` 21 s; `rev_04` 32 s; `06_analisis.py` 106 s. Un proceso a la vez,
`OMP_NUM_THREADS=1`.
