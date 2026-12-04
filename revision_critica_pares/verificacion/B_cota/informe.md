# Informe agente B (M2, M3, M6-pared/precisión)

Todo con solucionador radial propio (`radial_b.py`: disparo DOP853 + empalme exterior exacto), NO con integral de camino.
Control: reproduce dc=1.190612421060601, c=0.7411918, r_e=1.780632 y la columna «Disparo» de la Tabla 1 en todas sus cifras (`01_base.py/.json`).

## M2
**(a) TIENEN RAZÓN.** La ec. (8) es centro±barra de un ajuste (A: 1.190610665±6.66e-5; B: 1.1906124±3.8e-6); la barra es suma lineal de sistemáticos, sin cobertura. Nueve cifras para un ancho 1.3e-4 sobran.
**(b) TIENEN RAZÓN.** 1.19054410 < Ritz propio 1.19055 (5.9e-6) y < Gomes 1.19061074 (6.66e-5). El resumen de Gomes et al. da dos números: 1.19061227±4e-8 (extrapolación con exponentes críticos: NO es cota) y 1.19061074 = transición ligado/no ligado de la función de prueba psi=(e^{-ar}-e^{-br})/r+e^{-br}/(r+alpha): SÍ es cota inferior variacional. Fuente: resumen de PRA 50, 228 (scilit.com). Lo reproduje (`02_variacional.py`): con a->0 el funcional cambia de signo en delta=1.190610738 (b=1.26327, alpha=1.72984). Ritz propio con 24 exponenciales: 1.1906105. Ventana rigurosa: 1.1906107<dc<1.24305. Toda la mitad inferior del intervalo A (y 2.2e-6 del B) está ya excluida.
**(c) RAZÓN PARCIAL.** Aritmética correcta (4.216e-4/1.331e-4=3.2; /7.6e-6=55), pero compara una ventana de cota unilateral rigurosa con el ancho de una estimación. Comparación homogénea: M3 (misma regla, mismas cajas).
**(d) RAZÓN PARCIAL.** Sesgo cierto y no corregido, pero es proporcional a 1/R^2 (ver M6), igual que el término dominante: el ajuste con alpha libre y el Richardson de exponente 2 lo absorben (dhat-dc=-5.5e-6 sin pared y -4.1e-6 con pared, `04_ciego.py`; lo del ajuste es razonamiento, no lo reajusté). Solo contamina el «cruce corregido con constantes» (1.1905372: -7.6e-5).
**(e) RAZÓN PARCIAL.** Es asintótico, no teorema; pero el cruce exacto queda sobre dc en los 11 pares R=5...3200 (+9.0e-2 ... +1.4e-7). El 1.1906083 (A) está a 0.03 barras de dc: es ruido, no contraejemplo. Hay que matizar la frase.

## M3 — experimento ciego (radial) `04_ciego.py/.txt/.json`
Regla declarada en la cabecera antes de calcular, sin constantes del umbral: dhat=d2-(d1-d2)/3; barra b=(d1-d2)(1/3-1/7) (sensibilidad a +1 en el exponente); ligado si delta<dhat-b, no ligado si delta>dhat+b, si no indeciso. Cruces buscados en corchete ciego [1.0,1.4]. 12 casos: dc±{1e-2,3e-3,1e-3,3e-4,1e-4,3e-5}.

