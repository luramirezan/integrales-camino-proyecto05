# Informe A_ley_l1: puntos M5, C1 y C6

Todo sale de scripts propios en `/home/claude/work/A_ley_l1/` (disparo independiente en doble precisión, `comun.py`;
umbral y constantes propias en `01_umbral.py`: A²(2p) = 6.610168, S = 0.126016; A²(3d) = 16593.81, S = 0.221917).
No recalculé la integral de camino: para la prueba de artefacto leí los cruces de `camino_l/resultados/06_analisis.json`.
Mi disparo se queda sin cifras en R ≥ 3200 (2p) y R ≥ 800 (3d); ahí usé los cruces de precisión arbitraria del proyecto
(`cruce_l/revision/resultados/r02_cruces_*.json`), que coinciden con los míos a 2×10⁻⁶ o mejor hasta R = 1600 (2p).

## M5. Veredicto: RAZÓN PARCIAL (tienen razón en la ec. (7); no en que la barra de la Fig. 4 esté mal escalada)

**Evidencia.**
- Cruces propios 2p (`02_cruces.py`, `03_coef_l1.py`): desviación respecto de α_Y R⁻⁴ = +18.10 %, +17.06 %, +9.26 %,
  +4.68 %, +2.34 %, +1.17 %, +0.585 % para R = 25…1600 (idénticos a los de la crítica). Potencia local de la desviación
  entre R = 100 y 1600: 0.984, 0.999, 1.001, 1.001. Es 1/R, no 1/R².
- Derivación (sympy, `03_coef_l1.py`). Fuera del alcance la condición de caja es exacta: c d + r₁E = k³y₁(x)/j₁(x) =
  −(3/R³)(1 + 3x²/5 − 12x⁴/175 + …), con r₁ = −2/A², c = 2S/A², x² = 3A²Y/R. Con e = A²/R y w = −2S d R³/(3A²):
  w + Y = 1 + (9/5)eY − (108/175)e²Y². El cruce Y(e, w) = Y(e/2, 8w) da w* = −(9/70)e[1 + (99/70)e + O(e²)], es decir
  **δ*_Y − δ_c = (27A⁴/140S) R⁻⁴ [1 + 99A²/(70R) + O(R⁻²)], con 99A²/70 = 9.3487.**
  Es el segundo orden en ε₁ = 9A²/(5R) (norma del estado recortado) más el término x⁴; la intuición de la crítica
  (norma truncada) es correcta y su 9.4 empírico es este 9.349. El término de forma (el γ_Y del artículo) existe para
  ℓ = 1 pero entra a orden R⁻².
- Verificación: (desv − 9.3487/R)·R² = +8.3, +10.6, +11.6, +12.2 en R = 400, 800, 1600, 3200: acotado, tiende a ≈ +13
  (coeficiente numérico del término R⁻², no derivado).
- ℓ = 2 (`04_l2_y_artefacto.py`): desviación −49.5 % (R = 100), −12.8 % (200), −3.25 % (400); potencia local 1.95, 1.98,
  1.99, 1.996; −desv·R² = 4955, 5127, 5203, 5252, 5278, 5291 → **γ_Y = 5304** (extrapolado 5304.0 y 5304.7; la fórmula
  interna del proyecto da 5304.4). Para ℓ = 2 la forma [1 − γ_Y/R²] del artículo es correcta; faltaba el número.
- El "+2.9×10⁻³" de la Tabla 3 (`06_tabla3.py`): es medido/(término dominante) − 1 en el par 3200/6400 = +2.923×10⁻³,
  y 9.3487/3200 = 2.921×10⁻³. Con el término 1/R el residuo baja a **+1.2×10⁻⁶**. La crítica acierta.
