---
title: Primes, gcd and congruences
subtitle: Inside the integers
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Chapter 16 ended with the matrix *F* = [1 1; 1 0] and the Fibonacci numbers held in its powers:

1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584…

They are integers, and integers have questions of their own. What is the largest number that divides two of them at once? Which ones are **prime**? What happens if you only look at the **remainder** each one leaves when divided by 7?

Those three questions are the three pieces of elementary number theory: the **greatest common divisor**, **primes** and **congruences**.

## The question

How does Sage calculate the gcd, how does it decide whether a number is prime and how does it work with remainders? And what is special about the Fibonacci numbers?

## The idea

- **`gcd(a, b)`** is the greatest common divisor, and **`xgcd(a, b)`** writes it as a combination of *a* and *b* (Bézout's identity). Internally, they use Euclid's algorithm.
- **`is_prime(n)`** decides whether *n* is prime, and **`factor(n)`** breaks it down into primes. PARI takes care of `is_prime`. For `factor`, it's FLINT if the number has up to about 18 digits, and PARI if it's larger.
- **`Zmod(n)`** is the set of remainders when dividing by *n*, with their own addition and their own multiplication: **modular** arithmetic. There, 3 + 5 = 1 if you work modulo 7.

## Building it

### 1 · Euclid by hand

The gcd of two numbers doesn't change if you subtract the smaller from the larger, or if you take the smaller away as many times as it fits: gcd(*a*, *b*) = gcd(*b*, *a* mod *b*). If you repeat, the second number goes down to 0, and then the first one is the gcd.

:::{tip} Predict
How many times does 144 go into 2584, and what remainder is left?
:::

```{code-cell} sage
a = 2584
b = 144
while b != 0:
    print(a, "=", a // b, "·", b, "+", a % b)
    a, b = b, a % b
a
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/17-primes-1.json","config":{"titulo":"Three divisions","etiqueta":"Euclid's algorithm · // and %","idea":"2584 = 17·144 + 136, 144 = 1·136 + 8 and 136 = 17·8 + 0. When the remainder is 0, the gcd is the last divisor: 8. And 8 is F₆, the gcd of F₁₈ and F₁₂.","columnas":["a","b"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- The console prints one division on each pass: `2584 = 17 · 144 + 136`, `144 = 1 · 136 + 8` and `136 = 17 · 8 + 0`.
- `a // b` is the quotient and `a % b` the remainder, both in ZZ.
- `a, b = b, a % b` changes both at once: the divisor becomes the dividend, and the remainder becomes the divisor.
- When `b` reaches 0, the loop ends and `a` is `8`.

It only takes three divisions, even though 2584 has four digits: Euclid's algorithm is very fast. And the result is no coincidence: 2584 is *F*₁₈, 144 is *F*₁₂ and 8 is *F*₆, with 6 = gcd(18, 12). This program uses only integers, and the lab runs all of it in the browser.

### 2 · `gcd`, `xgcd` and `lcm`

```{code-cell} sage
gcd(2584, 144)
g, s, t = xgcd(2584, 144)
s*2584 + t*144
m = lcm(2584, 144)
gcd(2584, 144)*m == 2584*144
inverse_mod(5, 12)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/17-primes-2.json","config":{"titulo":"Bézout","etiqueta":"gcd · xgcd · lcm · inverse_mod","idea":"xgcd gives the gcd and two numbers s and t with s·2584 + t·144 = 8: here s = −1 and t = 18. The gcd times the lcm is the product. And since gcd(5, 12) = 1, 5 has an inverse modulo 12: 5 itself, because 25 = 2·12 + 1.","columnas":["g","s","t","m"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `gcd(2584, 144)` prints `8`. **GMP** calculates it: Sage ends up calling its `mpz_gcd` function.
- `xgcd(2584, 144)` gives three numbers: `g` = `8`, `s` = `-1` and `t` = `18`. Internally, it calls `mpz_gcdext`, also from GMP.
- `s*2584 + t*144` prints `8`: −2584 + 2592 = 8. This is **Bézout's identity**: the gcd can always be written as *s*·*a* + *t*·*b*, with *s* and *t* integers.
- `m` is `46512`, the **least common multiple**, and `gcd(2584, 144)*m == 2584*144` prints `True`.
- `inverse_mod(5, 12)` prints `5`: 5·5 = 25 = 2·12 + 1, so 5 is its own **inverse** modulo 12.

Bézout is what lies behind `inverse_mod`. If gcd(*a*, *n*) = 1, then *s*·*a* + *t*·*n* = 1, and modulo *n* that says *s*·*a* = 1: *s* is the inverse of *a*. If the gcd isn't 1, there is no inverse (exercise 4).

### 3 · Which ones are prime?

```{code-cell} sage
f = [fibonacci(n) for n in [1..20]]
p = [n for n in [1..30] if is_prime(fibonacci(n))]
fibonacci(19)
factor(fibonacci(19))
factor(fibonacci(30))
is_prime(fibonacci(83))
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/17-primes-3.json","config":{"titulo":"The Fibonacci primes","etiqueta":"fibonacci · is_prime · factor","idea":"Up to F₃₀, the Fibonacci primes are in positions 3, 4, 5, 7, 11, 13, 17, 23 and 29: all of them prime, except 4. But a prime position isn't enough: F₁₉ = 4181 = 37·113.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `f` is the list of the first twenty Fibonacci numbers. By default, `fibonacci(n)` calls the function `fibo` in **PARI**.
- `p` is `[3, 4, 5, 7, 11, 13, 17, 23, 29]`: the positions *n* where *F*ₙ is prime, up to 30.
- `fibonacci(19)` prints `4181`, and `factor(fibonacci(19))` prints `37 * 113`: 19 is prime, but *F*₁₉ isn't.
- `factor(fibonacci(30))` prints `2^3 * 5 * 11 * 31 * 61`. On both `factor` lines, PARI calculates the Fibonacci number and **FLINT** factors it.
- `is_prime(fibonacci(83))` prints `True`: *F*₈₃ = 99194853094755497, with 17 digits, is prime.

There is a rule behind this: if *m* divides *n*, *F*ₘ divides *F*ₙ. That is why, if *n* = 15 = 3·5, *F*₁₅ is a multiple of *F*₃ = 2 and of *F*₅ = 5, and it can't be prime. The exception is 4, because *F*₂ = 1 doesn't count as a divisor.

**PARI** does the work for `is_prime`, with its `isprime` function. And the answer isn't a guess: by default, Sage asks for a **proof** that the number is prime. The one for *F*₈₃ takes less time than reading the number.

### 4 · Congruences: the arithmetic of remainders

Two numbers are **congruent** modulo 7 if they leave the same remainder when divided by 7: 10 ≡ 3 (mod 7). In Sage, the remainders modulo 7 form a ring of their own, `Zmod(7)`, where the calculations are already done with remainders.

```{code-cell} sage
R = Zmod(7)
a = R(3)
a^6
a^-1
[fibonacci(n) % 7 for n in [0..17]]
F = matrix(Zmod(7), [[1, 1], [1, 0]])
F^8
F.multiplicative_order()
power_mod(3, 100, 7)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/17-primes-4.json","config":{"titulo":"Remainders that repeat","etiqueta":"Zmod(7) · Fermat · period","idea":"In Zmod(7), 3⁶ = 1: it is Fermat's little theorem. The Fibonacci numbers modulo 7 repeat every 16 terms, because the matrix F, with entries in Zmod(7), satisfies F¹⁶ = I. And 3¹⁰⁰ = 3⁴ = 4, because 100 = 6·16 + 4.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `R` is the ring of remainders modulo 7, *Ring of integers modulo 7*, with the label `ring`: it's a parent, like ZZ or QQ.
- `a` is `3`, with the label `Zmod(7)`: it isn't the integer 3, but the **remainder** 3 modulo 7.
- `a^6` prints `1`. This is **Fermat's little theorem**: if *p* is prime and *a* isn't a multiple of *p*, *a*ᵖ⁻¹ ≡ 1 (mod *p*).
- `a^-1` prints `5`: 3·5 = 15 ≡ 1 (mod 7). Dividing is possible.
- The list of the Fibonacci numbers modulo 7 is `[0, 1, 1, 2, 3, 5, 1, 6, 0, 6, 6, 5, 4, 2, 6, 1, 0, 1]`: from position 16 on it starts over, 0, 1…
- `F^8` is `[6 0; 0 6]`: 6 ≡ −1, so *F*⁸ = −I. **LinBox** multiplies it, as with the matrices over GF(*p*) in chapter 12.
- `F.multiplicative_order()` prints `16`: the first power that gives the identity. That is why the sequence repeats every 16 terms.
- `power_mod(3, 100, 7)` prints `4`. With Fermat you get it without calculating 3¹⁰⁰: 100 = 6·16 + 4, so 3¹⁰⁰ ≡ 3⁴ = 81 ≡ 4.

`Zmod(7)` and `GF(7)` have the same arithmetic: since 7 is prime, every remainder that isn't 0 has an inverse, and the remainders form a **field**. With a modulus that isn't prime, such as 9, `Zmod(9)` is a ring where 3 has no inverse.

::::{div}
:class: afondo
### 5 · The number that fools Fermat

Fermat's little theorem gives a quick test: if *a*ⁿ⁻¹ ≢ 1 (mod *n*), then *n* is **not** prime. Does it work the other way around? If *a*ⁿ⁻¹ ≡ 1, is *n* prime?

```{code-cell} sage
n = 561
Mod(2, n)^(n - 1)
Mod(5, n)^(n - 1)
is_prime(n)
factor(n)
[a for a in [2..20] if Mod(a, n)^(n - 1) != 1]
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/17-primes-5.json","config":{"titulo":"561 passes itself off as a prime","etiqueta":"Carmichael · Fermat · is_prime","idea":"2⁵⁶⁰ and 5⁵⁶⁰ give 1 modulo 561, as if 561 were prime. It isn't: 561 = 3·11·17. The only values of a that give it away are the multiples of 3, 11 or 17. It is a Carmichael number, and is_prime isn't fooled.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `Mod(2, n)^(n - 1)` prints `1`, and with 5 it does too: 561 passes the Fermat test.
- `is_prime(n)` prints `False`, and `factor(n)` prints `3 * 11 * 17`.
- The list of values of *a* between 2 and 20 that **do** give 561 away is `[3, 6, 9, 11, 12, 15, 17, 18]`: exactly the multiples of 3, of 11 or of 17.

561 is the first **Carmichael number**: a composite *n* with *a*ⁿ⁻¹ ≡ 1 for **every** *a* that has no factors in common with *n*. A Fermat test with *a* = 2, 5, 7… never catches it. Only an *a* that shares a factor with 561 gives it away, and by then you've already found a divisor.

That is why `is_prime` doesn't use Fermat. If the number is below 1000, like 561, Sage looks it up in a table of primes, and if it's even, Sage rules it out right away. For the rest, it calls the function `isprime` in PARI, which **proves** whether the number is prime, combining several certification algorithms. If you only want a quick test, without a proof, there is `is_pseudoprime(n)`: it uses the Baillie–PSW test, and no composite number is known that fools it. For 561 it also gives `False`.
::::

:::{admonition} The same idea in three languages
:class: seealso
gcd, Bézout, primes and remainders (checked with Sage 10.8, SymPy 1.14 and Julia 1.13):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| gcd | `gcd(2584, 144)` gives `8` | `gcd(2584, 144)` gives `8` | `gcd(2584, 144)` gives `8` |
| Bézout | `xgcd(2584, 144)` gives `(8, -1, 18)` | `gcdex(2584, 144)` gives `(-1, 18, 8)` (the gcd at the end) | `gcdx(2584, 144)` gives `(8, -1, 18)` |
| Factoring | `factor(4181)` gives `37 * 113` | `factorint(4181)` gives `{37: 1, 113: 1}` | `factor(4181)` gives 37 · 113, with the `Primes` package |
| Prime? | `is_prime(561)` gives `False` | `isprime(561)` gives `False` | `isprime(561)` gives `false`, with `Primes` |
| Inverse | `inverse_mod(5, 12)` gives `5` | `mod_inverse(5, 12)` gives `5` | `invmod(5, 12)` gives `5` |
| Power | `power_mod(3, 100, 7)` gives `4` | `pow(3, 100, 7)` (from Python) gives `4` | `powermod(3, 100, 7)` gives `4` |

Sage has a ring for the remainders, `Zmod(7)`, where `3^6` already gives `1`. In SymPy and Julia, the usual way is to work with integers and take the remainder each time. When there is no inverse, Sage gives a `ZeroDivisionError`, SymPy a `ValueError` and Julia a `DomainError`.
:::

## Connections

- `//` and `%` are the same operators as in chapter 1, with exact GMP integers.
- The matrices over GF(*p*) in chapters 12 and 14 are matrices with entries in `Zmod(p)`: the inverse modulo 5 in chapter 14 is the `inverse_mod` in this chapter.
- The matrix *F* from chapter 16 comes back with entries in `Zmod(7)`: there *F*⁸ = −I and *F*¹⁶ = I. The order of a matrix is to its powers what the period is to the sequence.
- Fermat with `power_mod` does the same thing as *B*¹⁰ = *P*·*D*¹⁰·*P*⁻¹ in chapter 16: it avoids an enormous power by moving to a place where it's easy.

## What is still missing

Integers have a gcd, primes and remainders. **Polynomials** do too: you can divide them with a quotient and a remainder, they have a gcd, and they break down into “prime polynomials”, the **irreducible** ones. But the result depends on where the coefficients live. *x*⁴ + 1 can't be factored with rational coefficients; modulo 2, on the other hand, it's (*x* + 1)⁴, and modulo 3, 5, 7… it also splits into two pieces. How can a polynomial be irreducible and yet factor modulo every prime? That is chapter 18, **Polynomials and rings**.

## Exercises

1. **Two more Fibonacci numbers.** What does `gcd(610, 55)` give? Which Fibonacci numbers are 610, 55 and the result?

2. **A small Bézout.** What does `xgcd(7, 3)` give? How can you read off the inverse of 3 modulo 7 from it?

3. **Fermat's mistake.** Fermat believed that all the numbers 2^(2^*k*) + 1 were prime. What does `factor(2^32 + 1)` give?

4. **No inverse.** What does `Mod(3, 9)^-1` give? Why?

5. **Two remainders at once.** What does `crt(2, 3, 5, 7)` give? Check which remainders it leaves when divided by 5 and by 7.

6. **Trace by hand.** In the program from section 1, change `a` and `b` to 610 and 55. What does it print?

::::{div}
:class: afondo
7. **The gcd rule.** What does `all(gcd(fibonacci(m), fibonacci(n)) == fibonacci(gcd(m, n)) for m in [1..30] for n in [1..30])` give?

8. **Other periods.** What does `matrix(GF(p), [[1, 1], [1, 0]]).multiplicative_order()` give for *p* = 2, 3, 5 and 11?
::::

## Answers

1. `5`. 610 = *F*₁₅, 55 = *F*₁₀ and 5 = *F*₅, with 5 = gcd(15, 10).
2. `(1, 1, -2)`: 1·7 − 2·3 = 1. Modulo 7, that says −2·3 ≡ 1, so the inverse of 3 is −2 ≡ 5, the same one that `a^-1` gave in section 4.
3. `641 * 6700417`. Euler found this divisor in 1732: 2³² + 1 isn't prime.
4. `ZeroDivisionError: inverse of Mod(3, 9) does not exist`. gcd(3, 9) = 3, not 1: there is no *s* with 3·*s* ≡ 1 (mod 9), because 3·*s* is always a multiple of 3.
5. `17`: 17 = 3·5 + 2 and 17 = 2·7 + 3. This is the **Chinese remainder theorem**: since 5 and 7 have no factors in common, there is exactly one number modulo 35 with those two remainders.
6. `610 = 11 · 55 + 5`, `55 = 11 · 5 + 0` and, at the end, `5`.

::::{div}
:class: afondo
7. `True`: $\gcd(F_m, F_n) = F_{\gcd(m, n)}$ for every pair up to 30. It's the rule behind section 1.
8. `3`, `8`, `20` and `10`: the Fibonacci numbers repeat every 3 terms modulo 2 (even, odd, odd…), every 8 modulo 3, every 20 modulo 5 and every 10 modulo 11. They are called **Pisano periods**.
::::
