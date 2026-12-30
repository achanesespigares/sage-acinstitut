---
title: Vectors and matrices
subtitle: Over ℚ, ℝ and GF(p), and why it matters where the entries live
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

A store sells three products at 1, 2 and 3 euros. A customer takes 4 of the first, returns 1 of the second and buys half a kilo of the third. What they pay is 1·4 + 2·(−1) + 3·½ = 7/2 euros: you multiply the numbers in two lists position by position and add up the results. That is the **dot product** of two vectors.

**Vectors** are lists of numbers that can be added and multiplied by numbers. **Matrices** are tables of numbers that transform vectors: they rotate, stretch, mix. They are how we write systems of equations, the rotations in a video game or the solutions of the spring equation in chapter 11.

## The question

How do you work with vectors and matrices in Sage? And what changes depending on where their entries live: integers, fractions, decimals or remainders modulo *p*?

## The idea

In Sage, a vector or a matrix **has a parent**, like the numbers in chapter 1. That parent tells you two things: the size and the ring of the entries.

- `vector(QQ, [1, 2, 3])` lives in *Vector space of dimension 3 over Rational Field*. This book shortens it to **`QQ^3`**, which is how you write it in Sage.
- `matrix(QQ, [[1, 2], [3, 4]])` lives in *Full MatrixSpace of 2 by 2 dense matrices over Rational Field*. This book shortens it to **`Mat(2×2, QQ)`**.

The ring decides how the calculations are done, and also **who** does them: FLINT handles matrices of integers and fractions; LinBox handles matrices over GF(*p*); and matrices of decimals are calculated entry by entry with MPFR.

## Building it

### 1 · The dot product by hand

Before using `vector`, let's calculate the dot product with Python lists and a loop: multiply position by position and keep adding.

```{code-cell} sage
u = [1, 2, 3]
v = [4, -1, 1/2]
s = 0
for i in [0..2]:
    s = s + u[i]*v[i]
    print(i, s)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/12-matrices-1.json","config":{"titulo":"Multiply and add","etiqueta":"dot product · lists","idea":"The for goes through positions 0, 1 and 2. At each one, it multiplies u[i] by v[i] and adds it to s: 4, then 4 − 2 = 2, then 2 + 3/2 = 7/2.","columnas":["i","s"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- The positions in a Python list start at **0**: `u[0]` is `1` and `u[2]` is `3`. That is why the loop goes from 0 to 2.
- On pass 0, `s` becomes `1*4 = 4`; on pass 1, `4 + 2*(-1) = 2`; on pass 2, `2 + 3*1/2 = 7/2`.
- `s` is `7/2`, in `QQ`, because `1/2` is a Sage fraction.

Lists don't know how to add like vectors: `u + v` **joins** them (`[1, 2, 3, 4, -1, 1/2]`), and `2*u` repeats them. That is what `vector` is for. This program uses only lists and fractions, and the lab runs all of it in the browser.

### 2 · `vector`: lists that know how to add

```{code-cell} sage
u = vector(QQ, [1, 2, 3])
v = vector(QQ, [4, -1, 1/2])
w = u + v
d = 2*u
p = u*v
r = u.norm()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/12-matrices-2.json","config":{"titulo":"Actual vectors","etiqueta":"vector · QQ^3","idea":"A Sage vector lives in a vector space, QQ^3. Now u + v adds position by position, 2*u multiplies each component, and u*v is the dot product from section 1, without a loop.","columnas":["w","d","p","r"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `u` is `(1, 2, 3)`, with parentheses, and its label is `QQ^3`: the vectors with 3 rational components.
- `w` is `(5, 1, 7/2)`: the sum, component by component.
- `d` is `(2, 4, 6)`: each component times 2.
- `p` is `7/2`, in `QQ`: with two vectors, `*` is the **dot product**. A vector times a vector gives a number.
- `r` is `sqrt(14)`, in `SR`: the length of the vector, √(1² + 2² + 3²), exact.

In calculations with vectors over `QQ`, the **Who does the calculation** box says GMP: Sage's code (`vector_rational_dense.pyx`) stores each component as a GMP fraction and adds with `mpq_add`.

### 3 · `matrix`: the order matters

A matrix is written as a list of rows. The product of two matrices combines rows of the first with columns of the second.

:::{tip} Predict
For numbers, 2·3 = 3·2. Will *A*·*B* be equal to *B*·*A* for matrices too?
:::

