"""Umbral propio (B=0 a energia cero) y constantes A^2, S del estado de umbral, para 2p y 3d."""
import numpy as np, json
from scipy.optimize import brentq
import comun as c
out = {}
for l, rm in ((1, 400.0), (2, 900.0)):
    # B: u = A r^-l + B r^(l+1) fuera del alcance  => B = (r u' + l u) / ((2l+1) r^(l+1))
    def B(d):
        u, du = c.integra(l, d, 0.0, [rm])[:, -1]
        return (rm * du + l * u) / ((2 * l + 1) * rm**(l + 1))
    dcrit = brentq(B, -2e-12, 2e-12, xtol=1e-22, rtol=1e-15)
    sol = c.integra(l, dcrit, 0.0, [rm], dense=True)
    # norma, S=<exp(-dc r)>, con cuadratura de Gauss por tramos sobre la salida densa
    xg, wg = np.polynomial.legendre.leggauss(12)
    ed = np.concatenate([[0.0], np.geomspace(0.01, rm, 4000)])
    N = Sx = 0.0
    for a, b in zip(ed[:-1], ed[1:]):
        r = 0.5 * (b - a) * xg + 0.5 * (a + b); w = 0.5 * (b - a) * wg
        if b <= 0.01 + 1e-15:
            u = np.array([_serie(l, c.DC0[l] + dcrit, x) for x in r]) if False else r**(l + 1) * (1 - r / (l + 1))
        else:
            u = sol.sol(r)[0]
        N += np.sum(w * u * u); Sx += np.sum(w * u * u * np.exp(-(c.DC0[l] + dcrit) * r))
    u, du = sol.sol(rm)
    Acoef = u * rm**l                       # cola A r^-l (B=0)
    N += Acoef**2 * rm**(1 - 2 * l) / (2 * l - 1)   # cola analitica
    A2 = Acoef**2 / N; S = Sx / N
    out[str(l)] = dict(dc_semilla=c.DC0[l], d_c=dcrit, A2=A2, S=S)
    print(f"l={l}: d_c = {dcrit:+.3e} (umbral = semilla + d_c), A^2 = {A2:.6f}, S = {S:.8f}")
json.dump(out, open("01_umbral.json", "w"), indent=1)
