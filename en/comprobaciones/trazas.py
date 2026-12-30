"""trazas.py · ¿Hacen lo mismo los programas en inglés que los del original? Compara las trazas grabadas, paso a paso.

    python3 en/comprobaciones/trazas.py [-v]

De cada programa: los mismos pasos, en las mismas líneas; las mismas funciones abiertas; los mismos padres; los mismos
números y valores lógicos en la memoria, en la tabla y en la consola; y el mismo tipo de error. Lo que se sale de ahí se
escribe: tiene que estar en ESPERADOS y en en/diferencias.txt.
"""
import json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
clave = lambda p: p.stem[:2] + "-" + p.stem.rsplit("-", 1)[1]
es = {clave(p): p for p in (RAIZ / "datos" / "trazas").glob("*.json")}
en = {clave(p): p for p in (RAIZ / "en" / "datos" / "trazas").glob("*.json")}
NUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?:e-?\d+)?(?:/\d+)?|\bTrue\b|\bFalse\b|\bNone\b|\+Infinity")
numeros = lambda t: sorted(NUM.findall(t if isinstance(t, str) else json.dumps(t, ensure_ascii=False)))
error = lambda p: (re.match(r"\w+", p.get("excepcion") or "") or [""])[0]
# los que cambian a propósito: programa → por qué
ALFABETO = "el alfabeto inglés no tiene Ñ, y el mensaje es otro"
ESPERADOS = {"26-3": ALFABETO, "26-4": ALFABETO, "26-6": ALFABETO}

mal = vistos = 0
if set(es) != set(en):
    print("faltan o sobran trazas:", sorted(set(es) ^ set(en))); mal += 1
for k in sorted(set(es) & set(en)):
    a, b = (json.loads(d[k].read_text(encoding="utf-8")) for d in (es, en))
    dif = []
    if a["codigo"].count("\n") != b["codigo"].count("\n"): dif.append("no tienen las mismas líneas")
    if len(a["pasos"]) != len(b["pasos"]): dif.append(f"pasos: {len(a['pasos'])} y {len(b['pasos'])}")
    if list(map(numeros, a["filas"])) != list(map(numeros, b["filas"])): dif.append("la tabla de traza no tiene los mismos números")
    for i, (p, q) in enumerate(zip(a["pasos"], b["pasos"])):
        for c in ("linea", "vuelta", "fila"):
            if p.get(c) != q.get(c): dif.append(f"paso {i}: {c} {p.get(c)} y {q.get(c)}")
        if len(p.get("pila") or []) != len(q.get("pila") or []): dif.append(f"paso {i}: funciones abiertas")
        if sorted(p["padres"].values()) != sorted(q["padres"].values()): dif.append(f"paso {i} (línea {p['linea']}): los padres")
        if sorted(map(numeros, p["repr"].values())) != sorted(map(numeros, q["repr"].values())):
            dif.append(f"paso {i} (línea {p['linea']}): la memoria no tiene los mismos números")
        if numeros(p["salida"]) != numeros(q["salida"]) or p["salida"].count("\n") != q["salida"].count("\n"):
            dif.append(f"paso {i} (línea {p['linea']}): la consola no tiene los mismos números")
        if error(p) != error(q): dif.append(f"paso {i}: error «{p.get('excepcion')}» y «{q.get('excepcion')}»")
        if (p.get("motor") is None) != (q.get("motor") is None): dif.append(f"paso {i}: quién calcula")
    if dif and k in ESPERADOS:
        vistos += 1; print(f"· {en[k].stem}: {ESPERADOS[k]}")
    elif dif:
        mal += 1; print(f"✗ {en[k].stem}: {dif[0]}" + (f" (y {len(dif) - 1} más)" if len(dif) > 1 else ""))
        if "-v" in sys.argv: print("   " + "\n   ".join(dif[1:8]))
print(f"{len(set(es) & set(en))} programas comparados; {vistos} cambian a propósito; {mal} sin explicar")
sys.exit(bool(mal))