- Prueba de artefacto (Fig. 4). El código (`camino_l/codigo/06_analisis.py`, líneas 216–226) no usó γ_Y/R²: sumó a la
  barra del cruce el término dominante × (9A²/5)/R, o sea una estimación ∝ 1/R con coeficiente 11.90 en vez de 9.349
  (por exceso). Cubre el resto real: 8.1×10⁻⁵ frente a 3.1×10⁻⁵ (par 25/50) y 2.55×10⁻⁶ frente a 1.83×10⁻⁶ (50/100).
  Recalculado (`04_l2_y_artefacto.py`): con la barra del código, 1 de 8 (25/50) y 8 de 8 (50/100), como en el artículo;
  con el coeficiente exacto 99A²/70, **2 de 8 y 8 de 8**; aplicando la corrección 1/R al cruce y dejando en la barra
  (99A²/70R)², 5 de 8 y 8 de 8. Ningún veredicto erróneo en ninguna variante. Sin ningún resto en la barra, 6 de 8 y
  8 de 8, pero δ_c queda fuera de la barra (por eso se añadió). Sí es cierto que esas cajas trabajan con correcciones del
  17 % (R = 50) y 9 % (R = 100).
- Origen del error: la frase del artículo generalizó a todo ℓ la corrección que es dominante solo para ℓ = 2; el
  `teoria.md` interno ya decía que para ℓ = 1 domina 1/R, pero sin coeficiente.

**Corrección propuesta.** En la ec. (7) cambiar el corchete de δ*_Y por `\big[1+\rho_\ell(R)+\dots\big]` y sustituir la
frase que le sigue ("y $\gamma_Y$ el coeficiente … rango efectivo") por:

```latex
y $\rho_1=99A^2/(70R)=9.35/R$ (segundo orden en la norma del estado recortado), $\rho_2=-\gamma_Y/R^2$ con
$\gamma_Y=5.30\times10^3$ (término de forma del rango efectivo).
```
Tabla 3, fila 2p–Y, última columna: `$+\ee{1.2}{-6}$`. En §3.5, cambiar "Con una barra que incluye el término siguiente
de la ley (7)" por "Con una barra que suma una cota del término siguiente, $\alpha_YR^{-4}\cdot9A^2/(5R)$". Coste: cero
líneas netas.

**Frase para los revisores.** Tienen razón: para ℓ = 1 la primera corrección del cruce de Y es O(1/R) y la ec. (7)
estaba mal escrita. La hemos derivado: el factor es 1 + 99A²/(70R) = 1 + 9.349/R, que reproduce su 9.4 y deja el residuo
del par 3200/6400 en 1.2×10⁻⁶; para ℓ = 2 la corrección sí es −γ_Y/R² con γ_Y = 5304, compatible con sus −49.6 % y
−12.7 %. En cambio, la barra de la prueba en onda p no usaba γ_Y/R²: el código sumaba el término dominante por
(9A²/5)/R, una cota ∝ 1/R que cubre el resto real; con el coeficiente exacto los veredictos son 8 de 8 (50/100) y 2 de 8
(25/50), sin ninguno erróneo.

## C1. Veredicto: TIENEN RAZÓN

**Evidencia** (`05_r_medio_2p.py`, 33 puntos, Δ/δ_c de 10⁻¹ a 10⁻⁹): ⟨r⟩ va de 8.556 (κ = 0.0955) a 64.491
(κ = 7.45×10⁻⁶); pendiente entre extremos 5.914; pendientes locales de 3.55 (κ ≈ 0.08) a 6.605 (κ ≈ 9×10⁻⁶); pasan de
6.28 en κ ≈ 1.2×10⁻³ y de 6.597 en κ ≈ 2×10⁻⁵. Un ajuste lineal a todo el barrido da 6.10 ± 0.06 con residuos de hasta
3.0. El 6.597 sale de `E4/codigo/42_barridos.py`: ajuste solo en las dos últimas décadas de Δ (9 puntos,
κ de 7.5×10⁻⁵ a 7.5×10⁻⁶); lo reproduzco: **6.5970 ± 0.0014**, donde ± es el error estándar del ajuste. La frase del
artículo atribuye esa pendiente a todo el barrido; es correcta solo para esa ventana. En el resumen, la pendiente es A²
(cuadrado de la amplitud), no A.

