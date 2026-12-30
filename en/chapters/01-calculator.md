---
title: Sage as an exact calculator
subtitle: Integers, fractions and decimals, each with its parent
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Type 2^100 into a scientific calculator. It will most likely answer something like 1.2676506 × 10³⁰: a 31-digit number cut down to eight digits. The other 23 have been lost along the way, and the calculator doesn't warn you. The same thing happens with 1/3: the screen shows 0.3333333, which isn't one third but a slightly smaller number.

For buying groceries, that doesn't matter. For doing math, it does: one third is one third, and 2¹⁰⁰ has its 31 digits.

## The question

Can we calculate **without losing anything**, neither a digit of a huge number nor the exactness of a fraction? And what do we do when an approximate number is precisely what we want?

## The idea

Sage calculates **exactly by default**. An integer can have as many digits as it needs. Dividing two integers gives a **fraction**, in lowest terms, not a decimal. Only when you write a number with a decimal point, or when you ask with `n()`, does Sage switch to **approximate** numbers.

And every value knows which set of numbers it belongs to. Sage calls that set its **parent**:

| Parent | What it contains | Examples |
|---|---|---|
| `ZZ` | the integers, with no maximum size | `7`, `-3`, `2^100` |
| `QQ` | the rational numbers, as fractions in lowest terms | `7/2`, `1/3`, `-5/8` |
| `RR` | the approximate real numbers, with 53 bits of precision | `0.5`, `3.14159265358979` |

The names come from the letters on the blackboard: ℤ, ℚ and ℝ, written with two letters because the keyboard doesn't have the double-struck ones.

:::{important} The decimal point takes you to another world
`1/3` is the fraction one third, exact, in `QQ`. `1/3.` (with the point) is 0.333333333333333, an approximate decimal in `RR`. A single point decides whether Sage calculates exactly or approximately.
:::

## Building it

### 1 · The operations

The operators are the usual ones. Powers are written with `^`, as on the board: `7^2` gives `49`. For division there are three:

- `/` is true division: with two integers it gives a fraction, not a decimal.
- `//` gives the integer quotient.
- `%` gives the remainder.

```{code-cell} sage
a = 7 + 2
b = 7 / 2
c = 7^2
d = 7 // 2
r = 7 % 2
g = 2^100
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/01-calculator-1.json","config":{"titulo":"The operations, exact","etiqueta":"operators · ZZ and QQ","idea":"Look at the label of each result. 7 / 2 doesn't give 3.5: it gives the fraction 7/2, in QQ. And 2^100 comes back whole, with its 31 digits, in ZZ.","columnas":["a","b","d","r"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

`b` is `7/2`, in `QQ`. Sage hasn't rounded, and it hasn't turned the division into a decimal: it has stored the fraction. `d` and `r` are the quotient and the remainder of dividing 7 by 2: 3 and 1, because 7 = 2 · 3 + 1. And `g` has its 31 digits: 1267650600228229401496703205376.

Look at the preparser box too. You write `7^2` and Sage rewrites it as `Integer(7)**Integer(2)` before running it. In the next chapter you'll see why that translation is needed.

The order of operations is the usual one: powers first, then multiplication and division, and finally addition and subtraction. `2 + 3*4^2` gives `50`, and `-2^2` gives `-4`, because the power goes before the minus sign. If you want a different order, use parentheses: `(2 + 3)*4` gives `20`.

### 2 · Exact fractions

With fractions, Sage does what you would do on paper: it finds the common denominator, does the operation and simplifies.

:::{tip} Predict
`4/2` is 2. But which parent does it have: `ZZ`, because 2 is an integer, or `QQ`, because it comes from a division?
:::

```{code-cell} sage
a = 1/3
b = a + 1/6
c = b * 6
d = 4/2
e = d + 1
parent(d)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/01-calculator-2.json","config":{"titulo":"Fractions that don't get rounded","etiqueta":"QQ · simplifying","idea":"1/3 + 1/6 gives 1/2, in lowest terms. And 4/2 is 2, but it is still in QQ: the parent depends on the operation, not on whether the result looks like an integer.","columnas":["a","b","c","d"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

`1/3 + 1/6` gives `1/2`: Sage has added the sixths and simplified. `c` is `3`, exactly, without the calculator's 2.9999999.

And `d` is `2`, but in `QQ`. Dividing two integers always gives a rational number, even if the result is an integer, and `parent(d)` confirms it: *Rational Field*, the full name of `QQ`. This almost never matters, because the 2 in `QQ` and the 2 in `ZZ` are the same number and Sage treats them alike. But some questions only make sense with integers, such as whether a number is prime, and then it helps to know where each number lives. To move `d` to `ZZ`, all you need is `ZZ(d)`.

