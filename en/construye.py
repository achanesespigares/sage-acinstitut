"""construye.py · monta el libro en inglés en en/_obra y, con --web, lo construye con MyST en /en.

    python3 en/construye.py              capítulos, visualizadores, laboratorio y datos (sin web)
    python3 en/construye.py --web        además, la web en en/_obra/_build/html, lista para copiar a /en
    python3 en/construye.py --graba      antes, vuelve a ejecutar con Sage los programas en inglés de los capítulos y
                                         guarda lo que contestan en en/datos (trazas y gráficos)
    python3 en/construye.py --comprobar  lo mismo, sin guardar nada: se para si algo ha cambiado

Lo que contesta Sage se guarda en el repositorio, como hace el libro en español con datos/: al publicar no hace falta
Sage. Tras cambiar un programa hay que pasar --graba, con el Python que tenga herramientas/requisitos.txt instalado
(por ejemplo, .sage/bin/python en/construye.py --graba).
"""
import json, os, re, shutil, subprocess, sys
from pathlib import Path

EN = Path(__file__).resolve().parent
RAIZ, OBRA = EN.parent, EN / "_obra"
GRABADO = ("trazas", "graficos")
CON_TABLA = ["widgets/traza-sage.mjs", "widgets/rutas.mjs", "herramientas/trazar.py", "herramientas/laboratorio.py", "lab/minisage.py"]
DEL_LAB = ["herramientas/trazar.py", "herramientas/laboratorio.py", "lab/minisage.py", "lab/preparse_sage.py", "lab/nombres_sage.json"]
TITULO_A_FONDO = 'content:"A fondo"', 'content:"In depth"'


def corre(*a, **k):
    subprocess.run([str(x) for x in a], check=True, **k)


shutil.rmtree(OBRA, ignore_errors=True)
OBRA.mkdir()
shutil.copytree(EN / "chapters", OBRA / "chapters")
for f in ("index.md", "myst.yml"):
    shutil.copy(EN / f, OBRA / f)
if (EN / "datos").exists():
    shutil.copytree(EN / "datos", OBRA / "datos")

shutil.copytree(RAIZ / "estilo", OBRA / "estilo")
css = OBRA / "estilo" / "ac-institut.css"
texto = css.read_text(encoding="utf-8")
if texto.count(TITULO_A_FONDO[0]) != 1:
    raise SystemExit("estilo/ac-institut.css: ya no está la cápsula «A fondo»")
css.write_text(texto.replace(*TITULO_A_FONDO) + (EN / "estilo-en.css").read_text(encoding="utf-8"), encoding="utf-8")
(OBRA / "node_modules").symlink_to(RAIZ / "node_modules")
shutil.copy(RAIZ / "package.json", OBRA)

# los visualizadores, el trazador, el puente del laboratorio y el mini-Sage; el preparador es una copia del de Sage y no tiene frases
corre(sys.executable, EN / "traduce.py", *[x for f in CON_TABLA for x in (RAIZ / f, EN / "textos" / f"{Path(f).name}.txt", OBRA / f)])
for f in set(DEL_LAB) - set(CON_TABLA):
    shutil.copy(RAIZ / f, OBRA / f)


def grabaciones(d):
    return {p.relative_to(d).as_posix(): p.read_bytes() for g in GRABADO for p in sorted((d / g).glob("*.*"))}


if "--graba" in sys.argv or "--comprobar" in sys.argv:
    antes = grabaciones(EN / "datos") if (EN / "datos").exists() else {}
    for d in GRABADO:
        shutil.rmtree(OBRA / "datos" / d, ignore_errors=True)
        (OBRA / "datos" / d).mkdir(parents=True)
    corre(sys.executable, "herramientas/trazar.py", *[f"chapters/{c.name}" for c in sorted((OBRA / "chapters").glob("*.md"))], cwd=OBRA)
    # el mapa del capítulo 24 no lo dibuja Sage: es un SVG hecho a mano, traducido en en/datos/graficos
    for f in (EN / "datos" / "graficos").glob("*-map.svg"):
        shutil.copy(f, OBRA / "datos" / "graficos")
    # el trazador reescribe la línea de cada visualizador en el capítulo: tiene que decir lo mismo que en en/chapters
    for c in sorted((EN / "chapters").glob("*.md")):
        a, b = ([json.loads(l) for l in (d / c.name).read_text(encoding="utf-8").split("\n") if re.match(r'\{"(config|archivo)"', l)]
                for d in (EN / "chapters", OBRA / "chapters"))
        if a != b:
            raise SystemExit(f"{c.name}: la configuración de un visualizador o su archivo no son los que se han grabado")
        shutil.copy(c, OBRA / "chapters" / c.name)
    ahora = grabaciones(OBRA / "datos")
    cambian = [f for f in sorted({*antes, *ahora}) if antes.get(f) != ahora.get(f)]
    if "--graba" in sys.argv:
        for f in cambian:                                                             # lo que no ha cambiado no se toca
            (EN / "datos" / f).unlink(missing_ok=True)
            if f in ahora:
                (EN / "datos" / f).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(OBRA / "datos" / f, EN / "datos" / f)
        print(f"{len(ahora)} grabaciones, {len(cambian)} nuevas o cambiadas")
    elif cambian:
        raise SystemExit("ha cambiado lo que contesta Sage: " + ", ".join(cambian))
    else:
        print(f"{len(ahora)} grabaciones, iguales que las guardadas")
if "--web" in sys.argv:
    corre(RAIZ / "node_modules" / ".bin" / "myst", "build", "--html", cwd=OBRA, env={**os.environ, "BASE_URL": "/en"})
    web = OBRA / "_build" / "html"
    shutil.copytree(OBRA / "datos", web / "datos")
    (web / "lab").mkdir()
    for f in DEL_LAB:
        shutil.copy(OBRA / f, web / "lab")
    # las trazas que piden los capítulos y los gráficos que piden las trazas tienen que estar en la web
    pedidos = {(c.name, a) for c in (EN / "chapters").glob("*.md") for a in re.findall(r'"archivo":"([^"]+)"', c.read_text(encoding="utf-8"))}
    for t in sorted((web / "datos" / "trazas").glob("*.json")):
        pedidos |= {(t.name, g) for p in json.loads(t.read_text(encoding="utf-8"))["pasos"] for g in re.findall(r"\x00img:(\S+)", p["salida"])}
    if rotos := [f"{c}: {a}" for c, a in sorted(pedidos) if not (web / a).exists()]:
        raise SystemExit("archivos que no están en la web: " + ", ".join(rotos))
