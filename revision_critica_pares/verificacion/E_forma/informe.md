# Informe E_forma (M7, M8, C2, C3, C8, C9, C10, tabla de cumplimiento)

Scripts: contar_controles.py -> conteo_controles.json; resumen_conteo.py -> conteos_forma.json; comparacion_umbrales.json; resumen_nuevo.tex.

## M7 — RAZÓN PARCIAL
(a) Recuento propio de las 8 tablas: 471 = 395 + 49 + 27 (cuadra; K11b de E2 es informativo y no cuenta).
| Bloque | n | pasan | no | otros | Por qué fallan | ¿Afecta conclusión? |
|---|---|---|---|---|---|---|
| Fases 2–3 | 40 | 28 | 3 | 9 | Trotter en cajas que tocan la pared (vuelve a 1.98–1.99 con R+β√ε); F½ = 1 a 1e-10 (redondeo); orden no medible en δ=0.2 | No |
| E1 contexto | 12 | 9 | 3 | 0 | Rogers 0.83991 vs 0.8399039 (redondeo de Rogers); malla de caja; criterio mal planteado (Tulin) | No |
| E2 cruce s | 31 | 27 | 4 | 0 | Trotter 75 % de celdas (pared/ε=0.2); interpolación 4.6e-7 en ⟨r⟩/R; colapso evaluado a δ fijo | No |
| E3 perfiles | 32 | 29 | 2 | 1 | ajuste cúbico de κ(δ) en ECSC; truncación de desfasajes | No |
| E4 según ℓ | 129 | 105 | 16 | 8 | error absoluto FD cerca del umbral, suelo de redondeo, H-F centrada, tabla U₁, pared en δ=0.219 | No |
| E5 Feynman–Kac | 43 | 34 | 4 | 5 | perfil φ, pendiente preasintótica de varianza (2), puente con 3 nodos | No (fuera del artículo) |
| Cruce ℓ, disparo | 113 | 111 | 2 | 0 | exponente 3d-Y 7.85 en doble precisión (pasa en precisión arbitraria); nodo espurio en 3/210 celdas | No (ya discutido) |
| Cruce ℓ, camino | 71 | 52 | 15 | 4 | corte de banda (+4.9e-11), orden en h = 0.98 (pared −h/2), β a ε=0.2, autovalores −1e-12, artefacto con cruce crudo y par 25/50 | Sí, matiz: conclusión 5 |
Hallazgos propios: (i) el cruce crudo 50/100 acierta 7/8 (control 70 no pasa); el "8 de 8" usa una barra añadida por el revisor *después*; (ii) en camino_l los 71 umbrales se escribieron después de ver los datos, y en cruce_l 48/113 tolerancias son "después" → 119 controles con criterio posterior, lo que contradice el anexo ("cada control se escribía con su tolerancia antes"). La versión larga (articulo_final_v2, tabla tab:controles y lista de causas) sí tenía todo esto; se perdió en el recorte.
(b) IA: hecho, pero no en el artículo. Ver frase en el mensaje final.
(c) HEAD main = 16d2c4183cbbe4f86d91d7bd579c83ed5b22f384 (10-11-2026, solo fases 1–3); sin etiquetas. Fase 4 está en PR #1 (3ad2a1f) y el artículo en PR #2 (1d3adbe), sin fusionar. camino_l/ y cruce_l/ no están en ninguna rama.
# E_forma: M7, M8, C2, C3, C8–C10 y la tabla de cumplimiento

La mayoría de los puntos son justos respecto al artículo de 6 páginas, pero no respecto a todo lo entregado. Lo que el enunciado pide está casi todo en las bitácoras y presentaciones; lo que falta es citarlo. Hay dos hallazgos nuevos que van contra nosotros, ambos en M7(a). Archivos en /home/claude/work/E_forma/ (informe.md, conteo_controles.json, comparacion_umbrales.json, resumen_nuevo.tex, conteos_forma.json).

## M7 — RAZÓN PARCIAL

**(a) Controles.** `contar_controles.py` recuenta las 8 tablas y da 471 = 395 + 49 + 27; el total cuadra. La tabla completa por bloque, con las causas, está en informe.md.

