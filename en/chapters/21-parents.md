---
title: Parents and elements
subtitle: Every Sage value knows which set it belongs to, and that set is an object too
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Since chapter 1, every value in this book has carried a label: `ZZ`, `QQ`, `RR`, `GF(7)`, `QQ[x]`, `Mat(10×10, ZZ)`… That label is its **parent**: the mathematical set it belongs to.

Chapter 20 ended with an exception. A graph has no parent, and its label is its class, `Graph`. So a parent isn't something that every Sage object has. It's something Sage gives to numbers, polynomials, matrices… to the **elements** of an algebraic structure.

## The question

What exactly is a parent? What can you ask it? Why are there two different parents, `GF(7)` and `Zmod(7)`, for the same seven remainders? And what does Sage gain by storing the parent of each value?

## The idea

- A **parent** is a Sage object that represents a set with its structure: the integers, the rational numbers, a finite field, a polynomial ring, a space of matrices.
- An **element** is a value that belongs to a parent, and it knows which one: `parent(a)` returns it.
- You can ask the parent mathematical questions: whether it's a field, how many elements it has, what its zero is.
- With a parent you can **convert** a value (`QQ(3)`) and ask whether a value **belongs** to it (`3 in QQ`).
- Each parent is **unique**: writing `GF(7)` twice gives the same object.
- Parents are grouped into **categories** (rings, fields…), and the category of a parent can change when Sage finds out something new about it.

## Building it

### 1 · Belonging and converting

`parent(a)` says which parent `a` belongs to. `a in QQ` asks whether `a` is in the rational numbers. And `QQ(a)` converts `a` into a rational number.

:::{tip} Predict
`c = 4/2` is 2. Is its parent `ZZ` or `QQ`? And what does `c in ZZ` answer?
:::

```{code-cell} sage
a = 3
b = 1/2
parent(a)
parent(b)
a in QQ
b in ZZ
c = 4/2
parent(c)
c in ZZ
d = ZZ(c)
parent(d)
QQ(a)
ZZ(b)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/21-parents-1.json","config":{"titulo":"The parent of each value","etiqueta":"parent · in · conversion","idea":"4/2 is 2, but it is a division, and its parent is QQ. Even so, c in ZZ says True: there is an integer equal to c. ZZ(c) converts it and changes its parent. No integer is equal to 1/2, so ZZ(b) gives an error.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `parent(a)` prints `Integer Ring`, and `parent(b)` prints `Rational Field`. These are the full names of `ZZ` and `QQ`.
- `a in QQ` prints `True`: every integer is a rational number.
- `b in ZZ` prints `False`: no integer is equal to 1/2.
- `c = 4/2` is `2`, but `parent(c)` prints `Rational Field`. Dividing integers always gives a rational number, even if the result is an integer.
- Even so, `c in ZZ` prints `True`.
- `d = ZZ(c)` converts `c` into an actual integer: `parent(d)` prints `Integer Ring`.
- `QQ(a)` prints `3`, but now it's a rational number.
- `ZZ(b)` gives `TypeError: no conversion of this rational to integer`. There is no integer equal to 1/2.

**Trap:** `in` and `parent` are different questions. `c in ZZ` asks whether there is an integer **equal** to `c`. To answer, Sage tries to convert `c` into an integer and compares: that is how the documentation of `Parent.__contains__` explains it. But `c` is still a rational number, and its parent is still `QQ`.

This program uses only ZZ and QQ: the lab runs all of it in the browser.

### 2 · The parent is an object too

`ZZ`, `QQ` and `GF(7)` aren't just labels: they are Sage objects, and they have their own methods.

```{code-cell} sage
ZZ.is_field()
QQ.is_field()
GF(7).is_field()
GF(7).cardinality()
ZZ.cardinality()
GF(7).characteristic()
QQ.zero()
GF(7).list()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/21-parents-2.json","config":{"titulo":"Questions for the parent","etiqueta":"is_field · cardinality · characteristic","idea":"ZZ isn't a field, because 2 has no integer inverse. QQ and GF(7) are. GF(7) has 7 elements, and ZZ has infinitely many. In GF(7), adding 1 seven times gives 0: its characteristic is 7.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `ZZ.is_field()` prints `False`: in the integers, 2 has no inverse. `QQ.is_field()` and `GF(7).is_field()` print `True`.
- `GF(7).cardinality()` prints `7`, and `ZZ.cardinality()` prints `+Infinity`.
- `GF(7).characteristic()` prints `7`: the **characteristic** is how many times you have to add 1 to reach 0. In ZZ and QQ you never do, and the characteristic is 0.
- `QQ.zero()` prints `0`: the zero of the rational numbers, which is an element of QQ.
- `GF(7).list()` prints `[0, 1, 2, 3, 4, 5, 6]`: you can go through every element of a finite field.

### 3 · Only one parent for each set

An element stores its parent, and you can ask for it with `c.parent()`. Python's operator `is` asks whether two things are **the same object** in memory, not just whether they are equal.

