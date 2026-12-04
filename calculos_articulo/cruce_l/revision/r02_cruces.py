"""r02_cruces.py <estado> -- REVISION: cruces delta*(R,2R) y borde del signo delta_0(R) con el integrador de Taylor
en precision arbitraria (rev_mp.py), independiente de cl_comun.py. delta_c propio (r01_constantes.json, 40 cifras).
Pares R = 25 ... 3200 (un par mas que el autor). Observables: y (R^2 E), Y (R^{2l+1} E), Pi = R^{2l-1} P_ext (l >= 1);
y, P_ext (l = 0). Semilla de la secante: el valor del autor (si existe) o la prediccion dominante; la raiz se verifica
con g(d) = 0 calculado aqui, asi que no depende de la semilla.
Salida incremental: revision/resultados/r02_cruces_<estado>.json
"""
import json, sys, os, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rev_mp as r
from gmpy2 import mpfr
BASE = "/mnt/project-files/articulo_final_v2/calculos/cruce_l/"
OUT = BASE + "revision/resultados/"
st = sys.argv[1]
obs_lista = sys.argv[2].split(",") if len(sys.argv) > 2 else None
K = json.load(open(OUT + "r01_constantes.json"))["estados"][st]
l, n = K["l"], K["n"]
dc = mpfr(K["delta_c"])
XL = {0: math.pi, 1: 4.493409457909064, 2: 5.763459196894550}
AUT = json.load(open(BASE + "resultados/03_cruces_%s.json" % st))
dc_aut = mpfr(AUT["delta_c"])
if l >= 1:
    A2, S = mpfr(K["A2"]), mpfr(K["S"])
    nu = mpfr((2 * l + 1) ** 2) / ((2 * l - 1) * (2 * l + 3))
else:
    S = mpfr(K["c"]) / 2
fn = OUT + "r02_cruces_%s.json" % st
out = json.load(open(fn)) if os.path.exists(fn) else dict(script="r02_cruces.py", estado=st, delta_c=K["delta_c"], pares={}, delta_cero={})
T0 = time.time()


def guarda():
    json.dump(out, open(fn + ".tmp", "w"), indent=1)
    os.replace(fn + ".tmp", fn)


def E_guess(d, R):
    if l == 0:
        e = mpfr(math.pi ** 2) / (8 * R * R)
        return e, e / 2
    num = S * d + (2 * l + 1) * A2 / (2 * mpfr(R) ** (2 * l + 1))
    den = 1 - nu * A2 / mpfr(R) ** (2 * l - 1)
    e = num / den if den > 0.3 else num
    el = mpfr(XL[l] ** 2) / (2 * R * R)
    e = min(e, el)
    return e, max(abs(e) / 20, el / 1000)


memo = {}


def fm(x):
    return "{0:.32e}".format(x)


def nivel(d, R):
    key = (d, R)
    if key in memo:
        return memo[key]
    prev = [(abs(k[0] - d), k[0], v) for k, v in memo.items() if k[1] == R]
    if prev:
        _, dp, Ep = min(prev)
        Eg, w = Ep + S * (d - dp), abs(S * (d - dp)) / 2 + abs(Ep) * mpfr(10) ** -9
    else:
        Eg, w = E_guess(d, R)
    E = r.nivel(l, dc + d, R, n, Eg, w)
    memo[key] = E
    return E


def Pext(d, R):
    E = nivel(d, R)
    (m, t), _ = r.norma_parcial(l, dc + d, E, [mpfr(R) / 2, R])
    return 1 - m / t


def O(nb, d, R):
    if nb == "y":
        return mpfr(R) ** 2 * nivel(d, R)
    if nb == "Y":
        return mpfr(R) ** (2 * l + 1) * nivel(d, R)
    if nb == "Pi":
        return mpfr(R) ** (2 * l - 1) * Pext(d, R)
    if nb == "Pext":
        return Pext(d, R)


def seed(nb, R):
    x = AUT["pares"].get("R%d" % R, {}).get(nb, {})
    if x.get("ok"):
        return mpfr(x["d"]) + dc_aut - dc, "autor"
    y = AUT["pares"].get("R%d" % (R // 2), {}).get(nb, {})          # par extra: escala del anterior
    p = 2 if l == 0 else (4 * l if nb == "Y" else 2 * l + 1)
    return (mpfr(y["d"]) + dc_aut - dc) / 2 ** p, "escala"


nombres = obs_lista or (["y", "Y", "Pi"] if l >= 1 else ["y", "Pext"])
RS = [25, 50, 100, 200, 400, 800, 1600, 3200]
for R in RS + [6400]:
    k = "R%d" % R
    if k in out["delta_cero"]:
        continue
    s0 = -(2 * l + 1) * A2 / (2 * S * mpfr(R) ** (2 * l + 1)) if l >= 1 else -1 / (2 * S * R)
    f = lambda d: r.uR(l, dc + d, 0, R)
    try:
        d0 = r.secante(f, s0, s0 * mpfr("1.02"))
        nn = r.Nnod(l, dc + d0 * (1 + mpfr(10) ** -20), 0, R)[0]
        out["delta_cero"][k] = dict(d=fm(d0), nodos_dentro=nn, ok=bool(nn == n - 1))
    except Exception as ex:
        out["delta_cero"][k] = dict(error=repr(ex))
    print("delta_0", R, out["delta_cero"][k], flush=True)
guarda()
for R in RS:
    k = "R%d" % R
    fila = out["pares"].setdefault(k, {})
    for nb in nombres:
        if nb in fila:
            continue
        t = time.time()
        memo.clear()
        try:
            s, origen = seed(nb, R)
            g = lambda d: O(nb, d, R) - O(nb, d, 2 * R)
            d = r.secante(g, s * mpfr("0.999"), s * mpfr("1.001"), tolrel=mpfr(10) ** -22)
            resid = g(d)
            dg = (g(d * (1 + mpfr("1e-6"))) - resid) / (d * mpfr("1e-6"))
            fila[nb] = dict(ok=True, d=fm(d), semilla=origen, E_R=fm(nivel(d, R)), E_2R=fm(nivel(d, 2 * R)),
                            valor=fm(O(nb, d, R)), residuo_en_d=float(abs(resid / dg)), t=time.time() - t)
        except Exception as ex:
            fila[nb] = dict(ok=False, error=repr(ex), t=time.time() - t)
        print(st, R, nb, fila[nb], flush=True)
        guarda()
print("fin", time.time() - T0)
