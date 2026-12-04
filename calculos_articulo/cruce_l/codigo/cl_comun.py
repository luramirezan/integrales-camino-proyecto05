"""cl_comun.py -- utilidades del calculo "cruce de cajas para l >= 1 y estados excitados" (articulo final v2).

Proyecto 05 (Yukawa V = -g e^{-delta r}/r, hbar = m = g = 1). Ecuacion radial de la onda l:
    u'' = [l(l+1)/r^2 + 2 V(r) - 2 E] u,   u(0) = 0,   u(R) = 0 (esfera de pared dura).

Metodo SIN malla ("disparo con exterior exacto"):
  1. serie de Frobenius (10 terminos) hasta r0 = 1e-3;
  2. integracion DOP853 (rtol = 1e-13 por omision) hasta r1 = min(r_ext, R), r_ext = 42/delta
     (alli e^{-delta r} = 5.7e-19 y el potencial se desprecia);
  3. para r1 < r < R la solucion es EXACTAMENTE una combinacion de r j_l(kr), r y_l(kr) (E > 0),
     r i_l(kappa r), r k_l(kappa r) (E < 0) o r^{l+1}, r^{-l} (E = 0); se empalma u, u' en r1 y se
     evalua u(R) en forma cerrada. El costo no depende de R.
  4. el nivel n-esimo se aisla contando nodos (teorema de oscilacion de Sturm) y se afina con brentq.
Tambien: constantes de energia cero y de rango efectivo K(E) = k^{2l+1} cot(eta_l) = -1/a_l + r_l E + P_l E^2.

No modifica nada fuera de articulo_final_v2/. Para los controles importa (solo lectura) comun4.py de E4.
Determinista.
"""
import json
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import spherical_jn, spherical_yn, ive, kve

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)
RES = os.path.join(BASE, "resultados")
FIG = os.path.join(BASE, "figuras")
RAIZ = "/mnt/project-files"
E4 = os.path.join(RAIZ, "fase4", "extensiones", "E4_extension_segun_l")
E2 = os.path.join(RAIZ, "fase4", "extensiones", "E2_cruce_de_cajas")

# referencias de las fases anteriores (E4/LEEME.md); aqui solo se usan para comparar
REF = {"1s": 1.1906124210606, "2s": 0.3102092827139, "2p": 0.2202168066066, "3d": 0.0913451207717}
ESTADOS = {"1s": dict(l=0, n=1, br=(1.1, 1.3)), "2s": dict(l=0, n=2, br=(0.25, 0.4)),
           "2p": dict(l=1, n=1, br=(0.18, 0.26)), "3d": dict(l=2, n=1, br=(0.07, 0.12))}
X_L = {0: math.pi, 1: 4.493409457909064, 2: 5.763459196894550}     # primer cero de j_l
R0 = 1e-3
ATOL = 1e-200


def dfact(n):
    """doble factorial con (-1)!! = 1"""
    return 1 if n <= 0 else n * dfact(n - 2)


def D_l(l):
    return dfact(2 * l + 1) * dfact(2 * l - 1)


def b_l(l):
    return (2 * l + 1) / ((2 * l - 1) * (2 * l + 3))


def guardar(nombre, obj):
    fn = os.path.join(RES, nombre + ".json")
    tmp = fn + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1, default=float)
    os.replace(tmp, fn)
    return fn


def cargar(nombre):
    with open(os.path.join(RES, nombre + ".json")) as f:
        return json.load(f)


def ahora():
    return time.strftime("%Y-%m-%d %H:%M:%S")


# ----------------------------------------------------------------------------- interior
def frobenius(l, delta, E, g=1.0, K=10):
    """a_k de u = r^{l+1} sum a_k r^k para u'' = [l(l+1)/r^2 - 2 g e^{-delta r}/r - 2E] u."""
    c = {j: -2.0 * g * (-delta)**(j + 1) / math.factorial(j + 1) for j in range(-1, K)}
    c[0] += -2.0 * E
    a = [1.0]
    for k in range(1, K + 1):
        a.append(sum(c[j] * a[k - 2 - j] for j in range(-1, k - 1)) / (k * (k + 2 * l + 1)))
    return a


