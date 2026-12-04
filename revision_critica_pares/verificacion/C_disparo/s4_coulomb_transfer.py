"""s4: control de Coulomb (W = 0) de la matriz de transferencia del repo (fase2/codigo), R = 40, para fijar
la metrica de la cifra "Coulomb a 2.2e-7": |E + 1/2| con h = 0.02 sin Richardson, por eps; y con Richardson h^4
(0.04, 0.02) y extrapolacion eps^2 (0.1, 0.05). Copia el codigo a una carpeta temporal para no escribir en el repo.
Salida: s4_coulomb_transfer.json"""
import json, os, shutil, sys, tempfile, warnings
warnings.simplefilter("ignore")
tmp = tempfile.mkdtemp()
shutil.copytree("/home/claude/repo/fase2/codigo", os.path.join(tmp, "codigo"))
os.makedirs(os.path.join(tmp, "resultados", "tablas"), exist_ok=True)
sys.path.insert(0, os.path.join(tmp, "codigo"))
import pares, transferencia as tr
out = {}
E = {}
for eps in (0.2, 0.1, 0.05):
    tb = pares.tabla_richardson(eps)
    for h in (0.04, 0.02):
        d = tr.resolver(40.0, h, eps, W=None, tabla=tb, aviso_pared=False)
        E[(h, eps)] = d["E0"]
        out[f"h{h}_eps{eps}"] = dict(E0=d["E0"], err=d["E0"] + 0.5, r_med_err=d["r_med"] - 1.5)
        print(h, eps, f"E0+0.5={d['E0']+0.5:+.3e}  <r>-1.5={d['r_med']-1.5:+.3e}", flush=True)
EhR = {e: (16 * E[(0.02, e)] - E[(0.04, e)]) / 15 for e in (0.2, 0.1, 0.05)}
Eb = EhR[0.05] + (EhR[0.05] - EhR[0.1]) / 3
out["E_rich_h"] = {str(e): v + 0.5 for e, v in EhR.items()}
out["E_extrapolada_mas_0.5"] = Eb + 0.5
print("Richardson h:", {e: f"{v+0.5:+.2e}" for e, v in EhR.items()}, " extrapolada:", f"{Eb+0.5:+.2e}")
json.dump(out, open("/home/claude/work/C_disparo/s4_coulomb_transfer.json", "w"), indent=1)
