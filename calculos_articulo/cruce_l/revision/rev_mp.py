"""rev_mp.py -- REVISION INDEPENDIENTE. Integrador de Taylor por tramos en precision arbitraria (gmpy2, 220 bits).

No usa nada del codigo revisado (cl_comun.py): ni solve_ivp, ni empalme con Bessel, ni corte del potencial en r_ext.
Ecuacion: u'' = [l(l+1)/r^2 - 2 g e^{-delta r}/r - 2E] u, u ~ r^{l+1} en 0.
  * 0 < r <= RS: serie de Frobenius en r = 0 (radio de convergencia infinito), 90 terminos;
  * r > RS: en cada punto r_c se desarrolla q(r_c + s) en serie de Taylor exacta (1/r^2, e^{-delta r}/r) y se
    obtiene la serie de u hasta orden M = 50; paso h <= r_c/5 (error de truncamiento ~5^-50), h <= 3/delta mientras
    el potencial cuenta, h <= 2/sqrt(2|E|). El potencial se integra SIEMPRE (no se corta) hasta delta r > 170.
  * nodos: cambios de signo de la serie local en 8 subpuntos por paso, INCLUIDO el signo en la pared u(R)
    (asi N(E) = numero de autovalores por debajo de E, tambien cuando el ultimo nodo acaba de entrar por la pared).
  * integrales por identidades de Wronskiano (sin cuadratura):
        int_0^r u^2            = (u' d_E u - u d_E u')/2
        int_0^r e^{-delta r}u^2 = (u d_delta u' - u' d_delta u)/2      (g = 1)
"""
import gmpy2
from gmpy2 import mpfr
import operator
gmpy2.get_context().precision = 220
M = 50
RS = mpfr("0.5")
_ZERO = mpfr(0)


def F(x):
    return x if isinstance(x, type(_ZERO)) else mpfr(str(x)) if isinstance(x, str) else mpfr(x)


def frob(l, delta, E, g, r, K=90):
    v = {-1: -2 * g}
    t = mpfr(1)
    for j in range(0, K):
        t = t * (-delta) / (j + 1)          # (-delta)^{j+1}/(j+1)!
        v[j] = -2 * g * t
    v[0] = v[0] - 2 * E
    a = [mpfr(1)]
    for k in range(1, K + 1):
        s = _ZERO
        for j in range(-1, k - 1):
            s += v[j] * a[k - 2 - j]
        a.append(s / (k * (k + 2 * l + 1)))
    u = _ZERO; up = _ZERO
    rp = r ** l
    for k, ak in enumerate(a):
        u += ak * rp * r
        up += ak * (k + l + 1) * rp
        rp = rp * r
    return u, up


def paso_series(l, delta, E, g, rc, u0, u1):
    """coeficientes de Taylor de u alrededor de rc (u_0 = u, u_1 = u')."""
    L = l * (l + 1)
    inv = [None] * (M + 1)      # 1/r
    x = 1 / rc
    t = x
    for n in range(M + 1):
        inv[n] = t
        t = -t * x
    q = [L * (n + 1) * (inv[n] * x) for n in range(M + 1)]      # L (-1)^n (n+1)/rc^{n+2}
    if delta * rc < 170:
        ex = [None] * (M + 1)
        t = gmpy2.exp(-delta * rc)
        for n in range(M + 1):
            ex[n] = t
            t = t * (-delta) / (n + 1)
        for n in range(M + 1):
            s = sum(map(operator.mul, ex[:n + 1], inv[n::-1]))
            q[n] = q[n] - 2 * g * s
    q[0] = q[0] - 2 * E
    u = [u0, u1]
    for n in range(M - 1):
        s = sum(map(operator.mul, q[:n + 1], u[n::-1]))
        u.append(s / ((n + 1) * (n + 2)))
    return u


def horner(c, h):
    s = _ZERO
    for a in reversed(c):
        s = s * h + a
    return s


def horner_d(c, h):
    s = _ZERO
    for k in range(len(c) - 1, 0, -1):
        s = s * h + k * c[k]
    return s


def integra(l, delta, E, paradas, g=1, nodos=False):
    """u, u' en cada parada (lista creciente, todas > RS). Devuelve ([(u,u')...], n_nodos en (0, ultima parada))."""
    delta, E, g = F(delta), F(E), F(g)
    paradas = [F(p) for p in paradas]
    rc = RS
    u0, u1 = frob(l, delta, E, g, rc)
    nn = 0
    sg_prev = 1          # u > 0 cerca del origen (a_0 = 1)
    if nodos:            # nodos en (0, RS): muestreo de la serie de Frobenius
        for i in range(1, 41):
            uu = frob(l, delta, E, g, RS * i / 40, K=60)[0]
            s = 1 if uu > 0 else -1
            if s != sg_prev:
                nn += 1
                sg_prev = s
    kk = gmpy2.sqrt(2 * abs(E)) if E != 0 else _ZERO
    out = []
    for R in paradas:
        while rc < R:
            h = rc / 5
            if delta * rc < 170:
                h = min(h, 3 / abs(delta))
            if kk > 0:
                h = min(h, 2 / kk)
            ult = False
            if rc + h >= R * (1 - mpfr(10) ** -40) or R - (rc + h) < h / 20:
                h = R - rc
                ult = True
            c = paso_series(l, delta, E, g, rc, u0, u1)
            if nodos:
                for i in range(1, 9):
                    uu = horner(c, h * i / 8)
                    s = 1 if uu > 0 else -1
                    if s != sg_prev:
                        nn += 1
                        sg_prev = s
            u0, u1 = horner(c, h), horner_d(c, h)
            rc = R if ult else rc + h
        out.append((u0, u1))
    return out, nn


