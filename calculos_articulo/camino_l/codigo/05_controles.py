"""05_controles.py -- controles de la integral de camino fuera del estado base. Uso: python 05_controles.py K1 K3 ...
(incremental: cada bloque se guarda en resultados/05_controles.json).

K1  Pared y malla: en el umbral 2p (R = 50, eps = 0.1) la energia de la transferencia es de orden 1 en h (no 4),
    porque la suma de Nystrom termina en el ultimo nodo: la pared efectiva esta en R + BETA sqrt(eps) - h/2.
    Se mide el orden en h (h = 0.08, 0.04, 0.02, 0.01) y los coeficientes del corrimiento (esperados -1/2 y BETA).
K2  Lo mismo para el segundo autovalor de la onda s (umbral 2s, R = 50).
K3  2s: diagonalizacion DENSA completa de T (R = 50; h = 0.04 y 0.02; eps = 0.1): el autovalor usado es el SEGUNDO
    del espectro, T es simetrica y de elementos >= 0, el primer autovector es de signo constante (Perron) y el
    segundo tiene exactamente un nodo y es ortogonal al primero.
K4  2s por PROYECCION en tiempo imaginario con peso positivo: iteracion de subespacio (bloque de 3 funciones de
    prueba, T aplicado M veces con reortogonalizacion) y Rayleigh-Ritz; E1(tau) converge al autovalor de K3.
K5  Sesgo de las tablas de la accion de pares: se repite una celda con tablas mas finas (h_tab = 0.005, 0.0025) para
    l = 1 (2p) y l = 0 (2s); el cambio de E se traduce a delta (2p: dE/S; 2s: con la pendiente numerica).
K6  Cuarto paso temporal eps = 0.025 (no usado en la receta): E y el cruce (25, 50) de Y para 2p con h = 0.04, 0.02,
    para comprobar la ley eps^2 una vez descontada la pared.
"""
import importlib, math, sys, time
import numpy as np
import clcomun as c

cr = importlib.import_module("04_cruces_camino")
NOMBRE = "05_controles"
out = c.cargar(NOMBRE) if c.existe(NOMBRE) else dict(script="05_controles.py")
c.Tee(NOMBRE, "a")
bloques = sys.argv[1:]


def pared_orden(estado, clave):
    l, nivel = c.ESTADOS[estado]["l"], c.ESTADOS[estado]["nivel"]
    d, R = c.DC[estado], 50
    E0 = c.disparo_caja(l, d, R, nivel)
    dEdR = (c.disparo_caja(l, d, R + 0.01, nivel) - c.disparo_caja(l, d, R - 0.01, nivel)) / 0.02
    res = dict(estado=estado, delta=d, R=R, E_disparo=E0, dE_dR=dEdR, eps={})
    hs = (0.08, 0.04, 0.02, 0.01)
    for e in c.EPSS:
        Es = [c.E_tr(l, nivel, d, R, h, e, E0)["E"] for h in hs]
        p = [math.log2(abs(Es[i] - Es[i + 1]) / abs(Es[i + 1] - Es[i + 2])) for i in range(2)]
        coef_h = (Es[2] - Es[3]) / (0.01 * dEdR)                 # dR_ef/dh, esperado -1/2
        E_h0 = 2 * Es[3] - Es[2]                                # extrapolacion lineal h -> 0
        corr_eps = (E_h0 - E0) / dEdR                           # R_ef - R en h -> 0, esperado BETA sqrt(eps)
        res["eps"][f"{e:g}"] = dict(E=Es, orden_h=p, coef_h=coef_h, E_h0=E_h0, corrimiento=corr_eps,
                                    corrimiento_sobre_sqrt_eps=corr_eps / math.sqrt(e))
        print(f"{clave} {estado} eps={e}: orden en h = {p[0]:.3f}, {p[1]:.3f}; dR_ef/dh = {coef_h:+.4f} (esperado -0.5); "
              f"corrimiento(h->0)/sqrt(eps) = {corr_eps / math.sqrt(e):.4f} (BETA = {c.BETA:.4f})", flush=True)
    res["BETA"] = c.BETA
    return res


if "K1" in bloques:
    out["K1"] = pared_orden("2p", "K1"); c.guardar(NOMBRE, out)
if "K2" in bloques:
    out["K2"] = pared_orden("2s", "K2"); c.guardar(NOMBRE, out)

