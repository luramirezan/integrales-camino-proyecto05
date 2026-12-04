"""clcomun.py -- utilidades comunes de calculos/camino_l (articulo final v2, proyecto 05, Yukawa).

Criterio de cruce de cajas con la INTEGRAL DE CAMINO (matriz de transferencia con accion de pares de Coulomb) fuera
del estado base: onda p (2p, l = 1) y primer estado excitado de la onda s (2s).
Unidades hbar = m = g = 1, V = -e^{-delta r}/r.

Reutiliza SIN modificar: fase2/codigo (pares, radial, transferencia), fase3/codigo/comun3.py (tablas l = 0),
fase4/extensiones/E4_extension_segun_l/codigo (comun4, pares_l). La cache de las tablas U_1 se redirige a
resultados/tablas/ de ESTA carpeta (pares_l.DIR_CACHE); las tablas l = 0 se leen de la cache de la Fase 2.

Contenido:
  disparo_caja(l, delta, R, nivel)     autovalor de la caja de Dirichlet [0, R] por disparo: integracion numerica
                                       (DOP853, rtol 1e-13) hasta r_m = min(R, 42/delta) y, de alli a R, solucion
                                       libre exacta de la onda l (funciones enteras de z = 2 E r^2, validas para
                                       E > 0, E < 0 y E = 0). Sin malla.
  T_onda(l, delta, R, h, eps)          matriz de transferencia (l = 0: fase2; l = 1: pares_l con K_1 exacto y U_1).
  autovalor(T, r, eps, Eg, nivel, h)   autovalor de T mas cercano a e^{-eps Eg} (shift-invert) y comprobaciones:
                                       numero de nodos del autovector, residuo, minimo de T.
  celda(...)                           receta de la Fase 3 en una caja (h = 0.04, 0.02 con Richardson h^4;
                                       eps = 0.2, 0.1, 0.05 con ley eps^2; error = malla + Trotter + |pared|).
"""
import json
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.sparse.linalg import eigsh

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)
RES = os.path.join(BASE, "resultados")
FIG = os.path.join(BASE, "figuras")
RAIZ = "/mnt/project-files"
BASE_PUB = RAIZ + "/articulo_final_v2/calculos/camino_l"
E4 = os.path.join(RAIZ, "fase4", "extensiones", "E4_extension_segun_l")
E2 = os.path.join(RAIZ, "fase4", "extensiones", "E2_cruce_de_cajas")
sys.path.insert(0, os.path.join(RAIZ, "fase3", "codigo"))
sys.path.insert(0, os.path.join(E4, "codigo"))
import comun4 as c4          # noqa: E402  (anade fase2/codigo)
import pares_l as pl         # noqa: E402
import pares                 # noqa: E402
import radial                # noqa: E402
import transferencia as tr   # noqa: E402
import comun3                # noqa: E402

pl.DIR_CACHE = os.path.join(RES, "tablas")        # cache de U_1 DENTRO de esta carpeta
BETA = tr.BETA_PARED
EPSS = (0.2, 0.1, 0.05)
HS = (0.04, 0.02)

_K = json.load(open(os.path.join(E4, "resultados", "41_constantes_umbral.json")))["constantes"]
DC = {"1s": _K["1s"]["delta_c"], "2s": _K["2s"]["delta_c"], "2p": _K["2p"]["delta_c"]}
A2_2P = _K["2p"]["An2"]          # A^2 de la cola u0 -> A/r de la solucion de energia cero normalizada
S_2P = _K["2p"]["S"]             # <e^{-delta r}> = -dE/d(delta) en el umbral
C0_2S = _K["2s"]["c0_pred"]      # d(1/a)/d(delta) en el umbral 2s (con signo: 1/a = c0 (delta_c - delta))
ESTADOS = {"2p": dict(l=1, nivel=0), "2s": dict(l=0, nivel=1)}


def y_de(E, R):
    return 2.0 * R * R * E / math.pi**2


def Y_de(E, R):
    return 2.0 * R**3 * E / (3.0 * A2_2P)


# ------------------------------------------------------------------ salida
def _limpiar(x):
    if isinstance(x, dict):
        return {str(k): _limpiar(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_limpiar(v) for v in x]
    if isinstance(x, np.ndarray):
        return _limpiar(x.tolist())
    if isinstance(x, (np.floating,)):
        x = float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, np.bool_):
        return bool(x)
    if isinstance(x, float) and not math.isfinite(x):
        return None
    return x


def guardar(nombre, obj):
    fn = os.path.join(RES, nombre + ".json")
    tmp = fn + ".tmp"
    with open(tmp, "w") as f:
        json.dump(_limpiar(obj), f, indent=1, ensure_ascii=False)
    os.replace(tmp, fn)
    return fn


