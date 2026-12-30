"""ejecuta.py · ejecuta bloques de Sage como la consola, sin el grabador. Lo usan consola.py, bloques.py y afirmaciones.py."""
import ast, contextlib, io, re, signal, sys, traceback
import sage.all
from sage.repl.preparse import preparse


class Tarda(Exception):
    pass


def _reloj(*_):
    raise Tarda("más de 60 s")


def nuevo():
    d = {"__name__": "__main__"}
    exec("from sage.all import *", d)
    d["x"] = d["SR"].var("x")
    return d


def corre(codigo, d=None, segundos=60):
    """(lo que escribe la consola, el error o "") de un programa: cada línea suelta escribe su valor."""
    d = nuevo() if d is None else d
    out = io.StringIO()
    antes, signal_antes = sys.displayhook, signal.signal(signal.SIGALRM, _reloj)
    sys.displayhook = lambda v: v is None or print(repr(v))
    signal.alarm(segundos)
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            try:
                for nodo in ast.parse(preparse(codigo, reset=True)).body:
                    exec(compile(ast.Interactive([nodo]), "<programa>", "single"), d)
                error = ""
            except (Exception, KeyboardInterrupt) as e:
                error = (type(e).__name__ + ": " + str(e)).strip()
    finally:
        signal.alarm(0); signal.signal(signal.SIGALRM, signal_antes); sys.displayhook = antes
    return out.getvalue(), error


NUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?:e[-+]?\d+)?(?:/\d+)?|\bTrue\b|\bFalse\b")
numeros = lambda t: sorted(NUM.findall(t))
