---
title: Series, Taylor and sums
subtitle: Infinite sums that give a number, and functions that turn into polynomials
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Add 1 + 1/2 + 1/4 + 1/8 + … without stopping. Each term is half the previous one, and the sum never goes past 2: it's always short by exactly the last term. Now add 1 + 1/2 + 1/3 + 1/4 + … The terms also get as small as you like, but this sum grows without bound.

The two sums look very much alike, but one gives a number and the other doesn't. Telling them apart is the first problem in this chapter. The second is the reverse: writing a function like sin *x* as an infinite sum of powers.

## The question

How does Sage know whether an infinite sum gives a number, and which one? What is a Taylor polynomial, and how far can you rely on it?

## The idea

A **series** is an infinite sum. You can't add it term by term to the end, because there is no end. What you do is look at the **partial sums**: the sum of the first *n* terms. If they approach a number as *n* grows, the series **converges** and that number is its sum. If not, it **diverges**.

Sage has two ways of working with this:

- **Adding by hand**, with a loop and exact fractions, to see the partial sums.
- **Asking for the exact sum** with `sum(term, k, start, oo)`. Sage hands it to **Maxima**, which knows the classic series and their sums.

A **Taylor polynomial** is the same thing, but with powers of *x*: the sum of the first terms of a series that, near a point, looks like the function. `taylor` calculates it, also with Maxima.

## Building it

### 1 · Partial sums

We add the first seven terms of the two series, with exact fractions: `s` is the geometric series 1 + 1/2 + 1/4 + …, and `h` is the **harmonic** series 1 + 1/2 + 1/3 + …

