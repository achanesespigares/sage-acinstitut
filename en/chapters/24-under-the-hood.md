---
title: What lies underneath
subtitle: The programs that do the calculations, and how to talk to them with no go-between
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Chapter 23 ended with a list: MPFR, the processor, MPFI, Arb… and before that GMP, PARI, FLINT, LinBox, NTL, Maxima, Pynac.

Since chapter 0, the viewer has been telling you **who does the calculation** on each line. It's almost never Sage.

## The question

How many programs are there underneath Sage? How does Sage talk to them? Can you talk to them directly, in their own language?

## The idea

- Sage is written in Python, and it hands out the work. The calculations are done by libraries and programs that already existed, many of them with decades of history.
- There are two ways to talk to them. A **library** is loaded inside Sage, and the calls are direct: that is how GMP, MPFR, PARI, FLINT and GAP work. A **separate program** runs in its own process: Sage writes to it and reads the text it answers with, as a person would in a console.
- Some can be used either way. Maxima and Singular work as libraries for the usual calculations, and as separate programs with `maxima(...)` and `singular(...)`.
- Each one has its own language, with its own names and its own habits: `Size` in GAP, `isprime` in PARI. Sage translates in both directions.
- An object that comes from underneath isn't a Sage element. To bring it back you have to convert it: with `ZZ(...)`, with `.sage()`…

:::{figure} ../datos/graficos/24-under-the-hood-map.svg
:alt: The programs underneath Sage, grouped by topic, with the chapters where they have appeared
:width: 480px

The programs the viewer has named so far, by topic. GAP already calculated the order of a group in chapter 20; Singular appears for the first time in this one.
:::

## Building it

### 1 · What you've already seen

Three calculations from the first chapters and a factorization. Between them, three different programs do the work.

:::{tip} Predict
Who calculates `1/3 + 1/6`? What about `0.1 + 0.2`? And the factorization?
:::

```{code-cell} sage
a = 2^32 + 1
b = 1/3 + 1/6
c = 0.1 + 0.2
f = factor(a)
f
is_prime(641)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/24-under-the-hood-1.json","config":{"titulo":"Three programs in four lines","etiqueta":"GMP · MPFR · FLINT","idea":"GMP calculates the integer and the fraction, MPFR does the decimal, and FLINT does the factorization. Sage only decides who to ask. To know whether 641 is prime, it asks nobody: it has a table of the primes below 1000.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `a = 2^32 + 1` is `4294967297`, and `b = 1/3 + 1/6` is `1/2`. **GMP** calculates both.
- `c = 0.1 + 0.2` is `0.300000000000000`. **MPFR** calculates it.
- `f = factor(a)` stores `641 * 6700417`. **FLINT** calculates it: in Sage, FLINT factors integers of up to about 18 digits.
- `is_prime(641)` prints `True`, and the box doesn't appear: Sage has a table of the primes below 1000, and it asks nobody.

Fermat believed that every number of the form 2^(2^n) + 1 was prime. This is the one for n = 5, and Euler found in 1732 that it's divisible by 641. Today FLINT does it in a few millionths of a second.

This program uses only integers, fractions and decimals: the lab runs all of it in the browser.

### 2 · PARI, with no go-between

`pari(...)` passes PARI a string written in its own language, GP, and returns PARI's answer. PARI is a library: it lives inside Sage, through **cypari2**.

```{code-cell} sage
p = pari('2^64 + 1')
p
type(p)
p.factor()
M = pari(2)^127 - 1
M.isprime()
ZZ(p)
parent(ZZ(p))
pari.version()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/24-under-the-hood-2.json","config":{"titulo":"Talking to PARI","etiqueta":"pari · Gen · factor · isprime · ZZ","idea":"p is not a Sage integer: it is a Gen, a PARI object, with no parent. Its methods are PARI's, and you get the factorization as a PARI matrix. ZZ(p) brings p back to the Sage integers.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `p` prints `18446744073709551617`, but `type(p)` prints `<class 'cypari2.gen.Gen'>`. It's a **Gen**, the type of every PARI object, and it has no Sage parent.
- `p.factor()` prints `[274177, 1; 67280421310721, 1]`. It's a PARI matrix: the first column has the primes, and the second one has the exponents. The `;` separates the rows.
- `M = pari(2)^127 - 1` is the number that Édouard Lucas proved prime by hand in 1876. `M.isprime()` prints `True`.
- `ZZ(p)` prints the same number, but now `parent` says `Integer Ring`: it's back in Sage.
- `pari.version()` prints `(2, 17, 4)`: PARI 2.17.4.

