---
title: Coercion
subtitle: What Sage does when it adds two things that live in different parents
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Chapter 21 ended with three calculations:

- `1 + 1/2` adds an element of ZZ and one of QQ, and the result is in QQ.
- `Zmod(7)(3) == GF(7)(3)` compares elements of two different parents, and gives `True`.
- `GF(7)(3) + 1/2` gives `TypeError: unsupported operand parent(s)`.

To add, Sage needs both numbers to live in the same parent. If they don't, it has to take them to a common one. Sometimes it knows how to do it and sometimes it doesn't.

## The question

Who decides which parent the two numbers are taken to? Why can ZZ go to QQ, but QQ can't go to GF(7)? And what happens when neither of the two parents contains the other?

## The idea

- A **coercion** is an arrow from one parent to another that Sage can use **without anyone asking for it**: ZZ → QQ → RR, ZZ → GF(7)…
- A **conversion** is what you do **by hand**, by calling the parent: `ZZ(4/2)`, `GF(7)(1/2)`. There are many more conversions than coercions.
- Sage only uses a coercion if it's **safe**: if it respects the calculations and doesn't depend on any choice.
- Before adding, multiplying or comparing, the **coercion model** looks for the common parent and takes both elements there. If it doesn't find one, adding or multiplying gives a `TypeError`.
- If neither of the two parents contains the other, Sage can **build** a new parent that contains both: the *pushout*.

## Building it

### 1 · Toward the larger parent

ZZ is inside QQ, and QQ is inside RR. When you mix them, Sage takes the element of the smaller parent to the larger one.

:::{tip} Predict
`2 + 1/3` mixes ZZ and QQ. `1/3 + 0.5` mixes QQ and RR. Which parent does each sum end up in?
:::

```{code-cell} sage
a = 2
b = 1/3
c = 0.5
s = a + b
parent(s)
t = b + c
parent(t)
u = a*c
parent(u)
v = int(5) + b
parent(v)
w = float(0.5) + b
type(w)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/22-coercion-1.json","config":{"titulo":"Toward the larger parent","etiqueta":"ZZ → QQ → RR","idea":"2 + 1/3 ends up in QQ, and 1/3 + 0.5 ends up in RR: the number from the smaller parent is taken to the larger one. A Python int enters Sage as just another integer. A Python float, on the other hand, takes the result to Python.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `s = a + b` is `7/3`, and `parent(s)` prints `Rational Field`: the 2 was taken to QQ before adding.
- `t = b + c` is `0.833333333333333`, and `parent(t)` prints `Real Field with 53 bits of precision`. The 1/3 was taken to RR, and it's no longer exact.
- `u = a*c` is `1.00000000000000`, in RR.
- `v = int(5) + b` is `16/3`, in QQ: a Python `int` is treated as a Sage integer.
- `w = float(0.5) + b` is `0.8333333333333333`, and `type(w)` prints `<class 'float'>`. With a Python `float`, Sage returns a Python `float`, not an element of RR.

You always go toward the parent where both fit. Never the other way around: no integer represents 1/3.

This program uses only ZZ, QQ, RR and Python numbers: the lab runs all of it in the browser.

### 2 · Coercion and conversion

`P.has_coerce_map_from(Q)` asks whether there is a coercion from Q to P: an arrow that Sage can use without asking permission.

```{code-cell} sage
QQ.has_coerce_map_from(ZZ)
ZZ.has_coerce_map_from(QQ)
RR.has_coerce_map_from(QQ)
QQ.has_coerce_map_from(RR)
GF(7).has_coerce_map_from(ZZ)
GF(7).has_coerce_map_from(QQ)
GF(7)(1/2)
GF(7)(3) + 1/2
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/22-coercion-2.json","config":{"titulo":"The arrows Sage uses on its own","etiqueta":"has_coerce_map_from · conversion","idea":"There is a coercion from ZZ to QQ, from QQ to RR and from ZZ to GF(7), but not the other way around, nor from QQ to GF(7). Even so, GF(7)(1/2) works: it is a conversion you ask for by hand. What Sage does not do is use it on its own when it adds.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `QQ.has_coerce_map_from(ZZ)` prints `True`, and `ZZ.has_coerce_map_from(QQ)` prints `False`.
- `RR.has_coerce_map_from(QQ)` prints `True`, and `QQ.has_coerce_map_from(RR)` prints `False`. A decimal in RR could be converted into many different rational numbers: there isn't just one safe way (section 5).
- `GF(7).has_coerce_map_from(ZZ)` prints `True`: each integer has its remainder modulo 7, with nothing to choose.
- `GF(7).has_coerce_map_from(QQ)` prints `False`. 1/2 does have a remainder, the inverse of 2, which is 4. But 1/7 wouldn't have one, because 7 is 0 in GF(7) and you can't divide by 0. A coercion has to work for the whole parent, and this one would fail.
- `GF(7)(1/2)` prints `4`. It's a **conversion**: you ask for it by hand, and Sage does it because this fraction does make sense in GF(7).
- `GF(7)(3) + 1/2` gives `TypeError: unsupported operand parent(s) for +: 'Finite Field of size 7' and 'Rational Field'`. To add, Sage uses only coercions, and there isn't one between these two parents.

