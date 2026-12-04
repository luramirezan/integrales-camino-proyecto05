"""04_analisis.py -- ley de convergencia de los cruces, comparacion con las predicciones sin parametros libres,
extrapolacion e intervalos para delta_c, y comparacion con el criterio de signo.

Lee 01_constantes, 02_rejilla_*, 03_cruces_* (rtol 1e-13 y, si existe, 1e-12 como barra numerica).
Reglas fijadas antes de mirar los numeros:
  * exponente p de cada cruce: l = 0: 2 (y, rho, P_ext);  l >= 1: 2l+1 (y, Pi), 4l (Y);
  * barra numerica de un cruce = |d(rtol 1e-13) - d(rtol 1e-12)|; un par es "utilizable" si barra <= 1 % de |d|;
  * extrapolacion de Richardson con el exponente teorico: T_i = (2^p d_{i+1} - d_i)/(2^p - 1);
    valor central = ultimo T utilizable; barra = max(|T_ult - T_penult|, 2 * barra numerica mayor de los pares usados);
  * intervalo sin extrapolar: delta_0(R_max) < delta_c < delta*(ultimo par utilizable)  (delta_0: E = 0 en la caja).
Salida: resultados/04_analisis.json y 04_analisis_salida.txt.  ~1 min (modelo ERE con mpmath).
"""
import math, sys, time, os
import numpy as np
import mpmath as mp
import cl_comun as c
import modelo as m


class Tee:
    def __init__(s, fn):
        s.f = open(fn, "w"); s.o = sys.stdout
    def write(s, x):
        s.o.write(x); s.f.write(x)
    def flush(s):
        s.o.flush(); s.f.flush()


sys.stdout = Tee(os.path.join(c.RES, "04_analisis_salida.txt"))
T0 = time.time()
K = c.cargar("01_constantes")["estados"]
# [revision] referencia de 40 cifras y cruces recalculados en precision arbitraria (revision/resultados/, codigo en revision/)
import json as _json
_REV = os.path.join(c.BASE, "revision", "resultados")
REF40 = {st: x["delta_c"] for st, x in _json.load(open(os.path.join(_REV, "r01_constantes.json")))["estados"].items()}
REVC = _json.load(open(os.path.join(_REV, "r04_comparacion.json")))["estados"]


def dif40(st, dc, d):
    """(dc + d) - delta_c de 40 cifras, sin perder cifras en la resta."""
    with mp.workdps(40):
        return float(mp.mpf(dc) + mp.mpf(d) - mp.mpf(REF40[st]))


RS = [25, 50, 100, 200, 400, 800, 1600]
out = dict(script="04_analisis.py", fecha=c.ahora(), estados={})


def p_teo(l, nb):
    if l == 0:
        return 2
    return 4 * l if nb == "Y" else 2 * l + 1


def pred(l, cons, nb, R):
    """(termino dominante, con primera correccion) de d* = delta* - delta_c."""
    if l == 0:
        if nb == "y":
            return cons["alfa_y"] / R**2, cons["alfa_y"] / R**2 + cons["beta_y"] / R**3
        if nb == "rho":
            return cons["alfa_rho"] / R**2, None
        return None, None
    if nb == "y":
        a = cons["alfa_y"] / R**(2 * l + 1)
        return a, a * (1 + cons["g_y"] / R**(2 * l - 1))
    if nb == "Y":
        a = cons["alfa_Y"] / R**(4 * l)
        return a, (a * (1 - cons["gamma_Y"] / R**2) if l == 2 else None)      # [revision] correccion R^-2 del termino de forma
    return cons["alfa_Pi"] / R**(2 * l + 1), None