```{code-cell} sage
s = 0
h = 0
for k in [0..6]:
    s = s + 1/2^k
    h = h + 1/(k + 1)
    print(k, s, h)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/09-series-1.json","config":{"titulo":"Two sums that grow differently","etiqueta":"partial sums · fractions","idea":"The geometric series s always stays just below 2: 127/64 is 2 − 1/64. The harmonic series h also grows more and more slowly, but nothing stops it: after 7 terms it has reached 363/140 ≈ 2.59, and with more terms it would go past any number.","columnas":["k","s","h"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `s` goes `1`, `3/2`, `7/4`, `15/8`… Each partial sum is 2 − 1/2^*k*: it's always short of 2 by exactly the last term.
- `h` goes `1`, `3/2`, `11/6`, `25/12`… With seven terms it is `363/140`, a little more than 2.59.
- Both grow more and more slowly, and in seven terms you can't see the difference. We need another kind of reasoning, and that is why we ask Sage for the exact sum.

With fractions, the partial sums are exact, with no rounding: the lab runs all of this program in the browser.

### 2 · Exact infinite sums

`sum(term, k, start, oo)` adds from `k = start` to infinity. First you have to create the variable `k` with `var`.

:::{tip} Predict
The sum 1 + 1/4 + 1/9 + 1/16 + … of the reciprocals of the squares converges. Will it be a fraction, a decimal or something with π?
:::

```{code-cell} sage
var('k')
a = sum(1/2^k, k, 0, oo)
b = sum(1/k^2, k, 1, oo)
c = sum((-1)^(k+1)/k, k, 1, oo)
d = sum(x^k/factorial(k), k, 0, oo)
sum(1/k, k, 1, oo)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/09-series-2.json","config":{"titulo":"Infinitely many terms, one exact number","etiqueta":"sum · oo","idea":"Maxima knows the classic series: the geometric one gives 2, the one with the squares gives π²/6, the alternating harmonic one gives log(2), and the one with x^k/k! gives e^x. The harmonic series doesn't give any number: Sage stops with “Sum is divergent”.","columnas":["a","b","c","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a` is `2`, with the label `ZZ`: when the sum is an integer, Sage returns it as a Sage integer.
- `b` is `1/6*pi^2`. It's the **Basel problem**, which Euler solved in 1734: the sum of the reciprocals of the squares is π²/6.
- `c` is `log(2)`. The harmonic series with alternating signs does converge, to the natural logarithm of 2.
- `d` is `e^x`. The series with the terms *x*^*k*/*k*! adds up to the exponential: it's the Taylor series of e^*x*.
- The last line, the harmonic series without the signs, gives `ValueError: Sum is divergent.` There is no number to give.

On every line where `sum` gives a result, the **Who does the calculation** box says Maxima. With a final number instead of `oo`, `sum` gives the finite sum: `sum(k, k, 1, 100)` is `5050`.

### 3 · Taylor: functions that turn into polynomials

`taylor(f, x, a, n)` calculates the **Taylor polynomial** of degree *n* of *f* around *x* = *a*: the polynomial that looks most like *f* near *a*. Its coefficients come from the derivatives in chapter 7: the coefficient of (*x* − *a*)^*k* is *f*^(*k*)(*a*)/*k*!.

```{code-cell} sage
p = taylor(sin(x), x, 0, 7)
a = p(x=1)
b = n(a)
c = n(sin(1))
plot(sin(x), (x, -4, 4), color='black') + plot(p, (x, -4, 4), color='red', ymin=-2, ymax=2)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/09-series-3.json","config":{"titulo":"The sine as a polynomial","etiqueta":"taylor · degree 7","idea":"p is x − x³/6 + x⁵/120 − x⁷/5040. At x = 1 it gives 4241/5040, which matches sin 1 to four decimal places. In the picture, the red polynomial hugs the black sine near 0 and pulls away as you move farther out.","columnas":["a","b","c"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `p` is `-1/5040*x^7 + 1/120*x^5 - 1/6*x^3 + x`: the first four terms of the sine series. Sage writes them starting with the one of highest degree.
- `a` is `4241/5040`: the polynomial at *x* = 1, an exact fraction.
- `b` is `0.841468253968254` and `c`, the real sine, is `0.841470984807897`. They match in the first four decimal digits.
- The picture shows why: near 0, you can't tell the red curve (the polynomial) from the black one (the sine). Far from 0, at ±4, the polynomial pulls away from the sine.

With a higher degree, the polynomial hugs the sine over a longer stretch. The math libraries in computers calculate the sine, the exponential or the logarithm with well-chosen polynomials: not exactly Taylor's, but from the same family.

::::{div}
:class: afondo
### 4 · Taylor far from the center

The Taylor polynomial of sin *x* gets better everywhere as the degree goes up. But not all functions are like that. Look at the logarithm log(1 + *x*) around 0, at *x* = 1/2 and at *x* = 2, with degrees 5, 10 and 20.

```{code-cell} sage
D = [5, 10, 20]
A = [n(taylor(log(1 + x), x, 0, d)(x=1/2)) for d in D]
B = [n(taylor(log(1 + x), x, 0, d)(x=2)) for d in D]
a = n(log(3/2))
b = n(log(3))
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/09-series-4.json","config":{"titulo":"Higher degree, worse result","etiqueta":"taylor · radius of convergence","idea":"At x = 1/2, raising the degree brings the polynomial closer to log(3/2). At x = 2 the opposite happens: 5.07, then −64.8, then −34,360. The series of log(1 + x) only converges if −1 < x ≤ 1: its radius of convergence is 1, and 2 is outside.","columnas":["a","b"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `A` is `[0.407291666666667, 0.405434647817460, 0.405465092734177]`: as the degree goes up, the values get closer to `a`, the true value, `0.405465108108164`.
- `B` is `[5.06666666666667, -64.8253968253968, -34359.7080921143]`. The true value is `b`, `1.09861228866811`, and the polynomial moves farther and farther away, changing sign.

The series of log(1 + *x*) is *x* − *x*²/2 + *x*³/3 − … At *x* = 2, its terms have size 2^*k*/*k*: instead of getting small, they grow without bound. The series only converges when −1 < *x* ≤ 1, an interval of **radius** 1 around the center. Outside that **radius of convergence**, a Taylor polynomial of higher degree doesn't help: it makes things worse.

At *x* = 1, on the edge, the series converges (slowly) to log 2: it's the alternating harmonic series from section 2.
::::

:::{admonition} The same idea in three languages
:class: seealso
The sum of the reciprocals of the squares, the harmonic series and the Taylor polynomial of sin *x* (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with Symbolics 7.49):

