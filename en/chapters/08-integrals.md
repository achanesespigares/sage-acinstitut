---
title: Exact and numerical integrals
subtitle: Areas, antiderivatives and what happens when there is no formula
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

What is the area under the parabola *y* = *x*² between *x* = 0 and *x* = 1? It isn't a triangle or a rectangle, and no formula from geometry will do. Archimedes found it more than two thousand years ago by filling it with smaller and smaller shapes: it's 1/3.

Today the answer is one line of Sage: `integrate(x^2, x, 0, 1)`. But behind that line there are two very different ideas, and Sage uses both.

## The question

How does Sage calculate an integral? What does it do when the function has no antiderivative that can be written down? And can we always rely on the exact result?

## The idea

An integral can be calculated in two ways:

- **Exact.** You look for an **antiderivative** *F*, a function whose derivative is *f*, and you apply the fundamental theorem of calculus: the integral from *a* to *b* is *F*(*b*) − *F*(*a*). That is what `integrate` does. Sage asks **Maxima**; if Maxima can't do it, Sage tries Giac (if it's installed) and **SymPy**.
- **Numerical.** You add up the areas of small pieces at well-chosen points, without looking for any antiderivative. That is what `numerical_integral` does, with the **GSL**, the GNU Scientific Library. It gives a number, together with an estimate of its error.

The first one gives an exact formula when there is one. The second one almost always answers, but the number is approximate, and if the integral diverges it means nothing.

## Building it

### 1 · The area with rectangles

We split the interval [0, 1] into *n* equal pieces and put a rectangle on each one, as tall as the parabola at its right endpoint. The sum of their areas is a **Riemann sum**.

```{code-cell} sage
def riemann(n):
    return sum([(k/n)^2 * (1/n) for k in [1..n]])

for n in [2, 4, 8, 16]:
    print(n, riemann(n))
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/08-integrals-1.json","config":{"titulo":"Thinner and thinner rectangles","etiqueta":"Riemann sum · fractions","idea":"Each rectangle is 1/n wide and (k/n)^2 tall. With exact fractions, the sums are 5/8, 15/32, 51/128, 187/512: they go down toward 1/3 without ever getting there, because the rectangles stick out a little above the curve.","columnas":["n"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- With 2 rectangles, the area is `5/8` = 0.625. With 16, `187/512` ≈ 0.365.
- The sums go down toward 1/3 ≈ 0.333, but they always stay above it: each rectangle takes its height from its right endpoint, where the curve is highest, and sticks out a little above the curve.
- With *n* rectangles, the sum is exactly 1/3 + 1/(2*n*) + 1/(6*n*²). As *n* grows, the last two terms go to 0.

Inside `riemann`, the list is built with `[… for k in [1..n]]`: one rectangle for each `k`. The program uses only fractions, so the lab runs all of it.

### 2 · The sum with *n* rectangles, in general

Sage can also add with a letter as the number of terms. `sum(expression, k, 1, m)` adds from *k* = 1 to *k* = *m*, with a symbolic *m*, and gives a formula. Then `limit` sends *m* to infinity.

```{code-cell} sage
var('k m')
S = sum((k/m)^2 * (1/m), k, 1, m)
T = S.expand()
a = limit(S, m=oo)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/08-integrals-2.json","config":{"titulo":"Infinitely many rectangles","etiqueta":"symbolic sum · limit","idea":"The sum of the m rectangles, with m as a letter, is a formula: 1/6·(2m^2 + 3m + 1)/m^2. Expanded, 1/3 + 1/(2m) + 1/(6m^2). Its limit as m tends to infinity is the exact area: 1/3.","columnas":["S","T","a"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `S` is `1/6*(2*m^2 + 3*m + 1)/m^2`. Maxima has added the squares from 1 to *m* with the formula 1² + 2² + … + *m*² = *m*(*m* + 1)(2*m* + 1)/6.
- `T`, the same formula expanded, is `1/2/m + 1/6/m^2 + 1/3`. Sage writes `1/2/m` for 1/(2*m*).
- `a` is `1/3`. The limit of the Riemann sums is the **integral**, and it's exact.

We use `m` and not `n` on purpose: `var('n')` would create a symbolic variable called `n` and hide Sage's function `n()`, the one that turns things into decimals. After that, `n(a)` would no longer work.

### 3 · integrate: antiderivatives and areas

`integrate(f, x)` looks for an antiderivative. With two more numbers, `integrate(f, x, a, b)` calculates the definite integral between *a* and *b*. You can also write `integral`.

:::{tip} Predict
The derivative of `x^3/3` is `x^2`. What will Sage write as the antiderivative of `x^2`: `1/3*x^3`, or `1/3*x^3 + C`?
:::