**Corrección propuesta** (§3.4, sustituye "es lineal en … predicha"):
```latex
su pendiente local en $\ln(1/\kappa)$ sube de 3.6 a 6.605, y un ajuste lineal en la última década de $\kappa$
($\kappa<\ee{7.5}{-5}$, 9 puntos) da $6.597\pm0.001$ (error del ajuste) frente a $A^2=6.610$ predicha
```
Resumen: "cuya pendiente es el cuadrado de la amplitud de la cola a energía cero". Coste: unas 10 palabras; se
compensa quitando "(la diferencia del 0.2 % es la corrección $O(\kappa\ln\kappa)$)" si hiciera falta.

**Frase para los revisores.** Tienen razón. La pendiente 6.597 ± 0.001 es un ajuste en la última década de κ (9 puntos,
κ < 7.5×10⁻⁵) y el ± es el error estándar de ese ajuste; en el barrido completo la pendiente local sube de 3.6 a 6.605 y
la media entre extremos es 5.91, como ustedes calculan. Lo hemos precisado en el texto, y en el resumen ahora dice
"cuadrado de la amplitud".

## C6. Veredicto: TIENEN RAZÓN

**Evidencia** (`06_tabla3.py` y `cruce_l/tablas.md`): "exponente local" = log₂[(δ*(R,2R) − δ_c)/(δ*(2R,4R) − δ_c)] con
R = 1600 (reproduzco 4.0042 para 2p–Y; la corrección 1/R predice 4 + 99A²/(140·1600·ln 2) = 4.0042). "medido/pred. − 1"
se calculó en el par 3200/6400 contra la ley con su primera corrección en todas las filas **menos en 2p–Y**, que se
comparó solo con el término dominante: de ahí el +2.9×10⁻³ (ver M5). Los 84 cruces son 4 estados (1s, 2s, 2p, 3d) × 7
pares (25/50 a 1600/3200) × 3 observables (y, ⟨r⟩/R y P_ext en onda s; y, Y y Π = R^{2ℓ−1}P_ext para ℓ ≥ 1); la Tabla 3
solo usa y e Y.

**Corrección propuesta.** Pie de la Tabla 3:
```latex
\caption{Leyes del cruce $\delta^*(R,2R)-\dc=\alpha R^{-p}$, con $d_R\equiv\delta^*(R,2R)-\dc$. Exponente local:
$\log_2(d_{1600}/d_{3200})$. Última columna: $d_{3200}$ medido sobre la ley con su primera corrección, menos 1.
$\alpha$ predicho sin ajuste.}
```
y en §3.5: "se hallaron 84 cruces (4 estados, 7 pares de 25/50 a 1600/3200 y 3 observables; aquí se usan $y$ e $Y$)".
Coste: una línea; se puede recortar "(factores que salen de comparar las cajas $R$ y $2R$)" de §2.4.

**Frase para los revisores.** Tienen razón: faltaban las definiciones. El exponente local es log₂ del cociente de los
dos últimos cruces (pares 1600/3200 y 3200/6400) y la última columna compara el par 3200/6400 con la ley incluida su
primera corrección; la fila 2p–Y era la única comparada solo con el término dominante, y con la corrección 1/R pasa de
+2.9×10⁻³ a +1.2×10⁻⁶. Los 84 cruces son 4 estados × 7 pares × 3 observables, y así se dice ahora.

## Archivos
Scripts y JSON: `comun.py`, `01_umbral.*`, `02_cruces.py` (+ `02_cruces_l1_25_6400.json`, `02_cruces_l2_50_1600.json`),
`03_coef_l1.*`, `04_l2_y_artefacto.*`, `05_r_medio_2p.*`, `06_tabla3.*`. Figura de apoyo (no para el artículo):
`05_r_medio_2p.png`. Nada nuevo debe entrar al artículo salvo los cambios de texto y la celda de la Tabla 3.
