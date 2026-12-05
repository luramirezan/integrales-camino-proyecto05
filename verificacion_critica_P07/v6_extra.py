import numpy as np
from scipy import integrate, special, sparse
from scipy.sparse.linalg import eigsh
from nucleoA import energias, F_m
pr = print
# S1 y S3 con el núcleo cuerda (prefactor plano (2 pi eta)^(-d/2))
for eta in (1e-2, 1e-3):
    lam1 = lambda n: np.sqrt(2*np.pi/eta)*special.ive(n, 1/eta)          # S1: Funk-Hecke exacto
    E1 = [-np.log(lam1(n))/eta - n*n/2 for n in range(4)]
    def lam3(l):  # S3: medida 4 pi sin^2 g, armónicos sin((l+1)g)/((l+1) sin g)
        f = lambda g: 4*np.pi*np.sin(g)**2*(2*np.pi*eta)**-1.5*np.exp(-(1-np.cos(g))/eta)*np.sin((l+1)*g)/((l+1)*np.sin(g))
        return integrate.quad(f, 1e-12, min(np.pi, 40*np.sqrt(eta)), limit=400, epsrel=1e-13)[0]
    E3 = [-np.log(lam3(l))/eta - l*(l+2)/2 for l in range(4)]
    pr(f"eta={eta:g}  S1: N-1 = {lam1(0)-1:+.3e} (eta/8 = {eta/8:.3e}); corrimiento E_n - n^2/2 =", np.round(E1, 4))
    pr(f"          S3: N-1 = {lam3(0)-1:+.3e} (-3eta/8 = {-3*eta/8:.3e}); corrimiento E_l - l(l+2)/2 =", np.round(E3, 4))
# N_A(theta=0) con rama principal a eta finito
def NA0(eta):
    f = lambda tp: np.sin(tp)/(2*np.pi*eta)*np.exp(-tp*tp/(2*eta))*F_m(np.sin(tp/2), 0, eta, "principal")
    return integrate.quad(f, 1e-14, np.pi, limit=400)[0]
pr("N_A(0), rama principal: eta=0.1 ->", round(NA0(0.1), 4), "; eta=0.01 ->", round(NA0(0.01), 4))
# extrapolación lineal en [0.005, 0.1]
et = np.array([0.1, 0.05, 0.03, 0.02, 0.01, 0.005])
for rama in ("imagenes", "principal"):
    E = np.array([energias(e, 0, rama, k=1)[0] for e in et])
    c = np.polyfit(et, E, 1)
    pr(f"extrapolación lineal en [0.005,0.1] ({rama}): E(0) = {c[1]:.4f}")
# estado base de H_sim = H_LB + E1[1/8 + 1/(8 sin^2)] en m = 0 (chi = sqrt(sin) Theta), dominio de Friedrichs
for N in (4000, 16000, 64000):
    h = np.pi/N; th = h*np.arange(1, N)
    d = 1/h**2 - 0.25/np.sin(th)**2*0 + 0.0
    V = -0.25/np.sin(th)**2 + 0.25/np.sin(th)**2   # (m^2-1/4)/s^2 - 1/4 + 2*(1/8 + 1/(8 s^2)) con m=0
    main = 0.5*(2/h**2 + V - 0.25 + 0.25); off = -0.5/h**2*np.ones(N-2)
    H = sparse.diags([off, main, off], [-1, 0, 1])
    pr(f"H_sim (m=0), N={N}: E0 = {eigsh(H, k=1, sigma=0, which='LM', return_eigenvectors=False)[0]:.5f} E1")