def inicio(l, delta, E, g=1.0, r0=R0):
    a = frobenius(l, delta, E, g)
    u = sum(ak * r0**(k + l + 1) for k, ak in enumerate(a))
    up = sum(ak * (k + l + 1) * r0**(k + l) for k, ak in enumerate(a))
    return u, up


def _rhs(l, delta, E, g):
    cl = l * (l + 1.0)
    exp = math.exp
    E2_ = 2.0 * E
    g2 = 2.0 * g

    def f(r, y):
        u = y[0]
        ed = exp(-delta * r)
        return [y[1], (cl / (r * r) - g2 * ed / r - E2_) * u, u * u, r * u * u, ed * u * u]
    return f


def _nodo(r, y):
    return y[0]


def interior(l, delta, E, R, g=1.0, rtol=1e-13, r_ext=None, partir=True, sin_pared=False):
    """Integra de r0 a r1 = min(r_ext, R). Devuelve dict con u, u' en r1, integrales acumuladas
    I0 = int u^2, I1 = int r u^2, IS = int e^{-delta r} u^2 sobre [0, r1], la parte de I0 e I1 en [0, R/2]
    (si R/2 < r1) y el numero de nodos interiores."""
    r_ext = (42.0 / delta if delta > 0 else R) if r_ext is None else r_ext
    r1 = min(r_ext, R)
    u0, up0 = inicio(l, delta, E, g)
    p = 2 * l + 3
    y = [u0, up0, R0**p / p, R0**(p + 1) / (p + 1), R0**p / p]
    f = _rhs(l, delta, E, g)
    nod = 0
    mitad = None
    tramos = [R0, r1]
    if partir and R0 < 0.5 * R < r1:
        tramos = [R0, 0.5 * R, r1]
    for a, b in zip(tramos[:-1], tramos[1:]):
        s = solve_ivp(f, [a, b], y, method="DOP853", rtol=rtol, atol=ATOL, events=_nodo)
        tope = min(b * (1 - 1e-12), R * (1 - 1e-6)) if sin_pared else b * (1 - 1e-12)
        nod += int(np.sum((s.t_events[0] > a * (1 + 1e-12)) & (s.t_events[0] < tope)))
        y = list(s.y[:, -1])
        if len(tramos) == 3 and b == tramos[1]:
            mitad = (y[2], y[3])
    return dict(r1=r1, u=y[0], up=y[1], I0=y[2], I1=y[3], IS=y[4], mitad=mitad, nodos=nod, r_ext=r_ext)


# ----------------------------------------------------------------------------- exterior exacto
def base_ext(l, E, r, R, r1):
    """Dos soluciones libres independientes (p, q) y sus derivadas en r (escalar o arreglo).
    E > 0: r j_l(kr), r y_l(kr);  E < 0: r i_l, r k_l con factores exponenciales escalados;  E = 0: potencias."""
    r = np.asarray(r, dtype=float)
    if abs(E) < 1e-60:
        return r**(l + 1), (l + 1) * r**l, r**(-l), -l * r**(-l - 1)
    if E > 0:
        k = math.sqrt(2 * E)
        z = k * r
        j, jp = spherical_jn(l, z), spherical_jn(l, z, derivative=True)
        yy, yp = spherical_yn(l, z), spherical_yn(l, z, derivative=True)
        return r * j, j + z * jp, r * yy, yy + z * yp
    ka = math.sqrt(-2 * E)
    z = ka * r
    pre = np.sqrt(math.pi / (2 * z))
    ei = np.exp(z - ka * R)
    ek = np.exp(-(z - ka * r1))
    il, ilm = pre * ive(l + 0.5, z) * ei, pre * ive(l - 0.5, z) * ei
    kl, klm = pre * kve(l + 0.5, z) * ek, pre * kve(l - 0.5, z) * ek
    return r * il, z * ilm - l * il, r * kl, -z * klm - l * kl


