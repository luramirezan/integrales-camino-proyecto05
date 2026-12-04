# Contexto común para los agentes de verificación

Proyecto 05 (curso de Investigación Teórica, U. Nacional de Colombia): umbral de ligadura del potencial de Yukawa
V = -e^{-δ r}/r (ħ=m=g=1), con integral de camino (acción de pares de Coulomb, matriz de transferencia) y solucionador radial.

Otro grupo envió una crítica a nuestro artículo de 6 páginas. Hay que decidir, punto por punto y con evidencia propia
(recalculando cuando haga falta), si tienen razón, razón parcial o no. No confíes en ninguno de los dos textos: verifica.

## Archivos
- Crítica (texto): /home/claude/work/critica.txt (PDF: /home/claude/work/critica.pdf, 11 págs.). Puntos M1–M8 y C1–C10.
- Artículo entregado (LaTeX, NO modificar): /home/claude/work/articulo_6p_entregado.tex
- Anexo IA entregado: /home/claude/work/anexo_metodologia_ia.tex
- Enunciado del curso: /mnt/project-files/enunciado/guia_texto.txt (Proyecto 05, líneas ~112–122)
- Cálculos detrás del artículo (código, JSON con todos los dígitos, LEEME):
  - /mnt/project-files/articulo_final_v2/calculos/cruce_l/   (cruce generalizado ℓ≥1, 2s, disparo, leyes de la Tabla 3)
  - /mnt/project-files/articulo_final_v2/calculos/camino_l/  (integral de camino para 2p y 2s, prueba de artefacto onda p)
  - /mnt/project-files/articulo_final_v2/articulo/ (versión larga del artículo, revisiones previas, figuras_codigo)
  - /mnt/project-files/fase4/extensiones/ (E2 cruce de cajas 1s, E3 perfiles, E4 extensión según ℓ, auditoría Gemini, bibliografía)
  - /mnt/project-files/fase1/, fase2/, fase3/, entrega_fase4/ (bitácoras), y el repo clonado en /home/claude/repo (fases 1–3; código de radial, pares, transferencia).
- Python 3 con numpy, scipy, mpmath y matplotlib instalados. pdflatex instalado.

## Reglas
- /mnt/project-files/ es un montaje de red compartido: SOLO LECTURA para ti. No escribas ni borres nada ahí. No busques recursivamente en todo /mnt/project-files/ (usa rutas concretas, con barra final en directorios).
- Escribe tus scripts, salidas y figuras en tu carpeta propia /home/claude/work/<tu_carpeta>/ (te la indica el encargo). Cada cifra que reportes debe salir de un script tuyo que la imprima o la guarde en JSON.
- Escribe en español.
- No edites el artículo; propón texto. El artículo debe seguir cabiendo en 6 páginas, así que las correcciones propuestas deben ser cortas (una o dos frases, o una fila de tabla) y decir qué se puede recortar a cambio si añaden espacio.

## Formato del informe final (tu último mensaje, y también en /home/claude/work/<tu_carpeta>/informe.md)
Para cada punto asignado:
1. Veredicto: TIENEN RAZÓN / RAZÓN PARCIAL / NO TIENEN RAZÓN.
2. Evidencia: qué calculaste o leíste (ruta del script y cifras clave).
3. Corrección propuesta al artículo (texto LaTeX listo para pegar, y dónde va) o "ninguna".
4. Frase para la respuesta a los revisores (2–4 frases, tono cordial y preciso; reconocer cuando tienen razón, rebatir con cifras cuando no).
Al final, lista de archivos producidos (figuras, tablas) que deban entrar al artículo.