| Bloque | n / pasan / no / otros | ¿Afecta una conclusión? |
|---|---|---|
| Fases 2–3 | 40/28/3/9 | No |
| E1 contexto | 12/9/3/0 | No |
| E2 cruce s | 31/27/4/0 | No |
| E3 perfiles | 32/29/2/1 | No |
| E4 según ℓ | 129/105/16/8 | No |
| E5 Feynman–Kac | 43/34/4/5 | No |
| Cruce ℓ, disparo | 113/111/2/0 | No |
| Cruce ℓ, camino | 71/52/15/4 | Sí: matiza la conclusión 5 |

Hallazgos nuevos:
- **Prueba de artefacto en onda p.** El cruce crudo del par 50/100 acierta 7 de 8 (control 70 de camino_l: no pasa). El «8 de 8» del artículo usa una barra que el revisor añadió después de ver los datos.
- **Criterios fijados después.** Los 71 umbrales de camino_l y 48 de las 113 tolerancias de cruce_l se escribieron después de ver los resultados: 119 controles en total. El anexo dice que cada tolerancia se escribía antes; eso es falso para esos 119.
- La versión larga (articulo_final_v2, tab:controles) sí traía la tabla, las causas y esta salvedad; se perdió al recortar a 6 páginas.

**Corrección propuesta (§3.6).** Sustituir «(lista en el repositorio)» por:
> «(por bloque: 28/40, 9/12, 27/31, 29/32, 105/129, 34/43, 111/113 y 52/71; los fallos son la pared sin imagen, el redondeo y criterios mal planteados, y ninguno cambia una conclusión; en la integral de camino para $\ell\ge1$ los umbrales se fijaron después de ver los datos).»

En el anexo, añadir «salvo en los cálculos del cruce generalizado».

**(b) IA.** Frase citable:
> En la Fase 1 se pidió a Claude una lista de límites físicos (19 ítems, fase1/secciones/07_limites_fisicos.md) y se verificó cada uno con un script. Quedaron 14 confirmados, 3 precisados (c=0.741 y no 0.75; ⟨r⟩≃1/2κ solo asintótica; el término $a^2$ del suavizado) y uno corregido (L13: sin la longitud de dispersión, $E_0R^2\to\pi^2/2$ declara falsos «no ligados»). En la Fase 3, Gemini 3.1 Pro auditó los autovalores cercanos a cero (fase3/auditoria_gemini) con 7 hallazgos: seis se refutaron calculando (sesgo de malla hacia arriba, conteo de Sturm, $R_c\to a_s=2203.8$), y el séptimo, válido, obligó a calcular la integral de camino en R=6400 y 12800 (controles B4–B5).

**(c) Repositorio.**
- `main` = 16d2c4183cbbe4f86d91d7bd579c83ed5b22f384 (10-11-2026), solo con las fases 1–3 y sin etiquetas.
- La Fase 4 está en el PR #1 (3ad2a1f) y el artículo en el PR #2 (1d3adbe); ninguno está fusionado.
- camino_l/ y cruce_l/ no están en ninguna rama.
- Hay que fusionar, subir esas carpetas, etiquetar (`v1.0-articulo`) y citar el hash.

## M8 — RAZÓN PARCIAL

**(a) Literatura de finite-size scaling.** Las dos referencias existen.
- Serra y Kais, «Data collapse for the Schrödinger equation», Chem. Phys. Lett. 319, 273–277 (2000). El DOI 10.1016/S0009-2614(00)00139-1 lo deduje del PII; no está comprobado. Usa colapso de datos con el tamaño de la base N, **no** cruces.
- Moy, Carignano y Kais, «Finite Element Method for Finite-Size Scaling in Quantum Mechanics», J. Phys. Chem. A 112, 5448–5452 (2008), doi:10.1021/jp800346z. **Sí** usa cruces de curvas Γ, con N = número de elementos finitos.
- Serra, Neirotti y Kais 1998 (nuestra [8]) también usa cruces, con la base como tamaño. El artículo solo la cita por los exponentes.
- Conclusión: el criterio de cruce existe; lo nuevo se reduce a pared dura espacial, punto fijo y=1/4 con coeficientes del rango efectivo, y la variable Y para ℓ≥1. Sus λc coinciden con nuestros 1/δc a menos de 1e-6 en términos relativos (`comparacion_umbrales.json`).

