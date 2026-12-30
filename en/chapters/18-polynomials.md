---
title: Polynomials and rings
subtitle: Dividing, factoring and changing where the coefficients come from
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

In chapter 17, integers could be divided with a quotient and a remainder, they had a greatest common divisor and they broke down into primes. **Polynomials** do the same:

- you can divide them with a quotient and a remainder, as in synthetic division;
- they have a gcd, and Euclid's algorithm works just as well;
- they break down into “prime polynomials”, which are called **irreducible**.

But there is one difference: a polynomial depends on **where its coefficients live**. *x*⁴ + 1 can't be factored with rational coefficients. Modulo 2, on the other hand, it's (*x* + 1)⁴. It looks like the same polynomial, but it isn't.

## The question

How does Sage store a polynomial, and how is it different from a symbolic expression? Why can the same *x*⁴ + 1 be irreducible in one place and split in another?

## The idea

- **`R.<x> = QQ[]`** creates the **polynomial ring** in *x* with coefficients in QQ. Its elements aren't expressions in SR: they are lists of coefficients with their own addition, multiplication and division.
- **`quo_rem`**, **`gcd`**, **`roots`** and **`factor`** work as they do with integers.
- **`change_ring(GF(p))`** takes the same polynomial to a different ring of coefficients. There it may factor in a different way.

## Building it

### 1 · Synthetic division by hand