| Conjunto | dhat-dc | b | Ligados: L/NL/ind | No ligados: L/NL/ind | Signo (caja mayor) |
|---|---|---|---|---|---|
| radial 25/50/100 | -4.5e-5 | 3.8e-4 | 3/0/3 | 0/3/3 | 0 de 12 |
| radial 50/100/200 | -5.5e-6 | 9.0e-5 | 5/0/1 | 0/5/1 | 1 de 12 |
| radial 100/200/400 | -6.7e-7 | 2.2e-5 | 6/0/0 | 0/6/0 | 1 de 12 |
| radial + pared c_w, barra A 2.3e-4 | -4.1e-6 | 2.3e-4 | 4/0/2 | 0/4/2 | 1 de 12 |
| radial + pared c_w, barra B 7.4e-5 | -4.1e-6 | 7.4e-5 | 5/0/1 | 0/5/1 | 1 de 12 |
| cruces publicados camino A (Tabla 1) | -4.3e-6 | 2.3e-4 | 4/0/2 | 0/4/2 | — |
| cruces publicados camino B (Tabla 1) | -3.9e-6 | 7.5e-5 | 5/0/1 | 0/5/1 | — |

Cero veredictos erróneos en 84 casos; sesgo real (-4beta/3R2^3, confirmado -5.5e-6) <= 0.12 b. El signo nunca decide del lado no ligado.
**Veredicto: RAZÓN PARCIAL.** Circularidad de la variante con constantes y punto único: ciertos. Pero la variante sin constantes supera la prueba a ambos lados. Límites honestos: resuelve |Delta|>=3e-4 (A), >=1e-4 (B); el «1.5 barras» del cruce corregido debe retirarse. Aviso: el estimador no depende del delta de prueba, así que la matriz equivale a comprobar que dc cae en dhat±b; las filas «camino» usan datos ya publicados (no ciegos). Si las barras por par fueran 1 sigma gaussianas, la barra lineal sería 1.41 sigma (cobertura 84 %) y la tasa de error <=6 % en |Delta|=3e-5.

## M6 (pared, precisión) `03_pared.py/.json`
**Pared: TIENEN RAZÓN.** 1.67=pi^2/(8c)=1.6645: con pared en R+c_w e y con R nominal, y->y(1-2c_w/R), y el cruce se desplaza -pi^2 c_w/(8cR^2); fracción de alpha_y = 2c_w/r_e=12.6 %. Exacto con mi disparo: -8.28e-5, -1.97e-5, -4.79e-6, -1.18e-6 (iguales a los del artículo). Observado B-disparo: -7.59e-5, -1.78e-5, -4.17e-6, -9.5e-7 (cociente 0.92, 0.91, 0.87, 0.80). Hallazgo: falta el residuo de -h/2 bajo Richardson h^4, -(16*0.01-0.02)/15=-0.0093; con R_ef=R+0.1030 predigo -7.594e-5 y -1.803e-5 (a 0.1 % y 1.2 % de lo observado). Corregible sin constantes: definir y con R_ef deja -2.2e-6 en 50/100 (38 veces menos).
**Precisión: RAZÓN PARCIAL.** Las barras A crecen con R (cierto; el artículo lo explica: barra de E0 por R^2). 22 % cierto, pero la barra es conservadora: mi E0(1.19, R=12800)=-1.03028e-7, error real del camino 1.6e-9 (1.6 %; 0.07 barras). E0 libre=-1.030320e-7, a_s=2203.81.

