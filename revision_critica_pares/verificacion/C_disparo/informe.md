# Informe C_disparo: M4, C7 y M6 (parte documental)

## M4. Método de referencia sin documentar
**Veredicto: RAZÓN PARCIAL.** Sí falta documentar el método. No es cierto que haya un error: "exterior exacto" es correcto para el potencial cortado, y el corte vale e^{-42}=6e-19.

**Evidencia (código).**
- 2s/2p/3d (`fase4/.../E4/comun4.py`, `cruce_l/codigo/cl_comun.py`): serie de Frobenius (8–10 términos) hasta r0=1e-3; DOP853 de scipy con rtol 1e-13, atol 1e-200 y doble precisión, hasta r_m=42/δ (191 en 2p, 460 en 3d). Allí se empalma con la libre A r^-l + B r^(l+1), y δc es la raíz de B con brentq. Las cajas usan el mismo disparo con exterior de Bessel (j_l, y_l, i_l, k_l) y el nivel se aísla por conteo de nodos.
- 1s (`fase2/codigo/radial.py`, `umbral`): u(r0)=r0, u'(r0)=1 con r0=1e-8; DOP853 con rtol 1e-13 y condición u'(R)=0 en R=200, 400 y 800, que es justo el procedimiento de Edwards. Hay una revisión independiente con Taylor de 220 bits.
- `s1_umbral_sensibilidad.py`: reproduzco la tabla de los revisores para el 2p (r_m=20: -2.18e-4; 40: -4.23e-7; 60: -1.66e-9; ≥120: <1e-15). Con el r_m que usamos el error es <1e-15. 1s: r_m≥30 da <3e-14. rtol 1e-12 a 3e-14, Radau y los arranques de Frobenius o lineal con r0=1e-3 a 1e-10 cambian δc en ≤2.5e-14. mpmath (30 cifras) da 1.190612421060617705343. **Barra: ±3e-14 en los 13 dígitos publicados.**
- Edwards (`s2_edwards.py`, `s2b_tolerancias8.py`), con g(r0)=r0, g'(r0)=1 y r0=1e-10:
  - Con rtol 1e-13 sale 1.190612421061 para cualquier r_max ≥ 25.
  - Si el signo de g' se mira a r_max finito, μ_ap(r_max) = δc − 2e^{-δr}/(cδr). Sale **1.1906122105 con r_max = 11.49**, y 11.491–11.495 dan su horquilla 1.190612210–211.
  - Con tolerancias por defecto, odeint (LSODA, 1.49e-8) da −2.9e-7 y LSODA con rtol=atol=1e-8 da −1.7e-7. Es el mismo signo y orden que el −2.1e-7 de Edwards. NDSolve también usa LSODA por omisión. RK45 por defecto da +1.2e-5 y DOP853 +5.5e-7.
  - Causa probable: la cola de la pendiente a r≈11–12, o la tolerancia de ~8 cifras. Su texto no da r_max ni tolerancias, así que no podemos decidir entre las dos.
- Solucionador radial (`radial.py`): diferencias finitas de 3 puntos en r_j=jh, con u(0)=u(R)=0 y R=(N+1)h. El primer nodo no tiene tratamiento especial: se evalúa V(h). El orden de Coulomb medido es 1.9986–1.9999. Se usa eigh_tridiagonal y Richardson p=2 (residuo O(h^4)). Se usa h=1/40 y 1/80 por defecto, y h=1/80 y 1/160 cuando hacen falta 1e-9 (Fig. 1, y δ=1.19 en Fig. 2, porque con 1/40 el error pasa del 10 % de |E0|). El "orden de malla 4.00" del artículo **no es del radial**: es el orden de Nyström de la matriz de transferencia (error de extremo del trapecio en la cúspide, medido con h=0.04, 0.02 y 0.01 en 6 casos), y por eso se usan h=0.04 y 0.02 con exponente 4.

