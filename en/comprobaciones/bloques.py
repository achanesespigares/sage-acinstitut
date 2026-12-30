"""bloques.py · ejecuta todos los bloques de código Sage de los capítulos, en las dos lenguas, y los compara.

    .sage/bin/python en/comprobaciones/bloques.py [-v] [07 12 …]

De cada bloque (los que llevan visualizador y los que no) mira si da error, de qué tipo, y qué números escribe: tienen
que ser los mismos. Los bloques que no son un visualizador se ejecutan después de los del capítulo que van delante.
También comprueba los archivos .py de los capítulos con los doctests de Sage, y que sus programas de Sage real compilan.
"""
import re, subprocess, sys, tempfile
from pathlib import Path
from ejecuta import corre, nuevo, numeros

RAIZ = Path(__file__).resolve().parents[2]
ES = {p.name[:2]: p for p in (RAIZ / "capitulos").glob("[0-9]*.md")}
EN = {p.name[:2]: p for p in (RAIZ / "en" / "chapters").glob("[0-9]*.md")}
ALF = "el alfabeto inglés no tiene Ñ, y el mensaje es otro"
ESPERADOS = {("26", 3): ALF, ("26", 4): ALF, ("26", 7): ALF}


def bloques(p):
    t = p.read_text(encoding="utf-8")
    return [(m[2], re.sub("^" + m[1], "", m[3], flags=re.M)) for m in
            re.finditer(r"^( *)```(\{code-cell\} sage|sage|python)\n(.*?)^\1```$", t, re.S | re.M)]


def doctests(c):
    """El archivo .py del capítulo, comprobado con sage -t (sage-runtests)."""
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "modulo.py"; f.write_text(c, encoding="utf-8")
        t = subprocess.run([Path(sys.executable).with_name("sage-runtests"), "--environment=sage.all", f], capture_output=True, text=True, cwd=d)
        n = re.search(r"\[(\d+) tests?", t.stdout)
        return f"{n and n[1]} doctests; {'pasan todos' if t.returncode == 0 and 'All tests passed' in t.stdout else 'fallan: ' + t.stdout[-1500:] + t.stderr[-500:]}"


def resultado(lista):
    r, antes = [], nuevo()
    for clase, c in lista:
        if "sage: " in c:
            r.append((doctests(c), ""))
        elif clase.endswith("cell} sage"):
            r.append(corre(c)); corre(c, antes)
        else:
            r.append(corre(c, antes))
    return r


malos = total = 0
elegidos = [a for a in sys.argv[1:] if a.isdigit()] or sorted(EN)
for n in elegidos:
    a, b = bloques(ES[n]), bloques(EN[n])
    if len(a) != len(b):
        print(f"✗ {EN[n].name}: {len(a)} bloques en español y {len(b)} en inglés"); malos += 1; continue
    for i, (x, y) in enumerate(zip(resultado(a), resultado(b)), 1):
        total += 1
        dif = [k for k, u, v in (("error", x[1].split(":")[0], y[1].split(":")[0]), ("números", numeros(x[0]), numeros(y[0]))) if u != v]
        if dif and (n, i) in ESPERADOS:
            print(f"· {EN[n].name}, bloque {i}: {ESPERADOS[n, i]}")
        elif dif:
            malos += 1; print(f"✗ {EN[n].name}, bloque {i}: {', '.join(dif)}")
        if "-v" in sys.argv and (dif or y[1] or "doctests" in y[0]):
            for l, r in (("es", x), ("en", y)): print(f"   {i} {l}: {r[1][:150]} | {r[0][-200:]!r}")
print(f"{total} bloques en cada lengua; {malos} diferencias")
sys.exit(bool(malos))
