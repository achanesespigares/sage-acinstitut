"""consola.py · ¿Dice la consola del visualizador lo mismo que Sage al ejecutar el programa sin el grabador?

    .sage/bin/python en/comprobaciones/consola.py

Mira los programas grabados de las dos lenguas. Una diferencia que sale igual en español es del libro, no de la traducción,
y se cuenta aparte.
"""
import json, re, subprocess, sys
from pathlib import Path
from ejecuta import corre

RAIZ = Path(__file__).resolve().parents[2]
clave = lambda p: p.stem[:2] + "-" + p.stem.rsplit("-", 1)[1]


def mira(p):
    t = json.loads(p.read_text(encoding="utf-8"))
    u = t["pasos"][-1]
    s, e = corre(t["codigo"])
    ultimo = [x["excepcion"] for x in t["pasos"] if x.get("excepcion")][-1:] or [""]
    v = u["salida"].rstrip("\n"), ultimo[0].split("\n")[0]
    r = s.rstrip("\n"), e.split("\n")[0]
    # el grabador escribe además el traceback y, en vez de «Graphics object…», el dibujo
    sin = lambda x: re.sub(r"\x00img:\S+|Graphics(3d)? [Oo]bject.*", "<dibujo>", re.sub(r"\n?Traceback \(most.*", "", re.sub(r"0x[0-9a-f]+", "0x", x), flags=re.S))
    return None if (sin(v[0]), v[1]) == (sin(r[0]), r[1]) else f"\n     visor: {v[0][-200:]!r} {v[1][:120]!r}\n     Sage:  {r[0][-200:]!r} {r[1][:120]!r}"


def solo(p):
    """Otra vez, en un proceso nuevo: los programas de antes pueden haber dejado algo puesto."""
    return mira(p) and subprocess.run([sys.executable, __file__, str(p)], capture_output=True, text=True).stdout


if len(sys.argv) > 1 and sys.argv[1].endswith(".json"):
    print(mira(Path(sys.argv[1])) or "", end=""); sys.exit()
es = {clave(p): p for p in (RAIZ / "datos" / "trazas").glob("*.json")}
mal = igual = total = 0
for p in sorted((RAIZ / "en" / "datos" / "trazas").glob("*.json")):
    total += 1
    d = solo(p)
    if not d: continue
    if solo(es[clave(p)]):
        igual += 1; print(f"· {p.stem}: también en español" + (d if "-v" in sys.argv else ""))
    else:
        mal += 1; print(f"✗ {p.stem}{d}")
print(f"{total} programas; {igual} con una diferencia que también está en español; {mal} solo en inglés")
sys.exit(bool(mal))
