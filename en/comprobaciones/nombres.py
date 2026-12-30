"""nombres.py · ¿tapa algún programa en inglés un nombre de Sage, de Python o del libro que el original no tapaba?

    .sage/bin/python en/comprobaciones/nombres.py

Mira los nombres que se asignan, se definen o se crean con var() en todos los bloques de los capítulos. Los de una letra se
quedan como en español. Escribe los que ya existen en Sage o en Python y en el capítulo en español no se tapaban.
"""
import builtins, re, sys
from pathlib import Path
import sage.all as S

RAIZ = Path(__file__).resolve().parents[2]
SERIE = set(vars(S)) | set(vars(builtins)) | {"in", "is"}
NOMBRE = re.compile(r"^\s*(?:def |class )?([A-Za-z_]\w*)(?=\s*(?:=(?!=)|,\s*\w+(?:,\s*\w+)*\s*=(?!=)|\())|\bfor ([A-Za-z_]\w*)", re.M)


def nombres(p):
    r = set()
    for m in re.finditer(r"^( *)```(?:\{code-cell\} )?sage\n(.*?)^\1```", p.read_text(encoding="utf-8"), re.S | re.M):
        for linea in m[2].split("\n"):
            l = linea.strip()
            for x in re.findall(r"^(?:def|class) (\w+)", l) + re.findall(r"\bfor (\w+) in", l) + re.findall(r"^(\w+)\([\w, ]*\) *=(?!=)", l):
                r.add(x)
            a = re.match(r"^([A-Za-z_]\w*(?:, *[A-Za-z_]\w*)*) *=(?!=)", l)
            if a: r |= {x.strip() for x in a[1].split(",")}
            for x in re.findall(r"\bvar\('([^']*)'\)", l): r |= set(re.split(r"[ ,]+", x))
            d = re.match(r"^def \w+\(([^)]*)\)", l)
            if d: r |= {x.split("=")[0].strip(" *") for x in d[1].split(",") if x.strip()}
    return {x for x in r if len(x) > 1}


# mirados: dentro de una función no tapan nada (un parámetro y una variable local)
VISTOS = {"27-exercise-maker.md": {"seed", "sign"}}

mal = 0
for q in sorted((RAIZ / "en" / "chapters").glob("[0-9]*.md")):
    es = next((RAIZ / "capitulos").glob(q.name[:3] + "*.md"))
    a, b = nombres(es), nombres(q)
    tapa = sorted((b & SERIE) - a - VISTOS.get(q.name, set()))
    if tapa:
        mal += 1
        print(f"✗ {q.name}: {', '.join(tapa)}")
print("nombres revisados;", mal, "capítulos con algo que mirar")
sys.exit(bool(mal))
