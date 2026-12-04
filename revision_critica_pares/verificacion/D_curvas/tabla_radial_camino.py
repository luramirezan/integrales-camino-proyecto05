"""Tabla radial vs integral de camino en los ocho delta de 21_barrido_delta.py (fase 3).
Lee /home/claude/repo/fase3/resultados/21_barrido.json (E_tr extrapolada en h=0.02,0.04 y eps=0.1,0.05;
radial de referencia = Richardson h=1/40,1/80 en la MISMA caja R) y anade el valor de caja exacto
del disparo (solver_disparo.caja) y el de espacio libre."""
import json, warnings
warnings.simplefilter("ignore")
import solver_disparo as s
d = json.load(open("/home/claude/repo/fase3/resultados/21_barrido.json"))
g = json.load(open("/home/claude/repo/fase3/resultados/26_transferencia_grande.json"))
filas = []
for p in d["puntos"]:
    t = p.get("tr")
    if not t:
        continue
    dl, R = p["delta"], float(t["R"])
    El, rl = s.libre(dl)
    Ec, rc = s.caja(dl, R, El)
    f = dict(delta=dl, R=R, E_tr=t["E_mejor"], err_tr=t["err"], E_rad_repo=t["radial"]["E0"],
             err_rad_repo=t["radial"]["err"], E_caja_disparo=Ec, E_libre=El, r_libre=rl, r_caja=rc,
             r_tr=t["obs"]["r_med"]["mejor"], err_r_tr=t["obs"]["r_med"]["err"],
             dif_tr_repo=t["dif_rad"], dif_tr_exacta=t["E_mejor"] - Ec, dif_repo_exacta=t["radial"]["E0"] - Ec)
    f["rel_tr_repo"] = f["dif_tr_repo"] / abs(Ec)
    f["rel_tr_exacta"] = f["dif_tr_exacta"] / abs(Ec)
    filas.append(f)
    print(f"d={dl:<5} R={R:<6.0f} E_tr={f['E_tr']:+.10e}+-{f['err_tr']:.1e} E_repo={f['E_rad_repo']:+.10e} "
          f"E_caja={Ec:+.12e} | tr-repo={f['dif_tr_repo']:+.1e} ({f['rel_tr_repo']:+.1e} rel) "
          f"tr-exacta={f['dif_tr_exacta']:+.1e} ({f['rel_tr_exacta']:+.1e}) repo-exacta={f['dif_repo_exacta']:+.1e} "
          f"| E_libre={El:+.12e} <r>_libre={rl:.4f} <r>_caja={rc:.4f} <r>_tr={f['r_tr']:.4f}")
c = g["celdas"]["R12800"]
Ec, rc = s.caja(1.19, 12800.0)
extra = dict(delta=1.19, R=12800, E_tr=c["E_mejor"], err_tr=c["err"], E_caja_disparo=Ec, r_caja=rc,
             r_sobre_R_tr=c["obs"]["r_sobre_R"]["mejor"], err_rR=c["obs"]["r_sobre_R"]["err"],
             dif=c["E_mejor"] - Ec, rel=(c["E_mejor"] - Ec) / abs(Ec))
print("1.19 R=12800:", extra)
mx = max(filas, key=lambda f: abs(f["dif_tr_repo"]))
print(f"max |tr-repo| = {abs(mx['dif_tr_repo']):.2e} en delta={mx['delta']} (absoluta, Hartree reducido)")
mx2 = max(filas, key=lambda f: abs(f["dif_tr_exacta"]))
print(f"max |tr-exacta| = {abs(mx2['dif_tr_exacta']):.2e} en delta={mx2['delta']}")
json.dump(dict(filas=filas, delta119_R12800=extra), open("tabla_radial_camino.json", "w"), indent=1)
