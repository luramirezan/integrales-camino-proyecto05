"""Verificación independiente (equipo P05) del núcleo A del artículo P07, por sectores m.
No usa código del grupo P07. Nyström con Gauss-Legendre compuesto, paneles ~ sqrt(eta),
refinados geométricamente cerca de los polos; matriz dispersa en banda."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.special import wofz

def malla(eta, orden=12, nref=10):
    h = np.sqrt(eta)
    # bordes: refinamiento geométrico en [0, h] y [pi-h, pi]
    izq = h * 2.0**(-np.arange(nref, 0, -1)); izq = np.concatenate([[0.0], izq])
    n = int(np.ceil((np.pi - 2*h) / h)); medio = np.linspace(h, np.pi - h, n + 1)
    der = np.pi - izq[::-1]
    bordes = np.unique(np.concatenate([izq, medio, der]))
    x0, w0 = np.polynomial.legendre.leggauss(orden)
    a, b = bordes[:-1, None], bordes[1:, None]
    x = (0.5*(b-a)*x0 + 0.5*(b+a)).ravel(); w = (0.5*(b-a)*w0).ravel()
    return x, w

def F_m(sbar, m, eta, rama):
    """Integral en Delta-phi del factor angular para el sector m."""
    a = sbar**2 / (2*eta)
    if rama == "imagenes":   # phi' sobre R (suma de imágenes)
        return np.sqrt(2*np.pi*eta)/sbar * np.exp(-eta*m*m/(2*sbar**2))
    # rama principal: int_{-pi}^{pi} e^{-a D^2} cos(m D) dD, forma estable con Faddeeva
    sa = np.sqrt(a)
    z = sa*np.pi + 1j*m/(2*sa)
    val = np.exp(-m*m/(4*a)) - np.real(np.exp(-a*np.pi**2) * (-1)**m * wofz(1j*z))
    return np.sqrt(np.pi/a) * val

def matriz(eta, m, rama, corte=14.0, **kw):
    x, w = malla(eta, **kw)
    n = len(x); filas, cols, vals = [], [], []
    ancho = corte*np.sqrt(eta)
    j0 = np.searchsorted(x, x - ancho); j1 = np.searchsorted(x, x + ancho)
    for i in range(n):
        j = np.arange(j0[i], j1[i])
        th, tp = x[i], x[j]
        sbar = np.sin(0.5*(th+tp))
        G = np.sqrt(np.sin(th)*np.sin(tp)) / (2*np.pi*eta) * np.exp(-(th-tp)**2/(2*eta)) * F_m(sbar, m, eta, rama)
        filas.append(np.full(len(j), i)); cols.append(j); vals.append(np.sqrt(w[i]*w[j])*G)
    S = sp.csr_matrix((np.concatenate(vals), (np.concatenate(filas), np.concatenate(cols))), shape=(n, n))
    return 0.5*(S + S.T)

def energias(eta, m, rama, k=3, **kw):
    S = matriz(eta, m, rama, **kw)
    if S.shape[0] < 3000:
        lam = np.linalg.eigvalsh(S.toarray())[::-1][:k]
    else:
        lam = np.sort(sla.eigsh(S, k=k, which="LA", return_eigenvectors=False))[::-1]
    return -np.log(lam)/eta