```{code-cell} sage
f(x) = x^2
F = integrate(f(x), x)
a = integrate(f(x), x, 0, 1)
b = integrate(sin(x), x, 0, pi)
plot(f, (x, 0, 1), fill=True)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/08-integrals-3.json","config":{"titulo":"The antiderivative and the area","etiqueta":"integrate · F(b) − F(a)","idea":"integrate asks Maxima. The antiderivative comes without the constant + C. With the limits 0 and 1 you get the exact area, 1/3; and under one arch of the sine curve, exactly 2. The picture shades the area of the parabola.","columnas":["F","a","b"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `F` is `1/3*x^3`, **without** the “+ C”. Sage gives one antiderivative, not all of them: you add the constant yourself.
- `a` is `1/3`, Archimedes's area: *F*(1) − *F*(0) = 1/3 − 0.
- `b` is `2`: the area under one arch of the sine curve, from 0 to π. A whole number that comes from a curve.
- The last line draws the parabola with `fill=True`, which shades the area between the curve and the *x*-axis.

On the three lines with `integrate`, the **Who does the calculation** box says Maxima.

### 4 · Exact and numerical

`exp(-x^2)` is the bell curve, and its antiderivative can't be written with elementary functions: no polynomials, no sines, no logarithms. Sage writes it with a special function, `erf`, the **error function**. And the antiderivative of `x^x` has no known closed form, not even with special functions.

```{code-cell} sage
a = integrate(exp(-x^2), x, 0, 1)
b = n(a)
c = numerical_integral(exp(-x^2), 0, 1)
d = integrate(x^x, x, 0, 1)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/08-integrals-4.json","config":{"titulo":"With a formula and without one","etiqueta":"integrate · numerical_integral","idea":"The bell curve has an exact integral with erf. x^x doesn't: Maxima can't do it, Sage tries SymPy, and SymPy can't either; the integral comes back unevaluated. numerical_integral doesn't look for antiderivatives: the GSL adds up pieces and gives the number with its estimated error.","columnas":["a","b","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a` is `1/2*sqrt(pi)*erf(1)`: exact, with the error function.
- `b` is `0.746824132812427`: the same number, turned into a decimal with `n()`.
- `c` is `(0.746824132812427, 8.291413475940723e-15)`. `numerical_integral` returns a **pair**: the value and an estimate of its error, about 10⁻¹⁴. Both are Python `float`s. The GSL appears in the **Who does the calculation** box.
- `d` is `integrate(x^x, x, 0, 1)`: the integral, **unevaluated**. Look at the **Who does the calculation** box: Maxima couldn't do it, Sage asked SymPy, and SymPy couldn't either. Sage returns it as it was, instead of giving an error.

Without a formula, the numerical integral still works: `numerical_integral(x^x, 0, 1)` gives `(0.783430509431797, 3.2535723438599945e-07)`. You'll see it in exercise 7.

According to Sage's documentation, `numerical_integral` uses the GSL with a **Gauss–Kronrod** rule: it evaluates the function at certain chosen points of each piece, and splits the pieces where the estimated error is large.

::::{div}
:class: afondo
### 5 · When exact goes wrong

An exact result seems more reliable than a numerical one. It almost always is, but not every time. Let's compare the two ways with `sin(x)/x` between 0 and 1, with the Sage in this book: Sage 10.8 installed with passagemath, which comes with Maxima 5.50.

```{code-cell} sage
a = integrate(sin(x)/x, x, 0, 1)
b = n(a)
c = numerical_integral(sin(x)/x, 0, 1)
d = n(sin_integral(1))
b - d
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/08-integrals-5.json","config":{"titulo":"Two answers that don't match","etiqueta":"integrate versus numerical_integral","idea":"With the Maxima in this book, the exact formula, turned into a decimal, gives 4.0877; the numerical integral gives 0.9461. The numerical one is right: it is the sine integral at 1, Si(1). The difference is exactly π: the formula has +π/2 where it should have −π/2.","columnas":["b","c","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a` is `1/2*pi - 1/2*I*Ei(I) + 1/2*I*Ei(-I)`: an exact formula with the **exponential integral** `Ei` of complex numbers.
- `b`, its decimal value, is `4.08767572395698`, with the label `CC`: a **complex** number, because the formula contains `I`, even though its imaginary part is 0. And it can't be right: `sin(x)/x` is at most 1 over the whole interval, whose length is 1, so the area can't be more than 1.
- `c`, the numerical integral, gives `0.946083070367183`, with an estimated error of 10⁻¹⁴.
- `d` is the **sine integral**, `sin_integral(1)`, the special function whose value is exactly this integral: `0.946083070367183`. It matches the numerical one.
- The last line gives `3.14159265358979`: the exact formula is off by exactly **π**.

The correct formula starts with `-1/2*pi`, not with `1/2*pi`: one sign is wrong, and that is why there is exactly one π too many. Press **Real Sage**: SageMathCell has Sage 10.10 with Maxima 5.49, and there the formula has `-1/2*pi` and the last line gives `0.000000000000000`. The same program gives different results depending on the version. You can also ask SymPy for the integral, with `integrate(sin(x)/x, x, 0, 1, algorithm='sympy')`, which gives the right answer: `sin_integral(1)`.

