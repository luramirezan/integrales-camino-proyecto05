"""Pruebas del solucionador de disparo: Hulthen exacto, sensibilidad a rtol, R0, RM; Coulomb en caja."""
import json, warnings, numpy as np
warnings.simplefilter("ignore")
import solver_disparo as s
out = {}
Vy = s.V
# Hulthen: V=-d/(e^{dr}-1), E=-(1/2)(1-d/2)^2  (libre). Ojo: libre() usa DELTA_C para el barrido; da igual.
s.V = lambda r, d: -d / np.expm1(d * r)
for d in (0.2, 1.0, 1.9, 1.99):
    E, r = s.libre(d) if d < 1.9 else (None, None)
    if E is None:
        # cerca del umbral de Hulthen (d=2): barrido de kappa adaptado
        s.DELTA_C, s.C_PEND = 2.0, 0.5
        E, r = s.libre(d)
        s.DELTA_C, s.C_PEND = 1.1906124210606, 0.741192
    Ex = -0.5 * (1 - d / 2)**2
    out[f"hulthen_{d}"] = dict(E=E, Eexacta=Ex, dif_rel=(E - Ex) / abs(Ex))
    print(f"Hulthen d={d}: E={E:+.15e} exacta={Ex:+.15e} rel={(E-Ex)/abs(Ex):+.1e}")
s.V = Vy
for rt in (1e-10, 1e-11, 1e-12, 1e-13):
    s.RTOL = rt
    E1, r1 = s.libre(0.2); E2, r2 = s.libre(1.19)
    out[f"rtol_{rt:g}"] = [E1, r1, E2, r2]
    print(f"rtol={rt:g}: E(0.2)={E1:+.15e} <r>={r1:.10f}  E(1.19)={E2:+.12e} <r>={r2:.6f}")
s.RTOL = 1e-12
for rm in (1.0, 4.0):
    s.RM = rm
    E1, r1 = s.libre(0.2); E2, r2 = s.libre(1.19)
    print(f"RM={rm}: E(0.2)={E1:+.15e} E(1.19)={E2:+.12e} <r>={r2:.6f}")
    out[f"RM_{rm}"] = [E1, E2, r2]
s.RM = 2.0
json.dump(out, open("test_solver.json", "w"), indent=1)