```{code-cell} sage
c = GF(7)(3)
c.parent()
c.parent() is GF(7)
c + 5
c^-1
Z = Zmod(7)
Z == GF(7)
Z(3) == c
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/21-parents-3.json","config":{"titulo":"The same parent, always","etiqueta":"parent() · is · GF versus Zmod","idea":"Every time you write GF(7), Sage returns the same object. Zmod(7) has the same seven remainders, but it is a different parent. Even so, the 3 in one and the 3 in the other are considered equal.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `c.parent()` prints `Finite Field of size 7`.
- `c.parent() is GF(7)` prints `True`. The second `GF(7)` doesn't create a new field: Sage stores each parent only once and returns it whenever you ask for it.
- `c + 5` prints `1`, and `c^-1` prints `5`: an element's parent decides how its calculations are done. In GF(7), 3 + 5 = 8 = 1 and 3·5 = 15 = 1.
- `Z == GF(7)` prints `False`. `Zmod(7)` is *Ring of integers modulo 7*: the remainders modulo 7 seen as a ring. `GF(7)` is the field with 7 elements. They have the same elements, but they are two different parents.
- `Z(3) == c` prints `True`: the 3 in one and the 3 in the other are considered equal. To compare them, Sage has to take both to the same parent. Chapter 22 explains how.

The fact that each parent is unique has an advantage: comparing two parents is extremely fast, because all it takes is checking whether they are the same object. And Sage compares parents constantly, in every sum and in every product.

### 4 · Parents made from parents

Many parents are built from another one, their **base ring**. The polynomials in QQ[x] have coefficients in QQ; the 2×2 matrices over GF(7) have entries in GF(7).

```{code-cell} sage
R = QQ['x']
R.base_ring()
x = R.gen()
p = x^2 + 1/2
p.parent() is R
M = MatrixSpace(GF(7), 2)
M.cardinality()
A = M([1, 2, 3, 4])
A.parent() is M
A.det()
G = graphs.PetersenGraph()
parent(G)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/21-parents-4.json","config":{"titulo":"One parent on top of another","etiqueta":"QQ['x'] · MatrixSpace · base_ring","idea":"QQ['x'] is built on QQ, and MatrixSpace(GF(7), 2) on GF(7). The number of 2×2 matrices over GF(7) is 7⁴ = 2401. The Petersen graph has no parent: parent(G) returns its class.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `R = QQ['x']` is the ring of polynomials in *x* with rational coefficients. `R.base_ring()` prints `Rational Field`.
- `x = R.gen()` is the **generator** of the ring, the *x*. It's what `R.<x> = QQ[]`, from chapter 18, does internally.
- `p = x^2 + 1/2` is an element of `R` (FLINT does the calculation, as in chapter 18), and `p.parent() is R` prints `True`.
- `M = MatrixSpace(GF(7), 2)` is the parent of the 2×2 matrices with entries in GF(7). `M.cardinality()` prints `2401` = 7⁴: four entries, seven possibilities for each one.
- `A = M([1, 2, 3, 4])` creates a matrix by calling its parent, just as `QQ(3)` creates a rational number. `A.parent() is M` prints `True`.
- `A.det()` prints `5`: 1·4 − 2·3 = −2, which in GF(7) is 5. **LinBox** calculates it, like the determinants over GF(*p*) in chapter 14.
- `parent(G)` prints `<class 'sage.graphs.graph.Graph'>`. A graph isn't an element of any algebraic structure, so `parent` returns the only thing it has: its class.

::::{div}
:class: afondo
### 5 · Categories: Sage learns about its parents

Each parent belongs to a **category**: rings, fields, finite sets… The category says which operations make sense, and Sage uses it to choose its algorithms.