**(b) Pared esférica.** La fuente original es Carlson, Pandharipande y Wiringa, Nucl. Phys. A 424, 47 (1984). La verifiqué como cita original en Lu, Lähde, Lee y Meißner, Phys. Lett. B 760, 309 (2016), doi:10.1016/j.physletb.2016.06.081. Borasoy 2007 no la cita. No encontré el DOI del artículo de 1984.

**(c) Referencias completas:**
- Jost, R. y Pais, A. (1951), Phys. Rev. 82, 840–851, doi:10.1103/PhysRev.82.840.
- Harris, G. M. (1962), «Attractive two-body interactions in partially ionized plasmas», Phys. Rev. 125, 1131–1140, doi:10.1103/PhysRev.125.1131.
- Garavelli, S. L. y Oliveira, F. A. (1991), «Analytical solution for a Yukawa-type potential», Phys. Rev. Lett. 66, 1310–1313, doi:10.1103/PhysRevLett.66.1310.
- [9] (serra28.pdf): pozo cuadrado con ℓ=1, radio de corte, condición de Siegert y cruces Γ(R₁,R₂). No encontré que se publicara en revista. La reseña Kais y Serra, Adv. Chem. Phys. 125 (2003), tiene una sección de FSS espacial (no leí el texto completo). Recomiendo citarla junto a [9] o en su lugar.

**(d) Umbrales.** Roy (arXiv:1904.11166), que cita a Díaz, Fernández y Castro, J. Phys. A 24, 2061 (1991), da 0.310209, 0.220216806 y 0.091345120. Coincidimos en todas las cifras citadas (diferencias de 2.8e-7 y menores de 1e-9, todas por redondeo). Bunker, Atoms 14, 18 (2026), doi:10.3390/atoms14030018, da 0.310209… Rogers da 1.190607 (vía Edwards 2017), 5e-6 por debajo. Los valores de Rogers para 2s, 2p y 3d no los pude leer. Propuesta: «coinciden con Díaz et al. (1991) en todas sus cifras».

**(e) «Propias».** La crítica es justa. La prueba $e^{-r/b}$ es la de Harris (1962) y Edwards (ec. 4.3). El Ritz da 1.19055, peor que Gomes (1.19061074). Cambiar «propias» por «reproducidas» y usar Gomes como cota inferior.

## C2 — TIENEN RAZÓN

Todas las colisiones existen en el .tex. Sustituciones:
- Unidad de longitud $a\to a_0$; además, $1/a\to1/a_s$ en todo el texto (hoy conviven $a$ y $a_s$ para la longitud de dispersión).
- «$u=rR(r)$» → «$u=r\psi(r)$».
- Métodos «A/B» → «E/X» (receta en $E$ / en el cruce).
- $\gamma_Y\to g_Y$ (la notación de cruce_l).
- $Y\to w$.
- Borrar $s=2^{2\ell+1}$ y escribir $2^{2\ell+1}$ directamente.

## C3 — TIENEN RAZÓN

«Espacio libre» aparece 3 veces. En §2.3 y §3.1, cambiarlo por «volumen infinito»; en §2.2 se queda.

## C8 — TIENEN RAZÓN

El resumen tiene unas 348 palabras y 15–25 cifras. Además, «se reportan los controles» promete algo que el cuerpo no tiene. Propuesta de unas 160 palabras con 4 cifras (resumen_nuevo.tex):

> Estudiamos el apantallamiento crítico $\dc$ del potencial de Yukawa, $V=-g\,e^{-\mu r}/r$, en función de $\delta=\mu\hb^2/(mg)$. Su valor para el estado fundamental ya se conoce con muchas cifras; la pregunta aquí es otra: cómo decidir, con un cálculo en caja finita, si un estado casi sin ligar existe o es un artefacto de la caja. Calculamos la energía y el radio medio con un solucionador radial y con una integral de camino en tiempo imaginario con acción de pares de Coulomb, evaluada como matriz de transferencia, y validamos ambos con los casos exactos de Coulomb y Hulthén. Para pares de cajas $(R,2R)$, las curvas de $y=2R^2E_0/\pi^2$ frente a $\delta$ se cruzan en un punto que tiende a $\dc$ como $R^{-2}$, con el coeficiente que da el desarrollo de rango efectivo. Este cruce clasifica $\delta=1.19$ como ligado con cajas en las que la energía todavía es positiva. Extendemos el criterio a momento angular no nulo y a estados excitados, y señalamos sus limitaciones.

