"""04_cruces_camino.py -- cruces delta*(R, 2R) con la INTEGRAL DE CAMINO (matriz de transferencia), sin interpolar en
delta: para cada (h, eps) se busca por el metodo de la secante la raiz de
    D(delta) = X(delta, R) - X(delta, 2R),   X = y = 2R^2E/pi^2  o  Y = 2R^3E/(3A^2),
con E el autovalor de la transferencia (2p: el mayor de la onda p; 2s: el SEGUNDO de la onda s). Los seis cruces crudos
(h = 0.04, 0.02; eps = 0.2, 0.1, 0.05) se combinan con la receta de la Fase 3 (Richardson h^4, ley eps^2):
  receta F3:      barra = malla + Trotter + |pared|; la pared (cruce del disparo con las cajas R + BETA sqrt(eps),
                  extrapolado igual) solo entra en la barra (decision 5 de la Fase 2).
  pared corrida:  a cada cruce crudo se le resta el corrimiento del cruce del disparo cuando las dos cajas se llevan
                  a R_ef = R + BETA sqrt(eps) - h/2 (clcomun.R_ef); barra = malla + Trotter de lo que queda.
Uso: python 04_cruces_camino.py 2p y 25 50 100     (incremental, un proceso, < 9 min)
Salida: resultados/04_cruces_<estado>_<var>.json
"""
import math, sys, time
import clcomun as c

FUN = {"y": c.y_de, "Y": c.Y_de}


def secante(D, x0, x1, tol, itmax=8):
    f0, f1 = D(x0), D(x1)
    n = 2
    while n < itmax:
        if f1 == f0:
            break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0, x1 = x1, f1, x2
        f1 = D(x1); n += 1
        if abs(x1 - x0) < tol:
            break
    return x1, f1, n, abs(x1 - x0)


def cruce_disparo(estado, var, R, Ra, Rb, d0, escala):
    """Cruce por disparo con cajas reales Ra y Rb pero X calculado con los radios nominales R y 2R."""
    l, nivel = c.ESTADOS[estado]["l"], c.ESTADOS[estado]["nivel"]
    f = FUN[var]
    D = lambda d: f(c.disparo_caja(l, d, Ra, nivel), R) - f(c.disparo_caja(l, d, Rb, nivel), 2 * R)
    return secante(D, d0, d0 + 0.05 * escala, 1e-14 + 1e-9 * escala, itmax=12)[0]


def cruce_tr(estado, var, R, h, eps, d0, escala):
    l, nivel = c.ESTADOS[estado]["l"], c.ESTADOS[estado]["nivel"]
    f = FUN[var]
    mem = {}

    def D(d):
        Es = []
        for RR in (R, 2 * R):
            Eg = mem.get(RR)
            if Eg is None:
                Eg = c.disparo_caja(l, d, RR, nivel)
            r = c.E_tr(l, nivel, d, RR, h, eps, Eg)
            mem[RR] = r["E"]
            Es.append(r["E"])
        return f(Es[0], R) - f(Es[1], 2 * R)
    x, fx, n, paso = secante(D, d0, d0 + 0.05 * escala, 1e-14 + 1e-9 * escala)
    return dict(cruce=x, D_final=fx, evaluaciones=n, ultimo_paso=paso, valor=f(mem[R], R))


if __name__ == "__main__":
    estado, var = sys.argv[1], sys.argv[2]
    Rs = [int(x) for x in sys.argv[3:]]
    nombre = f"04_cruces_{estado}_{var}"
    c.Tee(nombre, "a")
    ref = {x["R"]: x for x in c.cargar("02_disparo_cruces")["cruces"][f"{estado}_{var}"]}
    out = c.cargar(nombre) if c.existe(nombre) else dict(script="04_cruces_camino.py", estado=estado, var=var,
                                                         delta_c=c.DC[estado], pares={})
    for R in Rs:
        if str(R) in out["pares"]:
            continue
        t0 = time.time()
        ds = ref[R]["cruce"]
        esc = abs(ds - c.DC[estado])
        crudo, X = {}, {}
        for h in c.HS:
            for e in c.EPSS:
                r = cruce_tr(estado, var, R, h, e, ds, esc)
                crudo[f"h{h:g}_eps{e:g}"] = r
                X[(h, e)] = r["cruce"]
        cb = c.combinar(X)
        b = c.BETA
        pared = {e: cruce_disparo(estado, var, R, R + b * math.sqrt(e), 2 * R + b * math.sqrt(e), ds, esc) - ds
                 for e in c.EPSS}
        pared_ext = c.ext_eps(pared[0.1], pared[0.05])
        pared_h = {(h, e): cruce_disparo(estado, var, R, c.R_ef(R, h, e), c.R_ef(2 * R, h, e), ds, esc) - ds
                   for h in c.HS for e in c.EPSS}
        cc = c.combinar({k: X[k] - pared_h[k] for k in X})
        err = cb["err_malla"] + cb["err_trotter"] + abs(pared_ext)
        errc = cc["err_malla"] + cc["err_trotter"]
        out["pares"][str(R)] = dict(
            R=R, disparo=ds, dif_disparo_dc=ds - c.DC[estado],
            receta=dict(cruce=cb["mejor"], err=err, err_malla=cb["err_malla"], err_trotter=cb["err_trotter"],
                        pared_ext=pared_ext, orden_trotter=cb["orden_trotter"], hRich=cb["hRich"],
                        dif_disparo=cb["mejor"] - ds, compatible=bool(abs(cb["mejor"] - ds) <= 2 * err)),
            corrida=dict(cruce=cc["mejor"], err=errc, err_malla=cc["err_malla"], err_trotter=cc["err_trotter"],
                         orden_trotter=cc["orden_trotter"], hRich=cc["hRich"], dif_disparo=cc["mejor"] - ds,
                         compatible=bool(abs(cc["mejor"] - ds) <= 2 * errc)),
            pared={f"{e:g}": v for e, v in pared.items()},
            pared_h={f"h{h:g}_eps{e:g}": v for (h, e), v in pared_h.items()},
            crudo=crudo, t=time.time() - t0)
        p = out["pares"][str(R)]
        out["fecha"] = c.ahora()
        c.guardar(nombre, out)
        print(f"{estado} {var} ({R},{2 * R}): disparo {ds - c.DC[estado]:+.6e} | receta F3 "
              f"{cb['mejor'] - c.DC[estado]:+.6e} +- {err:.1e} (dif {p['receta']['dif_disparo']:+.1e}, pTrot "
              f"{cb['orden_trotter']:.2f}) | pared corrida {cc['mejor'] - c.DC[estado]:+.6e} +- {errc:.1e} "
              f"(dif {p['corrida']['dif_disparo']:+.1e}, pTrot {cc['orden_trotter']:.2f})  t={p['t']:.0f}s", flush=True)
