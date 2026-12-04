"""solver_disparo.py -- estado 1s del potencial de Yukawa V=-e^{-delta r}/r (hbar=m=g=1), l=0.
Disparo de dos lados (Wronskiano en r_m) con integracion de alta precision (DOP853, rtol 1e-12):
  - espacio libre: integracion hacia dentro desde r_out con u'/u = -sqrt(2(V-E)) (exacto si V(r_out) ~ 0),
    cola analitica e^{-kappa r} para r > r_out en la normalizacion y en <r>;
  - caja de Dirichlet de radio R: u(R)=0.
No usa malla uniforme: valido para Delta = delta_c - delta hasta ~1e-8 (1/kappa ~ 1e8).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

DELTA_C = 1.1906124210606
C_PEND = 0.741192
RTOL = 1e-12
R0 = 1e-8
RM = 2.0


def V(r, d):
    return -np.exp(-d * r) / r


def _rhs(d, E):
    def f(r, y):
        u, up = y[0], y[1]
        return [up, 2.0 * (V(r, d) - E) * u, u * u, r * u * u]
    return f


def _afuera(d, E):
    y0 = [R0 - R0**2, 1 - 2 * R0, 0.0, 0.0]
    s = solve_ivp(_rhs(d, E), (R0, RM), y0, method="DOP853", rtol=RTOL, atol=1e-300)
    return s.y[:, -1]


def _dentro(d, E, R=None):
    """Integracion desde r_out (libre) o desde R (caja) hasta RM. Devuelve estado en RM y la cola."""
    if R is None:
        kap = np.sqrt(-2 * E)
        r_out = min(60.0 / d, RM + 40.0 / kap)
        r_out = max(r_out, RM + 1.0)
        q = np.sqrt(2 * (V(r_out, d) - E))
        y0 = [1.0, -q, 0.0, 0.0]
        cola = (1 / (2 * kap), r_out / (2 * kap) + 1 / (4 * kap**2))  # integrales de e^{-2 kap (r-r_out)}
    else:
        r_out = R
        y0 = [0.0, -1.0, 0.0, 0.0]
        cola = (0.0, 0.0)
    s = solve_ivp(_rhs(d, E), (r_out, RM), y0, method="DOP853", rtol=RTOL, atol=1e-300)
    u, up, I0, I1 = s.y[:, -1]
    return u, up, -I0 + cola[0], -I1 + cola[1]


def wr(d, E, R=None):
    a = _afuera(d, E)
    b = _dentro(d, E, R)
    # Wronskiano normalizado
    return (a[1] * b[0] - a[0] * b[1]) / (abs(a[0] * b[0]) + abs(a[1] * b[1]) + 1e-300)


def observables(d, E, R=None):
    a = _afuera(d, E)
    b = _dentro(d, E, R)
    s = a[0] / b[0]
    N = a[2] + s * s * b[2]
    rm = (a[3] + s * s * b[3]) / N
    return rm


def libre(d):
    """E0 y <r> en espacio libre. Barrido en kappa desde 1 hacia abajo y brentq."""
    if d == 0:
        return -0.5, 1.5
    D = DELTA_C - d
    kap_hi = 1.0 - 1e-9
    kap_est = C_PEND * D
    ks = np.geomspace(kap_hi, max(kap_est * 0.2, 1e-12), 200)
    f = lambda k: wr(d, -0.5 * k * k)
    fprev, k_ant = f(ks[0]), ks[0]
    for k in ks[1:]:
        fk = f(k)
        if np.sign(fk) != np.sign(fprev):
            kk = brentq(f, k, k_ant, xtol=1e-22, rtol=4e-15, maxiter=200)
            E = -0.5 * kk * kk
            return E, observables(d, E)
        fprev, k_ant = fk, k
    raise RuntimeError(f"sin raiz delta={d}")


def caja(d, R, E_libre=None):
    """Estado base en caja de Dirichlet de radio R (E puede ser > 0)."""
    if E_libre is None:
        E_libre = libre(d)[0]
    lo = E_libre - 1e-6 * abs(E_libre) - 1e-300
    hi = E_libre + 3 * np.pi**2 / (2 * R**2) + 1e-300
    Es = np.linspace(lo, hi, 120)
    f = lambda E: wr(d, E, R)
    fp, Ep = f(Es[0]), Es[0]
    for E in Es[1:]:
        fe = f(E)
        if np.sign(fe) != np.sign(fp):
            Er = brentq(f, Ep, E, xtol=1e-24, rtol=4e-15, maxiter=200)
            return Er, observables(d, Er, R)
        fp, Ep = fe, E
    raise RuntimeError(f"sin raiz caja delta={d} R={R}")


if __name__ == "__main__":
    for d in (0.2, 0.5, 1.0, 1.18, 1.19):
        E, r = libre(d)
        print(f"libre delta={d}: E0={E:+.12e} <r>={r:.8f}")
    print("caja 0.2 R=200", caja(0.2, 200.0))
    print("caja 1.19 R=3200", caja(1.19, 3200.0))
    print("caja 1.19 R=12800", caja(1.19, 12800.0))


def caja_completa(d, R, E):
    """Para un autovalor E de la caja R: <r> y F_{1/2} (fraccion de la densidad en r < R/2)."""
    a = _afuera(d, E)
    f = _rhs(d, E)
    s1 = solve_ivp(f, (R, R / 2), [0.0, -1.0, 0.0, 0.0], method="DOP853", rtol=RTOL, atol=1e-300)
    y1 = s1.y[:, -1]
    s2 = solve_ivp(f, (R / 2, RM), [y1[0], y1[1], 0.0, 0.0], method="DOP853", rtol=RTOL, atol=1e-300)
    u, up, I0b, I1b = s2.y[:, -1]
    I0a, I1a = -y1[2], -y1[3]
    sc = a[0] / u
    N = a[2] + sc * sc * (-I0b + I0a)
    rmed = (a[3] + sc * sc * (-I1b + I1a)) / N
    F12 = 1 - sc * sc * I0a / N
    return rmed, F12