## Texto propuesto
(1) Resumen y conclusión 2: sustituir «$1.19054410<\dc<1.19067723$, un intervalo 3 veces ... al cruce)» por «la estimación $\dc=1.19061(7)$ ($1.190612(4)$ si la extrapolación se aplica al cruce)».
(2) Sec. 2.3, última frase: «Como $r_e>0$, el cruce exacto queda por encima de $\dc$ para $R$ grande (con el disparo, en todos los pares de $R=5$ a 3200); es un resultado asintótico, no un teorema.»
(3) Ec. (8) y párrafo:
```latex
\begin{equation}
\dc=1.19061(7)\ \ \text{(A)},\qquad \dc=1.190612(4)\ \ \text{(B)}.\label{eq:intervalo}
\end{equation}
Son estimaciones: la barra suma linealmente los sistemáticos de la receta y no es una cota ni un intervalo de confianza. Lo riguroso es más ancho, $1.1906107<\dc<1.24305$ (transición de la función de prueba de Gomes et al.~\cite{Gomes1994}, que reprodujimos, y Schwinger), y excluye la mitad inferior de la barra A. Como escala, el signo con $R=3200$ deja sin clasificar $0<\Delta<1/(cR)=\ee{4.2}{-4}$ (cota unilateral rigurosa), frente a anchos de $\ee{1.3}{-4}$ (A) y $\ee{7.6}{-6}$ (B) de la estimación; no son la misma magnitud. El método A es más ancho porque la barra de $E_0$, al pasar a $y$, se multiplica por $R^2$.
```
(4) Sec. 3.3, sustituir desde «Lo que clasifica es...» hasta el final:
```latex
La regla, fijada antes de calcular y sin constantes del umbral, es $\hat\delta=\delta^*_2-(\delta^*_1-\delta^*_2)/3$ (cruces 50/100 y 100/200, exponente teórico~2): «ligado» si $\delta<\hat\delta-b$, «no ligado» si $\delta>\hat\delta+b$, «indeciso» si no. La integral de camino da $\hat\delta=1.19061$ con $b=\ee{2.3}{-4}$ (A) y $\ee{7.5}{-5}$ (B): $\delta=1.19$ queda ligado a 2.7 y 8.3 barras. En un barrido de 12 valores $\dc\pm\{10^{-2},\dots,\ee{3}{-5}\}$ (solucionador radial con la pared de la integral de camino) la regla decide 8 (A) y 10 (B) casos y deja el resto indecisos, sin veredictos erróneos; el signo con $R=200$ decide uno. El sesgo de truncamiento ($-\ee{5}{-6}$) y el de pared ($\propto1/R^2$) quedan dentro de $b$.
```
(5) Sec. 3.2 (opcional, una frase): «... $R+c_w$; añadiendo el residuo de $-h/2$ ($R_{\mathrm{ef}}=R+0.103$) la predicción acierta al 1\,\%, y definir $y$ con $R_{\mathrm{ef}}$ reduce el sesgo a $\ee{2}{-6}$.»
Espacio: (3) y (4) ocupan lo mismo que lo que sustituyen (se eliminan «si solo se usan cajas R<=800, 15 y 93 veces» y el cruce corregido con constantes); (1) ahorra una línea.

## Respuesta a los revisores
- M2: «Tienen razón: la ec. (8) era una estimación presentada como cota y con cifras de más. La damos ahora como 1.19061(7) y 1.190612(4), separada de la ventana rigurosa 1.1906107<dc<1.24305; reprodujimos que 1.19061074 es la transición de la función de prueba de Gomes et al. Matizamos la "cota superior" (asintótica; se cumple en los 11 pares R=5-3200 del disparo) y retiramos la comparación 3/55 como medida de ventaja. El sesgo de pared de B es proporcional a 1/R^2 y no desplaza la extrapolación (-4e-6).»
- M3: «Aceptamos la crítica e hicimos el protocolo propuesto con el solucionador radial: regla declarada antes, sin constantes, 12 valores a ambos lados. Con 50/100/200 decide 8 (barra A) y 10 (barra B) de 12, sin veredictos erróneos, frente a 1 del signo; por debajo de 1e-4 (B) o 3e-4 (A) queda indeciso y así lo decimos. Retiramos el margen de 1.5 barras.»
- M6: «Su estimación es correcta: pi^2 c_w/(8c R^2), 12.6 % de alpha_y. Con el residuo de h/2 (R_ef=R+0.103) explica B al 1 %; corregimos definiendo y con R_ef. El 22 % es una barra conservadora: el error real frente al radial es 1.6 %.»

## Archivos
/home/claude/work/B_cota/: radial_b.py, 01_base.py/.json, 02_variacional.py/.json, 03_pared.py/.json, 04_ciego.py/.txt/.json, informe.md. Ninguna figura; la tabla de M3 puede ir al anexo o al repositorio.
