---
title: Doctests, Jupyter notebooks and Cython
subtitle: Examples that check themselves, cells that save your work and Python that runs like C
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Chapter 24 ended with two discoveries.

- The examples in Sage's documentation are run one by one, to check that each function does what it says.
- cypari2 and libgap, which Sage uses to talk to PARI and GAP, are written in **Cython**, just like a large part of Sage itself.

And since chapter 0, each program in this book has been in a cell, as in a notebook.

## The question

How do you write an example that checks itself? What is a Jupyter notebook, and how do you use Sage in one? What is Cython, and what do you gain with it?

## The idea

- A **doctest** is an example written in a function's documentation: a line of code and, below it, what it should print. A program runs it and compares the two pieces of **text**, character by character.
- Python comes with the `doctest` module, whose examples start with `>>>`. Sage uses `sage:`, and passes each example through the preparser before running it. `sage -t` checks all the examples in a file.
- A **Jupyter notebook** mixes text and code cells. Behind each notebook there is a **kernel**, the program that runs the cells. Sage has its own, `sagemath`, which preparses each cell before running it.
- **Cython** is Python with C types. It's translated into C and compiled, and a loop can be a hundred times faster. But a C `long` has 64 bits (on Linux and macOS), like Singular's `int` from chapter 24.

## Building it

### 1 · A doctest made by hand

Before using the module, let's do it by hand: each example is an input and the text it should print. You run it, take the text you get and compare the two.

:::{tip} Predict
`double(1/2)` should print `1`. In Sage, does it?
:::

```{code-cell} sage
def double(n):
    return 2*n
tests = [(3, '6'), (1/2, '1'), (2^10, '2048')]
for e, expected in tests:
    got = repr(double(e))
    print(got == expected, got)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/25-doctests-cython-1.json","config":{"titulo":"Comparing text","etiqueta":"repr · the text you see · ==","idea":"A doctest does not compare numbers: it compares text. repr gives the text the console would print, and the test passes if it matches the expected text character by character.","columnas":["e","expected","got"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `repr(double(e))` is the text the console would print: `'6'`, `'1'`, `'2048'`.
- All three match what was expected, and you get three `True`s.
- `double(1/2)` prints `1`, because `1/2` is a fraction in QQ, and 2 · 1/2 = 1 exactly.

That is all a doctest does. The rest is convenience: reading the examples from the documentation, counting the ones that fail and explaining why.

This program uses only integers, fractions and lists: the lab runs all of it in the browser.

### 2 · Python's doctest

Python's `doctest` module looks through the text for lines that start with `>>>`, runs them and compares the output with the line below.

:::{tip} Predict
The examples are inside a string. Do they go through the Sage preparser?
:::

```{code-cell} sage
import doctest
def double(n):
    """
    >>> double(3)
    6
    >>> double(1/2)
    1
    """
    return 2*n
test = doctest.DocTestParser().get_doctest(double.__doc__, globals(), 'double', 'double.py', 0)
doctest.DocTestRunner().run(test)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/25-doctests-cython-2.json","config":{"titulo":"A doctest that fails","etiqueta":"doctest · >>> · Expected · Got","idea":"The preparser does not touch what is inside a string. In the example, 1/2 is Python division, which gives 0.5, and double(0.5) prints 1.0. The doctest expected 1: it fails, and says what it expected and what it got.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `DocTestParser().get_doctest(...)` reads the examples from the string. `test` is displayed as `<DocTest double from double.py:0 (2 examples)>`: two examples.
- `DocTestRunner().run(test)` runs them. The first one passes silently.
- The second one fails: `Expected: 1`, `Got: 1.0`.
- At the end, `TestResults(failed=1, attempted=2)`: one failure out of two.

The Sage preparser turns `1/2` into a fraction, but it doesn't go inside strings. Inside the string, `1/2` is plain Python: the decimal 0.5. And `double(0.5)` multiplies a Sage integer by a `float`, which gives the `float` 1.0, just like the fraction in chapter 22.

**Trap:** the doctest compares text. `1.0` and `1` are the same number, but they aren't written the same way, so the example fails.