| | Sage | Python with SymPy | Julia with Symbolics |
|---|---|---|---|
| Σ 1/*k*² | `sum(1/k^2, k, 1, oo)` gives `1/6*pi^2` | `summation(1/k**2, (k, 1, oo))` gives `pi**2/6` | no exact infinite sums: `sum(1/k^2 for k in 1:10^6)` gives a decimal |
| The harmonic series | `ValueError: Sum is divergent.` | `oo`, with no error | — |
| Taylor of sin *x* | `taylor(sin(x), x, 0, 7)` | `series(sin(x), x, 0, 8)` | `taylor(sin(x), x, 0, 0:7)` |
| Result | `-1/5040*x^7 + 1/120*x^5 - 1/6*x^3 + x` | `x - x**3/6 + x**5/120 - x**7/5040 + O(x**8)` | `x - (1//6)*(x^3) + (1//120)*(x^5) - (1//5040)*(x^7)` |

Faced with a sum that diverges, Sage stops with an error; SymPy answers `oo`. SymPy also writes the term `O(x**8)`, a reminder that what is missing starts at *x*⁸ (in SymPy, the last number is the first degree that is **not** included). Symbolics writes fractions with `//`, the way Julia writes rational numbers.
:::

## Connections

- Partial sums are the discrete version of the Riemann sums in chapter 8, and convergence is the limit from chapter 6 applied to a sequence.
- The Taylor coefficients are the derivatives from chapter 7 divided by factorials. With `taylor` you see it at a glance.
- Series also come up with differential equations, the subject of chapter 11: many of their solutions can only be written as a series.
- π²/6 also appears in number theory: the probability that two integers chosen at random are coprime is 6/π².

## What is still missing

The Taylor polynomial of sin *x* gets close to the sine; but what if we want the exact point where a function is 0? For *x*² − 2 = 0 the answer is √2, but what about *x*⁵ − *x* − 1 = 0, or a system of three equations with three unknowns? Solving equations is the subject of chapter 10, **Equations and systems**, with `solve` for the exact solutions and `find_root` for the numerical ones.

## Exercises

1. **A finite sum.** What are `sum(k, k, 1, 100)` and `sum(k^2, k, 1, 10)`?

2. **Another geometric series.** What is `sum(1/3^k, k, 0, oo)`? What about `sum(2^k, k, 0, oo)`?

3. **The fourth powers.** What is `sum(1/k^4, k, 1, oo)`?

4. **Taylor for the cosine.** What does `taylor(cos(x), x, 0, 6)` give? Which powers of *x* appear and which don't?

5. **Taylor for the exponential.** What does `taylor(exp(x), x, 0, 5)` give? Evaluate it at *x* = 1 with `n()` and compare it with `n(e)`.

6. **Trace by hand.** What does this program print?

   ```sage
   t = 0
   for k in [1..4]:
       t = t + 1/(k*(k + 1))
       print(t)
   ```

::::{div}
:class: afondo
7. **Another center.** What does `taylor(sin(x), x, pi, 3)` give? Why does `(pi - x)` appear?

8. **On the edge.** In the program from section 4, change `x=2` to `x=1`. Does the polynomial get closer to `n(log(2))` as the degree goes up? Quickly or slowly?
::::

## Answers

1. `5050` and `385`.
2. `3/2` and an error: `ValueError: Sum is divergent.` The ratio is 2: the terms grow.
3. `1/90*pi^4`. Euler calculated this one too.
4. `-1/720*x^6 + 1/24*x^4 - 1/2*x^2 + 1`. Only even powers appear: the cosine is an even function, cos(−*x*) = cos *x*.
5. `1/120*x^5 + 1/24*x^4 + 1/6*x^3 + 1/2*x^2 + x + 1`. At *x* = 1 it gives `2.71666666666667`, and `n(e)` is `2.71828182845905`: they match to two decimal places.
6. `1/2`, `2/3`, `3/4` and `4/5`. Each term is 1/*k* − 1/(*k* + 1), so the sum **telescopes**: what is left is 1 − 1/(*n* + 1), which tends to 1.

::::{div}
:class: afondo
7. `pi - 1/6*(pi - x)^3 - x`. Around π, the polynomial is written with powers of *x* − π; Sage arranges it in its own way and writes `(pi - x)`.
8. Yes, but slowly and jumping back and forth: with degrees 5, 10 and 20, the polynomial gives `0.783333333333333`, `0.645634920634921` and `0.668771403175428`, above and below log 2, which is `0.693147180559945`. At the edge of the interval of convergence, the series converges, but each term only improves the result a little.
::::
