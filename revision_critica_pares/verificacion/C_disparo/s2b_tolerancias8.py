"""s2b: Edwards con tolerancias ~1e-8 (equivalentes a PrecisionGoal/AccuracyGoal 8 de NDSolve), r_max = 50.
Salida: s2b_tolerancias8.json"""
import json, math
from scipy.integrate import solve_ivp, odeint
from scipy.optimize import brentq
DC = 1.19061242106061770534; r0 = 1e-10
f = lambda r, y, mu: [y[1], -2 * math.exp(-mu * r) / r * y[0]]
out = {}
for met in ("RK45", "DOP853", "LSODA", "Radau"):
    for rt, at in ((1e-8, 1e-8), (1e-8, 1e-12), (1e-10, 1e-10)):
        fun = lambda m: solve_ivp(f, [r0, 50], [r0, 1.0], method=met, args=(m,), rtol=rt, atol=at).y[1, -1]
        try: v = brentq(fun, 1.15, 1.25, xtol=1e-15, rtol=8.9e-16)
        except Exception: v = float("nan")
        out[f"{met} rtol={rt} atol={at}"] = v - DC
        print(f"{met:7s} rtol={rt:g} atol={at:g}  mu-dc={v-DC:+.2e}", flush=True)
json.dump(out, open("/home/claude/work/C_disparo/s2b_tolerancias8.json", "w"), indent=1)
