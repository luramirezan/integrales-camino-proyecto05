"""Cuenta palabras y números del resumen del artículo entregado y de la propuesta nueva; busca colisiones de notación."""
import re, json, sys
tex = open('/home/claude/work/articulo_6p_entregado.tex', encoding='utf8').read()
def contar(txt):
    t = re.sub(r'\\ee\{([^}]*)\}\{([^}]*)\}', r'\1e\2', txt)
    t = re.sub(r'\\cite\{[^}]*\}', '', t)
    nums = re.findall(r'(?<![A-Za-z_\\^{])\d+(?:\.\d+)?(?:e-?\d+)?', t)
    plano = re.sub(r'\$[^$]*\$', ' X ', t); plano = re.sub(r'\\[a-zA-Z]+', ' ', plano)
    palabras = re.findall(r'[A-Za-zÁÉÍÓÚáéíóúñÑüX0-9]+', plano)
    return len(palabras), nums
m = re.search(r'\\textbf\{Resumen:\}\}\s*\{\\small(.*?)\\par\}', tex, re.S)
res = m.group(1)
w, n = contar(res)
print("Resumen entregado: palabras ~", w, "; números:", len(n)); print(n)
nuevo = open('/home/claude/work/E_forma/resumen_nuevo.tex', encoding='utf8').read() if len(sys.argv)>1 else ''
out = {"entregado": {"palabras": w, "numeros": len(n), "lista": n}}
if nuevo:
    w2, n2 = contar(nuevo); print("Resumen nuevo: palabras ~", w2, "; números:", len(n2), n2)
    out["nuevo"] = {"palabras": w2, "numeros": len(n2), "lista": n2}
# colisiones
body = tex.split(r'\begin{thebibliography}')[0]
pats = {"a unidad": r'\$a=\\hb\^2', "1/a (dispersion)": r'1/a', "a_s": r'a_s', "R(r)": r'rR\(r\)', "gamma": r'\\gamma', "gamma_Y": r'\\gamma_Y',
        "y=": r'(?<![A-Za-z\\])y(?![A-Za-z])', "Y": r'(?<![A-Za-z\\])Y(?![A-Za-z])', "S": r'(?<![A-Za-z\\])S(?![A-Za-z])', "s=2^": r's=2\^',
        "metodo A/B": r'\\emph\{A\}|\(A\)|\(B\)|método A|método B|, A|, B', "A r^-l": r'A\\,r\^\{-\\ell\}|A\^2', "B(delta)": r'B\(\\delta\)',
        "espacio libre": r'espacio libre'}
for k,p in pats.items():
    out.setdefault("notacion", {})[k] = len(re.findall(p, body)); print(f"{k:20s}", len(re.findall(p, body)))
for mm in re.finditer('espacio libre', body):
    print("  ...", body[max(0,mm.start()-90):mm.end()+40].replace("\n"," "))
json.dump(out, open('/home/claude/work/E_forma/conteos_forma.json','w'), ensure_ascii=False, indent=1)