### 3 · Decimals, when you need them

Sometimes the decimal is exactly what you want: to compare sizes, to measure, to draw. Sage gives it to you when you ask.

- `n(x)` or `x.n()` gives the approximate value of `x`. It's the `n` in *numerical*.
- A number written with a decimal point is already approximate: `0.5`, `1/3.`, `1e3`.

```{code-cell} sage
q = 1/3
x = q.n()
y = n(2/3)
z = q + 0.5
w = 1/3.
q == x
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/01-calculator-3.json","config":{"titulo":"From QQ to RR","etiqueta":"n() · decimals","idea":"n() turns a fraction into a decimal in RR, with 15 digits. When you add a fraction and a decimal, the result is a decimal: Sage converts both to the wider parent.","columnas":["q","x","z","w"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

Sage prints the decimals in `RR` with **15 significant digits**, without removing the zeros at the end: `n(1/2)` gives `0.500000000000000`. That's its way of reminding you that the number is approximate, and how much precision it has. That is why `y` shows up as `0.666666666666667`: the last digit is rounded.

`z` is the sum of a fraction and a decimal, and it gives a decimal: `0.833333333333333`, in `RR`. Sage can't store the result in `QQ`, because `0.5` is already approximate, so it turns the fraction into a decimal and adds. And the last line, `q == x`, gives `True`: to compare them, Sage also turns `q` into a decimal.

For more digits, you ask for the precision. `n(1/3, digits=30)` gives `0.333333333333333333333333333333`, and with `pi`, which Sage stores as the exact number π, `n(pi, digits=50)` gives its first 50 digits: `3.1415926535897932384626433832795028841971693993751`. The lab in the browser can't draw this program; press **Real Sage** in any of the viewers and type it there.

### 4 · Mixing integers, fractions and decimals

When an operation mixes numbers with different parents, Sage converts them to the wider of the two parents, following the chain `ZZ` → `QQ` → `RR`. An integer with a fraction gives a fraction; anything with a decimal gives a decimal. This conversion is called **coercion**, and Part V of the book studies it in depth.

There is one case worth knowing right away. Sage is Python on the inside, and some Python functions return Python numbers, not Sage ones. The most common is `len()`, which counts the items in a list.

```{code-cell} sage
L = [10, 20, 30]
n = len(L)
average = sum(L) / n
average
k = n / 4
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/01-calculator-4.json","config":{"titulo":"A Python number among Sage's","etiqueta":"coercion · int","idea":"len() belongs to Python and returns an int: look at its gray label. When you use that int with Sage numbers, it is converted automatically, and n / 4 gives an exact fraction again.","columnas":["n","average","k"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

`n` is 3, with the gray label `int`: it is a Python integer. But as soon as you use it with Sage numbers, it's converted automatically. `sum(L) / n` gives `20`, and `n / 4` gives `3/4`, an exact fraction, in `QQ`. In plain Python, `3 / 4` would give `0.75`.

::::{div}
:class: afondo
### 5 · How Sage stores each number

Behind each parent there is a specialized library at work, and the **Who does the calculation** box in the viewers says which one:

- The integers in `ZZ` are stored by **GMP**, a library for arithmetic with numbers of any size. An integer takes up as much memory as its digits require, and that is why `2^100` or `factorial(30)` (265252859812191058636308480000000) come back complete.
- The fractions in `QQ` are two GMP integers, the numerator and the denominator, always in lowest terms.
- The decimals in `RR` are calculated by **MPFR**, a library for approximate numbers with as much precision as you ask for. By default, 53 bits: the same as a decimal in Python or Julia, about 15 or 16 digits.

With 53 bits, many simple decimals, such as 0.1, have no exact representation in binary. And here Sage has a trap of its own:

