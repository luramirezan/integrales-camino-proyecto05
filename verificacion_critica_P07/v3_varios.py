import numpy as np
from scipy import integrate, special, optimize
pr = print
# ---------- capa polar (límite eta->0, variable t = theta/sqrt(eta)) ----------
phi = lambda x: np.exp(-x*x/2)/np.sqrt(2*np.pi)
def N_img(t):
    return integrate.quad(lambda u: phi(u-t)*2*u/(t+u) if t+u>0 else 2*phi(u), 0, np.inf, limit=200)[0]
def N_pri(t):
    def f(u):
        a = (t+u)**2/8
        return u/(2*np.pi)*np.exp(-(u-t)**2/2)*np.sqrt(np.pi/a)*special.erf(np.pi*np.sqrt(a))
    return integrate.quad(f, 1e-14, np.inf, limit=200)[0]
pr("capa polar: N_pri(0) =", round(N_pri(0),5), " 2/pi*arctan(pi/2) =", round(2/np.pi*np.arctan(np.pi/2),5), " N_img(0) =", round(N_img(1e-12),5))
r = optimize.minimize_scalar(N_img, bounds=(0.05,2), method="bounded")
pr(f"  imágenes: mínimo {r.fun:.4f} en t = {r.x:.3f}; sup|N-1| = {1-r.fun:.3f};  principal: sup|N-1| = {1-N_pri(0):.3f}")
# ---------- Funk-Hecke: núcleos isótropos ----------
def lam(w, l, eta):
    f = lambda g: 2*np.pi*w(g, eta)*special.eval_legendre(l, np.cos(g))*np.sin(g)
    return integrate.quad(f, 0, min(np.pi, 40*np.sqrt(eta)), limit=400, epsabs=0, epsrel=1e-13)[0]
w_geo = lambda g, e: np.exp(-g*g/(2*e))/(2*np.pi*e)
w_dw  = lambda g, e: w_geo(g, e)*np.sqrt(g/np.sin(g) if g > 1e-12 else 1.0)
w_B   = lambda g, e: np.exp(-(1-np.cos(g))/e)/(2*np.pi*e)
eta = 1e-3
for nom, w in [("geodésica", w_geo), ("DeWitt", w_dw), ("B", w_B)]:
    dE = [-np.log(lam(w, l, eta))/eta - l*(l+1)/2 for l in range(9)]
    pr(f"{nom:9s} eta=1e-3: corrimiento E0 = {dE[0]:+.5f} E1;  dE_l - dE_0 (l=1,2,3,8):",
       ", ".join(f"{dE[l]-dE[0]:+.2e}" for l in (1,2,3,8)), f"| max l<=8: {max(abs(d-dE[0]) for d in dE):.1e}")
pr("  referencia -eta*E_l/6 (l=1,2,3,8):", ", ".join(f"{-eta*l*(l+1)/2/6:+.2e}" for l in (1,2,3,8)))
for e in (1e-2, 1e-3, 1e-4):
    pr(f"  B: -ln(lam_l)/eta / [l(l+1)/2] - 1 para l=1,2 a eta={e:g}:",
       ", ".join(f"{(-np.log(lam(w_B,l,e))/e)/(l*(l+1)/2)-1:.3e}" for l in (1,2)), f"(eta/2 = {e/2:.1e}); N_B-1 = {lam(w_B,0,e)-1:.2e}")
# ---------- rotor ----------
def termo(E, g, tau):  # E en unidades de B, tau = kT/B
    E = E - E.min(); x = np.exp(-E/tau)*g; Z = x.sum(); m1 = (x*E).sum()/Z; m2 = (x*E*E).sum()/Z
    return Z, (m2-m1*m1)/tau**2
l = np.arange(400); Eex = l*(l+1.0); gex = 2*l+1.0
r = optimize.minimize_scalar(lambda t: -termo(Eex, gex, t)[1], bounds=(0.3,2), method="bounded")
pr(f"rotor exacto: C_max = {-r.fun:.4f} k_B en kT/B = {r.x:.3f}")
n = np.arange(200)[:, None]; m = np.arange(200)[None, :]
EA = ((n + 0.5 + np.sqrt(m*m + 0.5))**2).ravel()   # Pöschl-Teller (Friedrichs), unidades de B
gA = np.where(m == 0, 1.0, 2.0).repeat(200, 0).ravel()
r = optimize.minimize_scalar(lambda t: -termo(EA, gA, t)[1], bounds=(1,8), method="bounded")
pr(f"rotor con A (espectro de Pöschl-Teller): C_max = {-r.fun:.4f} k_B en kT/B = {r.x:.2f}")
c2 = 1.4387769  # cm K
for B in (1.92, 1.92253):
    pr(f"  CO, B = {B} cm^-1: Z(5,10,25 K) =", ", ".join(f"{termo(Eex, gex, T/(c2*B))[0]:.4f}" for T in (5,10,25)))
# ---------- M7: H_sim - H_LB por diferencias finitas (hbar = m = R = 1) ----------
th = np.linspace(0.3, 2.8, 6); h = 1e-4
f = lambda t: np.exp(np.sin(3*t)) + t**2
d1 = lambda g, t: (g(t+h)-g(t-h))/(2*h)
P = lambda g: (lambda t: d1(g, t) + 0.5/np.tan(t)*g(t))          # i*p_theta
Hsim = lambda t: -0.5*P(P(f))(t)                                  # (1/2m) p_theta^2
HLB = lambda t: -0.5*(d1(lambda s: np.sin(s)*d1(f, s), t)/np.sin(t))
pr("M7: (H_sim - H_LB) f / f :", np.round((Hsim(th)-HLB(th))/f(th), 5))
pr("    1/8 + 1/(8 sin^2)    :", np.round(1/8 + 1/(8*np.sin(th)**2), 5))
# ---------- M3: extensiones autoadjuntas en m = 0 (Pöschl-Teller, nu = 1/sqrt2) ----------
nu = 1/np.sqrt(2)
pr(f"M3: Friedrichs {0.5*(0.5+nu)**2:.5f}; mixta {0.5*0.5**2:.5f}; (-,-) {0.5*(0.5-nu)**2:.5f}")