def uR(l, delta, E, R, g=1):
    return integra(l, delta, E, [R], g)[0][0][0]


def Nnod(l, delta, E, R, g=1):
    o, nn = integra(l, delta, E, [R], g, nodos=True)
    return nn, o[0][0]


def illinois(f, a, b, fa, fb, tolrel=mpfr(10) ** -34, maxit=400):
    """falsa posicion (Illinois) con salvaguarda: si el intervalo no se reduce a la mitad, un paso de biseccion.
    (Hace falta para estados muy ligados en cajas grandes, donde u(R; E) varia como e^{kappa R}.)"""
    side = 0
    for _ in range(maxit):
        ancho = abs(b - a)
        c = (a * fb - b * fa) / (fb - fa)
        for intento in (0, 1):
            fc = f(c)
            if fc == 0:
                return c
            if (fc > 0) == (fb > 0):
                b, fb = c, fc
                if side == -1:
                    fa = fa / 2
                side = -1
            else:
                a, fa = c, fc
                if side == 1:
                    fb = fb / 2
                side = 1
            if abs(b - a) <= ancho / 2:
                break
            c = (a + b) / 2
            side = 0
        if abs(b - a) <= tolrel * max(abs(a), abs(b)) + mpfr(10) ** -60:
            return (a * fb - b * fa) / (fb - fa)
    raise RuntimeError("illinois no convergio")


def nivel(l, delta, R, n, Eg, w, g=1):
    """n-esimo nivel de la caja: N(E) = numero de nodos en (0,R) = numero de autovalores por debajo de E."""
    delta = F(delta); Eg = F(Eg); w = F(w)
    cache = {}

    def N(E):
        if E not in cache:
            cache[E] = Nnod(l, delta, E, R, g)
        return cache[E][0]
    a, b = Eg - w, Eg + w
    ww = w; k = 0
    while N(a) >= n:
        ww = 2 * ww; a = a - ww; k += 1
        if k > 300: raise RuntimeError("sin cota inferior")
    ww = w; k = 0
    while N(b) < n:
        ww = 2 * ww; b = b + ww; k += 1
        if k > 300: raise RuntimeError("sin cota superior")
    k = 0
    while not (N(a) == n - 1 and N(b) == n):
        m = (a + b) / 2
        if N(m) >= n: b = m
        else: a = m
        k += 1
        if k > 400: raise RuntimeError("no se aislo")
    f = lambda E: uR(l, delta, E, R, g)
    return illinois(f, a, b, cache[a][1], cache[b][1])


def secante(f, x0, x1, tolrel=mpfr(10) ** -30, maxit=60):
    f0, f1 = f(x0), f(x1)
    for _ in range(maxit):
        if f1 == f0:
            return x1
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        if abs(x2 - x1) <= tolrel * abs(x2):
            return x2
        x0, f0, x1, f1 = x1, f1, x2, f(x2)
    raise RuntimeError("secante no convergio")


def norma_parcial(l, delta, E, paradas, g=1):
    """int_0^r u^2 en cada parada, por la identidad de Wronskiano con derivada en E (diferencia central)."""
    E = F(E)
    h = max(abs(E), mpfr(10) ** -12) * mpfr(10) ** -18
    op, _ = integra(l, delta, E + h, paradas, g)
    om, _ = integra(l, delta, E - h, paradas, g)
    o, _ = integra(l, delta, E, paradas, g)
    res = []
    for (u, up), (a, ap), (b, bp) in zip(o, op, om):
        dEu, dEup = (a - b) / (2 * h), (ap - bp) / (2 * h)
        res.append((up * dEu - u * dEup) / 2)
    return res, o


def int_exp(l, delta, E, r, g=1):
    """int_0^r e^{-delta r} u^2 por Wronskiano con derivada en delta."""
    delta = F(delta)
    h = delta * mpfr(10) ** -18
    (a, ap), = integra(l, delta + h, E, [r], g)[0]
    (b, bp), = integra(l, delta - h, E, [r], g)[0]
    (u, up), = integra(l, delta, E, [r], g)[0]
    return (u * (ap - bp) - up * (a - b)) / (2 * h) / 2