**Corrección (Sec. 2.3, sustituir el paréntesis final "(diferencias finitas … exacta)"):**
```latex
La referencia es independiente de la integral de camino. Umbrales: la solución regular a $E=0$ se integra desde $r_0=10^{-3}$ (serie de Frobenius) con DOP853 (rtol $10^{-13}$, doble precisión) hasta $r_m=42/\delta$, donde $e^{-\delta r_m}<10^{-18}$ y el potencial se desprecia, y allí se empalma con la solución libre $A\,r^{-\ell}+B\,r^{\ell+1}$; $\dc$ es la raíz de $B(\delta)$ y no cambia en más de $\ee{3}{-14}$ al variar $r_m$, la tolerancia o el arranque (un cálculo con mpmath da $1.19061242106061771$). Cajas: el mismo disparo con $u(R)=0$ y exterior de Bessel. Radial: diferencias de tres puntos en $r_j=jh$, $u(0)=u(R)=0$, sin trato especial del nodo $r=h$ (orden~2 medido en Coulomb), con Richardson $(4X_{h/2}-X_h)/3$, $h=1/80,1/160$ ($1/40,1/80$ lejos del umbral).
```
Sec. 1, en lugar de "se reporta como discrepante, sin afirmar la causa":
```latex
el de Edwards et al.~\cite{Edwards2017}, que usa la misma condición de energía cero, queda $\ee{2.1}{-7}$ por debajo; lo reproducimos si la pendiente se evalúa en $r\approx11.5$ ($1.1906122105$) o con LSODA a tolerancias $\sim10^{-8}$ ($-1.7$ a $\ee{-2.9}{-7}$), y desaparece con rtol $10^{-13}$ y $r\ge25$.
```
En §3.6 se quita "y la discrepancia con Edwards… queda sin causa". Para compensar el espacio se puede recortar la frase de la ley de Bargmann/Schwinger o la lista de exponentes medidos de §3.4.

**Respuesta:** Tienen razón en que el método estaba descrito en una frase. Ya damos integrador, tolerancia, arranque y r_m=42/δ (191 en el 2p, muy por encima de su r_m≥120), junto con una barra de 3e-14 medida variando r_m, la tolerancia y el arranque, y lo contrastamos con mpmath. "Exterior exacto" es correcto para el potencial cortado a e^{-42}. Seguimos su sugerencia con Edwards: con su arranque recuperamos su valor si la pendiente se mira en r≈11.5, o con LSODA a tolerancias de ~1e-8. Así que la discrepancia es numérica y ya no queda "sin causa".

## C7. Columna "Teoría" de la Tabla 1
**Veredicto: RAZÓN PARCIAL.** El texto no permite reproducirla, pero el valor es correcto.

**Evidencia (`s3_teoria_tabla1.py`; código original `E2/codigo/01_teoria.py`, `modelo_ERE`):** la columna resuelve x cot x = R/a(δ) − r_e(δ)x²/(2R) con a(δ) y r_e(δ) calculados a energía cero **en cada δ**. Con eso obtengo 1.1912380456 en 50/100, igual que el artículo. Con r_e fijo y 1/a exacto o cuadrático sale 1.1912379177, y con 1/a lineal 1.1912381461. Son exactamente las dos cifras de los revisores. Desde 200/400 las cuatro variantes coinciden a ≤1e-9. En 50/100 el modelo de rango efectivo dista 5.0e-7 del disparo, porque le falta el término de forma, así que los 9 dígitos son del modelo y no de la física.

**Corrección (pie de la Tabla 1):** `Teoría: ec.~\eqref{eq:caja} sin desarrollar, con $a(\delta)$ y $r_e(\delta)$ calculados a energía cero en cada $\delta$.`

**Respuesta:** Tienen razón: la columna usa a(δ) y r_e(δ) evaluados en cada δ, no r_e fijo. Con esa prescripción se reproduce a 1e-10, y sus dos cifras corresponden exactamente a las variantes con r_e fijo. Lo indicamos en el pie de la tabla.

## M6 (parte documental)
**Veredicto: TIENEN RAZÓN** (falta información). Las cifras son correctas una vez se definen.

