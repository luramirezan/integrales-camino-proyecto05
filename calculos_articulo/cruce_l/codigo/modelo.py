"""modelo.py -- predicciones SIN parametros libres del cruce de cajas a partir de constantes de energia cero.

Condicion de caja exacta fuera del alcance:  K(E; delta) = k^{2l+1} y_l(kR)/j_l(kR)  (ver teoria.md, ec. (3)).
"Modelo ERE": K(E; delta) = c d + c2 d^2 + (r + r' d) E + P E^2, con d = delta - delta_c y las constantes
(c, c2, r, r', P) calculadas en 01_constantes.py; el lado derecho se evalua exacto con mpmath.
Tambien: funciones de escala de la cola, kappa_l, nu_l y f_l'(0) para el observable Pi.
"""
import math
import mpmath as mp

mp.mp.dps = 30


def dfact(n):
    return 1 if n <= 0 else n * dfact(n - 2)


def lado_derecho(l, E, R):
    """k^{2l+1} y_l(kR)/j_l(kR), real y analitica en E (se continua a E < 0 con k imaginario)."""
    E = mp.mpf(E)
    if abs(E) < mp.mpf(10)**(-40):
        return -mp.mpf(dfact(2 * l + 1) * dfact(2 * l - 1)) / mp.mpf(R)**(2 * l + 1)
    k = mp.sqrt(2 * E)
    z = k * R
    return mp.re(k**(2 * l + 1) * mp.bessely(l + mp.mpf(1) / 2, z) / mp.besselj(l + mp.mpf(1) / 2, z))


def K_modelo(co, d, E):
    return co["c"] * d + co["c2"] * d * d + (co["r"] + co["rp"] * d) * E + co["P"] * E * E


def E_modelo(l, co, d, R):
    """Nivel de la caja segun el modelo ERE (rama del estado que nace en el umbral)."""
    D = dfact(2 * l + 1) * dfact(2 * l - 1)
    if l == 0:
        E0 = mp.pi**2 / (8 * mp.mpf(R)**2)
        E1 = E0 * mp.mpf("1.01")
    else:
        E0 = (-co["c"] * d - D / mp.mpf(R)**(2 * l + 1)) / co["r"]
        E1 = E0 * mp.mpf("1.001") + mp.mpf(10)**(-30)
    f = lambda E: K_modelo(co, d, E) - lado_derecho(l, E, R)
    return mp.findroot(f, (E0, E1), solver="secant", tol=mp.mpf(10)**(-40), maxsteps=200)


def cruce_modelo(l, co, R, p, d0):
    """d* = delta* - delta_c donde R^p E(R) = (2R)^p E(2R) segun el modelo (p = 2: y;  p = 2l+1: Y)."""
    g = lambda d: E_modelo(l, co, d, R) - 2**p * E_modelo(l, co, d, 2 * R)
    return mp.findroot(g, (mp.mpf(d0), mp.mpf(d0) * mp.mpf("1.05")), solver="secant", tol=mp.mpf(10)**(-36), maxsteps=100)


# ----------------------------------------------------------------------------- cola en la caja (l >= 1)
def phi_cola(l, t, x2):
    """Solucion libre en t = r/R con phi(1) = 0 y coeficiente 1 en t^{-l}:
    phi = Gt(t) - Ft(t) Gt(1)/Ft(1), Gt = -x^{l+1} t y_l(xt)/(2l-1)!!, Ft = (2l+1)!! t j_l(xt)/x^l."""
    x2 = mp.mpf(x2)
    if abs(x2) < mp.mpf(10)**(-40):
        return t**(-l) - t**(l + 1)
    x = mp.sqrt(x2)
    sj = lambda z: mp.sqrt(mp.pi / (2 * z)) * mp.besselj(l + mp.mpf(1) / 2, z)
    sy = lambda z: mp.sqrt(mp.pi / (2 * z)) * mp.bessely(l + mp.mpf(1) / 2, z)
    G = lambda tt: -x**(l + 1) * tt * sy(x * tt) / dfact(2 * l - 1)
    F = lambda tt: dfact(2 * l + 1) * tt * sj(x * tt) / x**l
    return mp.re(G(t) - F(t) * G(1) / F(1))


def f_cola(l, x2):
    """f_l(x^2) = int_{1/2}^{1} phi^2 dt  (Pi = R^{2l-1} P_ext -> A^2 f_l)."""
    return mp.quad(lambda t: phi_cola(l, t, x2)**2, [mp.mpf(1) / 2, 1])


def constantes_cola(l):
    ka = f_cola(l, 0)
    h = mp.mpf("1e-6")
    fp = (f_cola(l, h) - f_cola(l, -h)) / (2 * h)
    nu = mp.mpf(1) / (2 * l - 1) + 1 - mp.mpf(1) / (2 * l + 3)
    q = mp.mpf(2)**(1 - 2 * l)
    return dict(kappa=float(ka), fprima=float(fp), nu=float(nu), q=float(q),
                factor_Pi=float(1 + ka * nu / ((2 * l + 1) * fp)))
