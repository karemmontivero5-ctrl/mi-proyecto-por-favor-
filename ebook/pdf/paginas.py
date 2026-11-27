# Lee el PDF y guarda en qué página empieza cada sección (para el índice).
# Busca el comienzo del primer párrafo de cada sección (más fiable que los títulos).
import json, re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contenido_principal as C
pdf = sys.argv[1]
n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
def norm(t): return re.sub(r"\s+", " ", re.sub(r"-\n", "", t)).replace("**", "")
paginas = [norm(subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout) for i in range(1, n + 1)]
claves = {"intro": C.INTRO["parrafos"][0], "usar": C.COMO_USAR["parrafos"][0], "plan": C.PLAN_21["intro"], "carta": C.CARTA["parrafos"][0]}
for i, c in enumerate(C.CAPITULOS, 1):
    claves[str(i)] = c["parrafos"][0]
res = {}
for k, txt in claves.items():
    frag = " ".join(norm(txt).split()[1:6])
    for i, t in enumerate(paginas, 1):
        if frag in t:
            res[k] = i; break
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(pdf)), "paginas.json"), "w"), ensure_ascii=False)
print(len(res), res)
