import numpy as np, time, json
from nucleoA import energias
etas = [1e-2, 3e-3, 1e-3, 3e-4, 1e-4, 3e-5, 1e-5, 3e-6, 1e-6]
res = {}
for rama in ["principal", "imagenes"]:
    res[rama] = []
    for eta in etas:
        t = time.time(); e = energias(eta, 0, rama, k=1, corte=10.0)[0]
        res[rama].append(e); print(rama, eta, f"{e:.7f}", f"{time.time()-t:.0f}s", flush=True)
json.dump({"etas": etas, **res}, open("v2_M3.json", "w"))
