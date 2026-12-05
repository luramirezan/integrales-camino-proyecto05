import numpy as np
from nucleoA import matriz
eta = 1e-3; mn = 1.0
for m in range(0, 80):
    for rama in ("imagenes",):
        lam = np.linalg.eigvalsh(matriz(eta, m, rama).toarray())
        mn = min(mn, lam.min())
print(f"T_A (imágenes), eta=1e-3, m=0..79: autovalor mínimo = {mn:.4f}")
