"""rev_02_banda_pared.py -- REVISION. Dos pruebas sobre la matriz de transferencia del autor (se importa su codigo):
A) ORIGEN DEL DESFASE CONSTANTE DE +5e-11: hipotesis del revisor = corte de la banda en 7 sqrt(eps). El peso
   gaussiano que queda fuera, def(h, eps) = 1 - h sum_{|d|<=nb} g(d h), baja todos los autovalores en el factor
   (1 - def), es decir E sube def/eps. Se comprueba (1) con la suma gaussiana analitica, (2) rehaciendo T con la
   banda ampliada a 9.5 sqrt(eps) (fuera de la banda tabulada se usa pares.U_extremos, error irrelevante en elementos
   de peso < 3e-11) en una celda ligada 2p y otra 2s, y (3) propagando def/eps por la receta (clcomun.combinar).
B) PARED EFECTIVA sin usar el disparo: particula LIBRE en la caja (l = 0 y l = 1), exacto E = x_l^2/(2 R_ef^2),
   x_0 = pi, x_1 = 4.493409457909064. Se mide R_ef - R y se compara con BETA sqrt(eps) - h/2.
Salida: revision/resultados/rev_02.json
"""
import json, math, os, sys, time
import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import eigsh
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "codigo"))
import clcomun as c
pl, tr, pares = c.pl, c.tr, c.pares
out = {}
t0 = time.time()

def nb_de(l, h, eps):
    tab = c.tabla_l1(eps) if l == 1 else c.comun3.tabla(eps)
    return int(np.floor(tab.banda / h + 1e-9)), tab

def deficit(h, eps, nb):
    d = np.arange(nb + 1, nb + 4000)
    return float(2 * h * np.sum(np.exp(-(d * h)**2 / (2 * eps))) / math.sqrt(2 * math.pi * eps))

def T_ext(l, delta, R, h, eps, factor):
    """Copia de matriz_T / matriz_T_l con banda ampliada a factor*sqrt(eps)."""
    nb0, tab = nb_de(l, h, eps)
    N = int(round(R / h)) - 1
    r = h * np.arange(1, N + 1)
    step = int(round(h / tab.h))
    Wr = tr.W_yukawa(delta)(r)
    nb = max(nb0, int(np.floor(factor * math.sqrt(eps) / h + 1e-9)))
    diags, offs = [], []
    for d in range(0, nb + 1):
        a, b = r[:N - d], r[d:]
        lk = pl.logK_l(a, b, eps, l) if l == 1 else pares.logKD(a, b, eps)
        Uv = pares.U_extremos(a, b, eps)
        k = (np.arange(N - d) + 1) * step - 1
        m = d * step
        dentro = (k + m) < tab.nt
        if m <= tab.nb:
            Uv[dentro] = tab.Ub[k[dentro], m]
        val = h * np.exp(lk - Uv - 0.5 * eps * (Wr[:N - d] + Wr[d:]))
        val[~np.isfinite(val)] = 0.0
        diags.append(val); offs.append(d)
        if d:
            diags.append(val); offs.append(-d)
    return sps.diags(diags, offs, shape=(N, N), format="csr"), r

# ---------------- A
A = dict(deficit={}, celdas={})
for est, R, off in (("2p", 200, -1e-3), ("2s", 200, -1e-3)):
    l, nivel = c.ESTADOS[est]["l"], c.ESTADOS[est]["nivel"]
    delta = c.DC[est] + off
    Eg = c.disparo_caja(l, delta, R, nivel)
    X0, X1, Xp = {}, {}, {}
    for h in c.HS:
        for e in c.EPSS:
            nb, tab = nb_de(l, h, e)
            df = deficit(h, e, nb)
            T, r = c.T_onda(l, delta, R, h, e)
            E0 = c.autovalor(T, r, e, Eg, nivel, h, R)["E"]
            # control: mi copia con factor 0 reproduce la del autor
            Tc, _ = T_ext(l, delta, R, h, e, 0.0)
            igual = float(abs(Tc - T).max())
            T2, r2 = T_ext(l, delta, R, h, e, 9.5)
            E1 = c.autovalor(T2, r2, e, Eg, nivel, h, R)["E"]
            X0[(h, e)], X1[(h, e)], Xp[(h, e)] = E0, E1, df / e
            A["deficit"][f"{est}_h{h:g}_eps{e:g}"] = dict(nb=nb, banda=nb * h, banda_sobre_sqrt_eps=nb * h / math.sqrt(e),
                deficit=df, dE_predicho=df / e, E_banda7=E0, E_banda9p5=E1, dE_medido=E0 - E1, copia_igual=igual)
            print(est, h, e, f"nb={nb} def={df:.3e} dE pred={df / e:.3e} medido={E0 - E1:.3e} copia={igual:.1e}", flush=True)
    cb0, cb1, cbp = c.combinar(X0), c.combinar(X1), c.combinar(Xp)
    # pared corrida (como el autor) para ver el desfase restante
    ph = {(h, e): c.disparo_caja(l, delta, c.R_ef(R, h, e), nivel, Eg=Eg) - Eg for h in c.HS for e in c.EPSS}
    c0 = c.combinar({k: X0[k] - ph[k] for k in X0})["mejor"] - Eg
    c1 = c.combinar({k: X1[k] - ph[k] for k in X1})["mejor"] - Eg
    A["celdas"][est] = dict(R=R, delta=delta, E_disparo=Eg, desfase_receta_predicho=cbp["mejor"],
                            desfase_receta_medido=cb0["mejor"] - cb1["mejor"],
                            dif_corrida_banda7=c0, dif_corrida_banda9p5=c1)
    print(est, A["celdas"][est], flush=True)
out["A_banda"] = A
json.dump(out, open(os.path.join(AQUI, "resultados", "rev_02.json"), "w"), indent=1)

# ---------------- B
B = {}
for l, x in ((0, math.pi), (1, 4.493409457909064)):
    R = 50
    for e in c.EPSS:
        for h in (0.04, 0.02, 0.01):
            if l == 0:
                T, r = tr.matriz_T(R, h, e, V=lambda r: 0 * r, banda=9.5 * math.sqrt(e))
            else:
                T, r = pl.matriz_T_l(R, h, e, 1)
            Eex = x * x / (2 * R * R)
            lam = eigsh(T, k=1, sigma=float(np.exp(-e * (Eex - 0.5 / R**2))), which="LM", tol=0)[0][0]
            E = -math.log(lam) / e
            if l == 1:
                E -= deficit(h, e, int(np.floor(pares.banda_def(e) / h + 1e-9))) / e
            Ref = x / math.sqrt(2 * E)
            B[f"l{l}_eps{e:g}_h{h:g}"] = dict(E=E, R_ef_menos_R=Ref - R, modelo=c.BETA * math.sqrt(e) - h / 2,
                                              dif=Ref - R - (c.BETA * math.sqrt(e) - h / 2))
            print(l, e, h, f"R_ef-R = {Ref - R:+.5f}  modelo {c.BETA * math.sqrt(e) - h / 2:+.5f}", flush=True)
out["B_pared_libre"] = B
out["t"] = time.time() - t0
json.dump(out, open(os.path.join(AQUI, "resultados", "rev_02.json"), "w"), indent=1)
