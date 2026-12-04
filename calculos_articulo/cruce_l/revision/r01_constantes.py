"""r01_constantes.py -- REVISION: umbrales y constantes de energia cero / rango efectivo en precision arbitraria.
delta_c: se anula la componente r^{l+1} de la solucion de energia cero en r = 200/delta (potencial integrado completo).
A^2, S, Sigma por identidades de Wronskiano; K(E; delta) = D_l alfa/beta empalmando con las soluciones libres enteras en E
(series de potencias en E r^2, sin funciones de Bessel); r_l, P_l, c, c2, r' por diferencias centrales en precision alta.
Salida: revision/resultados/r01_constantes.json
"""
import json, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rev_mp as r
from gmpy2 import mpfr
OUT = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/revision/resultados/"
REF = {"1s": "1.1906124210606", "2s": "0.3102092827139", "2p": "0.2202168066066", "3d": "0.0913451207717"}
EST = {"1s": (0, 1), "2s": (0, 2), "2p": (1, 1), "3d": (2, 1)}


def dfact(n):
    return 1 if n <= 0 else n * dfact(n - 2)


def FG(l, E, rr):
    """F -> r^{l+1}, G -> r^{-l}, soluciones libres enteras en E, y derivadas."""
    z = -E * rr * rr          # -(k r)^2/2
    Fs = Fd = Gs = Gd = mpfr(0)
    tF = mpfr(1); tG = mpfr(1)
    for n in range(0, 120):
        Fs += tF; Fd += (2 * n + l + 1) * tF
        Gs += tG; Gd += (2 * n - l) * tG
        tF = tF * z / ((n + 1) * (2 * l + 2 * n + 3))
        tG = tG * z / ((n + 1) * (2 * n + 1 - 2 * l))
    return rr ** (l + 1) * Fs, rr ** l * Fd, rr ** (-l) * Gs, rr ** (-l - 1) * Gd


def alfa_beta(l, delta, E):
    rr = 200 / delta
    (u, up), = r.integra(l, delta, E, [rr])[0]
    Fv, dF, G, dG = FG(l, r.F(E), rr)
    W = Fv * dG - G * dF
    return (u * dG - up * G) / W, (Fv * up - dF * u) / W, rr


def Kfun(l, delta, E):
    a, b, _ = alfa_beta(l, delta, E)
    return dfact(2 * l + 1) * dfact(2 * l - 1) * a / b


res = {}
T0 = time.time()
for st, (l, n) in EST.items():
    ref = mpfr(REF[st])
    f = lambda d: alfa_beta(l, d, 0)[0]
    dc = r.secante(f, ref * (1 - mpfr("1e-7")), ref * (1 + mpfr("1e-7")), tolrel=mpfr(10) ** -40)
    rr = 200 / dc
    nn = r.Nnod(l, dc, 0, rr)[0]
    a, b, _ = alfa_beta(l, dc, 0)
    e = dict(l=l, n=n, delta_c=str(dc)[:42], dif_ref_E4=float(dc - ref), nodos_energia_cero=nn)
    (I0,), _ = r.norma_parcial(l, dc, 0, [rr])
    IS = r.int_exp(l, dc, 0, rr)
    if l >= 1:
        N = I0 + b * b * rr ** (1 - 2 * l) / (2 * l - 1)
        A2 = b * b / N; S = IS / N
        e.update(A2=str(A2)[:32], S=str(S)[:32])
    else:
        Sig = IS / (b * b)
        e.update(Sigma=str(Sig)[:32])
    hE = dc * dc * mpfr(10) ** -10
    K0 = Kfun(l, dc, 0)
    Kp, Km = Kfun(l, dc, hE), Kfun(l, dc, -hE)
    Kp2, Km2 = Kfun(l, dc, 2 * hE), Kfun(l, dc, -2 * hE)
    rl = (8 * (Kp - Km) - (Kp2 - Km2)) / (12 * hE)
    P = (16 * (Kp + Km) - (Kp2 + Km2) - 30 * K0) / (12 * hE * hE) / 2
    hd = dc * mpfr(10) ** -10
    cc = (Kfun(l, dc + hd, 0) - Kfun(l, dc - hd, 0)) / (2 * hd)
    c2 = (Kfun(l, dc + hd, 0) + Kfun(l, dc - hd, 0) - 2 * K0) / (hd * hd) / 2
    def rde(d):
        return (Kfun(l, d, hE) - Kfun(l, d, -hE)) / (2 * hE)
    hd2 = dc * mpfr(10) ** -8
    rp = (rde(dc + hd2) - rde(dc - hd2)) / (2 * hd2)
    e.update(K0=float(K0), r=str(rl)[:32], P=str(P)[:32], c=str(cc)[:32], c2=str(c2)[:32], rp=str(rp)[:32])
    if l >= 1:
        e["rel_r_formula"] = float(rl / (-2 * dfact(2 * l - 1) ** 2 / A2) - 1)
        e["rel_c_formula"] = float(cc / (-rl * S) - 1)
    else:
        e["rel_c_formula"] = float(cc / (2 * Sig) - 1)
    res[st] = e
    print(st, e, f"{time.time()-T0:.0f}s", flush=True)
json.dump(dict(script="r01_constantes.py", precision_bits=220, estados=res), open(OUT + "r01_constantes.json", "w"), indent=1)