**Trap:** a Gen prints just like a Sage integer, but it isn't one. Its methods are PARI's: it has `isprime` and doesn't have `is_prime`.

### 3 · Maxima, a separate program

`maxima(...)` sends Maxima a string written in its language and reads the answer. This Maxima is a **separate program**: a different process from Sage's, which starts the first time you use it.

```{code-cell} sage
m = maxima('integrate(x^2, x)')
m
type(m)
maxima('factor(x^4 - 1)')
s = m.sage()
s
parent(s)
maxima.version()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/24-under-the-hood-3.json","config":{"titulo":"Talking to Maxima","etiqueta":"maxima · MaximaElement · .sage()","idea":"m lives inside Maxima, and it prints the way Maxima writes it: x^3/3. With .sage(), the expression moves to the Sage symbolic ring, which writes it its own way: 1/3*x^3.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `m` prints `x^3/3`, in Maxima's notation.
- `type(m)` prints `<class 'sage.interfaces.maxima.MaximaElement'>`. Its parent is the interface to Maxima: the object is a variable inside the Maxima process.
- `maxima('factor(x^4 - 1)')` prints `(x-1)*(x+1)*(x^2+1)`, with no spaces, the way Maxima writes it.
- `s = m.sage()` prints `1/3*x^3`, and `parent(s)` prints `Symbolic Ring`. It's the same expression, now in Sage.
- `maxima.version()` prints `'5.50.0'`.

The `integrate` from chapter 8 uses Maxima too, but not this one. Maxima is written in Lisp, and for the usual calculations Sage loads it as a library, inside ECL, a Lisp that runs inside Sage itself. `maxima(...)` starts another copy, separately. That is why the first call takes almost a second.

### 4 · GAP, the program for groups

GAP calculates with groups. Sage loads it as a library, **libgap**, and `libgap.` gives you access to all its functions, under their own names.

```{code-cell} sage
G = libgap.SymmetricGroup(5)
G
G.Size()
type(G.Size())
G.IsSolvable()
S5 = SymmetricGroup(5)
S5.order()
S5.gap()
libgap.eval('Size(AlternatingGroup(5))')
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/24-under-the-hood-4.json","config":{"titulo":"Talking to GAP","etiqueta":"libgap · Size · IsSolvable · gap()","idea":"G is a GAP group, with GAP names: Size, IsSolvable. S5 is a Sage group, with Sage names, but order() asks GAP. And .gap() gives the same group inside GAP.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `G` prints `Sym( [ 1 .. 5 ] )`: the group of permutations of five elements, in GAP's notation.
- `G.Size()` prints `120`, and `type` says `GapElement_Integer`: a GAP integer.
- `G.IsSolvable()` prints `false`, in lowercase: that is how GAP writes truth values.
- `S5 = SymmetricGroup(5)` is the same group, but as a Sage object. `S5.order()` prints `120`, and the viewer says that **GAP** calculates it: Sage doesn't store the order, so it asks GAP.
- `S5.gap()` prints `Sym( [ 1 .. 5 ] )`: the Sage group, passed to GAP.
- `libgap.eval('Size(AlternatingGroup(5))')` prints `60`. With `eval`, you write directly in GAP's language.

GAP uses names with capital letters, like `Size` or `IsSolvable`; Sage uses lowercase and underscores, like `order` or `is_solvable`. With `G` you use GAP's names, and with `S5` you use Sage's.

::::{div}
:class: afondo
### 5 · Singular and a 64-bit trap

Singular calculates with polynomials in several variables. The polynomials in `QQ['x,y']` belong to it: Sage stores them in **libsingular**, the library version. With `singular(...)`, the separate program is started as well.