def cargar(nombre):
    with open(os.path.join(RES, nombre + ".json")) as f:
        return json.load(f)


def existe(nombre):
    return os.path.exists(os.path.join(RES, nombre + ".json"))


class Tee:
    def __init__(self, nombre, modo="w"):
        self.f = open(os.path.join(RES, nombre + "_salida.txt"), modo)
        self.o = sys.stdout
        sys.stdout = self

    def write(self, s):
        self.o.write(s); self.f.write(s); self.f.flush()

    def flush(self):
        self.o.flush(); self.f.flush()


def ahora():
    return time.strftime("%Y-%m-%d %H:%M:%S")


# ------------------------------------------------------------------ disparo en la caja (sin malla)
def _CSD(z):
    """C = cos(x), S = sin(x)/x, D = (S - C)/z con z = x^2 (z real de cualquier signo; funciones enteras de z)."""
    if abs(z) < 1.0:
        C = S = D = 0.0
        t = 1.0                                   # (-z)^n
        for n in range(0, 14):
            f2n = math.factorial(2 * n)
            C += t / f2n
            S += t / (f2n * (2 * n + 1))
            if n >= 1:                            # termino n de (S - C)/z = sum_{n>=1} (-1)^n z^{n-1} [..]
                D += (t / z if z != 0 else (-1.0 if n == 1 else 0.0)) * (1.0 / (f2n * (2 * n + 1)) - 1.0 / f2n)
            t *= -z
        return C, S, D
    if z > 0:
        x = math.sqrt(z)
        C, S = math.cos(x), math.sin(x) / x
    else:
        x = math.sqrt(-z)
        C, S = math.cosh(x), math.sinh(x) / x
    return C, S, (S - C) / z


def libres(l, E, r):
    """Dos soluciones de -u''/2 + l(l+1)/(2r^2) u = E u, enteras en E: (phi1, phi1', phi2, phi2').
    l = 0: phi1 = sin(kr)/k, phi2 = cos(kr).   l = 1: phi1 -> r^2, phi2 -> 1/r cuando E -> 0."""
    z = 2.0 * E * r * r
    C, S, D = _CSD(z)
    if l == 0:
        return r * S, C, C, -(z / r) * S
    if l == 1:
        return 3 * r * r * D, 3 * r * (S - D), (C + z * S) / r, (z * C - z * S - C) / (r * r)
    raise ValueError("solo l = 0, 1")


def r_empalme(delta, R):
    return min(R, 42.0 / delta)


def _u_R(l, delta, E, R, nodos=False, r0=1e-3):
    rm = r_empalme(delta, R)
    u0, up0 = c4._inicio(l, delta, E, r0, False)
    s = solve_ivp(c4._rhs(l, delta, E, False, False), [r0, rm], [u0, up0], method="DOP853", rtol=1e-13, atol=1e-200,
                  events=c4._nodo if nodos else None)
    u, up = s.y[0, -1], s.y[1, -1]
    esc = 1.0 / math.hypot(u, rm * up)
    u, up = u * esc, up * esc
    nn = len(s.t_events[0]) if nodos else 0
    if rm >= R:
        return (u, nn) if nodos else u
    p1, d1, p2, d2 = libres(l, E, rm)
    w = p1 * d2 - d1 * p2
    a, b = (u * d2 - up * p2) / w, (up * p1 - u * d1) / w
    q1, _, q2, _ = libres(l, E, R)
    uR = (a * q1 + b * q2) * (rm / R)**l           # escala comoda (no cambia el cero)
    if nodos:
        rr = np.linspace(rm, R, 4001)[:-1]
        vv = np.array([a * libres(l, E, x)[0] + b * libres(l, E, x)[2] for x in rr])
        nn += int(np.sum(np.sign(vv[1:]) != np.sign(vv[:-1])))
        return uR, nn
    return uR


def guess_fd(l, delta, R, nivel, h=None):
    h = 0.05 if h is None else h
    d = c4.fd(c4.V_yukawa_np(delta), l, R, h=h, nev=nivel + 1)
    return d["E"][nivel]


