"""rev_taylor.py -- REVISION INDEPENDIENTE. Disparo propio por series de Taylor (sin scipy.integrate, sin codigo del
autor): u'' = [l(l+1)/r^2 - 2 e^{-delta r}/r - 2E] u, es decir -u''/2 + l(l+1)u/(2r^2) - e^{-delta r}u/r = E u.
Arranque: serie de Frobenius en r = 0 (u = r^{l+1}(1 + ...)) hasta r = 1; despues pasos de Taylor de orden NT con
recurrencia exacta de los coeficientes (r^2 u'' = q(r) u, q analitica), hasta la pared r = R. Sin empalme con funciones
de Bessel: la region libre se integra igual. Nivel n de la caja = E en el que el numero de nodos pasa de n a n+1.
"""
import math
import numpy as np
from scipy.optimize import brentq

NT = 44
_FACT = np.array([math.factorial(k) for k in range(NT + 2)], dtype=float)


def _frobenius(l, delta, E, r1=1.0, n=70):
    # u = sum c_n r^n, c_{l+1} = 1; q(r) = -2E r^2 - 2 r e^{-delta r}
    q = np.zeros(n + 1)
    for k in range(1, n + 1):
        q[k] = -2.0 * (-delta)**(k - 1) / math.factorial(k - 1) if k - 1 < 170 else 0.0
    q[2] += -2.0 * E
    c = np.zeros(n + 1)
    c[l + 1] = 1.0
    for m in range(l + 2, n + 1):
        s = 0.0
        for k in range(1, m - l):
            s += q[k] * c[m - k]
        c[m] = s / (m * (m - 1) - l * (l + 1))
    pw = r1**np.arange(n + 1)
    u = float(np.sum(c * pw))
    up = float(np.sum(np.arange(1, n + 1) * c[1:] * pw[:-1]))
    return u, up


def integrar(l, delta, E, R, nodos=False):
    """Devuelve (u(R), u'(R), n_nodos) con normalizacion arbitraria (se reescala en cada paso)."""
    r0 = min(1.0, 0.5 * R)
    u, up = _frobenius(l, delta, E, r0)
    nn = 0
    kk = math.sqrt(2.0 * abs(E))
    ll = l * (l + 1)
    ns = np.arange(NT + 1)
    sub = np.array([0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875, 1.0])
    P = sub[:, None]**ns[None, :]
    while r0 < R * (1 - 1e-15):
        T = 0.25 * r0
        dr = delta * r0
        if dr < 95.0:
            T = min(T, 1.0 / delta)
        if kk > 0:
            T = min(T, 1.0 / kk)
        fin = False
        if r0 + T >= R * (1 - 1e-12):
            T = R - r0
            fin = True
        rho = T / r0
        e0 = math.exp(-dr) if dr < 700 else 0.0
        # Q_k = q_k T^k, q(t) = ll - 2E (r0+t)^2 - 2 (r0+t) e0 e^{-delta t}
        dk = (-delta * T)**ns / _FACT[:NT + 1]                 # coeficientes de e^{-delta t} por T^k
        Q = -2.0 * e0 * r0 * dk
        Q[1:] += -2.0 * e0 * T * dk[:-1]
        Q[0] += ll - 2.0 * E * r0 * r0
        Q[1] += -4.0 * E * r0 * T
        Q[2] += -2.0 * E * T * T
        C = np.zeros(NT + 1)
        C[0], C[1] = u, up * T
        r2 = rho * rho
        for n in range(NT - 1):
            s = float(np.dot(Q[:n + 1], C[n::-1])) if n > 0 else Q[0] * C[0]
            C[n + 2] = (r2 * s - 2.0 * rho * (n + 1) * n * C[n + 1] - r2 * n * (n - 1) * C[n]) / ((n + 2) * (n + 1))
        if nodos:
            v = P @ C
            prev = u
            for x in v:
                if x == 0.0 or (x > 0) != (prev > 0):
                    nn += 1
                prev = x
            unew = float(v[-1])
        else:
            unew = float(np.sum(C))
        upnew = float(np.dot(ns, C)) / T
        esc = 1.0 / math.hypot(unew, upnew * (r0 + T))
        u, up = unew * esc, upnew * esc
        r0 = R if fin else r0 + T
    return u, up, nn


def nivel_caja(l, delta, R, n, lo=-0.05, hi=0.05, pista=None):
    """Autovalor numero n (0 = mas bajo de la onda l) de la caja de Dirichlet [0, R]."""
    cnt = lambda E: integrar(l, delta, E, R, nodos=True)[2]
    if pista is not None:
        w = max(abs(pista) * 1e-3, 1e-3 / R**2)
        a, b = pista - w, pista + w
        k = 0
        while not (cnt(a) <= n and cnt(b) >= n + 1) and k < 60:
            w *= 3; a, b = pista - w, pista + w; k += 1
        lo, hi = a, b
    clo, chi = cnt(lo), cnt(hi)
    if not (clo <= n and chi >= n + 1):
        raise RuntimeError(f"horquilla mala: nodos({lo})={clo}, nodos({hi})={chi}, n={n}")
    # biseccion por numero de nodos hasta que la horquilla contenga solo el autovalor n
    while not (clo == n and chi == n + 1):
        mid = 0.5 * (lo + hi)
        cm = cnt(mid)
        if cm <= n:
            lo, clo = mid, cm
        else:
            hi, chi = mid, cm
    f = lambda E: integrar(l, delta, E, R)[0]
    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:       # el nodo n+1 esta pegado a la pared: afinar por nodos
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if cnt(mid) <= n: lo = mid
            else: hi = mid
            if f(lo) * f(hi) < 0: break
    return brentq(f, lo, hi, xtol=1e-300, rtol=8.9e-16, maxiter=200)


if __name__ == "__main__":
    import time
    t = time.time()
    # control: Coulomb-like limite delta -> 0 no disponible en caja; control libre: l=1, delta enorme => libre
    # caja libre l = 0: E = pi^2/(2R^2); l = 1: x = 4.493409457909064
    for l, x in ((0, math.pi), (1, 4.493409457909064)):
        R = 30.0
        E = nivel_caja(l, 60.0, R, 0, lo=1e-6, hi=0.05)   # delta = 60: potencial de alcance ~0 (no nulo)
        print(l, E, x * x / (2 * R * R))
    print(time.time() - t)
    t = time.time()
    print(nivel_caja(1, 0.2202168066066, 100.0, 0), time.time() - t)
