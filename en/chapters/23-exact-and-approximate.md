---
title: Exact versus approximate
subtitle: How many digits of a result you can trust, and how to get Sage to tell you
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Chapter 22 ended with three warnings:

- `QQ(RR(1/3))` gave 1/3, even though the stored number was `6004799503160661/18014398509481984`.
- `1/10 == 0.1` gave `True`, even though 0.1 isn't exactly 1/10.
- When you mixed precisions, Sage kept the lower one without warning.

A number in RR is written with 15 digits, but that doesn't mean all 15 are correct. Maybe only 10 are, or none.

## The question

When should you calculate with exact numbers (ZZ, QQ, QQbar), and when with approximate ones? What approximate parents does Sage have, besides RR? And how do you know how many digits of a result you can trust?

## The idea

- An **exact** number (ZZ, QQ) is precisely the number you want. Calculations lose nothing, but the numbers can grow a lot.
- An **approximate** number (RR, RDF, `RealField(n)`) stores a fixed number of bits. Each calculation rounds, and the rounding errors add up.
- **RR** uses MPFR and allows any precision with `RealField(n)`. **RDF** uses the processor's decimals, like Python's `float`: it's faster, but it always has 53 bits.
- An **interval** (RIF) stores two numbers, one below and one above the exact value. Calculations round them outward, so the exact value always stays inside.
- A **ball** (RBF) stores a center and a radius, and the exact value is always within one radius of the center.
- With intervals and balls, Sage writes only the digits that are certain. If there are none, it says so.

## Building it

### 1 · Ten times one tenth

We add 1/10 ten times, in QQ, and 0.1 ten times, in RR. Both sums should give 1.

:::{tip} Predict
Both sums look like 1. Are they both equal to 1?
:::

```{code-cell} sage
s = 0
r = 0.0
for k in [1..10]:
    s = s + 1/10
    r = r + 0.1
s
r
s == 1
r == 1
1 - r
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/23-exact-and-approximate-1.json","config":{"titulo":"Ten times one tenth","etiqueta":"QQ versus RR · rounding adds up","idea":"In QQ, ten times 1/10 is exactly 1. In RR, 0.1 is already rounded, and each addition rounds again: r is printed as 1.00000000000000, but r == 1 gives False. It is 1.11 · 10⁻¹⁶ short.","columnas":["k","s","r"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `s` prints `1`, and `s == 1` prints `True`. In QQ nothing is lost.
- `r` prints `1.00000000000000`, but `r == 1` prints `False`.
- `1 - r` prints `1.11022302462516e-16`: what got lost along the way.

0.1 can't be written exactly in binary, just as 1/3 can't in decimal: RR stores the nearest binary fraction. Each addition rounds again, and the errors add up. RR shows only 15 digits, and the error is further out: that is why you can't see it.

This program uses only ZZ, QQ and RR: the lab runs all of it in the browser.

### 2 · The approximate parents

Sage has several parents for approximate real numbers. They differ in how many bits they store and in who does the calculations.

```{code-cell} sage
a = RR(1/3)
b = RDF(1/3)
c = RealField(200)(1/3)
RDF.prec()
a + b
b + a
sum([RDF(0.1)]*10)
RDF(2).sqrt()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/23-exact-and-approximate-2.json","config":{"titulo":"RR, RDF and RealField(200)","etiqueta":"precision · MPFR · the processor","idea":"RR and RDF store 53 bits, but RR shows 15 digits and RDF shows up to 17, like Python. RealField(200) stores 200 bits. Between RR and RDF there is a coercion in both directions, so the result ends up in the parent of the number on the left.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a = RR(1/3)` is `0.333333333333333`. **MPFR** calculates it.
- `b = RDF(1/3)` is `0.3333333333333333`. RDF uses the processor's double-precision numbers (`double`, in C): the processor itself does the calculations, without any library.
- `c = RealField(200)(1/3)` is `0.33333333333333333333333333333333333333333333333333333333333`, with 200 bits.
- `RDF.prec()` prints `53`: RR and RDF store the same number of bits. RR shows 15 digits and RDF shows up to 17, like Python's `float`.
- `a + b` prints `0.666666666666667`, in RR, and `b + a` prints `0.6666666666666666`, in RDF. There is a coercion from RR to RDF and from RDF to RR. When there is one in both directions, the parent of the number on the left wins.
- `sum([RDF(0.1)]*10)` prints `0.9999999999999999`. With more digits, you can now see the error from section 1.

**Trap:** just because RR shows fewer digits doesn't mean it stores fewer. Both store 53 bits; RDF shows as many digits as you need to recover the stored number (up to 17), and RR shows only 15.

### 3 · Intervals: two numbers instead of one

`RIF` is the parent of intervals of real numbers. Each element stores one endpoint below the exact value and another one above it. **MPFI** calculates them, and it always rounds outward.

```{code-cell} sage
I = RIF(1/3)
I
I.lower()
I.upper()
I.absolute_diameter()
J = 3*I
J
J == 1
1 in J
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/23-exact-and-approximate-3.json","config":{"titulo":"An interval that contains the exact value","etiqueta":"RIF · lower · upper · the final ?","idea":"RIF(1/3) is printed as 0.3333333333333334?: the ? says that the last digit is not certain. 3·I contains 1, but other numbers too, so J == 1 cannot give True. Sage only says True when it is sure.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `I` prints `0.3333333333333334?`. The final `?` means that every digit is certain except the last one, which can be off by one.
- `I.lower()` prints `0.333333333333333` and `I.upper()` prints `0.333333333333334`: the two endpoints. The exact 1/3 is between them.
- `I.absolute_diameter()` prints `5.55111512312578e-17`: how wide the interval is.
- `J = 3*I` prints `1.000000000000000?`.
- `J == 1` prints `False`, but `1 in J` prints `True`. `J` contains 1, but also other numbers very close to it, and Sage can't guarantee that `J` is exactly 1. With intervals, `==` only gives `True` if both sides are the same number beyond any doubt.

