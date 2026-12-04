# Informe D_curvas (M1, C4, C5, M6-tabla)

Solucionador propio: `solver_disparo.py` (disparo de dos lados, DOP853 rtol 1e-12, sin malla; cola analítica e^{-κr}).
Pruebas (`test_solver.py` → `test_solver.json`): Hulthén exacto a 3e-15 (δ=1), 3e-10 rel. a δ=1.99 (|E|=1.25e-5);
E(1.19) estable a 1e-18 al variar rtol y punto de empalme.

## M1 — TIENEN RAZÓN
Evidencia: las 4 figuras del entregado son y(δ) en 1.1895–1.192, δ=1.19 vs R, convergencia del cruce y onda p; ninguna da E0(δ) ni ⟨r⟩(δ) de 0 a δc.
`curvas_calculo.py` (→ `curvas.json`): 99 δ libres + 108 cajas. Ajuste κ=cΔ+bΔ² (Δ<1e-3): c=0.741192, b=0.0565; κ/Δ=0.741193 y ⟨r⟩κ=0.500000 en Δ=1e-8.
Mesetas de caja ⟨r⟩/R en Δ=1e-8: 0.3036 (R=100), 0.2989 (400), 0.2977 (1600) → 1/2−2/π²=0.2974.
Figura nueva: `fig_curvas_1s.pdf` (18.4×5.0 cm). Puntos de integral de camino: 8 δ de fase3/21_barrido.json (+ δ=1.19 con R=12800, 26_transferencia_grande.json).

LaTeX (tras §3.1, p. ej. junto a la frase de los "ocho valores"):
\begin{figure}[t]\centering
\includegraphics[width=\textwidth]{fig_curvas_1s.pdf}
\caption{Estado 1s de $\delta=0$ a $\dc$. (a) $E_0(\delta)$: disparo en espacio libre (línea) e integral de camino (círculos); trazos: Coulomb, $-1/2$. Recuadro: $\sqrt{-2E_0}/\Delta\to c=0.741192$ cuando $\Delta=\dc-\delta\to0$. (b) $\mr$ frente a $\Delta$: espacio libre, ley $1/(2c\Delta)$ y cajas $R=100$, $400$, $1600$, que se saturan en $\mr\simeq0.297R$ ($1/2-2/\pi^2$).}\label{fig:curvas}
\end{figure}
Frase: "La Fig.~\ref{fig:curvas} muestra las curvas pedidas: un ajuste $\kappa=c\Delta+b\Delta^2$ con $\Delta<10^{-3}$ da $c=0.741192$, y $\mr\kappa=0.500000$ en $\Delta=10^{-8}$."
Respuesta: "Tienen razón: el entregable central faltaba como figura. Añadimos la Fig. X con E0(δ) y ⟨r⟩(Δ) de δ=0 a δc (disparo sin malla hasta Δ=1e-8 y los nueve puntos de integral de camino), que reproduce c=0.741192 y ⟨r⟩κ→1/2, y cajas finitas saturando en 0.2974R."

## M6 (tabla) — RAZÓN PARCIAL
`tabla_radial_camino.py` → `tabla_radial_camino.json`. Origen: fase3/codigo/21_barrido_delta.py + comun3.celda. La diferencia 1.8e-8 es ABSOLUTA (E_IC − E_radial en la MISMA caja), máxima en δ=1.0 (−1.75e-8; rel. 1.7e-6). IC: h=0.02 y 0.04 (Richardson h⁴), ε=0.1 y 0.05 (extrapolación ε²), cajas R=200 (δ≤1.0), 370, 828, 3200, 3200. Referencia radial: malla uniforme h=1/40 y 1/80 con Richardson, que tiene un sesgo propio de +4.3 a +6.6e-9 (frente al disparo exacto) y de +2.7e-9 (3.7 %) en δ=1.19.
En δ=1.19, R=3200 la diferencia es −1.6e-9 = 2.3 % relativa (no 18 %); frente al disparo exacto, +1.1e-9 (1.5 %); barra IC 1.8e-8 (25 %).
Tabla de 4 filas (propuesta):
\begin{tabular}{llll}\hline
$\delta$ ($R$) & $E_0$ integral de camino & $E_0$ disparo (misma caja) & dif. abs. (rel.)\\\hline
0.2 (200) & $-0.32680851\pm2.4\times10^{-7}$ & $-0.3268085114$ & $+4.8\times10^{-9}$ ($1.5\times10^{-8}$)\\
1.0 (200) & $-0.01028580\pm1.6\times10^{-7}$ & $-0.0102857900$ & $-1.2\times10^{-8}$ ($1.1\times10^{-6}$)\\
1.18 (3200) & $-3.09857\times10^{-5}\pm1.4\times10^{-8}$ & $-3.098591\times10^{-5}$ & $+1.7\times10^{-10}$ ($5\times10^{-6}$)\\
1.19 (3200) & $-7.15\times10^{-8}\pm1.8\times10^{-8}$ & $-7.2582\times10^{-8}$ & $+1.1\times10^{-9}$ ($1.5\times10^{-2}$)\\\hline
\end{tabular}
Texto alternativo (1 frase, sin tabla): "…coinciden en ocho valores de δ∈[0.2,1.19] (misma caja, R=200 a 3200) con diferencia absoluta máxima 1.2e-8 frente al disparo exacto (relativa 1.1e-6 en δ=1; 1.5 % en δ=1.19, donde |E0|≈7e-8), siempre dentro de la barra."