```{code-cell} sage
A = matrix(QQ, [[1, 2], [3, 4]])
B = matrix(QQ, [[0, 1], [1, 0]])
C = A*B
D = B*A
A*B == B*A
t = A.transpose()
y = A*vector(QQ, [1, 1])
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/12-matrices-3.json","config":{"titulo":"A·B isn't B·A","etiqueta":"matrix · product · transpose","idea":"B swaps things: on the right (A·B) it swaps the columns of A; on the left (B·A) it swaps the rows. That is why A·B and B·A are different. A matrix times a vector gives another vector.","columnas":["C","D","t","y"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `A` is the table `[1 2]` / `[3 4]`, with the label `Mat(2×2, QQ)`.
- `C` = *A*·*B* is `[2 1]` / `[4 3]`: the **columns** of *A*, swapped.
- `D` = *B*·*A* is `[3 4]` / `[1 2]`: the **rows** of *A*, swapped.
- `A*B == B*A` prints `False` in the console. The matrix product **isn't commutative**.
- `t` is `[1 3]` / `[2 4]`: the transpose turns rows into columns.
- `y` is `(3, 7)`: each row of *A* times the vector (1, 1), that is, the sum of each row.

In products of matrices over `QQ`, the box says FLINT: in Sage's code, the product of `Matrix_rational_dense` calls `_multiply_flint`.

### 4 · The same matrix in four rings

The same numbers, 1, 2, 3 and 4, in four different places.

```{code-cell} sage
A = matrix(ZZ, [[1, 2], [3, 4]])
H = A/2
R = matrix(RR, [[1, 2], [3, 4]])
S = R^2
M = matrix(GF(5), [[1, 2], [3, 4]])
Q = M^2
c = GF(5)(2)/GF(5)(3)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/12-matrices-4.json","config":{"titulo":"Where the entries live","etiqueta":"ZZ · QQ · RR · GF(5)","idea":"Dividing a matrix of integers by 2 takes it to QQ, like 1/2 in chapter 1. In RR, the entries are decimals. In GF(5), everything is done modulo 5: M² gives [2 0] / [0 2], and 2/3 is 4 because 3·4 = 12 leaves remainder 2.","columnas":["H","S","Q","c"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `A` is in `Mat(2×2, ZZ)`. `H` = *A*/2 is `[1/2 1]` / `[3/2 2]` and moves to `Mat(2×2, QQ)`: the coercion from chapter 1, now with matrices.
- `R` prints each entry with 15 digits, `1.00000000000000`. `S` = *R*² is `[7.00000000000000 10.0000000000000]` / `[15.0000000000000 22.0000000000000]`. The box says MPFR: each entry is an MPFR decimal.
- `M` is in `Mat(2×2, GF(5))`, the matrices with entries in the field with 5 elements {0, 1, 2, 3, 4}. `Q` = *M*² is `[2 0]` / `[0 2]`: over ℚ you would get `[7 10]` / `[15 22]`, and 7, 10, 15 and 22 leave remainders 2, 0, 0 and 2 when divided by 5.
- For `Q`, the box says LinBox: in Sage's code, the product of these matrices calls `linbox_matrix_matrix_multiply`, which uses the FFLAS-FFPACK library from the LinBox project.
- `c` is `4`. In GF(5) you can divide by any number that isn't 0: 2/3 is the number that, multiplied by 3, gives 2. And 3·4 = 12, which leaves remainder 2.

GF(*p*) stands for *Galois field*. Finite fields are the basis of error-correcting codes (QR codes use one with 256 elements) and of a good part of cryptography. Their calculations are **exact** and never grow: everything stays between 0 and *p* − 1.

::::{div}
:class: afondo
### 5 · Rotating by 30° twelve times

The matrix that rotates by 30° has cos 30° and sin 30° in its entries. Twelve rotations by 30° make one full turn: *R*¹² should be the identity.

```{code-cell} sage
R = matrix([[cos(pi/6), -sin(pi/6)], [sin(pi/6), cos(pi/6)]])
P = R^12
N = matrix(RR, R)
Q = N^12
Q == identity_matrix(RR, 2)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/12-matrices-5.json","config":{"titulo":"A full turn, or almost","etiqueta":"SR versus RR","idea":"In SR, R¹² is exactly the identity. In RR, each of the products rounds, and after twelve rotations there are leftovers of 10⁻¹⁶ off the diagonal: Q isn't the identity.","columnas":["P","Q"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `R` is `[1/2*sqrt(3) -1/2]` / `[1/2 1/2*sqrt(3)]`, in `Mat(2×2, SR)`: Sage has calculated cos(π/6) = √3/2 and sin(π/6) = 1/2 exactly.
- `P` is `[1 0]` / `[0 1]`: the identity, exact. The square roots of 3 cancel out on their own.
- `N` is the same matrix in `RR`: `0.866025403784439` instead of √3/2.
- `Q` is `[0.999999999999999 -3.88578058618805e-16]` / `[3.88578058618805e-16 0.999999999999999]`: almost the identity, but not quite.
- `Q == identity_matrix(RR, 2)` prints `False`.

It's the same phenomenon as `0.1 + 0.2 == 0.3` in chapter 1, repeated in every product. In a video game that rotates an object a little in every frame, those errors pile up and the object ends up deformed; that is why it's common to “fix” the matrix every so often. With exact entries there's no need.
::::

:::{admonition} The same idea in three languages
:class: seealso
Dot product, matrix product and a matrix modulo 5 (checked with Sage 10.8, SymPy 1.14 and Julia 1.13):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| Dot product | `vector(QQ, [1, 2, 3])*vector(QQ, [4, -1, 1/2])` gives `7/2` | `Matrix([1, 2, 3]).dot(Matrix([4, -1, Rational(1, 2)]))` gives `7/2` | `[1, 2, 3]' * [4, -1, 1//2]` gives `7//2` |
| *A*·*B* | `matrix(QQ, [[1, 2], [3, 4]])*matrix(QQ, [[0, 1], [1, 0]])` gives `[2 1]` / `[4 3]` | `Matrix([[1, 2], [3, 4]])*Matrix([[0, 1], [1, 0]])` gives `Matrix([[2, 1], [4, 3]])` | `[1 2; 3 4] * [0 1; 1 0]` gives `[2 1; 4 3]` |
| *M*² in GF(5) | `matrix(GF(5), [[1, 2], [3, 4]])^2` gives `[2 0]` / `[0 2]` | `(Matrix([[1, 2], [3, 4]])**2).applyfunc(lambda e: e % 5)` gives `Matrix([[2, 0], [0, 2]])` | `mod.([1 2; 3 4]^2, 5)` gives `[2 0; 0 2]` |