### 3 · With the preparser

`preparse` does by hand what the preparser does with each line. If you write the example already preparsed, it passes.

```{code-cell} sage
import doctest
preparse('double(1/2)')
def double(n):
    """
    >>> double(3)
    6
    >>> double(Integer(1)/Integer(2))
    1
    """
    return 2*n
test = doctest.DocTestParser().get_doctest(double.__doc__, globals(), 'double', 'double.py', 0)
doctest.DocTestRunner(verbose=True).run(test)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/25-doctests-cython-3.json","config":{"titulo":"The example, preparsed","etiqueta":"preparse · verbose · ok","idea":"preparse('double(1/2)') gives 'double(Integer(1)/Integer(2))'. With the example written like this, the division is between Sage integers and you get 1. With verbose=True, the doctest reports each example: Trying, Expecting, ok.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `preparse('double(1/2)')` prints `'double(Integer(1)/Integer(2))'`.
- With `verbose=True`, the doctest prints each example: `Trying:` (what it runs), `Expecting:` (what it expects) and `ok`.
- At the end, `TestResults(failed=0, attempted=2)`: both pass.

Nobody writes `Integer(1)/Integer(2)` in an example. That is why Sage has its own doctest: the examples start with `sage:`, and each one goes through the preparser before it runs. This is a file, `mymod.py`, with three Sage-style examples:

```python
def double(n):
    r"""
    Return twice ``n``.

    EXAMPLES::

        sage: double(3)
        6
        sage: double(1/2)
        1
        sage: double(2^10)
        2048
    """
    return 2*n
```

`sage -t mymod.py` checks them, with passagemath too (or with `sage-runtests`, which is the same thing). Among other lines, it prints:

```text
Doctesting 1 file.
    [3 tests, 0.01s wall]
----------------------------------------------------------------------
All tests passed!
```

If an example expects `1.5` and the function returns `3/2`, the report has the same form as Python's: `Failed example`, `Expected: 1.5`, `Got: 3/2`. That is how every function in Sage gets checked.

### 4 · Python or Cython?

The functions you write in a cell are Python functions. Many of Sage's own aren't.

```{code-cell} sage
import sage.arith.misc
is_prime.__module__
sage.arith.misc.__file__.endswith('.py')
type(ZZ(7)).__module__
import sage.rings.integer
sage.rings.integer.__file__.endswith('.py')
sage.rings.integer.__file__.endswith('.so')
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/25-doctests-cython-4.json","config":{"titulo":"Two kinds of files","etiqueta":"__module__ · __file__ · .py · .so","idea":"is_prime is in sage/arith/misc.py, a Python file. The Sage integers are in sage.rings.integer, which is a .so: a compiled library, built from a Cython file, integer.pyx.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `is_prime.__module__` prints `'sage.arith.misc'`, and its file ends in `.py`: the function `is_prime` is written in Python.
- `type(ZZ(7)).__module__` prints `'sage.rings.integer'`, and its file ends in `.so`, not in `.py`: it's a compiled library.
- That `.so` comes from a Cython file, `integer.pyx`: Cython translates it into C, and the C compiler turns it into machine code.

`is_prime(641)`, from chapter 24, goes through both layers. The Python function calls the integer's method, which is compiled. That method looks up 641 in a table of primes; with a larger number, it would call PARI.

The lab doesn't have Sage's internal modules, so this program stops with a message on the first line. Try it with **Real Sage**.

## Jupyter notebooks

A **notebook** is a document with text cells and code cells. Each code cell is run and its result stays below it, saved with the notebook. What runs it is a **kernel**, a separate program that receives the cells and sends back the results.

- With passagemath installed, `jupyter kernelspec list` shows the `sagemath` kernel, which Jupyter calls “passagemath 10.8.14”. There are two more, for PARI: `pari_jupyter` and `xeus-gp`.
- The `sagemath` kernel preparses each cell: `1/3 + 1/6` prints `1/2` and `2^10` prints `1024`, as in the console.
- In a notebook, a cell only prints the value of its **last line**. A cell with `2`, `3`, `print(4)` and `5`, each one on its own line, prints `4` (the `print`) and `5`. The viewer in this book, on the other hand, prints the value of every line that is just an expression, like the Sage console.
- SageMathCell, which runs the **Real Sage** buttons in this book, works the same way: internally, a Jupyter kernel runs each cell.