def coef_ext(l, E, R, itr):
    """c1, c2 de u_ext = c1 p + c2 q empalmando u y u' en r1."""
    p, dp, q, dq = base_ext(l, E, itr["r1"], R, itr["r1"])
    W = p * dq - q * dp
    c1 = (itr["u"] * dq - itr["up"] * q) / W
    c2 = (p * itr["up"] - dp * itr["u"]) / W
    return float(c1), float(c2)


def u_ext(l, E, R, itr, r):
    c1, c2 = coef_ext(l, E, R, itr)
    p, dp, q, dq = base_ext(l, E, r, R, itr["r1"])
    return c1 * p + c2 * q


def evalua(l, delta, E, R, g=1.0, rtol=1e-13, r_ext=None):
    """(numero de nodos en (0, R) contando el signo de u(R), u(R), datos del interior).
    La cuenta usa: nodos interiores (eventos del integrador) + cambios de signo de la solucion exterior
    exacta muestreada en 4001 puntos de [r1, R] (los nodos de una solucion distan >= pi/k, asi que no se
    pierde ninguno)."""
    itr = interior(l, delta, E, R, g, rtol, r_ext, partir=False)
    if itr["r1"] >= R:
        return itr["nodos"] + (1 if _signo_final(itr) else 0), itr["u"], itr
    rr = np.linspace(itr["r1"], R, 4001)
    ue = u_ext(l, E, R, itr, rr)
    sg = np.sign(ue)
    sg[sg == 0] = 1
    return itr["nodos"] + int(np.sum(sg[1:] != sg[:-1])), float(ue[-1]), itr


def _signo_final(itr):
    # con la caja dentro del alcance: el signo de u(R) frente a (-1)^nodos indica si un nodo mas ya paso por R
    return (itr["u"] > 0) != (itr["nodos"] % 2 == 0)


def nivel(l, delta, R, n, E_guess, w, g=1.0, rtol=1e-13, r_ext=None, obs=True):
    """n-esimo nivel (n = 1 es el mas bajo) de la onda l en la caja de radio R.
    Se busca a con N(a) = n-1 y b con N(b) = n (N = numero de nodos, incluido el que acaba de entrar por R);
    entre a y b hay exactamente un autovalor y u(R) cambia de signo."""
    cache = {}

    def N(E):
        if E not in cache:
            nn, uR, _ = evalua(l, delta, E, R, g, rtol, r_ext)
            cache[E] = (nn, uR)
        return cache[E][0]

    a, b = E_guess - w, E_guess + w
    ww = w
    k = 0
    while N(a) >= n:
        ww *= 2
        a -= ww
        k += 1
        if k > 200 or a < -1.0:
            raise RuntimeError("sin cota inferior")
    ww = w
    k = 0
    while N(b) < n:
        ww *= 2
        b += ww
        k += 1
        if k > 200 or b > 50.0:
            raise RuntimeError("sin cota superior")
    k = 0
    while not (N(a) == n - 1 and N(b) == n):
        m = 0.5 * (a + b)
        if N(m) >= n:
            b = m
        else:
            a = m
        k += 1
        if k > 200:
            raise RuntimeError("no se aislo el nivel")
    F = lambda E: cache[E][1] if E in cache else evalua(l, delta, E, R, g, rtol, r_ext)[1]
    E = brentq(F, a, b, xtol=1e-28, rtol=8.9e-16, maxiter=300)
    out = dict(E=float(E), n_eval=len(cache))
    if obs:
        out.update(observables(l, delta, E, R, g, rtol, r_ext))
    return out


_GLX, _GLW = np.polynomial.legendre.leggauss(240)