**Trap:** just because `GF(7)(1/2)` works doesn't mean that `GF(7)(3) + 1/2` will. You have to ask for a conversion; Sage looks for a coercion on its own, and uses only the ones that always work.

### 3 · A new parent for both

Sometimes neither of the two parents contains the other. A polynomial in ZZ[x] isn't in QQ, and 1/2 isn't in ZZ[x]. But both are in QQ[x].

```{code-cell} sage
x = ZZ['x'].gen()
p = x + 1/2
parent(x)
parent(p)
coercion_model.common_parent(ZZ['x'], QQ)
M = matrix(ZZ, [[1, 2], [3, 4]])
N = M/2
N.parent()
import operator
coercion_model.explain(x, 1/2, operator.add)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/22-coercion-3.json","config":{"titulo":"Building the common parent","etiqueta":"pushout · common_parent · explain","idea":"x is in ZZ[x], and 1/2 is in QQ. Neither one contains the other, so Sage builds QQ[x]: it replaces ZZ with QQ in the construction of ZZ[x]. The same thing happens with a matrix of integers divided by 2. explain tells you, step by step, which arrows it used.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `x = ZZ['x'].gen()` is the *x* of the polynomials with integer coefficients, and `parent(x)` prints `Univariate Polynomial Ring in x over Integer Ring`.
- `p = x + 1/2` is `x + 1/2`, and `parent(p)` prints `Univariate Polynomial Ring in x over Rational Field`: a parent that neither of the two terms belonged to.
- `coercion_model.common_parent(ZZ['x'], QQ)` prints the same QQ[x]. `coercion_model` is the coercion model, the Sage object that makes these decisions.
- `N = M/2` divides a matrix of integers by 2, and `N.parent()` prints `Full MatrixSpace of 2 by 2 dense matrices over Rational Field`. Dividing in ZZ takes you to QQ, so matrices go there too.
- `coercion_model.explain(x, 1/2, operator.add)` prints the reasoning. The left operand is taken from ZZ[x] to QQ[x] (*Induced from base ring*), and the right one is taken from QQ to QQ[x] (*Polynomial base injection morphism*). It ends with *Result lives in Univariate Polynomial Ring in x over Rational Field*. After that, the console prints QQ[x] once more: it's what `explain` returns.

This common parent is called the **pushout**. Sage knows that ZZ[x] is built by applying “polynomials in *x*” to ZZ. To combine it with QQ, it applies the same construction to the common parent of ZZ and QQ, which is QQ.

`operator.add` is Python's addition as a function. Without it, `explain` would explain multiplication.

### 4 · Comparing uses coercion too

`==` doesn't just compare the numbers: first, it takes both elements to a common parent. And in GF(7), 10 and 3 are the same element.

```{code-cell} sage
a = GF(7)(3)
a + 2
a == 10
c = Zmod(7)(4)
a + c
parent(a + c)
b = GF(5)(3)
a == b
a + b
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/22-coercion-4.json","config":{"titulo":"Comparing in the common parent","etiqueta":"== · GF(7) · Zmod(7) · GF(5)","idea":"a == 10 takes the 10 to GF(7), where it is 3, and gives True. Between Zmod(7) and GF(7) there is a coercion, and the sum ends up in GF(7). Between GF(7) and GF(5) there is none: comparing gives False, and adding gives an error.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a + 2` prints `5`: the 2 is taken to GF(7).
- `a == 10` prints `True`. The 10 is taken to GF(7), where 10 = 7 + 3 is 3.
- `a + c` prints `0`, and `parent(a + c)` prints `Finite Field of size 7`. There is a coercion from `Zmod(7)` to `GF(7)`, but not the other way around: `GF(7).has_coerce_map_from(Zmod(7))` gives `True`, and `Zmod(7).has_coerce_map_from(GF(7))` gives `False`.
- `a == b` prints `False`. There is no coercion between GF(7) and GF(5): a 3 modulo 7 and a 3 modulo 5 can't be compared, and Sage answers that they aren't equal.
- `a + b` gives `TypeError: unsupported operand parent(s) for +: 'Finite Field of size 7' and 'Finite Field of size 5'`.

**Trap:** comparing elements of parents with no coercion between them doesn't give an error, it gives `False`. Adding them does give an error.

::::{div}
:class: afondo
### 5 · Exactness gets lost

With RR and QQ, coercion goes from exact to approximate. And between two precisions, the lower one wins.

```{code-cell} sage
p = RealField(100)(1/3)
q = RR(1/3)
s = p + q
parent(s)
r = QQ(q)
r
q.exact_rational()
1/10 == 0.1
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/22-coercion-5.json","config":{"titulo":"The lower precision wins","etiqueta":"RealField · simplest_rational · exact_rational","idea":"When you add 100 bits and 53 bits, the result has 53: Sage does not make up digits it does not have. QQ(q) does not give the exact value q stores, but the simplest rational number that rounds to q, 1/3.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `s = p + q` adds a 100-bit number and a 53-bit one, and `parent(s)` prints `Real Field with 53 bits of precision`.
- There is a coercion from `RealField(100)` to RR, and not the other way around. If the result had 100 bits, Sage would be making up 47 bits that `q` doesn't have.
- `r = QQ(q)` is a conversion, and `r` prints `1/3`. But `q` doesn't store 1/3: it stores the nearest binary fraction.
- `q.exact_rational()` prints `6004799503160661/18014398509481984`: the number `q` stores, exactly.
- `QQ(q)` gives 1/3 because, to convert a decimal in RR, Sage picks the simplest rational number that rounds to the same decimal (`simplest_rational`, in the code of `Rational`). That is why it can't be a coercion: it's a choice, not the only possible answer.
- `1/10 == 0.1` prints `True`: the 1/10 is taken to RR and rounds to the same value as the 0.1.
::::