for st in ("1s", "2s", "2p", "3d"):
    l, n = c.ESTADOS[st]["l"], c.ESTADOS[st]["n"]
    cons = K[st]; dc = cons["delta_c"]
    A = c.cargar(f"03_cruces_{st}")
    try:
        B = c.cargar(f"03_cruces_{st}_rtol1e-12")
    except Exception:
        B = None
    e = dict(l=l, n=n, delta_c_energia_cero=dc, delta_c_E4=c.REF[st], delta_c_ref40=REF40[st], dif_energia_cero_ref40=dif40(st, dc, 0),
             dif_E4_ref40=dif40(st, c.REF[st], 0), cruces={})
    print(f"\n================ {st}  (l={l}, nivel {n}),  delta_c (energia cero) = {dc:.13f}")
    co = dict(c=cons["c"], c2=cons["c2"], r=cons["r"], rp=cons["rp"], P=cons["P"])
    for nb in (["y", "Y", "Pi"] if l >= 1 else ["y", "rho", "Pext"]):
        p = p_teo(l, nb)
        filas = []
        for R in RS:
            x = A["pares"].get(f"R{R}", {}).get(nb, {})
            if not x.get("ok"):
                filas.append(dict(R=R, ok=False)); continue
            f = dict(R=R, ok=True, d=x["d"], valor=x["valor"])
            if B is not None and B["pares"].get(f"R{R}", {}).get(nb, {}).get("ok"):
                f["barra_num"] = abs(B["pares"][f"R{R}"][nb]["d"] - x["d"])
                f["utilizable"] = bool(f["barra_num"] <= 0.01 * abs(x["d"]))
            f["pred_dom"], f["pred_nlo"] = pred(l, cons, nb, R)
            if nb in ("y", "Y"):
                try:
                    pp = 2 if nb == "y" else 2 * l + 1
                    f["pred_modelo"] = float(m.cruce_modelo(l, co, R, pp, x["d"]))
                    f["dif_modelo_rel"] = f["pred_modelo"] / x["d"] - 1
                except Exception as ex:
                    f["pred_modelo"] = None
            if f["pred_dom"]:
                f["cociente_medido_sobre_dom"] = x["d"] / f["pred_dom"]
            if f["pred_nlo"]:
                f["cociente_medido_sobre_nlo"] = x["d"] / f["pred_nlo"]
            filas.append(f)
        for i in range(len(filas) - 1):
            a, b = filas[i], filas[i + 1]
            if a["ok"] and b["ok"] and a["d"] * b["d"] > 0:
                a["cociente_sucesivo"] = a["d"] / b["d"]
                a["exponente_local"] = math.log2(a["d"] / b["d"])
                a["richardson_d"] = (2**p * b["d"] - a["d"]) / (2**p - 1)        # estimacion de delta_c - delta_c(energia cero)
                a["richardson_delta"] = dc + a["richardson_d"]
        usable = [f for f in filas if f["ok"] and f.get("utilizable", B is None)]
        res = dict(p_teorico=p, cociente_teorico=2**p, filas=filas)
        Ts = [(f["R"], f["richardson_d"], f) for f in filas[:-1] if "richardson_d" in f and f.get("utilizable", B is None)
              and filas[filas.index(f) + 1].get("utilizable", B is None)]
        if len(Ts) >= 2:
            (R1, T1, f1), (R2, T2, f2) = Ts[-2], Ts[-1]
            bn = max([f.get("barra_num", 0.0) for f in usable]) if usable else 0.0
            barra = max(abs(T2 - T1), 2 * bn)
            res["extrapolacion"] = dict(pares=f"{R2}/{2*R2} y {2*R2}/{4*R2}", d=T2, barra=barra, delta_c=dc + T2,
                                        dif_con_E4=dc + T2 - c.REF[st], dentro_de_la_barra=bool(abs(dc + T2 - c.REF[st]) <= barra),
                                        dif_con_ref40=dif40(st, dc, T2), dentro_de_la_barra_ref40=bool(abs(dif40(st, dc, T2)) <= barra))
        # segunda extrapolacion: elimina tambien la primera correccion (exponente p2), solo donde p2 esta derivado
        p2 = {0: p + 1, 1: p + 1}.get(l, p + 3 if nb == "y" else (p + 2 if nb == "Y" else None))   # [revision] Y de l = 2: R^-2
        if p2:
            ok_u = lambda f: f["ok"] and f.get("utilizable", B is None)
            T2s = []
            for i in range(len(filas) - 2):
                if all(ok_u(filas[i + j]) for j in range(3)) and "richardson_d" in filas[i] and "richardson_d" in filas[i + 1]:
                    t2 = (2**p2 * filas[i + 1]["richardson_d"] - filas[i]["richardson_d"]) / (2**p2 - 1)
                    filas[i]["richardson2_d"] = t2
                    T2s.append((filas[i]["R"], t2))
            if len(T2s) >= 2:
                bn = max(f.get("barra_num", 0.0) for f in usable)
                amp = (2**p / (2**p - 1)) * (2**p2 / (2**p2 - 1)) * 2
                barra2 = max(abs(T2s[-1][1] - T2s[-2][1]), amp * bn)
                res["extrapolacion2"] = dict(p2=p2, pares_desde_R=T2s[-1][0], d=T2s[-1][1], barra=barra2, delta_c=dc + T2s[-1][1],
                                             dif_con_E4=dc + T2s[-1][1] - c.REF[st], dentro_de_la_barra=bool(abs(dc + T2s[-1][1] - c.REF[st]) <= barra2),
                                             dif_con_ref40=dif40(st, dc, T2s[-1][1]), dentro_de_la_barra_ref40=bool(abs(dif40(st, dc, T2s[-1][1])) <= barra2))
        if usable:
            res["ultimo_utilizable"] = dict(R=usable[-1]["R"], d=usable[-1]["d"], delta=dc + usable[-1]["d"])
            us4 = [f for f in usable if f["d"] > 0][-4:]
            if len(us4) >= 3:
                pf = np.polyfit(np.log([f["R"] for f in us4]), np.log([f["d"] for f in us4]), 1)
                res["pendiente_loglog_ultimos"] = float(pf[0]); res["R_ajuste"] = [f["R"] for f in us4]
        # [revision] cruces recalculados con el integrador de Taylor en precision arbitraria (incluye el par 3200/6400)
        if nb in REVC[st]["cruces"]:
            rv = REVC[st]["cruces"][nb]
            res["revision_mp"] = dict(max_dif_abs_con_autor=rv["max_dif_abs_con_autor"], p2=rv["p2"], filas=[
                {k: f.get(k) for k in ("R", "d_rev", "dif_abs", "barra_num_autor", "cociente_sucesivo", "exponente_local", "med_sobre_dom",
                                       "med_sobre_nlo", "richardson1_error_real", "richardson2_error_real")} for f in rv["filas"] if f["ok"]])
        e["cruces"][nb] = res
        print(f"--- cruce de {nb}: exponente teorico {p} (cociente {2**p})")
        for f in filas:
            if not f["ok"]:
                print(f"  R={f['R']:<5} sin cruce"); continue
            print(f"  R={f['R']:<5} d*={f['d']:+.6e} barra={f.get('barra_num', float('nan')):.1e} dom={f['pred_dom'] if f['pred_dom'] else float('nan'):.6e} "
                  f"med/dom={f.get('cociente_medido_sobre_dom', float('nan')):.5f} med/nlo={f.get('cociente_medido_sobre_nlo', float('nan')):.5f} "
                  f"modelo={f.get('pred_modelo') if f.get('pred_modelo') else float('nan'):.6e} coc={f.get('cociente_sucesivo', float('nan')):.3f} "
                  f"Rich={f.get('richardson_d', float('nan')):+.2e} valor={f['valor']:.6g}")
        if "extrapolacion" in res:
            x = res["extrapolacion"]
            print(f"  => delta_c = {x['delta_c']:.13f} +- {x['barra']:.1e}  (dif con E4 {x['dif_con_E4']:+.1e}, dentro: {x['dentro_de_la_barra']})")
        if "extrapolacion2" in res:
            x = res["extrapolacion2"]
            print(f"  => (2 pasos, p2={x['p2']}) delta_c = {x['delta_c']:.13f} +- {x['barra']:.1e}  (dif con E4 {x['dif_con_E4']:+.1e}, dentro: {x['dentro_de_la_barra']})")
    # criterio de signo
    sg = []
    for R in RS + [3200]:
        z = A["delta_cero"].get(f"R{R}", {})
        if "d" not in z:
            continue
        pr = cons["alfa_signo"] / R**(2 * l + 1) if l >= 1 else -1.0 / (cons["c"] * R)
        sg.append(dict(R=R, d=z["d"], pred_dom=pr, cociente=z["d"] / pr))
    e["signo"] = sg
    print("--- criterio de signo: d_0(R) = delta_0(R) - delta_c (E = 0 en la caja R)")
    for s in sg:
        print(f"  R={s['R']:<5} d_0={s['d']:+.6e} pred={s['pred_dom']:+.6e} coc={s['cociente']:.5f}")
    # comparacion de costo: ventana de delta mal clasificada con cajas hasta 2R
    comp = []
    for R in RS:
        f = dict(R_mayor=2 * R)
        z = A["delta_cero"].get(f"R{2*R}", {})
        f["ventana_signo"] = abs(z["d"]) if "d" in z else None
        for nb in e["cruces"]:
            x = [q for q in e["cruces"][nb]["filas"] if q["R"] == R][0]
            f["ventana_" + nb] = abs(x["d"]) if x["ok"] else None
        comp.append(f)
    e["ventanas"] = comp
    # intervalo sin extrapolar
    mejor = "Y" if l >= 1 else "y"
    uu = e["cruces"][mejor].get("ultimo_utilizable")
    if uu:
        Rm = 2 * uu["R"]
        z = A["delta_cero"]["R3200"]           # cota inferior rigurosa: la caja mayor disponible
        e["intervalo_sin_extrapolar"] = dict(variable=mejor, R_par=f"{uu['R']}/{Rm}", R_signo=3200, inferior=dc + z["d"], superior=uu["delta"],
                                             ancho=uu["d"] - z["d"], contiene_E4=bool(dc + z["d"] <= c.REF[st] <= uu["delta"]))
        print("--- intervalo sin extrapolar:", e["intervalo_sin_extrapolar"])
    # rejilla: valores en el umbral y en la meseta
    try:
        G = c.cargar(f"02_rejilla_{st}")
        um = []
        for R in G["Rs"]:
            x = G["celdas"][f"R{R}_d0"]
            f = dict(R=R, E=x["E"], y=x["y"], rho=x["r_sobre_R"], P_ext=x["P_ext"])
            if l >= 1:
                f.update(Y=x["Y"], Y_pred=1 + cons["g_Y_umbral"] / R**(2 * l - 1), Pi=x["Pi"], Pi_sobre_fijo=x["Pi"] / cons["Pi_fijo"],
                         Pi_pred_rel=1 + cons["g_Pi_umbral"] / R**(2 * l - 1), y_meseta=G["celdas"][f"R{R}_d0.02"]["y"])
            else:
                f.update(y_pred=0.25 * (1 + cons["r_e"] / R))
            um.append(f)
        e["umbral_en_cajas"] = um
        print("--- en delta_c:")
        for f in um:
            print("  ", {k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in f.items()})
    except Exception as ex:
        print("sin rejilla", ex)
    out["estados"][st] = e
    c.guardar("04_analisis", out)
# valores del modo libre de la caja (por encima del umbral): <r>/R y P_ext de u = x t j_l(x t)
from scipy.special import spherical_jn
libre = {}
for l in (0, 1, 2):
    t = np.linspace(0, 1, 400001)
    u2 = (c.X_L[l] * t * spherical_jn(l, c.X_L[l] * t))**2
    n0 = np.trapezoid(u2, t)
    libre[str(l)] = dict(rho=float(np.trapezoid(t * u2, t) / n0), P_ext=float(np.trapezoid(u2[t >= 0.5], t[t >= 0.5]) / n0),
                         y=float((c.X_L[l] / math.pi)**2), tau_escalon=float(c.X_L[l]**2 / 2))
out["modo_libre"] = libre
print("modo libre:", libre)
out["tiempo_s"] = time.time() - T0
c.guardar("04_analisis", out)
print("tiempo", out["tiempo_s"])
