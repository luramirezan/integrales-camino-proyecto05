"""Disparo propio (independiente del codigo del proyecto). V=-exp(-delta r)/r, hbar=m=1.
delta = DC0[l] + d : se parametriza con d para no perder cifras (la rejilla de dobles en delta es 2.8e-17).
u'' = [l(l+1)/r^2 - 2 exp(-delta r)/r - 2E] u."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
DC0 = {1: 0.2202168066066, 2: 0.0913451207717}   # semillas; el umbral propio es DC0 + d_c (se calcula)

def inicio(l, delta, E, r0=0.01, N=14):
    a = np.zeros(N + 1); a[0] = 1.0
    v = [(-delta)**m / np.math.factorial(m) if hasattr(np, "math") else 0 for m in range(N + 1)]
    import math
    v = [(-delta)**m / math.factorial(m) for m in range(N + 1)]
    for n in range(1, N + 1):
        s = -2 * sum(v[m] * a[n - 1 - m] for m in range(n))
        if n >= 2: s += -2 * E * a[n - 2]
        a[n] = s / (n * (n + 2 * l + 1))
    n = np.arange(N + 1)
    u = np.sum(a * r0**(n + l + 1)); du = np.sum(a * (n + l + 1) * r0**(n + l))
    return r0, u, du

def integra(l, d, E, Rs, rtol=1e-13, dense=False):
    """Devuelve u(R), u'(R) para cada R de Rs (creciente)."""
    dc = DC0[l]; delta = dc + d
    r0, u, du = inicio(l, delta, E)
    ll = l * (l + 1)
    def f(r, y):
        return [y[1], (ll / (r * r) - 2 * np.exp(-dc * r) * np.exp(-d * r) / r - 2 * E) * y[0]]
    sol = solve_ivp(f, (r0, Rs[-1]), [u, du], method="DOP853", rtol=rtol, atol=1e-300, t_eval=None if dense else Rs,
                    dense_output=dense)
    return sol if dense else sol.y

def E_caja(l, d, R, A2, Yint=(0.05, 6.0)):
    """Nivel mas bajo de la onda l en la caja R (primer cero de u(R;E) al subir E desde Y pequeno)."""
    e0 = (2 * l + 1) * A2 / (2 * R**(2 * l + 1))
    g = lambda Y: integra(l, d, Y * e0, [R])[0, -1]
    Ys = np.geomspace(Yint[0], Yint[1], 25)
    # busca el primer cambio de signo
    ga = g(Ys[0])
    for Ya, Yb in zip(Ys[:-1], Ys[1:]):
        gb = g(Yb)
        if ga * gb < 0:
            Y = brentq(g, Ya, Yb, xtol=1e-14, rtol=1e-13)
            return Y * e0
        ga = gb
    raise RuntimeError(f"sin raiz l={l} d={d} R={R}")

def E_caja_rapido(l, d, R, A2, Y0):
    """Secante alrededor de Y0 (para iterar en d)."""
    e0 = (2 * l + 1) * A2 / (2 * R**(2 * l + 1))
    g = lambda Y: integra(l, d, Y * e0, [R])[0, -1]
    a, b = Y0 * (1 - 1e-3), Y0 * (1 + 1e-3); ga, gb = g(a), g(b)
    for _ in range(40):
        if gb == ga or not np.isfinite(gb): break
        c = b - gb * (b - a) / (gb - ga)
        if not (0.2 * Y0 < c < 5 * Y0): return E_caja(l, d, R, A2)
        a, ga, b = b, gb, c; gb = g(b)
        if abs(b - a) < 1e-13 * abs(b): break
    return b * e0