### 4 · Balls: a center and a radius

`RBF` is the parent of **balls** of real numbers. Each element is a center and a radius, and the exact value is within one radius of the center. The calculations are done by **Arb**, the ball arithmetic library that is now part of FLINT.

```{code-cell} sage
B = RBF(1/3)
B
B.mid()
B.rad()
C = 3*B
C
C.contains_exact(1)
RBF(2).sqrt()
RealBallField(100)(pi)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/23-exact-and-approximate-4.json","config":{"titulo":"Center and radius","etiqueta":"RBF · mid · rad · Arb","idea":"RBF(1/3) is printed as [0.3333333333333333 +/- 7.04e-17]: a center and a bound on the error. When you multiply by 3, the radius grows, and the ball still contains 1. With 100 bits, you get π with 30 digits that are certain.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `B` prints `[0.3333333333333333 +/- 7.04e-17]`: the center and, after `+/-`, the radius rounded up.
- `B.mid()` prints `0.333333333333333` and `B.rad()` prints `5.5511151e-17`. The radius is stored with only a few bits: a bound is all you need.
- `C = 3*B` prints `[1.00000000000000 +/- 3.89e-16]`: the radius has grown, because multiplying makes the error grow too.
- `C.contains_exact(1)` prints `True`: the exact 1 is inside the ball.
- `RBF(2).sqrt()` prints `[1.414213562373095 +/- 2.99e-16]`.
- `RealBallField(100)(pi)` prints `[3.14159265358979323846264338328 +/- 2.25e-30]`: with 100 bits, you get 30 digits that are certain.

Intervals and balls say the same thing in two ways. An interval gives both endpoints; a ball gives the center and how far from it the value can be. At high precision, balls are usually faster, because the radius needs only a few bits.

::::{div}
:class: afondo
### 5 · Rump's example

In 1988 Siegfried Rump proposed a function of two variables that fools computers. Here it's written with fractions, so that the coefficients are exact in any parent.

```{code-cell} sage
def rump(a, b):
    return 1335/4*b^6 + a^2*(11*a^2*b^2 - b^6 - 121*b^4 - 2) + 11/2*b^8 + a/(2*b)
rump(RR(77617), RR(33096))
rump(RealField(100)(77617), RealField(100)(33096))
rump(RIF(77617), RIF(33096))
rump(RealIntervalField(130)(77617), RealIntervalField(130)(33096))
v = rump(77617, 33096)
v
n(v)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/23-exact-and-approximate-5.json","config":{"titulo":"A wrong result with all its digits","etiqueta":"Rump · RR · RealField(100) · RIF · QQ","idea":"RR gives −1.18 · 10²¹, and with 100 bits you get 1.17260394005317…: two wrong results, written with all their digits. With 53 bits, the interval gives 0.?e22: no digit is certain. With 130 bits, the interval gets it right, and QQ gives the exact value, −54767/66192.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `rump(RR(77617), RR(33096))` prints `-1.18059162071741e21`.
- With 100 bits, it prints `1.1726039400531786318588349045`: 29 digits, all of them wrong. With more precision, the result doesn't get closer: it changes completely.
- `rump(RIF(77617), RIF(33096))` prints `0.?e22`. The interval goes from about −5.9 · 10²¹ to 4.7 · 10²¹, and Sage tells you plainly: it doesn't know a single digit.
- With a 130-bit interval, it prints `-0.827396059946821368141165095479816291999?`, and those digits you can trust.
- `v = rump(77617, 33096)` is calculated with integers and fractions, and it's `-54767/66192`. `n(v)` prints `-0.827396059946821`.

The wrong results happen because the large terms cancel out almost completely. There are terms of about 10³⁷, and the result is below 1. With 53 bits you store about 16 digits of each term, and what is left after the cancellation is only the rounding error. With `RealField` you can check that it takes 122 bits: with 121, the result is still 1.17…

A plain approximation gives you a number and no warning. An interval gives you the number and how far you can trust it. An exact calculation, when it's possible, gives you the answer beyond any doubt.
::::