def _gl(fun, a, b):
    x = 0.5 * (b - a) * _GLX + 0.5 * (b + a)
    return 0.5 * (b - a) * np.sum(_GLW * fun(x))


def observables(l, delta, E, R, g=1.0, rtol=1e-13, r_ext=None):
    """<r>/R, P_ext = probabilidad en R/2 < r < R, <e^{-delta r}> y nodos del estado de energia E."""
    itr = interior(l, delta, E, R, g, rtol, r_ext, partir=True, sin_pared=True)
    r1 = itr["r1"]
    I0, I1, IS = itr["I0"], itr["I1"], itr["IS"]
    nod = itr["nodos"]
    if r1 >= R:
        m0, m1 = itr["mitad"]
        ext0 = I0 - m0
    else:
        # Forma anclada en la pared: u_ext = s [q(r) p(R) - p(r) q(R)], que se anula exactamente en R. En el autovalor
        # coincide con c1 p + c2 q, pero no amplifica el redondeo de E cuando kappa (R - r1) >> 1 (estado muy ligado
        # en caja grande), donde la componente creciente espuria dominaria la cola.
        pR, _, qR, _ = base_ext(l, E, R, R, r1)
        p1, dp1, q1, dq1 = base_ext(l, E, r1, R, r1)
        f1, df1 = q1 * pR - p1 * qR, dq1 * pR - dp1 * qR
        sc = (itr["u"] * f1 + r1**2 * itr["up"] * df1) / (f1**2 + r1**2 * df1**2)

        def ue(r):
            p, dp, q, dq = base_ext(l, E, r, R, r1)
            return sc * (q * pR - p * qR)
        if itr["mitad"] is not None:            # R/2 < r1 < R
            m0 = itr["mitad"][0]
            e0 = _gl(lambda r: ue(r)**2, r1, R)
            e1 = _gl(lambda r: r * ue(r)**2, r1, R)
            ext0 = (I0 - m0) + e0
        else:                                   # r1 <= R/2
            a0 = _gl(lambda r: ue(r)**2, r1, 0.5 * R)
            a1 = _gl(lambda r: r * ue(r)**2, r1, 0.5 * R)
            ext0 = _gl(lambda r: ue(r)**2, 0.5 * R, R)
            e0 = a0 + ext0
            e1 = a1 + _gl(lambda r: r * ue(r)**2, 0.5 * R, R)
        I0, I1 = I0 + e0, I1 + e1
        # nodos estrictamente interiores: se excluye la pared y la zona donde |u| < 1e-7 del maximo exterior
        # (en un estado ligado con kappa R >> 1 la cola junto a la pared es ruido de redondeo de E; diagnostico, no afecta a E)
        rr = np.linspace(r1, R, 4001)[:-40]
        uu = ue(rr)
        uu = uu[np.abs(uu) > 1e-7 * max(np.max(np.abs(uu)), abs(itr["u"]))]
        sg = np.sign(uu)
        nod += int(np.sum(sg[1:] != sg[:-1]))
    return dict(r_sobre_R=float(I1 / I0 / R), P_ext=float(ext0 / I0), S_HF=float(IS / I0), nodos=int(nod))