A **Gröbner basis** of a system of polynomial equations is another system with the same solutions, but easier to solve, like the echelon form you get with Gaussian elimination in chapter 13. Here, the circle x² + y² = 1 and the line x = y.

```{code-cell} sage
R.<x,y> = PolynomialRing(QQ, order='lex')
I = R.ideal([x^2 + y^2 - 1, x - y])
B = I.groebner_basis()
B
I.variety(AA)
singular(I).groebner()
singular('2^62')
singular('2^63')
singular('bigint(2)^63')
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/24-under-the-hood-5.json","config":{"titulo":"Talking to Singular","etiqueta":"Gröbner · variety · int · bigint","idea":"You read the Gröbner basis from the bottom up: y² = 1/2, and then x = y. Both solutions are real. In the Singular language, a plain number is a 64-bit int: 2^63 is too big and wraps around, without any warning from Sage.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `order='lex'` sorts the monomials like a dictionary: first by the power of x, then by the power of y. With this order, the Gröbner basis eliminates the variables one by one.
- `B` prints `[x - y, y^2 - 1/2]`. You read it from the bottom up: the last equation has only y, and gives y² = 1/2. The first one gives x = y.
- `I.variety(AA)` prints the two solutions, x = y = −0.7071067811865475? and x = y = 0.7071067811865475?. They are ±√2/2, in AA: the algebraic numbers in QQbar (chapter 16) that are real. Singular does the calculation here too.
- `singular(I).groebner()` does the same calculation in the separate program, and prints `2*y^2-1,` and `x-y`. Singular doesn't divide to make the first coefficient 1; Sage does.
- `singular('2^62')` prints `4611686018427387904`, which is correct.
- `singular('2^63')` prints `-9223372036854775808`, which is wrong. In Singular's language, a plain number is an `int`, a 64-bit machine integer, and the largest one is 2⁶³ − 1. When a number goes past that, it wraps around, like an odometer, and turns negative.
- `singular('bigint(2)^63')` prints `9223372036854775808`. A Singular `bigint` has no limit: GMP stores it.

Singular does warn you: `singular.eval('2^63')` prints `// ** int overflow(^), result may be wrong` before the number. But `singular(...)` keeps only the number, and the warning gets lost. When you talk directly to a program, you play by its rules, including the ones Sage normally hides.
::::

## Two ways to talk

| Program | How Sage loads it | How you talk to it directly | What it returns |
|---|---|---|---|
| PARI | library (cypari2) | `pari('...')` | a `Gen` |
| GAP | library (libgap) | `libgap.Function(...)`, `libgap.eval('...')` | a `GapElement` |
| Maxima | library inside ECL, for `integrate`, `limit`… | `maxima('...')`, separate program | a `MaximaElement` |
| Singular | library (libsingular), for polynomials in several variables | `singular('...')`, separate program | a `SingularElement` |

And to get back to Sage: `ZZ(...)`, `QQ(...)` or whichever parent you need, and `.sage()` for the objects of the interfaces.

:::{admonition} The same idea in three languages
:class: seealso
Who does the calculations in each language (checked with Sage 10.8, Python 3.13 with SymPy 1.14 and Julia with Nemo 0.57):

| | Sage | Python | Julia |
|---|---|---|---|
| Big integers | GMP | Python's `int`, with its own arithmetic | `BigInt`, with GMP 6.3.0 |
| High-precision decimals | MPFR | `mpmath`, written in Python | `BigFloat`, with MPFR 4.2.2 |
| Factoring 2³² + 1 | `factor(2^32 + 1)`, with FLINT | `sympy.factorint(2**32 + 1)` gives `{641: 1, 6700417: 1}` | `factor(ZZ(2)^32 + 1)`, with Nemo, gives `641 * 6700417` |
| Is 2¹²⁷ − 1 prime? | `is_prime(2^127 - 1)`, with PARI | `sympy.isprime(2**127 - 1)` gives `True` | `is_prime(ZZ(2)^127 - 1)` gives `true` |
| Who is underneath | PARI, GMP, FLINT, Maxima… | nobody: SymPy and mpmath are pure Python | Nemo is a layer on top of FLINT |