:::{admonition} The same idea in three languages
:class: seealso
Mixing types of numbers (checked with Sage 10.8, SymPy 1.14 and Julia 1.13):

| | Sage | SymPy | Julia |
|---|---|---|---|
| Integer plus fraction | `2 + 1/3` gives `7/3` (QQ) | `Integer(2) + Rational(1, 3)` gives `7/3` | `2 + 1//3` gives `7//3` (`Rational{Int64}`) |
| Fraction plus decimal | `1/3 + 0.5` gives `0.833333333333333` (RR) | `Rational(1, 3) + Float(0.5)` gives `0.833333333333333` (`Float`) | `1//3 + 0.5` gives `0.8333333333333333` (`Float64`) |
| Two precisions | the lower one wins: 100 and 53 bits give 53 | the higher one wins: 50 and 15 digits give a 169-bit `Float` | the higher one wins: `big(1)/3 + 1/3` is a 256-bit `BigFloat` |
| Who decides | the coercion model (`coercion_model`) | each class, in its own addition | `promote_rule` and `promote_type(Int, Rational{Int})`, which gives `Rational{Int64}` |

Sage is the only one of the three that keeps the lower precision when you mix precisions. It's the cautious option: the result can't be more precise than the least precise of the values.
:::

## Connections

- Since chapter 1, the viewer has been labeling `1/2` with QQ and `0.5` with RR. Every time they were mixed, there was a coercion from QQ to RR.
- `matrix(ZZ, …)/2` ends up in QQ, as in chapter 12, and the sum of a vector over ZZ and one over QQ ends up in QQ² (exercise 5).
- In exercise 7 of chapter 12, adding a matrix over QQ and one over GF(5) gave `TypeError: unsupported operand parent(s)`: there is no coercion between QQ and GF(5).
- The unique parents from chapter 21 make coercion fast. Sage stores the arrows it finds between each pair of parents, and the next time it already has them.