```{code-cell} sage
a = 0.1 + 0.2
b = 0.3
a == b
a - b
c = 1/10 + 2/10
c == 3/10
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/01-calculator-5.json","config":{"titulo":"0.1 + 0.2 isn't 0.3, even if it looks that way","etiqueta":"in depth · RR","idea":"a and b are printed the same, 0.300000000000000, but a == b gives False: they are decimals that differ from the 17th digit on. With fractions, the calculation is exact.","columnas":["a","b","c"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

`a` and `b` are printed the same, `0.300000000000000`, and yet `a == b` gives `False`. Sage shows 15 digits, but it stores a bit more: `a` is really 0.30000000000000004 and `b` is 0.29999999999999999 (with 17 digits). The difference, `a - b`, is `5.55111512312578e-17`, tiny but not zero. Julia and Python print `0.30000000000000004`, and that warns you; Sage rounds when it prints, and the difference stays hidden. The lesson is the same in every language: **don't compare decimals with `==`**.

With fractions, the problem disappears: `1/10 + 2/10 == 3/10` gives `True`, because all three are exact. And if you need decimals with more precision, Sage has other parents: `RealField(100)` works with 100 bits, and `RealField(100)(1/3)` gives `0.33333333333333333333333333333`.
::::

:::{admonition} The same idea in three languages
:class: seealso
Exact fractions and large numbers:

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| One third plus one sixth | `1/3 + 1/6` gives `1/2` | `Rational(1, 3) + Rational(1, 6)` gives `1/2` | `1//3 + 1//6` gives `1//2` |
| What if you don't ask for fractions? | `1/3 + 1/6` is already exact | `1/3 + 1/6` gives `0.5` | `1/3 + 1/6` gives `0.5` |
| 2¹⁰⁰ | `2^100` gives all 31 digits | `2**100` gives all 31 digits | `2^100` gives `0`; you need `big(2)^100` |
| Turning a fraction into a decimal | `n(1/3)` gives `0.333333333333333` | `N(Rational(1, 3))` gives `0.333333333333333` | `float(1//3)` gives `0.3333333333333333` |

All three can calculate exactly, but only Sage does it without being asked. In Python and Julia, `/` gives a decimal and you have to write fractions another way. With large integers, Python and Sage have no limit, and Julia, for speed, wraps around when it goes past 64 bits.
:::

## Connections

- **Parents** are the central idea of Sage. Here you've seen three, `ZZ`, `QQ` and `RR`; more will appear in the book: the symbolic ring `SR` later in Part I, the finite fields `GF(p)` in Part III, the polynomial rings in Part IV.
- **Coercion**, the automatic step from one parent to another, has its rules, and Part V explains them.
- The **quotient and the remainder** (`//` and `%`) are the basis of divisibility, prime numbers and congruences, in Part IV.

## What is still missing

Sage is Python on the inside. But in Python `7^2` isn't a power, it's a different operation that gives `5`, and `1/3` is a decimal, `0.3333333333333333`. How can the same code give `49` and an exact fraction in Sage? Something changes your program before Python sees it. In the next chapter, **The preparser**, you'll see what it is and what it does.

## Exercises

1. **The quotient and the remainder.** What do `17 // 5` and `17 % 5` give? Check that `5 * (17 // 5) + 17 % 5` gives 17 again.

2. **The order of operations.** Predict and then check: `2 + 3*4^2`, `(2 + 3)*4` and `-2^2`.

3. **Which parent?** Say which parent each result has before checking with `parent()`: `6/3`, `6//3`, `6/3.`, `2^10` and `2^-1`.

4. **An exact sum.** Calculate 1/2 + 1/3 + 1/4 + 1/5 + 1/6 as a fraction, and then its approximate value.

5. **Trace by hand.** What does the last line print, and which parent is the result in?

   ```sage
   a = 3
   b = a / 4
   c = b + 0.25
   c
   ```

6. **Real digits.** How many digits does 2¹⁰⁰⁰ have? (Hint: `len(str(2^1000))`).

::::{div}
:class: afondo
7. **Comparing decimals.** `0.1 + 0.2 == 0.3` gives `False`. Write a comparison that says they are equal to within a tolerance of one trillionth.

8. **Exact versus approximate.** Calculate `(1/3)^20` and `(1/3.)^20`. What is the difference between the two results?
::::

## Answers

1. `3` and `2`. `5 * 3 + 2` gives `17`: it's the integer division you learned in school, dividend = divisor · quotient + remainder.
2. `50`, `20` and `-4`. In `-2^2` the power goes before the minus sign: it's `-(2^2)`.
3. `6/3` gives `2` in `QQ` (it's a division); `6//3` gives `2` in `ZZ` (the integer quotient); `6/3.` gives `2.00000000000000` in `RR` (there is a decimal); `2^10` gives `1024` in `ZZ`; and `2^-1` gives `1/2` in `QQ`.
4. `1/2 + 1/3 + 1/4 + 1/5 + 1/6` gives `29/20`, and `n(29/20)` gives `1.45000000000000`.
5. `1.00000000000000`, in `RR`. `b` is `3/4`, in `QQ`; when you add `0.25`, which is a decimal, the result moves to `RR`.
6. 302 digits: `len(str(2^1000))` gives `302`. `str()` turns the number into a string and `len()` counts its characters.

::::{div}
:class: afondo
7. For example, `abs((0.1 + 0.2) - 0.3) < 10^-12`, which gives `True`.
8. `(1/3)^20` gives the exact fraction `1/3486784401`, in `QQ`. `(1/3.)^20` gives `2.86797199079244e-10`, a decimal in `RR` with 15 digits: the same number, approximated.
::::