::::{div}
:class: afondo
### 5 · Cython in real Sage

`cython("...")` compiles the code you give it and leaves its functions in the session. First, the speed: the same sum, in Python and in Cython.

```{anywidget} ../widgets/traza-sage.mjs
{"config":{"tipo":"sagereal","titulo":"Adding up to a million","etiqueta":"cython · cdef long · only in real Sage","idea":"sum_c declares s and k as C longs: the loop becomes a C loop. The result is the same, but the Python version takes something like a hundred times longer. Press the button to see the times on the server.","codigo":"cython(\"\"\"\ndef sum_c(long n):\n    cdef long s = 0\n    cdef long k\n    for k in range(n + 1):\n        s += k\n    return s\n\"\"\")\ndef sum_py(n):\n    s = 0\n    for k in range(n + 1):\n        s += k\n    return s\nimport time\nfor f in [sum_py, sum_c]:\n    t = time.perf_counter()\n    r = f(10^6)\n    t = time.perf_counter() - t\n    print(f.__name__, r, type(r).__name__, round(t*1000, 2), 'ms')"}}
```

- `cdef long s = 0` declares `s` as a C integer, with 64 bits.
- Both give `500000500000`. `sum_py` returns a Sage `Integer`, and `sum_c` returns a Python `int`.
- In SageMathCell, `sum_py` took about 90 ms and `sum_c` less than 1 ms. The times change a little with each run, but the difference is about a hundredfold.

And now, the price of using C types.

```{anywidget} ../widgets/traza-sage.mjs
{"config":{"tipo":"sagereal","titulo":"A long is not a Sage integer","etiqueta":"cython · long · 64 bits","idea":"With long n, the argument is converted into a 64-bit C integer. A square that is too big wraps around, without warning; 1/2 and 2.7 are truncated to 0 and 2, also without warning; and 2^63 no longer fits.","codigo":"cython(\"\"\"\ndef sq(long n):\n    return n*n\n\"\"\")\nprint(sq(7), type(sq(7)))\nprint(sq(2^31), sq(2^32), sq(3037000500))\nprint(sq(1/2), sq(2.7))\nsq(2^63)"}}
```

- `sq(7)` prints `49`, of type `int`: a Python integer, not a Sage one.
- `sq(2^31)` prints `4611686018427387904`, which is correct.
- `sq(2^32)` prints `0`, and `sq(3037000500)` prints `-9223372036709301616`. Both squares go past 2⁶³ − 1 and wrap around, like Singular's `int`.
- `sq(1/2)` prints `0`, and `sq(2.7)` prints `4`: the fraction and the decimal are truncated to an integer, without warning.
- `sq(2^63)` gives `OverflowError: Python int too large to convert to C long`. This is the only case where Cython complains.

**Trap:** with passagemath installed with pip, `cython()` fails on the computer used to write this book: `PackageNotFoundError: fflas-ffpack not found`. Sage looks for that library's header files, and installing with pip doesn't include them. In a full Sage installation, like the one in SageMathCell, it works.

C types are the reason for the speed, and also the danger. That is why the compiled parts of Sage store integers with GMP, which has no limit, and only use C types where it's clear that the number fits.
::::