**Evidencia:**
- **ρ_ℓ** (`fase2/codigo/pares.py`, `E4/pares_l.py`): H_ℓ de diferencias finitas en una caja de Dirichlet R_B=14 con h_tab=0.01 y 0.005, diagonalización completa, exponenciación espectral y división por el núcleo libre de la misma red. Después, Richardson h_tab². Se tabula en r,r'≤10 y |r−r'|≤7√ε. Para r>10 se usan los extremos más Wigner–Kirkwood (error de 8e-9 a 6.5e-8 en la diagonal). La diferencia entre las dos redes es ≤1e-4. Sin Richardson de tabla, Coulomb falla en 3e-5.
- **"LU en banda"** (`fase3/codigo/26_transferencia_grande.py`): iteración inversa con desplazamiento σ≈λ0 y LU de LAPACK en banda (dgbtrf/dgbtrs) hasta que el cociente de Rayleigh varía menos de 1e-15. Se usa porque el shift-invert de SuperLU no cupo en memoria con N=319999 (R=6400).
- **⟨r⟩ y F_{1/2}** (`transferencia._observables`, `comun3.celda`): v_i² se normaliza con pesos uniformes, y en F_{1/2} el nodo R/2 lleva peso 1/2. Se usa solo h=0.02 y ley ε² con ε=0.1 y 0.05. La barra es |Δ con h=0.04| + |Δ con extrapolación 0.2/0.1|.
- **"Coulomb a 2.2e-7"** (`s4_coulomb_transfer.py`, que reproduce 1c de la bitácora de fase 2): es |E0+1/2| con R=40 y h=0.02, **sin** Richardson, y ε=0.05 es el peor de los tres ε. Con la receta de producción sale **5.2e-9**.
- **"Hulthén a 5e-9"** (bitácora fase 2, §13.2): |E_extrap − E_exacta| absoluta con h⁴ (0.04 y 0.02) y ε² (0.1 y 0.05). Vale 5.1e-9 (δ=0.2, R=60), 2.5e-9 (δ=1.0, R=60) y 1.8e-9 (δ=1.5, R=100).
- **"1.8e-8"** (`fase3/resultados/21_salida.txt`): es la diferencia **absoluta** E_tr − E_rad en la misma caja para δ = 0.2, 0.5, 0.8, 1.0, 1.1, 1.15, 1.18 y 1.19. El máximo es −1.8e-8 en δ=1.0 (R=200). En δ=1.19 (R=3200, radial h=1/160) la diferencia es −1.6e-9, es decir 2.3 % relativo, dentro de la barra de 1.8e-8. La hipótesis del 18 % de los revisores no se cumple.

**Corrección (Sec. 3.1):**
```latex
los casos exactos se reproducen (energía absoluta, receta de producción: Coulomb a $\ee{5}{-9}$, $R=40$; Hulthén a $\le\ee{5}{-9}$ en $\delta=0.2$, 1, 1.5) y los dos métodos, en la misma caja, difieren a lo sumo $\ee{1.8}{-8}$ en ocho valores de $\delta\in[0.2,1.19]$ (máximo en $\delta=1$; en $\delta=1.19$, $\ee{1.6}{-9}$).
```
Añadir a §2.2: `$\rho_\ell$ se tabula por diagonalización de $H_\ell$ en una red ($h_{\rm tab}=0.01$, $0.005$, Richardson) para $r,r'\le10$; fuera, aproximación de extremos con Wigner–Kirkwood.` Para la Fig. 2: `LU en banda: iteración inversa con LU de LAPACK en banda`.

**Respuesta:** Tienen razón en que faltaban las métricas. Todas son energías absolutas. La cifra de Coulomb correspondía a la malla h=0.02 sin extrapolar; con la receta de producción es 5e-9. El 1.8e-8 se da en δ=1, y en δ=1.19 la diferencia es 1.6e-9, no 18 %. Documentamos la tabla de ρ_ℓ y la iteración inversa en banda.

## Archivos producidos
`/home/claude/work/C_disparo/`: s1_umbral_sensibilidad.py/.json, s2_edwards.py/.json, s2b_tolerancias8.py/.json, s3_teoria_tabla1.py/.json, s4_coulomb_transfer.py/.json. Ninguna figura nueva es imprescindible.
