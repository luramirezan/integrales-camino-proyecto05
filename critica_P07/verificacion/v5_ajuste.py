import numpy as np, json
d = json.load(open("v2_M3.json")); eta = np.array(d["etas"])
Einf = 0.5*(0.5+1/np.sqrt(2))**2
print(f"Friedrichs (Pöschl-Teller): {Einf:.7f}")
for r in ("principal", "imagenes"):
    E = np.array(d[r]); D = Einf - E
    p = np.diff(np.log(D))/np.diff(np.log(eta))
    print(r, "exponente local:", np.round(p, 4))
    sel = eta <= 1e-4
    a = np.exp(np.mean(np.log(D[sel]) - np.log(eta[sel])/np.sqrt(2)))
    print(f"   a (con exponente 1/sqrt2, eta<=1e-4) = {a:.3f}")
    s = (eta >= 1e-4) & (eta <= 1e-2)
    for nom, base in [("eta*ln(eta)", lambda e: np.c_[np.ones_like(e), e*np.log(e), e]),
                      ("eta^(1/sqrt2)+eta", lambda e: np.c_[np.ones_like(e), e**(1/np.sqrt(2)), e])]:
        X = base(eta[s]); c, *_ = np.linalg.lstsq(X, E[s], rcond=None)
        print(f"   ajuste {nom:18s} en [1e-4,1e-2]: E_inf = {c[0]:.6f}, rms = {np.sqrt(np.mean((X@c-E[s])**2)):.1e}")