# ----------------------------------------------------------------------------- energia cero y rango efectivo
def K_ere(l, delta, E, g=1.0, rtol=1e-13):
    """K(E) = k^{2l+1} cot(eta_l) para E >= 0, y los coeficientes (alfa, beta) de u = alfa F + beta G en r_ext,
    con F = (2l+1)!! r j_l(kr)/k^l -> r^{l+1} y G = -k^{l+1} r y_l(kr)/(2l-1)!! -> r^{-l} (enteras en E).
    K = D_l alfa/beta, D_l = (2l+1)!!(2l-1)!!."""
    r1 = 42.0 / delta
    itr = interior(l, delta, E, 10 * r1, g, rtol, r1, partir=False)
    if E == 0:
        F, dF, G, dG = r1**(l + 1), (l + 1) * r1**l, r1**(-l), -l * r1**(-l - 1)
    else:
        k = math.sqrt(2 * E)
        p, dp, q, dq = base_ext(l, E, r1, 10 * r1, r1)
        cF, cG = dfact(2 * l + 1) / k**l, -k**(l + 1) / dfact(2 * l - 1)
        F, dF, G, dG = cF * p, cF * dp, cG * q, cG * dq
    W = F * dG - G * dF
    al = (itr["u"] * dG - itr["up"] * G) / W
    be = (F * itr["up"] - dF * itr["u"]) / W
    return dict(K=float(D_l(l) * al / be), alfa=float(al), beta=float(be), itr=itr, r1=r1)


def umbral(l, a, b, g=1.0):
    """delta_c: se anula el coeficiente alfa de r^{l+1} de la solucion de energia cero."""
    f = lambda d: (lambda z: z["alfa"] * z["r1"]**(2 * l + 1) / math.hypot(z["beta"], z["alfa"] * z["r1"]**(2 * l + 1)))(K_ere(l, d, 0.0, g))
    return brentq(f, a, b, xtol=1e-16, rtol=8.9e-16, maxiter=200)


def ere_polinomio(l, delta, h, g=1.0, m=5):
    """Ajuste exacto (interpolacion) de K(E) en E = 0, h, ..., (m-1)h: devuelve [K0, K1, K2] = [-1/a, r, P]."""
    Es = [h * j for j in range(m)]
    Ks = [K_ere(l, delta, e, g)["K"] for e in Es]
    co = np.polynomial.polynomial.polyfit(np.array(Es) / h, Ks, m - 1)
    return [float(co[0]), float(co[1] / h), float(co[2] / h**2)], Ks


def constantes_umbral(l, dc):
    """A^2 (amplitud de la cola r^{-l} de la solucion de energia cero normalizada), S = <e^{-delta r}> (l >= 1);
    Sigma = int e^{-delta r} (u/C)^2 (l = 0)."""
    z = K_ere(l, dc, 0.0)
    itr, be, r1 = z["itr"], z["beta"], z["r1"]
    if l == 0:
        return dict(Sigma=float(itr["IS"] / be**2), c_pred=float(2 * itr["IS"] / be**2), alfa_r1_sobre_beta=float(z["alfa"] * r1 / be))
    N = itr["I0"] + be**2 * r1**(1 - 2 * l) / (2 * l - 1)
    return dict(A2=float(be**2 / N), S=float(itr["IS"] / N), N=float(N),
                alfa_r1_sobre_beta=float(z["alfa"] * r1**(2 * l + 1) / be))


def delta_cero(l, n, R, br, g=1.0):
    """delta_0(R): valor de delta en el que el nivel n de la caja R vale exactamente E = 0
    (el n-esimo nodo de la solucion de energia cero cae en R). Es el borde del criterio de signo."""
    def f(d):
        nn, uR, itr = evalua(l, d, 0.0, R, g)
        return uR / math.hypot(itr["u"], itr["r1"] * itr["up"])
    return brentq(f, br[0], br[1], xtol=1e-16, rtol=8.9e-16, maxiter=200)


# ----------------------------------------------------------------------------- estimaciones iniciales
def E_guess_l(l, n, delta, R, cons):
    """Estimacion de la energia del nivel para arrancar la busqueda (la busqueda no depende de que sea buena)."""
    dc = cons["delta_c"]
    if l == 0:
        return math.pi**2 / (8 * R * R), math.pi**2 / (16 * R * R)
    Eb = -cons["S"] * (dc - delta) + (2 * l + 1) * cons["A2"] / (2 * R**(2 * l + 1))
    El = X_L[l]**2 / (2 * R * R)
    Eg = min(Eb, El)
    return Eg, max(0.02 * abs(Eg), 1e-3 * El)