:::{admonition} The same idea in three languages
:class: seealso
Exact numbers, decimals and intervals (checked with Sage 10.8, Python 3.13 with mpmath 1.3 and Julia 1.13 with IntervalArithmetic.jl 1.0):

| | Sage | Python | Julia |
|---|---|---|---|
| Ten times 0.1, in a loop | `r == 1` gives `False` | `0.9999999999999999` | `sum(fill(0.1, 10))` gives `0.9999999999999999` |
| Ten times 1/10, exact | `1` in QQ | `Fraction(1, 10)` ten times gives `1` | `sum(fill(1//10, 10))` gives `1//1` |
| More precision | `RealField(200)` | `decimal.Decimal`, `mpmath` | `BigFloat` (256 bits by default) |
| Intervals | `RIF(1/3)` gives `0.3333333333333334?` | `mpmath.iv.mpf(1)/3` gives `[0.33333333333333331483, 0.33333333333333337034]` | `interval(1)/3` gives `[0.333333, 0.333334]` |
| Rump with 53 bits | `-1.18059162071741e21` | `-1.1805916207174113e+21` | `-1.1805916207174113e21` |
| Rump with intervals | `0.?e22` | from −5.9 · 10²¹ to 4.7 · 10²¹ | from −5.9 · 10²¹ to 4.7 · 10²¹ |

**A Python trap:** since version 3.12, `sum([0.1]*10)` gives `1.0`, because `sum` compensates for the rounding of `float` values. The same loop with `r += 0.1` still gives `0.9999999999999999`. In Sage, `sum` with elements of RR doesn't compensate: it gives `1.00000000000000`, and `== 1` gives `False`.
:::

## Connections

- In chapter 1, `0.1 + 0.2 == 0.3` gave `False`. It's the same rounding as in section 1.
- In chapter 7, the secant with decimals got worse as the points got closer: subtracting two almost equal numbers leaves only the error, as in Rump's example.
- In chapter 14, the inverse of the 10×10 Hilbert matrix in RR had a relative error of 10⁻⁴, and in QQ it was exact.
- In chapter 16, the matrix with 10⁻²⁰ stopped being diagonalizable in RR, because 4 − 10⁻²⁰ was rounded to 4.
- Chapter 22 explained why there is no coercion from RR to QQ: a decimal is really an interval of possible numbers. RIF and RBF say so openly.

## What is still missing

While talking about RR, RDF, RIF and RBF, we've met MPFR, the processor, MPFI and Arb. Before that, GMP, PARI, FLINT, LinBox, NTL, Maxima, Pynac… Sage does hardly any calculations itself: it asks other programs.

How many programs are there underneath Sage? How do you talk to each one? Can you call them directly, bypassing Sage? That is chapter 24, **What lies underneath**.

## Exercises

1. **One seventh.** What do `RR(1/7)` and `RDF(1/7)` print?

2. **Two thirds.** What does `RIF(2/3)` print? What does the `?` mean?

3. **Adding intervals.** What do `RIF(1, 2) + RIF(3, 4)` and `(RIF(1, 2) + RIF(3, 4)).endpoints()` print?

4. **A ball that comes back.** What does `(RBF(1/7)*7).contains_exact(1)` print?

5. **Trace by hand.** In the program from section 1, change `0.1` to `0.5` and `1/10` to `1/2`. What do `r` and `r == 5` print? Why is there no error now?

6. **Low precision.** What does `RealField(20)(pi)` print?

::::{div}
:class: afondo
7. **Rump's threshold.** What does `rump(RealIntervalField(120)(77617), RealIntervalField(120)(33096))` print? What does it mean?

8. **The dependency problem.** With `x = RIF(-1, 1)`, what do `(x^2).endpoints()` and `(x*x).endpoints()` give? Why don't they match?
::::

## Answers

1. `0.142857142857143` and `0.14285714285714285`: both store 53 bits, but RR shows 15 digits and RDF shows 17.
2. `0.6666666666666667?`. Every digit is certain except the last one.
3. `5.?` and `(4.00000000000000, 6.00000000000000)`. The sum of a number between 1 and 2 and another one between 3 and 4 is between 4 and 6. That is what `5.?` means: a 5 whose last digit can be off by one.
4. `True`: the ball `[1.00000000000000 +/- 4.17e-16]` contains 1.
5. `5.00000000000000` and `True`. 0.5 = 1/2 can be written exactly in binary, and adding 0.5 doesn't round anything.
6. `3.1416`: about 6 digits fit in 20 bits, and Sage shows 5.

::::{div}
:class: afondo
7. `0.?e1`: with `.endpoints()` you can see that the interval goes from −6.83 to 1.17, so no digit is certain. With 120 bits it still isn't enough; with 130, it is.
8. `(0.000000000000000, 1.00000000000000)` and `(-1.00000000000000, 1.00000000000000)`. `x^2` knows that it's a square and is never negative. `x*x` treats the two factors as if they were different numbers in the interval, and −1·1 = −1. Intervals don't remember that the two `x`s are the same.
::::