if "K3" in bloques or "K4" in bloques:
    d, R, eps = c.DC["2s"], 50, 0.1
    Eref = c.disparo_caja(0, d, R, 1)
if "K3" in bloques:
    res = dict(delta=d, R=R, eps=eps, E_disparo=Eref, h={})
    for h in (0.04, 0.02):
        T, r = c.T_onda(0, d, R, h, eps)
        A = T.toarray()
        w, v = np.linalg.eigh(A)
        w, v = w[::-1], v[:, ::-1]
        Es = -np.log(w[:4]) / eps
        sel = c.autovalor(T, r, eps, Eref, 1, h, R)
        v0 = v[:, 0] * np.sign(v[:, 0].sum())
        res["h"][f"{h:g}"] = dict(
            N=len(r), E_primeros=[float(x) for x in Es], E_usado=sel["E"],
            indice_del_usado=int(np.argmin(np.abs(Es - sel["E"]))), dif_denso=float(sel["E"] - Es[1]),
            asimetria=float(np.abs(A - A.T).max()), min_T=float(A.min()), elementos_negativos=int((A < 0).sum()),
            autovalor_min=float(w[-1]), autovalores_no_positivos=int((w <= 0).sum()),
            perron_min_v0=float(v0.min() / v0.max()), nodos_v1=c._nodos_vec(v[:, 1]), nodos_v2=c._nodos_vec(v[:, 2]),
            ortogonalidad_v0_v1=float(abs(v[:, 0] @ v[:, 1])))
        x = res["h"][f"{h:g}"]
        print(f"K3 h={h}: N={x['N']}, E = {x['E_primeros']}, usado = {x['E_usado']:.10e} (indice {x['indice_del_usado']}, "
              f"dif {x['dif_denso']:+.1e}); min T = {x['min_T']:.1e}, negativos = {x['elementos_negativos']}, "
              f"autovalor minimo = {x['autovalor_min']:.2e}, Perron v0 = {x['perron_min_v0']:.1e}, nodos v1 = "
              f"{x['nodos_v1']}, v2 = {x['nodos_v2']}", flush=True)
    out["K3"] = res; c.guardar(NOMBRE, out)

if "K4" in bloques:
    h = 0.04
    T, r = c.T_onda(0, d, R, h, eps)
    sel = c.autovalor(T, r, eps, Eref, 1, h, R)
    # funciones de prueba positivas o con nodos sencillos (no se usa informacion del autovector)
    Q = np.stack([r * np.exp(-r) * (R - r), np.sin(np.pi * r / R), np.sin(2 * np.pi * r / R)], axis=1)
    Q, _ = np.linalg.qr(Q)
    filas, M, bloque = [], 0, 100
    t0 = time.time()
    for tau_obj in (10, 30, 100, 300, 1000, 3000, 6000, 10000):
        while M * eps < tau_obj - 1e-9:
            for _ in range(bloque):
                Q = T @ Q
            M += bloque
            Q, _ = np.linalg.qr(Q)
        Hs = Q.T @ (T @ Q)
        mu = np.sort(np.linalg.eigvalsh(0.5 * (Hs + Hs.T)))[::-1]
        E = -np.log(mu) / eps
        filas.append(dict(tau=M * eps, M=M, E0=float(E[0]), E1=float(E[1]), dif_E1=float(E[1] - sel["E"])))
        print(f"K4 tau={M * eps:7.0f} (M={M}): E1 = {E[1]:+.10e}, dif con la diagonalizacion = {E[1] - sel['E']:+.2e}",
              flush=True)
    out["K4"] = dict(delta=d, R=R, eps=eps, h=h, E1_diagonalizacion=sel["E"], filas=filas, t=time.time() - t0,
                     brecha_E2_E1_estimada=math.pi**2 / R**2)
    c.guardar(NOMBRE, out)

