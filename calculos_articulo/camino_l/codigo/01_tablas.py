"""01_tablas.py -- tablas de la accion de pares de Coulomb en la onda p (U_1) para eps = 0.2, 0.1, 0.05, generadas con
pares_l.tabla_richardson_l de E4 pero con la cache redirigida a resultados/tablas/ de esta carpeta.
Controles: (T5) ningun elemento rho_l <= 0 en la red (peso positivo); (TC) las tablas nuevas coinciden bit a bit
con las de la cache de E4 (solo lectura) si esta existe; (T0) las tablas l = 0 de la Fase 2 se leen de su cache.
Salida: resultados/01_tablas.json
"""
import os, time
import numpy as np
import clcomun as c

T0 = time.time()
c.Tee("01_tablas")
out = dict(script="01_tablas.py", fecha=c.ahora(), cache=c.pl.DIR_CACHE, eps={})
dir_e4 = os.path.join(c.E4, "resultados", "tablas")
for eps in c.EPSS:
    t = time.time()
    tb = c.tabla_l1(eps)
    res = dict(nt=tb.nt, nb=tb.nb, banda=tb.banda, n_no_positivos=list(tb.info["n_no_positivos"]),
               de_cache=list(tb.info["cache"]), t=time.time() - t)
    difs = []
    for h in (0.01, 0.005):
        fn = os.path.basename(c.pl._nombre(1, eps, h, c.pl.RB_DEF, c.pl.RTAB_DEF, c.pares.banda_def(eps)))
        f4 = os.path.join(dir_e4, fn)
        if os.path.exists(f4):
            a, b = np.load(f4)["Ub"], np.load(os.path.join(c.pl.DIR_CACHE, fn))["Ub"]
            ok = np.isfinite(a) & np.isfinite(b)
            difs.append(float(np.abs(a[ok] - b[ok]).max()))
    res["dif_max_con_cache_E4"] = max(difs) if difs else None
    t0 = c.comun3.tabla(eps)
    res["l0_nt"] = t0.nt
    out["eps"][f"{eps:g}"] = res
    print(f"eps={eps}: nt={tb.nt} nb={tb.nb} no positivos={res['n_no_positivos']} "
          f"dif con E4={res['dif_max_con_cache_E4']} t={res['t']:.0f}s")
out["T5_pasa"] = all(sum(v["n_no_positivos"]) == 0 for v in out["eps"].values())
out["TC_pasa"] = all(v["dif_max_con_cache_E4"] is not None and v["dif_max_con_cache_E4"] < 1e-12
                     for v in out["eps"].values())
out["t_total"] = time.time() - T0
c.guardar("01_tablas", out)
print("T5 (peso positivo) pasa:", out["T5_pasa"], " TC (igual a E4) pasa:", out["TC_pasa"], f" t={out['t_total']:.0f}s")
