"""delta=1.19: E0, <r>/R y F_{1/2} exactos (disparo) en cajas R=50..25600. Salida delta119_cajas.json"""
import json, warnings
import numpy as np
from multiprocessing import Pool
import solver_disparo as s
D = 1.19


def uno(R):
    warnings.simplefilter("ignore")
    El = s.libre(D)[0]
    E, r = s.caja(D, R, El)
    rm, F = s.caja_completa(D, R, E)
    return dict(R=R, E=E, r_sobre_R=rm / R, F12=F, r_check=r)


if __name__ == "__main__":
    Rs = list(np.geomspace(40, 30000, 40)) + [50, 100, 200, 400, 800, 1600, 3200, 6400, 12800, 25600]
    with Pool(4) as p:
        out = sorted(p.map(uno, sorted(Rs)), key=lambda f: f["R"])
    for f in out:
        if f["R"] in (50, 1600, 3200, 6400, 12800, 25600):
            print(f)
    json.dump(out, open("delta119_cajas.json", "w"), indent=1)
