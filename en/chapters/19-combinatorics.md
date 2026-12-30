---
title: Combinatorics and probability
subtitle: Counting without mistakes, and dividing luck into exact fractions
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Chapter 18 ended with two calculations of the same power:

- in QQ[x], (*x* + 1)⁵ = *x*⁵ + 5*x*⁴ + 10*x*³ + 10*x*² + 5*x* + 1;
- in GF(5)[x], (*x* + 1)⁵ = *x*⁵ + 1.

The numbers 1, 5, 10, 10, 5, 1 have a name: they are the **binomial coefficients**. The 10 in front of *x*³ counts how many ways there are to choose 3 of the 5 factors (*x* + 1) to take the *x* from. And counting ways is the first step in **probability**: favorable outcomes over possible outcomes.

## The question

How does Sage count combinations, permutations and subsets? Why are the numbers in the middle multiples of 5? And how do you calculate probabilities without losing exactness?

## The idea

- **`binomial(n, k)`** is the number of ways to choose *k* things out of *n*, and **`factorial(n)`** is the number of ways to order *n* things. GMP calculates them.
- **`Combinations`**, **`Permutations`** and **`Subsets`** don't just count: they also **list** the possibilities one by one.
- A probability is a fraction. If you calculate it with Sage integers, it's exact, in QQ.

## Building it

### 1 · Pascal's triangle

Each number in the triangle is the sum of the two above it. With lists, each new row starts and ends with 1, and in between it adds the pairs in the previous row.

:::{tip} Predict
Row 4 is [1, 4, 6, 4, 1]. What is row 5?
:::

```{code-cell} sage
row = [1]
for n in [1..5]:
    new_row = [1]
    for k in [1..n-1]:
        new_row.append(row[k-1] + row[k])
    new_row.append(1)
    row = new_row
    print(row)
[c % 5 for c in row]
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/19-combinatorics-1.json","config":{"titulo":"Each number, the sum of the two above","etiqueta":"Pascal's triangle · lists","idea":"The rows come one after another: [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1] and [1, 5, 10, 10, 5, 1]. The remainders of the last row modulo 5 are [1, 0, 0, 0, 0, 1]: the numbers in the middle are multiples of 5.","columnas":["n","row"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- On the first pass, `[1..0]` is empty: row 1 is just `[1, 1]`.
- From row 2 on, the inner loop adds pairs: `row[0] + row[1]`, `row[1] + row[2]`…
- The console prints the five rows, and the last one is `[1, 5, 10, 10, 5, 1]`: the coefficients of (*x* + 1)⁵.
- The list of remainders modulo 5 is `[1, 0, 0, 0, 0, 1]`. That is why, in GF(5)[x], (*x* + 1)⁵ is just *x*⁵ + 1.

This program uses only lists and integers: the lab runs all of it in the browser.

### 2 · Counting: `binomial`, `factorial` and company

```{code-cell} sage
binomial(5, 2)
factorial(5)
C = Combinations(['a', 'b', 'c', 'd', 'e'], 2)
C.cardinality()
list(Combinations(['a', 'b', 'c'], 2))
Permutations(3).list()
Subsets([1..4]).cardinality()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/19-combinatorics-2.json","config":{"titulo":"Counting and listing","etiqueta":"binomial · factorial · Combinations","idea":"binomial(5, 2) = 10 is the number of pairs you can make with 5 letters, and factorial(5) = 120 is the number of ways to order 5 things. Combinations and Permutations don't just count the possibilities: they also write them out one by one. A set with 4 elements has 2⁴ = 16 subsets.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `binomial(5, 2)` prints `10`, and `factorial(5)` prints `120`. **GMP** calculates them, with its functions `mpz_bin_ui` and `mpz_fac_ui`.
- `C` is *Combinations of ['a', 'b', 'c', 'd', 'e'] of length 2*: an object that **stands for** the combinations without having written them out yet. `C.cardinality()` prints `10`, like `binomial(5, 2)`.
- `list(Combinations(['a', 'b', 'c'], 2))` prints `[['a', 'b'], ['a', 'c'], ['b', 'c']]`: now they are written out, one by one.
- `Permutations(3).list()` prints the 6 orderings of 1, 2 and 3, from `[1, 2, 3]` to `[3, 2, 1]`: 3! = 6.
- `Subsets([1..4]).cardinality()` prints `16`. Each element can be in or out: 2·2·2·2 = 2⁴.

The formula that connects the two functions is binomial(*n*, *k*) = *n*! / (*k*!·(*n* − *k*)!): 120 / (2·6) = 10.

### 3 · Why the numbers in the middle are multiples of *p*

binomial(*p*, *k*) = *p*! / (*k*!·(*p* − *k*)!). If *p* is prime and 0 < *k* < *p*, the *p* in the numerator can't cancel with anything in the denominator, because all the numbers there are smaller than *p*. So *p* divides binomial(*p*, *k*).