**A Python trap:** SymPy can use GMP if `gmpy2` is installed, and then it's much faster. Without it, `sympy.external.gmpy.GROUND_TYPES` is `'python'` and everything is done with Python's integers.
:::

## Connections

- In chapter 8, `integrate` went through Maxima, and `numerical_integral` went through the GSL. Here you've seen the Maxima behind it, and another one, separate.
- In chapter 17, PARI was behind `is_prime` and `fibonacci`. Here you've talked to it without Sage in between.
- In chapter 18, `roots(AA)` gave the exact real roots of a polynomial in one variable. `variety(AA)` does the same for a system in several.
- In chapter 20, GAP already calculated the order of the symmetry group of the Petersen graph.
- In chapters 21 and 22, each element had a parent. PARI's objects don't have one, and the parent of Maxima, GAP and Singular objects is the interface: that is why you have to convert them to get back.
- In chapter 23, MPFI and Arb handled the intervals and the balls. They're on the map, with the others.

## What is still missing

cypari2 and libgap are written in **Cython**, a language that mixes Python and C, and that is how Sage reaches the C libraries. A large part of Sage itself is written in it too.

And the examples in Sage's documentation aren't just examples: they are run one by one to check that each function does what it says.

How do you write those examples that check themselves? How do you use Sage in a Jupyter notebook? And how do you write a function in Cython to make it faster? That is chapter 25, **Doctests, Jupyter notebooks and Cython**.

## Exercises

1. **Fermat's next one.** What does `factor(2^64 + 1)` print? Who calculates it?

2. **True in GP.** What does `pari('isprime(2^127 - 1)')` print? Why doesn't it print `True`, like `M.isprime()`?

3. **A mixed sum.** What does `5 + pari(10)` print? What type is the result?

4. **Differentiating in Maxima.** What does `maxima('diff(sin(x)^2, x)')` print?

5. **Solvable groups.** What do `libgap.AlternatingGroup(5).IsSolvable()` and `libgap.SymmetricGroup(4).IsSolvable()` print?

6. **Maxima doesn't overflow.** What does `maxima('2^100')` print? Compare it with Singular.

::::{div}
:class: afondo
7. **All the way around.** What do `singular('2^64')` and `singular.eval('2^64')` print? Why do you get that number?

8. **The circle and the parabola.** With the ring from section 5, what does `R.ideal([x^2 + y^2 - 1, y - x^2]).groebner_basis()` print? How many points does `variety(AA)` give? What about `variety(QQbar)`?
::::

## Answers

1. `274177 * 67280421310721`. This time PARI calculates it, and not FLINT as in section 1: the number has 20 digits and no longer fits in a 64-bit integer.
2. `1`. GP has no `True` or `False`: true is 1, and false is 0. When you call `isprime` as a method from Python, cypari2 converts the result into a `bool`.
3. `15`, of type `Gen`: the result stays in PARI. To get back to Sage, `ZZ(5 + pari(10))`.
4. `2*cos(x)*sin(x)`.
5. `false` and `true`. The alternating group on 5 elements isn't solvable; the symmetric group on 4 is.
6. `1267650600228229401496703205376`, exact. Maxima uses integers with no limit, like GMP. In Singular, `2^100` would be a 64-bit `int`, and you'd get the wrong answer.

::::{div}
:class: afondo
7. `0`, and `'// ** int overflow(^), result may be wrong\n0'`. 2⁶⁴ goes all the way around the 64 bits, like an odometer that goes from 99999 to 00000, and comes back to 0. Only `eval` lets you see the warning.
8. `[x^2 - y, y^2 + y - 1]`. The last equation gives y = (−1 ± √5)/2. With y = 0.618033988749895?, x² = y has two real solutions, x = ±0.7861513777574233?: `variety(AA)` gives 2 points. With y = −1.618033988749895?, x² = y is negative: the solutions are complex, and `variety(QQbar)` gives 4 points.
::::