## What is still missing

`QQ(q)` gave 1/3, but `q` stores `6004799503160661/18014398509481984`. `1/10 == 0.1` gives `True`, even though 0.1 isn't exactly 1/10. And when you add numbers with different precisions, digits get lost without warning.

When should you work with exact numbers, and when with approximate ones? What other approximate parents does Sage have (RDF, intervals, balls)? And how do you know how many digits of a result you can trust? That is chapter 23, **Exact versus approximate**.

## Exercises

1. **Where does it end up?** What do `parent(3 + 1/2)` and `parent(3*0.5)` print?

2. **Arrows.** What do `ZZ.has_coerce_map_from(QQ)` and `RR.has_coerce_map_from(ZZ)` print?

3. **Modulo 5.** What do `GF(5)(2) + 4` and `GF(5)(2) == 7` print?

4. **To ask or not to ask.** What do `GF(7)(1/3)` and `GF(7)(3) + 1/3` print?

5. **Vectors.** What does `vector(ZZ, [1, 2]) + vector(QQ, [1/2, 0])` print, and which parent does it live in?

6. **Trace by hand.** In the lab, `v = int(5) + b` gave `16/3`. What would `v = int(5) + c` give, with `c = 0.5`? And what would its parent be?

::::{div}
:class: afondo
7. **Two precisions.** What does `RealField(200)(1/7) + RealField(30)(1/7)` print, and what is its parent?

8. **Inside 0.1.** What do `QQ(0.1)`, `0.1.exact_rational()` and `QQ(0.1) == 0.1.exact_rational()` print?
::::

## Answers

1. `Rational Field` and `Real Field with 53 bits of precision`.
2. `False` and `True`.
3. `1` (2 + 4 = 6 = 1) and `True` (7 is 2 in GF(5)).
4. `5`, because 3·5 = 15 = 1 in GF(7). And `TypeError: unsupported operand parent(s) for +: 'Finite Field of size 7' and 'Rational Field'`: converting by hand works, but there is no coercion from QQ to GF(7).
5. `(3/2, 2)`, in `Vector space of dimension 2 over Rational Field`.
6. `5.50000000000000`, in `Real Field with 53 bits of precision`: the 5 is taken to RR.

::::{div}
:class: afondo
7. `0.28571429`, in `Real Field with 30 bits of precision`: the lower one wins.
8. `1/10`, `3602879701896397/36028797018963968` and `False`. `QQ(0.1)` picks the simplest rational number; `exact_rational()` gives the one that 0.1 really stores.
::::