```{code-cell} sage
[binomial(7, k) for k in [0..7]]
[binomial(7, k) % 7 for k in [0..7]]
[binomial(6, k) % 6 for k in [0..6]]
R.<x> = GF(7)[]
(x + 1)^7
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/19-combinatorics-3.json","config":{"titulo":"The prime won't go away","etiqueta":"binomial(p, k) mod p","idea":"With 7, which is prime, all the numbers in the middle are multiples of 7. With 6 they aren't: binomial(6, 2) = 15 leaves remainder 3, because the 6 in the numerator cancels with the 2 and the 3 in the denominator. And in GF(7)[x], (x + 1)⁷ = x⁷ + 1.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- Row 7 is `[1, 7, 21, 35, 35, 21, 7, 1]`.
- Its remainders modulo 7 are `[1, 0, 0, 0, 0, 0, 0, 1]`.
- With 6, which isn't prime, the remainders are `[1, 0, 3, 2, 3, 0, 1]`: binomial(6, 2) = 15 and binomial(6, 3) = 20 aren't multiples of 6.
- `(x + 1)^7` prints `x^7 + 1`, and **FLINT** calculates it, with the polynomials in GF(7)[x] from chapter 18.

In GF(*p*)[x], (*x* + *a*)ᵖ = *x*ᵖ + *a*ᵖ for any *a*. This rule is jokingly called the “freshman's dream”, because it's the mistake so many people make with real numbers… and modulo *p* it turns out to be true.

### 4 · Exact probability

With two dice there are 6·6 = 36 outcomes, all equally likely. What is the probability that they add up to 7? For each value *a* on the first die, the second one has to show 7 − *a*, and that is only possible if 7 − *a* is between 1 and 6.

```{code-cell} sage
faces = [1..6]
outcomes = len(faces)^2
fav = len([a for a in faces if 1 <= 7 - a <= 6])
fav/outcomes
ZZ(fav)/outcomes
p = 1 - (5/6)^4
n(p)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/19-combinatorics-4.json","config":{"titulo":"Favorable outcomes over possible outcomes","etiqueta":"dice · len · QQ","idea":"6 of the 36 outcomes add up to 7, so the probability is 1/6. But len gives Python integers, and with them 6/36 is the decimal 0.16666666666666666. If you move one of them to ZZ, the division is done in QQ and you get an exact 1/6.","columnas":["outcomes","fav"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `outcomes` is `36` and `fav` is `6`: the six pairs (1, 6), (2, 5)… (6, 1). Both have the label `int`, from **Python**, not from Sage.
- **Trap:** `len` returns Python integers (chapter 1), and the preparser doesn't touch them. `len(faces)^2` also gives an `int`: a Python integer raised to a Sage integer is still a Python integer (chapter 2).
- `fav/outcomes` prints `0.16666666666666666`: two Python `int`s give a division with decimals.
- `ZZ(fav)/outcomes` prints `1/6`. With one Sage integer, the division is done in QQ.
- `p` is `671/1296`: the probability of getting at least one 6 in four rolls, one minus the probability of not getting any. `n(p)` prints `0.517746913580247`.

This is the **Chevalier de Méré**'s problem, which gave rise to the theory of probability (Pascal and Fermat, 1654): betting on at least one 6 in four rolls pays off, because you win a little more than half the time. This program also runs entirely in the lab.

::::{div}
:class: afondo
### 5 · The birthday problem

How many people do there have to be in a room for it to be more likely than not that two of them share a birthday? You calculate *q*, the probability that **all** the birthdays are different, by multiplying person by person: the first one has 365 free days out of 365, the second 364 out of 365…

