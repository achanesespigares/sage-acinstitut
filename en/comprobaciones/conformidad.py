"""conformidad.py · ¿Escribe el mini-Sage del laboratorio en inglés las mismas trazas que Sage de verdad?

    .sage/bin/python en/construye.py && .sage/bin/python en/comprobaciones/conformidad.py [filtro]

Es la herramienta del libro (herramientas/conformidad.py), con los capítulos y las frases en inglés, y el mismo banco de
pruebas (lab/pruebas). Añade los programas de ejemplo del laboratorio.
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
OBRA = RAIZ / "en" / "_obra"
t = (RAIZ / "herramientas" / "conformidad.py").read_text(encoding="utf-8")
if t.count('"capitulos"') != 1 or t.count('"NoEnElLaboratorio"') != 1:
    raise SystemExit("herramientas/conformidad.py ha cambiado")
(OBRA / "herramientas" / "conformidad.py").write_text(t.replace('"capitulos"', '"chapters"').replace('"NoEnElLaboratorio"', '"NotInTheLab"'), encoding="utf-8")
pruebas = OBRA / "lab" / "pruebas"
shutil.rmtree(pruebas, ignore_errors=True)
shutil.copytree(RAIZ / "lab" / "pruebas", pruebas)
s = (OBRA / "widgets" / "traza-sage.mjs").read_text(encoding="utf-8")
bloque = s[s.index("const LAB_EJEMPLOS = ["):]
bloque = bloque[:bloque.index("\n];")]
aviso = lambda i: "# espera: aviso\n" if i == 6 else ""  # el sexto es «Something the lab can't do yet»
for i, m in enumerate(re.finditer(r'codigo:\s*"((?:[^"\\]|\\.)*)"', bloque), 1):
    (pruebas / f"ejemplo-{i:02d}.sage").write_text(aviso(i) + json.loads('"' + m[1] + '"') + "\n", encoding="utf-8")
print(len(list(pruebas.glob("ejemplo-*"))), "programas de ejemplo del laboratorio")
sys.exit(subprocess.run([sys.executable, "herramientas/conformidad.py", *sys.argv[1:]], cwd=OBRA).returncode)
