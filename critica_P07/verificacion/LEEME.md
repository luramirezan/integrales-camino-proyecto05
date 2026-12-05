# Verificación de las cifras de la revisión crítica del Proyecto 07

Código del equipo P05 para recalcular las cifras propias de la revisión crítica del artículo del P07 (partícula libre en la esfera). Se escribió sin importar ni copiar el código del P07; ese código solo se consultó para ver qué rama de Δφ usa cada tabla (M1).

Requisitos: Python 3 con `numpy`, `scipy` y `matplotlib`. Cada script se ejecuta desde esta carpeta (`python3 v1_M1.py`, etc.) y su salida está guardada en `salida_*.txt`.

| Script | Qué comprueba | Sección de la crítica |
|---|---|---|
| `nucleoA.py` | Núcleo A por sectores m, en rama principal (forma cerrada con la función de Faddeeva) y en suma de imágenes; Nyström con Gauss–Legendre compuesto, paneles de ancho √η refinados en los polos | módulo común |
| `v1_M1.py` | E₀ᴬ, E₁₀, E₂₀ y la apertura ℓ = 1 en η = 0.1, 0.01 y 10⁻⁴, en las dos ramas | M1, Tabla R2 |
| `v2_M3.py` | E₀ᴬ desde η = 10⁻² hasta 10⁻⁶ en las dos ramas (tarda unos 15 min) | M3 |
| `v3_varios.py` | Capa polar (límite η → 0); núcleos geodésico, de DeWitt y B por Funk–Hecke; rotor exacto y con el espectro de A; Z del CO; H_sim − H_LB por diferencias finitas; extensiones en m = 0 | M1, M3, M5, M6, M7 |
| `v4_negativos.py` | Autovalores negativos de T_A a η = 10⁻³ | M7 |
| `v5_ajuste.py` | Exponente local, coeficiente a y ajustes η ln η frente a η^{1/√2} + η | M3 |
| `v6_extra.py` | Núcleo cuerda en S¹ y S³; N_A(0) a η finito; extrapolación lineal; estado base con el prefactor canónico | §2, M3, M7, Tabla R2 |
| `v7_figuras.py` | Figuras R1 y R2 de la crítica | M1, M3 |

No se recalcularon: E₀ᴬ en η = 10⁻⁷, la convergencia en nodos, la pendiente de V_ef ni el detalle de cada una de las 27 comprobaciones del informe completo.
