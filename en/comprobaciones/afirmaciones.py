"""afirmaciones.py · ¿es verdad lo que dice el texto? Evalúa en Sage las frases «`X` prints `Y`» y los ejercicios.

    .sage/bin/python en/comprobaciones/afirmaciones.py [07 12 …]

1. De cada frase «`X` prints/gives/is `Y`» de un apartado, ejecuta X después del programa que tiene más cerca por encima y
   mira si escribe Y. En las tablas, solo la columna de Sage.
2. De cada ejercicio, ejecuta el código que cita su enunciado y mira si lo que escribe sale en su respuesta.
Lo que no casa se escribe para mirarlo a mano: muchas veces la frase dice otra cosa (Python, Julia, un trozo del valor…).
"""
import os, re, sys, tempfile
from pathlib import Path
from ejecuta import corre, nuevo

RAIZ = Path(__file__).resolve().parents[2]
VERBO = r"(?:prints|gives|is|says|returns|are|would give|gets)"
FRASE = re.compile(r"`([^`]+)`(?:,? [\w ,]{0,40}?)? ?\b" + VERBO + r"\b(?: only| also| just| the| a| an| back)? `([^`]+)`")
plano = lambda s: re.sub(r"\s+", " ", s).strip()
solo = [a for a in sys.argv[1:] if a.isdigit()]
bien = mirar = 0
os.chdir(tempfile.mkdtemp())                    # un ejercicio guarda un dibujo: que no sea en el repositorio


FALTA = re.compile(r"NameError: name '([a-z])' is not defined")


def escribe(codigo, d, antes=()):
    """Lo que escribe, en una línea. Si falta una variable de una letra, la crea con var(); la y de «diff(y, x)», con function()."""
    d = dict(d); corre("forget()", d)
    s, e = corre(codigo, d, 30)
    for _ in range(4):
        m = FALTA.match(e)
        if not m: break
        corre(f"{m[1]} = function('{m[1]}')(x)" if f"diff({m[1]}" in codigo else f"var('{m[1]}')", d)
        s, e = corre(codigo, d, 30)
    return plano(s) if not e else e.split("\n")[0]


for p in sorted((RAIZ / "en" / "chapters").glob("[0-9]*.md")):
    if solo and p.name[:2] not in solo: continue
    t = p.read_text(encoding="utf-8")
    d, en_celda, celda = nuevo(), False, []
    cuerpo = t.split("\n## Exercises", 1)[0].split("\n## Challenges", 1)[0]
    raros = []
    for l in cuerpo.split("\n"):
        if l.startswith("```{code-cell} sage"): en_celda, celda = True, []; continue
        if en_celda and l.startswith("```"):
            en_celda = False; d = nuevo(); corre("forget()", d); corre("\n".join(celda), d); continue
        if en_celda: celda.append(l); continue
        if l.startswith(("{", "```", "|---")): continue
        trozos = [l]
        if l.startswith("|"):
            c = [x.strip() for x in re.split(r"(?<!\\)\|", l)]
            trozos = [c[2]] if len(c) > 2 else []
        for z in trozos:
            for x, y in FRASE.findall(z):
                r = escribe(x, d)
                e = r.split(": ")[0]
                if plano(y) in (r, e, repr(r)) or r.startswith(plano(y) + " [") or re.match(r"\S+ = ", x) and plano(y) == escribe(x.split(" = ")[0], d) or plano(y.rstrip("…")) and plano(y).endswith("…") and r.startswith(plano(y)[:-1]): bien += 1
                elif re.search(r"(?m)^" + re.escape(x) + r" = |^.*\b" + re.escape(x) + r"\b", "\n".join(celda)) and plano(y) == r: bien += 1
                else: raros.append(f"   `{x}` → dice `{y}`, sale {r[:140]!r}")
    # los ejercicios: el código del enunciado, después del último programa que cite («section n») o en limpio
    m = re.search(r"\n## (?:Exercises|Challenges)\n(.*?)\n## Answers\n(.*)", t, re.S)
    if m:
        parte = lambda s: {int(n): x for n, x in re.findall(r"(?ms)^(\d+)\. (.*?)(?=^\d+\. |^:::|\Z)", s)}
        q, a = parte(m[1]), parte(m[2])
        celdas = re.findall(r"(?ms)^```\{code-cell\} sage\n(.*?)^```", cuerpo)
        for n in sorted(q):
            d = nuevo(); corre('forget()', d)
            s = re.search(r"(?:section|step) (\d)|program from section (\d)", q[n])
            if s and int(s[1] or s[2]) <= len(celdas): corre(celdas[int(s[1] or s[2]) - 1], d)
            resp = plano(a.get(n, ""))
            for x in re.findall(r"(?<!`)`([^`\n]+)`(?!`)", q[n]):
                if re.fullmatch(r"[A-Za-z_]\w*|sage:?|>>>.*|\W+", x): continue
                if re.fullmatch(r"var\(.*|\w+ = .*", x): corre(x, d); continue
                r = escribe(x, d)
                if not r: continue
                llano = lambda z: re.sub(r"[ `/]", "", z)
                if r in resp or r.strip("'") in resp or llano(r) in llano(resp): bien += 1
                else: raros.append(f"   ej. {n}: `{x}` escribe {r[:140]!r}; la respuesta: {resp[:160]!r}")
    if raros:
        mirar += len(raros); print(p.name); print("\n".join(raros))
print(f"{bien} afirmaciones comprobadas; {mirar} para mirar a mano")