:::{admonition} The same idea in three languages
:class: seealso
Examples that check themselves, notebooks and fast code (checked with Sage 10.8 and 10.10, Python 3.13 and Julia 1.13; the times are only a guide, measured in SageMathCell and on the author's computer):

| | Sage | Python | Julia |
|---|---|---|---|
| Examples in the documentation | `sage:`, preparsed | `>>>`, not preparsed | `julia>`, in `jldoctest` blocks |
| Who checks them | `sage -t` (`sage-runtests`) | the `doctest` module | the Documenter.jl package |
| Jupyter kernel | `sagemath` | `python3` | IJulia |
| Adding from 0 to 10⁶ in a loop | about 90 ms with `Integer`; less than 1 ms with Cython | about 23 ms | about 4 ms, with nothing extra to do |
| Square of 2³² with 64-bit integers | `0` with a Cython `long` | doesn't happen: `int`s have no limit | `0` with `Int64` |

**A Julia trap:** Julia compiles each function the first time you call it, so an ordinary loop is already almost as fast as Cython. But its integers have 64 bits, like a `long`: `f(n) = n*n` gives `0` with 2³² and `-9223372036709301616` with 3037000500, the same numbers as Cython.
:::

## Connections

- In chapter 2, the preparser turned `1/2` into `Integer(1)/Integer(2)`. Here you've seen that it doesn't go inside strings, and that Sage's doctest applies it to each example.
- In chapter 22, a Sage fraction plus a `float` gave a `float`. The same happens with a Sage integer, and that is why Python's example got `1.0`.
- In chapter 24, Singular's `int` wrapped around when it went past 2⁶³. A Cython `long` does the same.
- Since chapter 0, each viewer has been running a cell, like a notebook, and the **Real Sage** button sends it to a Jupyter kernel.

## What is still missing

With what you've seen so far, you can already build something complete with Sage: a program with functions, with examples that check themselves, that uses the right parents and knows which program does each calculation.

For example, encrypting a message. RSA, the classic public-key cipher, uses what you saw in chapters 17 and 24: large primes, `inverse_mod` and `power_mod`. Can you put together a toy RSA for the classroom? Why is it secure with large primes, and how do you break it with small ones? That is chapter 26, **Toy RSA for the classroom**.

## Exercises

1. **Your first doctest.** In the docstring of `double`, write an example `>>> double(5)` that expects `10`. What does `doctest.DocTestRunner().run(test)` print?

2. **One space too many.** If the example `>>> double(3)` expects `6 `, with a space after it, does it pass?

3. **What Python expects.** In section 2, what would you have to write below `>>> double(1/2)` for Python's doctest to pass?

4. **The hidden xor.** An example `>>> double(2^3)` that expects `16`: does it pass in Python's doctest? What does it get?

5. **More modules.** What do `factor.__module__` and `type(QQ(1/2)).__module__` print?

6. **The last line.** In a notebook, a cell has `a = 2^10`, `a + 1` and `a`, each one on its own line. What does it print?

::::{div}
:class: afondo
7. **More wrapping around.** With the Cython `sq` from section 5, what do `sq(2^33)`, `sq(-7)` and `sq(2^31 + 1)` print?

8. **No types.** In Cython, `def sq_ok(n): return n*n`, without `long`. What do `sq_ok(2^32)`, its type and `sq_ok(1/2)` print?
::::

## Answers

1. `TestResults(failed=0, attempted=1)`: one example, and it passes.
2. No: `Expected: 6 ` versus `Got: 6`, and `TestResults(failed=1, attempted=1)`. The doctest compares the text exactly as it is, and the space counts.
3. `1.0`. Without the preparser, `1/2` is the `float` 0.5, and `double(0.5)` prints `1.0`.
4. It doesn't pass: it gets `2`. In Python, `^` is the bitwise *exclusive or*, and `2^3` is 1. With `sage:`, the preparser turns it into `2**3` and it would pass.
5. `'sage.arith.misc'` and `'sage.rings.rational'`. `factor` is a Python function too; fractions, like integers, are compiled.
6. Only `1024`, the value of `a`. `a + 1` is calculated, but it isn't the last line, and the notebook doesn't print it.

::::{div}
:class: afondo
7. `0`, `49` and `4611686022722355201`. 2⁶⁶ goes around several times and lands on 0. The square of −7 fits, and so does the square of 2³¹ + 1, because it's less than 2⁶³.
8. `18446744073709551616`, of type `Integer`, and `1/4`. Without a type, `n` is any object: it stays as a Sage integer or fraction, and Sage calculates `n*n`, with GMP. It's correct, but not as fast.
::::