def disparo_caja(l, delta, R, nivel, Eg=None):
    """Autovalor numero `nivel` (0 = mas bajo de la onda l) de la caja [0, R] por disparo. Comprueba los nodos."""
    if Eg is None:
        Eg = guess_fd(l, delta, R, nivel)
    f = lambda E: _u_R(l, delta, E, R)
    w = max(2e-3 * abs(Eg), 2e-4 / R**2)
    lo, hi = Eg - w, Eg + w
    flo, fhi = f(lo), f(hi)
    k = 0
    while flo * fhi > 0:
        k += 1
        if k > 40:
            raise RuntimeError(f"sin cambio de signo (l={l}, delta={delta}, R={R})")
        w *= 2
        lo, hi = Eg - w, Eg + w
        flo, fhi = f(lo), f(hi)
    E = brentq(f, lo, hi, xtol=1e-300, rtol=8.9e-16, maxiter=300)
    # nodos justo por debajo del autovalor (en el autovalor exacto u(R) = 0 puede contarse o no)
    _, nn = _u_R(l, delta, E - max(1e-6 * abs(E), 1e-12 / R**2), R, nodos=True)
    if nn != nivel:
        raise RuntimeError(f"nodos = {nn}, se esperaban {nivel} (l={l}, delta={delta}, R={R}, E={E})")
    return float(E)


# ------------------------------------------------------------------ transferencia
_TAB1 = {}


def tabla_l1(eps):
    if eps not in _TAB1:
        _TAB1[eps] = pl.tabla_richardson_l(1, eps)
    return _TAB1[eps]


def T_onda(l, delta, R, h, eps):
    if l == 0:
        return tr.matriz_T(R, h, eps, W=tr.W_yukawa(delta), tabla=comun3.tabla(eps))
    return pl.matriz_T_l(R, h, eps, 1, W=tr.W_yukawa(delta), tabla=tabla_l1(eps))


def _nodos_vec(v):
    """Cambios de signo del autovector, ignorando las componentes menores que 1e-9 del maximo."""
    a = v[np.abs(v) > 1e-9 * np.abs(v).max()]
    s = np.sign(a)
    return int(np.sum(s[1:] != s[:-1]))


def autovalor(T, r, eps, Eg, nivel, h, R, vecs=False):
    """Autovalor de T mas cercano a e^{-eps Eg} por shift-invert (k = 3 vecinos); E = -ln(lambda)/eps.
    Comprueba que el autovector tiene `nivel` nodos (nivel = 0: Perron-Frobenius; nivel = 1: primer excitado)."""
    t = time.perf_counter()
    sep = 0.5 / R**2                                   # mucho menor que la separacion de niveles (~pi^2/R^2)
    sigma = float(np.exp(-eps * (Eg - sep)))
    lam, v = eigsh(T, k=3, sigma=sigma, which="LM", tol=0)
    Es = -np.log(lam) / eps
    i = int(np.argmin(np.abs(Es - Eg)))
    v0 = v[:, i] * np.sign(v[:, i][np.argmax(np.abs(v[:, i]))])
    res = float(np.linalg.norm(T @ v0 - lam[i] * v0) / np.linalg.norm(v0))
    ob = tr._observables(r, v0, R)
    out = dict(E=float(Es[i]), nodos=_nodos_vec(v0), residuo=res, min_T=float(T.data.min()), N=len(r),
               r_med=ob["r_med"], vecinos=sorted(float(x) for x in Es), t=time.perf_counter() - t)
    if nivel == 0:
        out["perron_min"] = float(v0.min() / np.abs(v0).max())
    if out["nodos"] != nivel:
        raise RuntimeError(f"autovector con {out['nodos']} nodos, se esperaban {nivel} (R={R}, h={h}, eps={eps})")
    if vecs:
        out["v"] = v0
    return out


def E_tr(l, nivel, delta, R, h, eps, Eg):
    T, r = T_onda(l, delta, R, h, eps)
    return autovalor(T, r, eps, Eg, nivel, h, R)


def ext_eps(a01, a005):
    return a005 + (a005 - a01) / 3.0


def combinar(X):
    """Receta de la Fase 3 aplicada a una cantidad X[(h, eps)] (energia o cruce): Richardson h^4, ley eps^2.
    Devuelve mejor valor, y las componentes malla y Trotter de la barra."""
    XhR = {e: (16 * X[(0.02, e)] - X[(0.04, e)]) / 15 for e in EPSS}
    best = ext_eps(XhR[0.1], XhR[0.05])
    gruesa = ext_eps(XhR[0.2], XhR[0.1])
    h002 = ext_eps(X[(0.02, 0.1)], X[(0.02, 0.05)])
    den = abs(XhR[0.1] - XhR[0.05])
    p = float(np.log2(abs(XhR[0.2] - XhR[0.1]) / den)) if den > 0 else float("nan")
    return dict(mejor=float(best), err_malla=float(abs(h002 - best)), err_trotter=float(abs(best - gruesa)),
                orden_trotter=p, hRich={f"{e:g}": float(v) for e, v in XhR.items()})