## C9 — TIENEN RAZÓN

Nuevo punto 6 de las conclusiones:
> \item Limitaciones: el intervalo~\eqref{eq:intervalo} es una estimación por ajuste, no una cota rigurosa; la ley~\eqref{eq:ley} usa constantes calculadas en $\dc$, así que solo las variantes sin constantes son pruebas ciegas; la integral de camino cubre solo $\ell\le1$ y el 2s, y la discrepancia con Edwards et al.\ sigue sin causa.

## C10 — TIENEN RAZÓN

- En §2.1, añadir «($m$: masa reducida en un problema de dos cuerpos)».
- En §3.1, escribir: «Coulomb a $|\Delta E_0|=\ee{2.2}{-7}$ ($\epsilon=0.05$, $h\to0$; $W\equiv0$) y Hulthén ($\delta=0.2$) a $\ee{5}{-9}$ ($h=0.04,0.02$; $\epsilon\to0$), ambos absolutos». Las cifras salen de los controles A1 y B8 de fase2/15_tabla_controles.

## Tabla de cumplimiento (§3)

Casi todos los «No cumple» y «Parcial» son justos respecto al artículo, pero no respecto a lo que entregamos:
- **Lista de límites físicos pedida a la IA (F1) y auditoría de autovalores cercanos a cero (F3):** injustos para el proyecto; ambas se hicieron (ver M7b). Justos para el artículo: hay que citarlas en una frase.
- **Comparación en un punto fuertemente ligado (F2):** injusto. La presentación de la Fase 2 (lámina 7) y fase2/figuras/18_primer_grafico.png comparan radial, matriz de transferencia y PIGS en δ=0.2.
- **Curvas de energía y extensión (entregable) y extensión espacial (F4):** existen en fase3/figuras/23_barrido_delta.png ($E_0(\delta)$, ⟨r⟩(δ) con los dos métodos y κ frente a Δ). En el artículo es un «No cumple» justo; hay que reinsertar esa figura (M1).
- **Criterio de estado ligado (F1):** parcial justo. Basta enunciar el criterio de nodos y longitud de dispersión a energía cero.
- **Solucionador radial (F2):** parcial justo; está documentado en fase2/secciones/10.
- **Convergencia temporal (F3):** parcial justo; la figura fase3/23_convergencia.png existe.
- **Cota del umbral (F4 y entregable):** parcial justo (M2).
- **Ampliación con otro perfil o criterio variacional:** injusto para el proyecto (E3 tiene 32 controles con ECSC, Hulthén y H estático) y justo para el artículo.
- **Segunda presentación, prueba de caja:** se cumplió como entregable (Fase 3, lámina 9). Lo discutible es el rigor (M3 y M5).

## Respuesta a los revisores (borrador)

> Tienen razón en que el artículo no documenta los controles fallidos ni la auditoría con IA. Ambas existen (19 límites físicos verificados en la Fase 1 y 7 hallazgos de Gemini en la Fase 3) y ahora se resumen. Comprobamos los totales (471/395/49/27) y reconocemos que 119 tolerancias se fijaron después de ver los datos. El repositorio se etiqueta con un commit citado.

Para M8: «Agradecemos las referencias. Moy et al. y Serra et al. ya usan cruces de curvas con el tamaño de la base; acotamos la novedad a la pared espacial con coeficientes de rango efectivo. Añadimos Carlson et al. 1984, Jost–Pais, Harris y Garavelli–Oliveira, y la comparación con Díaz et al. 1991.»

No hay figuras nuevas propias. Para el artículo se recomienda reinsertar fase3/figuras/23_barrido_delta.png.
