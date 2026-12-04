"""01_constantes.py -- constantes de energia cero y de rango efectivo en cada umbral, y predicciones.

Para 1s, 2s (l = 0), 2p (l = 1), 3d (l = 2):
  delta_c (propio, se compara con E4);  A^2, S (l >= 1) o Sigma (l = 0);
  K(E) = k^{2l+1} cot eta_l = -1/a_l + r_l E + P_l E^2 en delta_c (interpolacion en E = 0..4h, dos h);
  c = dK(0)/d delta, c2, r' = dr/d delta por diferencias centrales en delta;
  comprobaciones: r_l = -2[(2l-1)!!]^2/A^2,  c = -r_l S (l >= 1),  c = 2 Sigma (l = 0);
  coeficientes predichos de los cruces (teoria.md).
Salida: resultados/01_constantes.json.  ~1 min.
"""
import math, sys, time
import cl_comun as c
import modelo as m

T0 = time.time()
out = dict(script="01_constantes.py", fecha=c.ahora(), estados={})
for st, d in c.ESTADOS.items():
    l, n = d["l"], d["n"]
    br = (0.30, 0.32) if st == "2s" else d["br"]
    dc = c.umbral(l, *br)
    e = dict(l=l, n=n, delta_c=dc, delta_c_E4=c.REF[st], dif_E4=dc - c.REF[st])
    e.update(c.constantes_umbral(l, dc))
    h = 1e-4 * dc * dc
    (K0, r, P), _ = c.ere_polinomio(l, dc, h)
    (K0b, rb, Pb), _ = c.ere_polinomio(l, dc, 3 * h)
    e.update(h_E=h, K0=K0, r=r, P=P, r_h3=rb, P_h3=Pb, err_r=abs(r - rb), err_P=abs(P - Pb))
    hd = 2e-4 * dc
    pm = {}
    for s in (-2, -1, 1, 2):
        pm[s] = c.ere_polinomio(l, dc + s * hd, h)[0]
    cc = (pm[1][0] - pm[-1][0]) / (2 * hd)
    cc4 = (8 * (pm[1][0] - pm[-1][0]) - (pm[2][0] - pm[-2][0])) / (12 * hd)
    c2 = (pm[1][0] + pm[-1][0] - 2 * K0) / (2 * hd * hd)
    rp = (8 * (pm[1][1] - pm[-1][1]) - (pm[2][1] - pm[-2][1])) / (12 * hd)
    e.update(c=cc4, c_orden2=cc, c2=c2, rp=rp)
    D, b = c.D_l(l), c.b_l(l)
    e.update(D=D, b=b)
    if l == 0:
        e["c_pred_2Sigma"] = 2 * e["Sigma"]
        e["rel_c"] = cc4 / (2 * e["Sigma"]) - 1
        e["r_e"] = r
        # E2/teoria.md: delta* - delta_c = pi^2 r_e/(16 c R^2) + 3 pi^2 r_e^2/(32 c R^3)
        e["alfa_y"] = math.pi**2 * r / (16 * cc4)
        e["beta_y"] = 3 * math.pi**2 * r * r / (32 * cc4)
        e["alfa_rho"] = -(math.pi**2 * (4 + math.pi**2) / (16 * (math.pi**2 - 12))) * r / cc4
        e["y_fijo"] = 0.25
        e["rho_fijo"] = 0.5 - 2 / math.pi**2
        e["Pext_fijo"] = 0.5 - 1 / math.pi
    else:
        A2, S = e["A2"], e["S"]
        e["r_pred_A2"] = -2 * c.dfact(2 * l - 1)**2 / A2
        e["rel_r"] = r / e["r_pred_A2"] - 1
        e["c_pred_rS"] = -r * S
        e["rel_c"] = cc4 / (-r * S) - 1
        q, s2 = 2.0**(1 - 2 * l), 2.0**(2 * l + 1)
        Cc = (2 * l + 1) * A2 / 2
        e["alfa_y"] = Cc * (1 - q) / (3 * S)                       # delta*_y - delta_c = alfa_y R^-(2l+1) (1 + g_y R^-(2l-1))
        e["g_y"] = -(4 - q) / 3 * 2 * D * b / e["r_pred_A2"]
        e["alfa_Y"] = 2 * D * D * b * (1 - q) / ((s2 - 1) * S * e["r_pred_A2"]**2)   # delta*_Y - delta_c = alfa_Y R^-(4l)
        # [revision] primera correccion del cruce de Y para l = 2 (termino de forma P E^2; relativa R^-2):
        # delta*_Y - delta_c = alfa_Y R^-(4l) (1 - gamma_Y/R^2 + O(R^-(2l-1))), gamma_Y = P (2l+1)(s-1)/(2 r s (1-q) nu)
        e["gamma_Y"] = P * (2 * l + 1) * (s2 - 1) / (2 * r * s2 * (1 - q) * (2 * l + 1) * b)
        e["alfa_signo"] = -Cc / S                                  # delta_0(R) - delta_c = alfa_signo R^-(2l+1)
        e["Y_en_cruce_y"] = 1 + (1 - q) / 3
        e["g_Y_umbral"] = -2 * D * b / e["r_pred_A2"]              # Y(delta_c, R) = 1 + g R^-(2l-1)
        e["y_meseta"] = (c.X_L[l] / math.pi)**2
        cola = m.constantes_cola(l)
        e["cola"] = cola
        e["Pi_fijo"] = cola["kappa"] * A2
        e["alfa_Pi"] = e["alfa_y"] * cola["factor_Pi"]
        e["g_Pi_umbral"] = ((2 * l + 1) * cola["fprima"] + cola["kappa"] * cola["nu"]) / cola["kappa"] * A2
    out["estados"][st] = e
    print(st, {k: (f"{v:.10g}" if isinstance(v, float) else v) for k, v in e.items()}, flush=True)
out["tiempo_s"] = time.time() - T0
c.guardar("01_constantes", out)
print("tiempo", out["tiempo_s"])