def R_ef(R, h, eps):
    """Radio efectivo de la pared en la matriz de transferencia (medido en 05_controles.py)."""
    return R + BETA * math.sqrt(eps) - 0.5 * h


def celda(estado, delta, R, verbose=True):
    """Receta completa de la Fase 3 en la caja (delta, R) para el estado '2p' o '2s'. La referencia y el sesgo de
    pared salen del disparo (caja R y cajas R + BETA sqrt(eps))."""
    l, nivel = ESTADOS[estado]["l"], ESTADOS[estado]["nivel"]
    t0 = time.perf_counter()
    Eref = disparo_caja(l, delta, R, nivel)
    crudo, X = {}, {}
    for h in HS:
        for e in EPSS:
            d = E_tr(l, nivel, delta, R, h, e, Eref)
            crudo[f"h{h:g}_eps{e:g}"] = d
            X[(h, e)] = d["E"]
    cb = combinar(X)
    pared = {e: disparo_caja(l, delta, R + BETA * math.sqrt(e), nivel, Eg=Eref) - Eref for e in EPSS}
    pared_ext = ext_eps(pared[0.1], pared[0.05])
    err = cb["err_malla"] + cb["err_trotter"] + abs(pared_ext)
    # variante "pared corrida": la matriz de transferencia ve la pared en R_ef = R + BETA sqrt(eps) - h/2 (BETA sqrt(eps):
    # pared vigilada solo en tiempos discretos; -h/2: la suma de Nystrom llega hasta el ultimo nodo, R - h). A cada
    # (h, eps) se le resta el corrimiento E_disparo(R_ef) - E_disparo(R) y despues se aplica la misma receta.
    pared_h = {(h, e): disparo_caja(l, delta, R_ef(R, h, e), nivel, Eg=Eref) - Eref for h in HS for e in EPSS}
    Xc = {(h, e): X[(h, e)] - pared_h[(h, e)] for h in HS for e in EPSS}
    cc = combinar(Xc)
    out = dict(estado=estado, delta=delta, R=R, E_disparo=Eref, E_mejor=cb["mejor"], err=err,
               err_malla=cb["err_malla"], err_trotter=cb["err_trotter"], pared={f"{e:g}": v for e, v in pared.items()},
               pared_ext=pared_ext, orden_trotter=cb["orden_trotter"], E_hRich=cb["hRich"],
               dif=cb["mejor"] - Eref, compatible=bool(abs(cb["mejor"] - Eref) <= 2 * err),
               corrida=dict(E=cc["mejor"], err=cc["err_malla"] + cc["err_trotter"], orden_trotter=cc["orden_trotter"],
                            dif=cc["mejor"] - Eref),
               nodos=[d["nodos"] for d in crudo.values()], residuo_max=max(d["residuo"] for d in crudo.values()),
               min_T=min(d["min_T"] for d in crudo.values()),
               perron_min=min(d.get("perron_min", 1.0) for d in crudo.values()) if nivel == 0 else None,
               crudo={k: {kk: vv for kk, vv in v.items() if kk != "vecinos"} for k, v in crudo.items()},
               t=time.perf_counter() - t0)
    if verbose:
        print(f"{estado} d={delta:.10f} R={R:<4} E_tr={cb['mejor']:+.9e}+-{err:.1e} disparo={Eref:+.9e} "
              f"dif={out['dif']:+.1e} comp={out['compatible']} pTrot={cb['orden_trotter']:.2f} | pared corrida: "
              f"dif={cc['mejor'] - Eref:+.1e}+-{out['corrida']['err']:.1e} pTrot={cc['orden_trotter']:.2f} "
              f"t={out['t']:.0f}s", flush=True)
    return out


# ------------------------------------------------------------------ corte de la banda (anadido en la revision)
def deficit_banda(l, h, eps):
    """Peso gaussiano que queda fuera de la banda de T (|r - r'| <= nb h, nb h ~ 7 sqrt(eps)):
    def = 1 - h sum_{|d| <= nb} g(d h), g gaussiana de varianza eps. Todos los autovalores de T bajan en el factor
    (1 - def), es decir la energia sube def/eps (constante, no depende de delta ni de R). Identificado y comprobado en
    revision/rev_02_banda_pared.py (rehaciendo T con banda 9.5 sqrt(eps))."""
    tab = tabla_l1(eps) if l == 1 else comun3.tabla(eps)
    nb = int(np.floor(tab.banda / h + 1e-9))
    d = np.arange(nb + 1, nb + 4000)
    return float(2 * h * np.sum(np.exp(-(d * h)**2 / (2 * eps))) / math.sqrt(2 * math.pi * eps))