A polynomial is its list of coefficients. To divide *p*(*x*) = *x*³ − 2*x*² − 5*x* + 6 by *x* − 3, synthetic division (also known as Ruffini's rule) brings down the first coefficient and then, at each step, multiplies by 3 and adds the next one.

:::{tip} Predict
First coefficient: 1. Multiply it by 3 and add −2. What do you get?
:::

```{code-cell} sage
c = [1, -2, -5, 6]
r = 3
b = [c[0]]
for k in [1..3]:
    b.append(b[-1]*r + c[k])
b
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/18-polynomials-1.json","config":{"titulo":"Bring down, multiply and add","etiqueta":"synthetic division · lists","idea":"1, then 1·3 − 2 = 1, then 1·3 − 5 = −2, and finally −2·3 + 6 = 0. The quotient is x² + x − 2 and the remainder 0: x = 3 is a root of p.","columnas":["k","b"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `b` starts with the first coefficient, `[1]`.
- Pass 1: 1·3 + (−2) = 1. Pass 2: 1·3 + (−5) = −2. Pass 3: (−2)·3 + 6 = 0.
- `b` ends up as `[1, 1, -2, 0]`: the first three numbers are the **quotient**, *x*² + *x* − 2, and the last one is the **remainder**, 0.

The remainder is exactly *p*(3): synthetic division is a quick way to evaluate the polynomial (it's called **Horner's method**). Since it gives 0, *x* = 3 is a **root**, and *x* − 3 divides *p*. This program uses only lists of integers: the lab runs all of it in the browser.

### 2 · The ring `QQ[x]`

```{code-cell} sage
R.<x> = QQ[]
p = x^3 - 2*x^2 - 5*x + 6
p(3)
q, r = p.quo_rem(x - 3)
p.roots()
p.factor()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/18-polynomials-2.json","config":{"titulo":"An actual polynomial","etiqueta":"QQ[x] · quo_rem · roots · factor","idea":"p is no longer an expression in SR: it lives in QQ[x]. quo_rem gives the same quotient and remainder as synthetic division, roots gives the three roots with their multiplicity, and factor breaks p down into (x − 3)(x − 1)(x + 2).","columnas":["q","r"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `R.<x> = QQ[]` isn't Python. The preparser rewrites it as `R = QQ['x']; (x,) = R._first_ngens(1)`: it creates the ring `R` and asks it for its variable, *x*.
- `R` has the label `ring`: it's *Univariate Polynomial Ring in x over Rational Field*.
- `p` has the label `QQ[x]`. **FLINT** does the calculations, with its type for polynomials with rational coefficients (`fmpq_poly`).
- `p(3)` prints `0`.
- `q` is `x^2 + x - 2` and `r` is `0`: the same as synthetic division.
- `p.roots()` prints `[(3, 1), (1, 1), (-2, 1)]`: each root with its **multiplicity**.
- `p.factor()` prints `(x - 3) * (x - 1) * (x + 2)`. To factor in QQ[x], Sage calls **PARI**.

How is it different from the symbolic *x* in chapter 3? In SR, *x* is just a symbol, and Sage doesn't know that (*x*² − 1)/(*x* − 1) has to be a polynomial. In QQ[x], *p* is a list of coefficients, and division, the gcd and factoring have a precise meaning, as with integers.

### 3 · Euclid with polynomials

Euclid's algorithm from chapter 17 works the same way: you divide, take the remainder and repeat. The gcd is the polynomial of highest degree that divides both.

```{code-cell} sage
R.<x> = QQ[]
p = x^3 - 2*x^2 - 5*x + 6
q = x^2 - 1
gcd(p, q)
d, s, t = xgcd(p, q)
s*p + t*q
lcm(p, q)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/18-polynomials-3.json","config":{"titulo":"The gcd of two polynomials","etiqueta":"gcd · xgcd · lcm in QQ[x]","idea":"p = (x − 3)(x − 1)(x + 2) and q = (x − 1)(x + 1) share only x − 1: that is the gcd. xgcd writes it as s·p + t·q, just like Bézout's identity for integers, but with polynomials s and t.","columnas":["d","s","t"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `gcd(p, q)` prints `x - 1`. Since you can divide in QQ, Sage gives the **monic** gcd, with leading coefficient 1.
- `d` is `x - 1`, `s` is `-1/4` and `t` is `1/4*x - 1/2`.
- `s*p + t*q` prints `x - 1`: −¼·*p* + (¼*x* − ½)·*q* = *x* − 1.
- `lcm(p, q)` prints `x^4 - x^3 - 7*x^2 + x + 6`, which is (*x* − 3)(*x* − 1)(*x* + 2)(*x* + 1).

All four calculations are done by **FLINT**: `gcd`, `xgcd` and `lcm` in QQ[x] call `fmpq_poly_gcd`, `fmpq_poly_xgcd` and `fmpq_poly_lcm`.

### 4 · The same polynomial, in other rings

```{code-cell} sage
R.<x> = QQ[]
f = x^4 + 1
f.is_irreducible()
f.factor()
for p in [2, 3, 5, 7, 17]:
    print(p, f.change_ring(GF(p)).factor())
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/18-polynomials-4.json","config":{"titulo":"Irreducible here, split there","etiqueta":"change_ring · GF(p)[x]","idea":"In QQ[x], x⁴ + 1 is irreducible. In GF(2)[x] it is (x + 1)⁴; in GF(3), GF(5) and GF(7) it splits into two factors of degree 2; in GF(17), into four of degree 1.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `f.is_irreducible()` prints `True`, and `f.factor()` prints `x^4 + 1`, in one piece.
- `2 (x + 1)^4`: in GF(2), (*x* + 1)⁴ = *x*⁴ + 4*x*³ + 6*x*² + 4*x* + 1, and 4 and 6 are even, so they are 0.
- `3 (x^2 + x + 2) * (x^2 + 2*x + 2)`, `5 (x^2 + 2) * (x^2 + 3)` and `7 (x^2 + 3*x + 1) * (x^2 + 4*x + 1)`: two factors of degree 2, different in each case.
- `17 (x + 2) * (x + 8) * (x + 9) * (x + 15)`: four factors of degree 1. Modulo 17, *x*⁴ + 1 has four roots: 2, 8, 9 and 15 (for example, 2⁴ + 1 = 17 ≡ 0).

`f.change_ring(GF(p))` is the same polynomial with its coefficients read modulo *p*. In GF(*p*)[x], the calculations and the factoring are done by **FLINT** (`nmod_poly_factor`), not PARI.

Being irreducible isn't a property of the polynomial alone: it belongs to the polynomial **and its ring**. The same thing happened with the rotation in chapter 16, which couldn't be diagonalized in QQ but could in QQbar.

::::{div}
:class: afondo
### 5 · Why it splits modulo every prime

The strange thing isn't that *x*⁴ + 1 splits modulo 17. The strange thing is that it splits modulo **every** prime, without exception, and in QQ it doesn't. There are three ways to split it:

- (*x*² + 1)² − 2*x*² = (*x*² + √2·*x* + 1)(*x*² − √2·*x* + 1), if 2 has a square root;
- *x*⁴ − (−1) = (*x*² + √−1)(*x*² − √−1), if −1 has a square root;
- (*x*² − 1)² + 2*x*² = (*x*² + √−2·*x* − 1)(*x*² − √−2·*x* − 1), if −2 has a square root.

```{code-cell} sage
for p in primes(3, 30):
    F = GF(p)
    print(p, F(-1).is_square(), F(2).is_square(), F(-2).is_square())
F = GF(7)
s = F(2).sqrt()
S.<y> = F[]
(y^2 + s*y + 1)*(y^2 - s*y + 1)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/18-polynomials-5.json","config":{"titulo":"There is always a square","etiqueta":"is_square · sqrt in GF(p)","idea":"For each odd prime, at least one of −1, 2 and −2 is a square in GF(p). In GF(7), 2 = 3²: with s = 3, (y² + 3y + 1)(y² − 3y + 1) = y⁴ + 1. In QQ none of the three is a square, and x⁴ + 1 doesn't split.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- Each line says whether −1, 2 and −2 are squares modulo *p*: `3 False False True`, `5 True False False`, `7 False True False`… No row is `False False False`.
- `s` is `3`: in GF(7), 3² = 9 ≡ 2.
- The product prints `y^4 + 1`. It's the factorization in GF(7) from section 4: −3 ≡ 4, so *y*² − 3*y* + 1 is *y*² + 4*y* + 1.

Why does it never fail? In GF(*p*), with an odd *p*, the product of two numbers that are **not** squares is a square. If −1 and 2 aren't, their product, −2, is. So one of the three ways always works (and for *p* = 2, *x*⁴ + 1 = (*x* + 1)⁴). In QQ, on the other hand, neither −1, nor 2, nor −2 is the square of a rational number. So none of the three ways works, and Sage checks that there is no other: `f.is_irreducible()` gives `True`.
::::

:::{admonition} The same idea in three languages
:class: seealso
Polynomials over QQ and over GF(3) (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with Nemo 0.57):

| | Sage | Python with SymPy | Julia with Nemo |
|---|---|---|---|
| The ring | `R.<x> = QQ[]` | no ring needed: `x = symbols('x')` | `R, x = polynomial_ring(QQ, :x)` |
| Division | `p.quo_rem(x - 3)` gives `(x^2 + x - 2, 0)` | `div(p, x - 3)` gives `(x**2 + x - 2, 0)` | `divrem(p, x - 3)` gives `(x^2 + x - 2, 0)` |
| Bézout | `xgcd(p, q)` gives `(x - 1, -1/4, 1/4*x - 1/2)` | `gcdex(p, q)` gives `(-1/4, x/4 - 1/2, x - 1)` | `gcdx(p, q)` gives `(x - 1, -1//4, 1//4*x - 1//2)` |
| In QQ | `factor(x^4 + 1)` doesn't split it | `factor(x**4 + 1)` doesn't split it | `factor(x^4 + 1)` doesn't split it |
| Modulo 3 | `(x^2 + x + 2) * (x^2 + 2*x + 2)` | `factor(x**4 + 1, modulus=3)` gives `(x**2 - x - 1)*(x**2 + x - 1)` | `(y^2 + y + 2) * (y^2 + 2*y + 2)` |

SymPy writes the remainders modulo 3 as −1, 0 and 1, not as 0, 1 and 2: *x*² − *x* − 1 is the same polynomial as *x*² + 2*x* + 2. Nemo, just like Sage, uses FLINT underneath.
:::

## Connections

- Synthetic division is Horner's method: evaluating *p*(3) takes three multiplications and three additions.
- The gcd, Bézout and factoring work for polynomials just as they do for the integers in chapter 17: both are **Euclidean domains**, where you can divide with a remainder.
- The characteristic polynomial in chapter 16 lived in `QQ[x]`: that is why `p.factor()` gave `(x - 4) * x * (x + 1)`.
- `solve` in chapter 10 looked for roots in SR; `roots()` looks for them in the ring you ask for, and `(x^2 - 2).roots()` in QQ gives `[]` (exercise 2).

## What is still missing

In section 4, (*x* + 1)⁴ lost its middle coefficients modulo 2. The same thing happens with the fifth power: in QQ[x], (*x* + 1)⁵ is *x*⁵ + 5*x*⁴ + 10*x*³ + 10*x*² + 5*x* + 1, and in GF(5)[x] it's just *x*⁵ + 1. Where do those numbers, 1, 5, 10, 10, 5, 1, come from? Why are all the numbers in the middle multiples of 5? They are **binomial coefficients**: they count the ways of choosing things. That is chapter 19, **Combinatorics and probability**.

## Exercises

1. **Synthetic division in Sage.** With `R.<x> = QQ[]`, what does `(x^3 - 7*x + 6).quo_rem(x - 2)` give?

2. **No rational roots.** What do `(x^2 - 2).roots()` and `(x^2 - 2).roots(AA)` give?

3. **True division.** In QQ[x], what do `(x^2 - 1)/(x - 1)` and `(x^2 - 1)//(x - 1)` give? How are they different?

4. **A gcd.** What does `gcd(x^4 - 1, x^6 - 1)` give?

5. **Irreducibles of degree 2.** What does `[f for f in GF(2)['x'].polynomials(of_degree=2) if f.is_irreducible()]` give?

6. **Trace by hand.** In the program from section 1, change `r = 3` to `r = 2`. What is `b` at the end? What does its last number mean?

::::{div}
:class: afondo
7. **With √2.** What does `K.<a> = QuadraticField(2)` followed by `(x^4 + 1).change_ring(K).factor()` give?

8. **Counting irreducibles.** What does `len([f for f in GF(3)['x'].polynomials(of_degree=2) if f.is_irreducible() and f.is_monic()])` give?
::::

## Answers

1. `(x^2 + 2*x - 3, 0)`: *x* = 2 is a root, and *x*³ − 7*x* + 6 = (*x* − 2)(*x*² + 2*x* − 3) = (*x* − 2)(*x* − 1)(*x* + 3).
2. `[]` and `[(-1.414213562373095?, 1), (1.414213562373095?, 1)]`. √2 isn't rational, so there are no roots in QQ, but there are in AA, the real algebraic numbers (the real numbers in the QQbar of chapter 16).
3. Both print `x + 1`, but the first one lives in *Fraction Field of Univariate Polynomial Ring in x over Rational Field*, the field of fractions of polynomials. `//` is integer division, as with numbers, and it stays in QQ[x].
4. `x^2 - 1`. *x*⁴ − 1 = (*x*² − 1)(*x*² + 1) and *x*⁶ − 1 = (*x*² − 1)(*x*⁴ + *x*² + 1), and the second factors have nothing in common.
5. `[x^2 + x + 1]`: it's the only polynomial of degree 2 with no roots in GF(2), because it is 1 at *x* = 0 and at *x* = 1.
6. `[1, 0, -5, -4]`. The quotient is *x*² − 5 and the remainder, −4, is *p*(2) = 8 − 8 − 10 + 6. Since it isn't 0, 2 isn't a root.

::::{div}
:class: afondo
7. `(x^2 - a*x + 1) * (x^2 + a*x + 1)`, with *a* = √2: the first of the three ways in section 5, now in a ring that contains √2.
8. `3`. There are 9 monic polynomials of degree 2 over GF(3), and 6 of them split (the ones that have roots, (*x* − *a*)(*x* − *b*)): that leaves 9 − 6 = 3 irreducibles. In general there are (*p*² − *p*)/2.
::::