The lesson isn't to distrust Sage, but to **check**. You can compare an exact integral with `numerical_integral` in one line, and it's a good habit, especially when special functions or complex numbers show up. There are bugs in every math program, and new versions fix them (and now and then introduce new ones).
::::

:::{admonition} The same idea in three languages
:class: seealso
The integral of the bell curve between 0 and 1, exact and numerical (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with QuadGK 2.11):

| | Sage | Python with SymPy | Julia with QuadGK |
|---|---|---|---|
| Exact | `integrate(exp(-x^2), x, 0, 1)` gives `1/2*sqrt(pi)*erf(1)` | `integrate(exp(-x**2), (x, 0, 1))` gives `sqrt(pi)*erf(1)/2` | — |
| Numerical | `numerical_integral(exp(-x^2), 0, 1)` | `N(Integral(exp(-x**2), (x, 0, 1)))` | `quadgk(x -> exp(-x^2), 0, 1)` |
| Result | `(0.746824132812427, 8.3e-15)` | `0.746824132812427` | `(0.746824132812427, 7.9e-13)` |
| `x^x`, exact | unevaluated | `Integral(x**x, (x, 0, 1))`, unevaluated | — |

Sage and Julia return the value with its estimated error, and both use Gauss–Kronrod rules; SymPy returns only the value, and hands the numerical calculation to mpmath. And the exact value of ∫₀¹ *x*^*x* d*x* does exist as a series: it's 1 − 1/2² + 1/3³ − 1/4⁴ + …, the “sophomore's dream”, 0.7834305107…
:::

## Connections

- The Riemann sum in section 1 is a finite sum; the one in section 2 is a sum with *m* terms that tends to an integral. Infinite sums, called **series**, are the subject of chapter 9.
- An antiderivative is a function whose derivative is *f*: `diff(integrate(f(x), x), x)` returns *f*. Integrating and differentiating are inverse operations.
- The differential equations in chapter 11 ask for harder antiderivatives: functions you only know through a relation with their derivative.
- Checking an exact result against a numerical one, as in section 5, comes back in Part V, in the chapter **Exact versus approximate**.

## What is still missing

The sum of the rectangles had *m* terms. What if a sum has infinitely many? 1 + 1/2 + 1/4 + 1/8 + … gives 2, but 1 + 1/2 + 1/3 + 1/4 + … doesn't give any number: it never stops growing. How does Sage know which is which? And how do you write sin *x* as an “infinite” polynomial? The answers are in chapter 9, **Series, Taylor and sums**.

## Exercises

1. **Antiderivative and area.** What do `integrate(x^3, x)` and `integrate(x^3, x, 0, 2)` give?

2. **The logarithm.** What do `integrate(1/x, x)` and `integrate(1/x, x, 1, e)` give?

3. **Half an arch.** What is `integrate(cos(x), x, 0, pi/2)`?

4. **The area between two curves.** The line *y* = *x* and the parabola *y* = *x*² cross at 0 and at 1. What is the area between them? (Integrate the top one minus the bottom one.)

5. **All the way to infinity.** What do `integrate(1/x^2, x, 1, oo)` and `integrate(1/x, x, 1, oo)` give?

6. **Trace by hand.** With the function `riemann` from section 1, what is `riemann(3)`?

::::{div}
:class: afondo
7. **The sophomore's dream.** Calculate `n(sum([(-1)^(k+1)/k^k for k in [1..20]]))` and compare it with `numerical_integral(x^x, 0, 1)`. At which digit do they part ways? Which one is closer to the true value?

8. **Another check.** What does `n(integrate(sin(x)/x, x, 0, 2))` give? What about `numerical_integral(sin(x)/x, 0, 2)`? How far apart are they?
::::

## Answers

1. `1/4*x^4` and `4`.
2. `log(x)` and `1`. In Sage, `log` is the natural logarithm, and log *e* − log 1 = 1.
3. `1`.
4. `integrate(x - x^2, x, 0, 1)` gives `1/6`.
5. `1`, and an error: `ValueError: Integral is divergent`. The area under 1/*x*² out to infinity is finite; the one under 1/*x* isn't.
6. `14/27`: (1 + 4 + 9)/27. With the formula, 1/3 + 1/6 + 1/54 = 14/27.

::::{div}
:class: afondo
7. The series gives `0.783430510712134`, and the numerical integral gives `0.783430509431797`: they part ways at the eighth decimal digit. With 20 terms of the series, every digit shown is already correct; the numerical integral is off by a little more than 10⁻⁹, within the error it estimates itself (3·10⁻⁷).
8. With the Sage in this book, `4.74700563039249` and `1.6054129768026952`: they are π apart again, 4.747 − 1.605 = 3.1416, and the right one is the numerical one. In SageMathCell, with Sage 10.10, both give 1.6054…
::::