```{code-cell} sage
ZZ in Fields()
QQ in Fields()
Z = Zmod(11)
Z.category()
Z in Fields()
Z.category()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/21-parents-5.json","config":{"titulo":"The category changes","etiqueta":"Fields() · category · Zmod","idea":"When Zmod(11) is created, Sage only knows that it is a finite commutative ring. When you ask whether it is a field, Sage checks that 11 is prime, answers True and writes it down: from then on, Zmod(11) is in the category of finite fields.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `ZZ in Fields()` prints `False`, and `QQ in Fields()` prints `True`. `Fields()` is the category of fields.
- The first time, `Z.category()` starts with `Join of Category of finite commutative rings`: Sage only knows that `Zmod(11)` is a finite commutative ring. For any *n*, `Zmod(n)` is a ring, but it's only a field if *n* is prime.
- `Z in Fields()` prints `True`: to answer, Sage checks whether 11 is prime.
- The second time, `Z.category()` starts with `Join of Category of finite enumerated fields`. Sage has written down what it found out: in its code, if the order is prime, `is_field` calls `_refine_category_(Fields())`. Now `Zmod(11)` is in the category of finite fields.

Since each parent is unique, what is written down holds for as long as that parent exists: any `Zmod(11)` you write while you still have `Z` already shows up as a field. That is why this program uses 11 and not 7: chapter 17 already worked with `Zmod(7)`, and in the same session Sage would already know it is a field.

With `GF(11)` there's no need: it's built as a field from the start. That is why, when you work with a prime, `GF(p)` is better than `Zmod(p)`. With `Zmod(9)`, the answer is `False`, because 3·3 = 9 = 0 and 3 has no inverse (exercise 8).
::::

:::{admonition} The same idea in three languages
:class: seealso
Parents and elements (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with Nemo 0.57):

| | Sage | SymPy | Julia with Nemo |
|---|---|---|---|
| The parent of 1/2 | `parent(1/2)` gives `Rational Field` | the domain `QQ`: `QQ.of_type(QQ(1, 2))` gives `True` | `parent(QQ(1, 2))` gives `Rational field` |
| Is it a field? | `QQ.is_field()` gives `True` | `QQ.is_Field` gives `True` | — |
| A finite field | `GF(7)(3)^-1` gives `5` | `GF(7)(3)**-1` gives `5 mod 7` | `inv(GF(7)(3))` gives `5` |
| Only one parent | `GF(7) is GF(7)` gives `True` | — | `GF(7) === GF(7)` gives `true` |
| Converting 1/2 into an integer | `ZZ(1/2)` gives a `TypeError` | `ZZ.convert(Rational(1, 2))` gives `CoercionFailed` | `ZZ(QQ(1, 2))` gives an `InexactError` |

In SymPy, parents only exist in the polynomials module (`sympy.polys.domains`): an ordinary `Rational(1, 2)` has no parent. In Julia, each value has a **type** (`typeof(1//2)` gives `Rational{Int64}`). Nemo adds parents on top, with a design very similar to Sage's.
:::

## Connections

- The labels `ZZ`, `QQ`, `RR`, `GF(7)` and `QQ[x]` that the viewer has been showing since chapter 1 are the parents from this chapter, in short form.
- `R.<x> = QQ[]`, from chapter 18, creates the parent `QQ['x']` and its generator `x`.
- The determinant 5 in GF(7) is calculated by LinBox, as in chapter 14.
- The graph from chapter 20 has no parent: `parent(G)` returns its class.

## What is still missing

`1 + 1/2` adds an element of ZZ and one of QQ, and the result is in QQ. `Z(3) == c` compares an element of `Zmod(7)` with one of `GF(7)`, and gives `True`. But `GF(7)(3) + 1/2` gives `TypeError: unsupported operand parent(s) for +: 'Finite Field of size 7' and 'Rational Field'`.

Who decides which parent the two numbers are taken to? Why can ZZ go to QQ, but QQ can't go to GF(7)? That is **coercion**, chapter 22.

## Exercises

1. **Divisions.** What do `parent(2/3)` and `parent(6/3)` print?

2. **Is it in or not?** What do `7 in ZZ`, `7/2 in ZZ` and `0.5 in QQ` print?

3. **A small field.** What do `GF(5).cardinality()` and `GF(5).list()` print?

4. **A field?** What do `Zmod(8).is_field()` and `Zmod(7).is_field()` print?

5. **Matrices of bits.** How many 2×2 matrices are there with entries in GF(2)? Check it with `MatrixSpace(GF(2), 2).cardinality()`.

6. **Trace by hand.** What does each of the lines `QQ(5)`, `ZZ(10/5)` and `ZZ(10/4)` print? What is the parent of the first two?

::::{div}
:class: afondo
7. **Polynomials over a finite field.** With `R = GF(7)['t']`, what do `R.base_ring().cardinality()`, `R.characteristic()` and `R.is_field()` print?

8. **A ring that isn't a field.** What do `Zmod(9) in Fields()`, `Zmod(9)(3)*Zmod(9)(3)` and `Zmod(9)(3)^-1` print?
::::

## Answers

1. `Rational Field` both times: even though 6/3 = 2, it's a division, and its parent is QQ.
2. `True`, `False` and `True`: 0.5 is exactly 1/2, and there is a rational number equal to it.
3. `5` and `[0, 1, 2, 3, 4]`.
4. `False` and `True`: 8 isn't prime (2·4 = 8 = 0), and 7 is.
5. `16` = 2⁴: four entries, two possibilities for each one.
6. `5`, `2` and `TypeError: no conversion of this rational to integer`. `QQ(5)` is in QQ, and `ZZ(10/5)` is in ZZ: converting changes the parent.

::::{div}
:class: afondo
7. `7`, `7` and `False`. A polynomial ring has the same characteristic as its ring of coefficients, and it is never a field: *t* has no inverse.
8. `False`, `0` and `ZeroDivisionError: inverse of Mod(3, 9) does not exist`. 3 multiplied by itself gives 0, so it can't have an inverse; it's the error from exercise 4 in chapter 17.
::::
