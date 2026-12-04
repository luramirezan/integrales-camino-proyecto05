"""Cuenta controles (pasa / no pasa / otros) en cada tabla de controles y compara con 471/395/49/27."""
import re, json
F = {
 "Fases 2 y 3": "/home/claude/repo/fase3/secciones/24_tabla_controles.md",
 "Contexto fisico (E1)": "/mnt/project-files/fase4/extensiones/E1_contexto_fisico/controles.md",
 "Cruce onda s (E2)": "/mnt/project-files/fase4/extensiones/E2_cruce_de_cajas/controles.md",
 "Otros perfiles (E3)": "/mnt/project-files/fase4/extensiones/E3_otros_perfiles/controles.md",
 "Extension segun l (E4)": "/mnt/project-files/fase4/extensiones/E4_extension_segun_l/controles.md",
 "Feynman-Kac (E5)": "/mnt/project-files/fase4/extensiones/E5_feynman_kac/controles.md",
 "Cruce generalizado, disparo": "/mnt/project-files/articulo_final_v2/calculos/cruce_l/controles.md",
 "Cruce generalizado, camino": "/mnt/project-files/articulo_final_v2/calculos/camino_l/controles.md",
}
def clas(v):
    v = v.strip().lower().replace("*", "")
    if v.startswith("no aplica"): return "otro"
    if v.startswith("no") : return "no"
    if v.startswith("sí") or v.startswith("si") or v.startswith("pasa"): return "si"
    return "otro"
out = {}; tot = {"n":0,"si":0,"no":0,"otro":0}
for k, f in F.items():
    rows = []; col = None; fallos = []
    for line in open(f, encoding="utf8"):
        if not line.startswith("|"): col = None if not line.strip() else col; continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if col is None:
            hdr = [c.lower() for c in cells]
            idx = [i for i,c in enumerate(hdr) if "pasa" in c or c == "resultado"]
            col = idx[-1] if idx else None; ncol = len(cells); continue
        if set(cells[0]) <= set("-: "): continue
        # celdas con '|' escapado: usar posición desde el final
        v = cells[col - ncol] if len(cells) != ncol else cells[col]
        if cells[0].startswith("K11b"): continue  # informativo, el propio archivo dice que no cuenta
        c = clas(v); rows.append(c)
        if c == "no": fallos.append(cells[0] + ": " + cells[1][:90])
    r = {"n": len(rows), "si": rows.count("si"), "no": rows.count("no"), "otro": rows.count("otro"), "fallos": fallos}
    out[k] = r
    for x in ("n","si","no","otro"): tot[x] += r[x]
    print(f"{k:32s} n={r['n']:4d} pasa={r['si']:4d} no={r['no']:3d} otros={r['otro']:3d}")
    for x in fallos: print("     NO:", x)
print("TOTAL", tot, " (articulo: 471/395/49/27)")
out["TOTAL"] = tot
json.dump(out, open("/home/claude/work/E_forma/conteo_controles.json","w"), ensure_ascii=False, indent=1)