if "K5" in bloques:
    res = {}
    eps, h, R = 0.1, 0.02, 50
    for estado in ("2p", "2s"):
        l, nivel = c.ESTADOS[estado]["l"], c.ESTADOS[estado]["nivel"]
        d = c.DC[estado]
        t0 = time.time()
        Eref = c.disparo_caja(l, d, R, nivel)
        Ea = c.E_tr(l, nivel, d, R, h, eps, Eref)["E"]
        if l == 1:
            tf = c.pl.tabla_richardson_l(1, eps, h1=0.005, h2=0.0025, cache=False)
            T, r = c.pl.matriz_T_l(R, h, eps, 1, W=c.tr.W_yukawa(d), tabla=tf)
        else:
            tf = c.pares.tabla_richardson(eps, h1=0.005, h2=0.0025, cache=False)
            T, r = c.tr.matriz_T(R, h, eps, W=c.tr.W_yukawa(d), tabla=tf)
        Eb = c.autovalor(T, r, eps, Eref, nivel, h, R)["E"]
        dd = 2e-5
        pend = (c.disparo_caja(l, d + dd, R, nivel) - c.disparo_caja(l, d - dd, R, nivel)) / (2 * dd)
        res[estado] = dict(delta=d, R=R, eps=eps, h=h, E_tabla=Ea, E_tabla_fina=Eb, dE=Eb - Ea, dE_ddelta=pend,
                           d_delta=abs(Eb - Ea) / abs(pend), t=time.time() - t0)
        print(f"K5 {estado}: E(tabla) = {Ea:+.12e}, E(tabla fina) = {Eb:+.12e}, dif = {Eb - Ea:+.2e}; dE/ddelta = "
              f"{pend:.4e} -> |d delta| = {res[estado]['d_delta']:.1e}  ({res[estado]['t']:.0f} s)", flush=True)
        out["K5"] = res; c.guardar(NOMBRE, out)

if "K6" in bloques:
    eps4 = (0.2, 0.1, 0.05, 0.025)
    d, R = c.DC["2p"], 50
    E0 = c.disparo_caja(1, d, R, 0)
    res = dict(delta=d, R=R, E_disparo=E0, energia={}, cruce={})
    for e in eps4:
        f = {}
        for h in c.HS:
            E = c.E_tr(1, 0, d, R, h, e, E0)["E"]
            Ew = c.disparo_caja(1, d, c.R_ef(R, h, e), 0)
            f[f"h{h:g}"] = dict(E=E, E_disparo_Ref=Ew, resto=E - Ew)
        f["resto_hRich"] = (16 * f["h0.02"]["resto"] - f["h0.04"]["resto"]) / 15
        f["crudo_hRich"] = (16 * f["h0.02"]["E"] - f["h0.04"]["E"]) / 15 - E0
        res["energia"][f"{e:g}"] = f
        print(f"K6 energia eps={e}: E - E_disparo(R) = {f['crudo_hRich']:+.3e}; E - E_disparo(R_ef) = {f['resto_hRich']:+.3e}",
              flush=True)
    rr = [res["energia"][f"{e:g}"]["resto_hRich"] for e in eps4]
    res["orden_resto"] = [math.log2(abs(rr[i] / rr[i + 1])) for i in range(3)]
    print("   orden en eps del resto:", [round(x, 3) for x in res["orden_resto"]])
    out["K6"] = res; c.guardar(NOMBRE, out)
    Rp = 25
    ds = [x for x in c.cargar("02_disparo_cruces")["cruces"]["2p_Y"] if x["R"] == Rp][0]["cruce"]
    esc = abs(ds - d)
    for e in eps4:
        f = {}
        for h in c.HS:
            x = cr.cruce_tr("2p", "Y", Rp, h, e, ds, esc)["cruce"]
            w = cr.cruce_disparo("2p", "Y", Rp, c.R_ef(Rp, h, e), c.R_ef(2 * Rp, h, e), ds, esc)
            f[f"h{h:g}"] = dict(cruce=x, cruce_disparo_Ref=w, resto=x - w)
        f["resto_hRich"] = (16 * f["h0.02"]["resto"] - f["h0.04"]["resto"]) / 15
        f["crudo_hRich"] = (16 * f["h0.02"]["cruce"] - f["h0.04"]["cruce"]) / 15 - ds
        res["cruce"][f"{e:g}"] = f
        print(f"K6 cruce Y (25,50) eps={e}: crudo - disparo = {f['crudo_hRich']:+.3e}; con pared corrida = "
              f"{f['resto_hRich']:+.3e}", flush=True)
        out["K6"] = res; c.guardar(NOMBRE, out)
    rr = [res["cruce"][f"{e:g}"]["resto_hRich"] for e in eps4]
    res["par_cruce"] = Rp; res["cruce_disparo"] = ds
    res["orden_resto_cruce"] = [math.log2(abs(rr[i] / rr[i + 1])) for i in range(3)]
    print("   orden en eps del resto del cruce:", [round(x, 3) for x in res["orden_resto_cruce"]])
    out["K6"] = res; c.guardar(NOMBRE, out)