## C4 — TIENEN RAZÓN
pdftotext de /home/claude/v7/articulo_6p.pdf, pág. 2, contiene "Table 1", "Teoría, ec. (3)", Tabla 1 de 4 filas y §2.4 duplicada; fig1_pagina.pdf trae 546 palabras. Figura nueva `fig1_cruces.pdf` (17.1×5.5 cm; solo 61 palabras: ejes y leyenda). (a): cajas exactas del disparo (difieren de E2/03_radial h=1/160 en ≤4.3e-6 en y); (b): los mismos cruces radiales h=1/160 de E2/05_cruces.json, ec. (5) y 1/(cR).
LaTeX: \includegraphics[width=0.93\textwidth]{fig1_cruces.pdf} (quitar trim/clip). Ahorra ~1.2 cm de altura. En el pie, "solucionador radial con Richardson, h=1/160 y 1/80" → "(a) disparo sin malla; (b) radial con Richardson, h=1/160 y 1/80".
Respuesta: "Tienen razón: la Fig. 1 se incluía recortando una página de una versión anterior y arrastraba su capa de texto. La regeneramos como imagen independiente."

## C5 — TIENEN RAZÓN (en todo; lo del pie de 3(b) es una omisión menor)
Tamaño final de letra medido: Fig. 2 ≈3.9 pt (PNG de 15 in a 0.8\textwidth), Fig. 3 ≈5.0 pt (ley. 4.3), Fig. 4 ≈5.1 pt. Las nuevas se dibujan a tamaño final con 7–8 pt.
- `fig2_delta119.pdf` (14.8×4.6 cm, width=0.8\textwidth): curva radial = caja exacta del disparo (`delta119_cajas.py`); se elimina la curva h=1/40 (sesgo 3.7 % en R=3200); un solo símbolo para la IC (incluye R=6400, 12800, antes "LU en banda"); líneas rotuladas 0.2974 y 1/2 en (b) y "criterio 0.95" en (c) (es la condición (b) de comun3.evaluar: F_{1/2}>0.95 en la caja mayor).
  Pie: añadir "Trazos: $\mr/R=1/2-2/\pi^2$ (umbral) y $1/2$ (modo libre); en (c), el criterio $F_{1/2}>0.95$."
- `fig3_convergencia.pdf` (11.1×5.8 cm, 0.6\textwidth): un color/marcador por estado, sin aspas ni tachados (en (b) se usan directamente los cruces en precisión arbitraria), borde del signo como línea punteada, eje cortado en 1e-16 (fuera: 3d con R=1600, 3200).
  Pie (b): "(b) Mejor variable ($y$ en onda~s, pendientes $-2$; $Y$ para el 2p y el 3d, $-4$ y $-8$), en precisión arbitraria, y borde del signo (punteado). Los cruces del 3d con $R\ge1600$ ($<10^{-17}$) quedan fuera de escala; los de $R=25$ y $50$ son negativos."
- `fig4_artefacto.pdf` (10.7×4.6 cm, 0.58\textwidth): mismos datos, sin títulos, "ligado/no ligado" rotulado.
Respuesta: "Tienen razón. Rehicimos las Figs. 2–4 a tamaño final (≥7 pt), quitamos símbolos superpuestos, explicamos la línea 0.95, añadimos 0.2974 y 1/2, cortamos la Fig. 3 en 1e-16 y el pie da las cuatro pendientes."

## Archivos
/home/claude/work/D_curvas/: fig_curvas_1s, fig1_cruces, fig2_delta119, fig3_convergencia, fig4_artefacto (.pdf y .png 300 dpi); tabla_radial_camino.json; curvas.json; delta119_cajas.json; scripts *.py; copias de los guiones originales orig_*.py.