Sage is the only one of the three in which the matrix **knows** that it lives in GF(5): SymPy and Julia calculate with integers and reduce at the end. In Julia, lists in square brackets are already vectors and matrices: `[1 2; 3 4]` is a matrix, and `'` transposes.
:::

## Connections

- The coercion from chapter 1 (ZZ ⊂ QQ → RR) works the same way with matrices: *A*/2 takes a matrix of integers to `QQ`.
- The lists from chapter 2 and the `for` from chapter 6 do the dot product by hand; `vector` does it in a single operation.
- The solutions of the spring equation in chapter 11, *K*₁ sin *x* + *K*₂ cos *x*, behave like the vectors (*K*₁, *K*₂): you can add them and multiply them by numbers.
- The system *x* + *y* = 5, *x* − *y* = 1 from chapter 10 is *A*·(*x*, *y*) = (5, 1), with *A* = `[1 1]` / `[1 -1]`.

## What is still missing

`solve` solved systems in chapter 10, but without saying **how**. With matrices, a system is *A*·*x* = *b*, and you solve it with Gaussian elimination: making zeros row by row. What steps does Sage take, and how can you tell whether the system has one solution, infinitely many or none? That is chapter 13, **Systems, rank and Gauss step by step**.

## Exercises

1. **Without naming the ring.** What is the parent of `vector([1, 2, 3])`? What about the parent of `vector([1.0, 2, 3])`?

2. **Cross product.** With `u` and `v` from section 2, what does `u.cross_product(v)` give? Check that it's perpendicular to `u`.

3. **Squared.** What does `matrix(QQ, [[1, 2], [3, 4]])^2` give?

4. **In GF(2).** What does `matrix(GF(2), [[1, 1], [1, 0]])^3` give?

5. **Matrices that aren't square.** With `A = matrix(QQ, 2, 3, [1..6])` and `B = matrix(QQ, 3, 2, [1..6])`, what size are `A*B` and `B*A`? What are they?

6. **Trace by hand.** In the program from section 1, change `v` to `[1, 1, 1]`. What does it print?

::::{div}
:class: afondo
7. **Rings that don't mix.** What does `matrix(QQ, [[1, 2], [3, 4]]) + matrix(GF(5), [[1, 0], [0, 1]])` give? Why?

8. **Sizes that don't fit.** With `A` from exercise 5, what does `A*A` give?
::::

## Answers

1. `Ambient free module of rank 3 over the principal ideal domain Integer Ring`, that is, `ZZ^3`. Sage doesn't call it a vector space but a **module**, because you can't divide in ZZ: 1/2 isn't an integer. With `1.0`, everything moves to RR: `Vector space of dimension 3 over Real Field with 53 bits of precision`.
2. `(4, 23/2, -9)`. And `u*(4, 23/2, -9)` = 4 + 23 − 27 = `0`: the cross product is perpendicular to both vectors.
3. `[ 7 10]` / `[15 22]`.
4. `[1 0]` / `[0 1]`, the identity: in GF(2), *M*³ = I.
5. `A*B` is 2×2, and it is `[22 28]` / `[49 64]`. `B*A` is 3×3, and it is `[ 9 12 15]` / `[19 26 33]` / `[29 40 51]`. They aren't even the same size.
6. `0 1`, `1 3` and `2 6`: with all ones, the dot product is the sum of `u`, 1 + 2 + 3 = 6.

::::{div}
:class: afondo
7. `TypeError: unsupported operand parent(s) for +: 'Full MatrixSpace of 2 by 2 dense matrices over Rational Field' and 'Full MatrixSpace of 2 by 2 dense matrices over Finite Field of size 5'`. There is no coercion between QQ and GF(5): 1/2 is a number in QQ, but in GF(5) it's 3 (because 2·3 = 6 leaves remainder 1). Sage doesn't guess which of the two meanings you want.
8. A `TypeError` of the same kind, with `'Full MatrixSpace of 2 by 3 dense matrices over Rational Field'` twice. To multiply, the first matrix must have as many columns as the second has rows, and 3 ≠ 2.
::::
