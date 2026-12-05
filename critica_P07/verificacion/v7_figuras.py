import numpy as np, json, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy import integrate, special
from nucleoA import F_m
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
AZ, NA = "#1f77e4", "#e8833a"
# ---------------- Fig. R1: capa límite polar ----------------
phi = lambda x: np.exp(-x*x/2)/np.sqrt(2*np.pi)
def lim(t, rama):
    if rama == "imagenes":
        f = lambda u: phi(u-t)*2*u/(t+u) if t+u > 0 else 2*phi(u)
    else:
        f = lambda u: u/(2*np.pi)*np.exp(-(u-t)**2/2)*np.sqrt(8*np.pi)/(t+u)*special.erf(np.pi*(t+u)/np.sqrt(8))
    return integrate.quad(f, 1e-14, np.inf, limit=200)[0]
def fin(t, eta, rama):
    th = t*np.sqrt(eta)
    f = lambda tp: np.sin(tp)/(2*np.pi*eta)*np.exp(-(tp-th)**2/(2*eta))*F_m(np.sin((th+tp)/2), 0, eta, rama)
    return integrate.quad(f, max(1e-14, th-12*np.sqrt(eta)), th+12*np.sqrt(eta), limit=200)[0]
t = np.linspace(0, 8, 161); tp = np.array([0, .15, .3, .45, .6, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 7.5])
fig, ax = plt.subplots(figsize=(6.2, 3.3))
for rama, c, lab in [("principal", AZ, r"Rama principal, $\Delta\phi\in(-\pi,\pi]$ (límite $\eta\to0$)"),
                     ("imagenes", NA, r"Imágenes periódicas (límite $\eta\to0$)")]:
    ax.plot(t, [lim(x, rama) for x in t], color=c, lw=1.6, label=lab)
    for eta, mk in [(1e-2, "o"), (1e-4, "s")]:
        ax.plot(tp, [fin(x, eta, rama) for x in tp], mk, mfc="none", mec=c, ms=4.5)
tt = t[t > 0.8]; ax.plot(tt, 1-1/(4*tt**2), "k--", lw=0.8, label=r"Desarrollo regular $1-1/4t^2$")
ax.plot([], [], "o", mfc="none", mec="k", ms=4.5, label=r"$\eta=10^{-2}$ (finito)")
ax.plot([], [], "s", mfc="none", mec="k", ms=4.5, label=r"$\eta=10^{-4}$ (finito)")
ax.axhline(1, color="0.8", lw=0.6)
ax.annotate(r"$\frac{2}{\pi}\arctan\frac{\pi}{2}=0.639$", (0, 0.639), (0.6, 0.62), color=AZ, fontsize=8, arrowprops=dict(arrowstyle="-", color=AZ, lw=0.6))
ax.annotate("mínimo 0.811 en $t=0.44$", (0.444, 0.8113), (1.3, 0.72), color=NA, fontsize=8, arrowprops=dict(arrowstyle="-", color=NA, lw=0.6))
ax.set_xlabel(r"$t=\theta/\sqrt{\eta}$"); ax.set_ylabel(r"Normalización $N_A$"); ax.set_ylim(0.58, 1.04)
ax.legend(fontsize=7, loc="lower right", frameon=False)
fig.tight_layout(); fig.savefig("figR1_capa_polar.png", dpi=220)
# ---------------- Fig. R2: ley de convergencia de E0^A ----------------
d = json.load(open("v2_M3.json")); eta = np.array(d["etas"]); Einf = 0.5*(0.5+1/np.sqrt(2))**2
fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 3.0))
for r, c, mk, lab in [("principal", AZ, "o", "Rama principal"), ("imagenes", NA, "s", "Imágenes periódicas")]:
    D = Einf - np.array(d[r]); a.loglog(eta, D, mk, mfc="none", mec=c, ms=5, label=lab)
    p = np.diff(np.log(D))/np.diff(np.log(eta)); em = np.sqrt(eta[1:]*eta[:-1])
    b.semilogx(em, p, mk+"-", color=c, mfc="none", ms=4.5, lw=0.8, label=lab)
e = np.logspace(-6.3, -1.8, 50)
a.loglog(e, 0.67*e**(1/np.sqrt(2)), "k-", lw=0.9, label=r"$0.67\,\eta^{1/\sqrt{2}}$")
a.loglog(e, (Einf-d["principal"][0])/1e-2*e, "--", color="0.5", lw=0.8, label=r"$\propto\eta$")
a.axvspan(1e-4, 3e-2, color="0.92", zorder=0); a.text(1.3e-4, 2e-5, "intervalo del\nartículo", fontsize=7, color="0.4")
a.set_xlabel(r"$\eta$"); a.set_ylabel(r"$0.728553-E_0^A/E_1$"); a.legend(fontsize=7, frameon=False)
b.axhline(1/np.sqrt(2), color="k", lw=0.9); b.text(3e-5, 0.716, r"$1/\sqrt{2}=0.7071$", fontsize=8)
b.axhline(1, color="0.5", ls="--", lw=0.8); b.text(2e-6, 0.975, r"$\eta$ o $\eta\ln\eta$ darían 1", fontsize=8, color="0.4")
b.set_ylim(0.6, 1.03); b.set_xlabel(r"$\eta$"); b.set_ylabel("exponente local"); b.legend(fontsize=7, frameon=False, loc="center right")
fig.tight_layout(); fig.savefig("figR2_convergencia.png", dpi=220)
print("ok")