```{code-cell} sage
q = 1
k = 0
while 1 - q < 1/2:
    q = q*(365 - k)/365
    k = k + 1
k
p = 1 - q
p.denominator()
n(p)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/19-combinatorics-5.json","config":{"titulo":"23 people are enough","etiqueta":"birthdays · GMP fractions","idea":"q goes down person by person: 364/365, 364·363/365², … With 23 people, 1 − q goes past 1/2: 0.507. The exact fraction has a 53-digit denominator, and Sage keeps every digit of it.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `q` is a fraction in QQ that keeps being multiplied, and **GMP** does each product.
- The loop ends with `k` = `23`.
- `p.denominator()` prints a number with **53 digits**, 75091883268515350125426207425223147563269805908203125: the exact fraction, already in lowest terms.
- `n(p)` prints `0.507297234323985`.

23 doesn't seem like many for 365 days. But the question isn't whether somebody has the same birthday as **you**, but whether **some pair** matches. And with 23 people there are binomial(23, 2) = 253 pairs.

The whole calculation is exact. The fractions grow, but GMP has no size limit: only at the end, with `n`, do we move to decimals. The lab runs this whole program too.
::::

:::{admonition} The same idea in three languages
:class: seealso
Counting and calculating probabilities (checked with Sage 10.8, SymPy 1.14 and Julia 1.13):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| Binomial coefficient | `binomial(5, 2)` gives `10` | `binomial(5, 2)` gives `10` (and `math.comb`) | `binomial(5, 2)` gives `10` |
| Factorial | `factorial(21)` gives `51090942171709440000` | `factorial(21)`, the same | `factorial(21)` gives an `OverflowError`; `factorial(big(21))` gives the number |
| Listing | `list(Combinations(['a', 'b', 'c'], 2))` | `list(subsets(['a', 'b', 'c'], 2))` gives tuples | not in the base library; there are packages (`Combinatorics`) |
| Two dice | `ZZ(len(sevens))/len(rolls)` gives `1/6` | `P(Eq(X + Y, 7))` with `sympy.stats` gives `1/6` | `count(t -> sum(t) == 7, d)//length(d)` gives `1//6` |
| Méré | `1 - (5/6)^4` gives `671/1296` | `1 - Rational(5, 6)**4` gives `671/1296` | `1 - (5//6)^4` gives `671//1296` |

Julia uses 64-bit integers by default: 20! still fits, but 21! doesn't. SymPy and Sage use integers of any size. And in Python without SymPy, `6/36` also gives the decimal `0.16666666666666666`, just like the `len` trap in section 4.
:::

## Connections

- The coefficients of (*x* + 1)ⁿ in chapter 18 are row *n* of Pascal's triangle: this is the **binomial theorem**.
- The fact that *p* divides binomial(*p*, *k*) is another side of Fermat's little theorem from chapter 17: from (*x* + 1)ᵖ = *x*ᵖ + 1 in GF(*p*) it follows that *a*ᵖ ≡ *a* (mod *p*).
- The series *e*ˣ = Σ *x*ᵏ/*k*! from chapter 9 uses the factorials in this chapter, and the probability of a complete mix-up tends to 1/*e* (exercise 8).
- The birthday problem is “exact versus approximate” again, as in chapter 1: the exact fraction and, at the end, its decimals.

## What is still missing

The 23 people in the birthday problem form 253 pairs. If you draw each person as a point and each pair as a line between two points, you get a figure with 23 points and 253 lines. With fewer lines (only between people who know each other, or between cities joined by a road), you get a different drawing. Can you go from one point to any other? Which path is the shortest? A drawing of points and lines is a **graph**: chapter 20, **Graphs**.

## Exercises

1. **A hand.** What does `binomial(10, 3)` give? In how many ways can you choose 3 people out of 10?

2. **Large factorials.** What do `factorial(20)` and `len(str(factorial(100)))` give?

3. **Subsets.** What does `Subsets([1..10]).cardinality()` give? Why?

4. **Double six.** In the program from section 4, change the 7 to 12. What do `fav/outcomes` and `ZZ(fav)/outcomes` print?

5. **Two sixes.** What does `binomial(4, 2)*(1/6)^2*(5/6)^2` give? What is it the probability of?

6. **Trace by hand.** In the program from section 1, change `[1..5]` to `[1..7]` and `c % 5` to `c % 7`. What does the last line print?

::::{div}
:class: afondo
7. **Thirty people.** Change the program from section 5 so that it calculates the probability with exactly 30 people. What do you get?

8. **Nobody with their own hat.** What do `Derangements(4).cardinality()` and `n(Derangements(10).cardinality()/factorial(10))` give? Compare the second one with `n(exp(-1))`.
::::

## Answers

1. `120`: 10·9·8 / 3! = 720 / 6.
2. `2432902008176640000` and `158`: 100! has 158 digits, and Sage calculates it exactly.
3. `1024` = 2¹⁰: each of the 10 elements is either in or out.
4. `0.027777777777777776` and `1/36`: only (6, 6) adds up to 12, so `fav` is 1.
5. `25/216`, around 11.6%: the probability of getting **exactly** two sixes in four rolls. binomial(4, 2) = 6 chooses which two rolls they come up in.
6. `[1, 0, 0, 0, 0, 0, 0, 1]`: row 7 is [1, 7, 21, 35, 35, 21, 7, 1] and all the numbers in the middle are multiples of 7.

::::{div}
:class: afondo
7. With `while k < 30:` instead of the condition in the section, `n(1 - q)` gives `0.706316242719269`: with 30 people, it's about 70%.
8. `9` and `0.367879464285714`, very close to `n(exp(-1))` = `0.367879441171442`. A **derangement** is a permutation in which nobody stays in their own place (nobody gets their own hat back), and the proportion tends to 1/*e*.
::::
