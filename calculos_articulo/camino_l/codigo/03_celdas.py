"""03_celdas.py -- integral de camino (matriz de transferencia con accion de pares) en una rejilla de delta alrededor
del umbral, para el estado 2p (nivel mas bajo de la onda p) o 2s (SEGUNDO autovalor de la onda s), con la receta
completa de la Fase 3 (clcomun.celda): h = 0.04 y 0.02 (Richardson h^4), eps = 0.2, 0.1, 0.05 (ley eps^2),
barra = malla + Trotter + |pared|. Referencia de cada celda: disparo sin malla en la misma caja.
Uso: python 03_celdas.py 2p 25 50 100      (incremental: solo calcula lo que falta; un proceso; < 9 min por llamada)
Rejillas fijadas antes de correr (desplazamientos respecto de delta_c):
"""
import sys, time
import clcomun as c

OFF = {"2p": (-3e-3, -2e-3, -1e-3, -5e-4, -2e-4, -1e-4, -5e-5, -2e-5, -1e-5, 0.0, 1e-5, 2e-5, 5e-5, 1e-4, 2e-4, 5e-4,
              1e-3, 2e-3, 3e-3),
       "2s": (-4e-3, -2e-3, -1e-3, -5e-4, -2e-4, -1e-4, -5e-5, -2e-5, 0.0, 2e-5, 5e-5, 1e-4, 2e-4, 5e-4, 1e-3, 2e-3,
              4e-3, 6e-3)}
if __name__ == "__main__":
    estado = sys.argv[1]
    Rs = [int(x) for x in sys.argv[2:]]
    TMAX = 480.0
    c.Tee(f"03_celdas_{estado}", "a")
    T0 = time.time()
    for R in Rs:
        nombre = f"03_celdas_{estado}_R{R}"
        out = c.cargar(nombre) if c.existe(nombre) else dict(script="03_celdas.py", estado=estado, R=R,
                                                             delta_c=c.DC[estado], celdas={}, tiempo_s=0.0)
        t = time.time()
        for off in OFF[estado]:
            k = f"{off:g}"
            if k in out["celdas"] or time.time() - T0 > TMAX:
                continue
            out["celdas"][k] = c.celda(estado, c.DC[estado] + off, R)
            out["fecha"] = c.ahora()
            out["tiempo_s"] += time.time() - t; t = time.time()
            c.guardar(nombre, out)
        faltan = sum(f"{o:g}" not in out["celdas"] for o in OFF[estado])
        print(f"{estado} R={R}: faltan {faltan} celdas; tiempo acumulado {out['tiempo_s']:.0f} s", flush=True)
