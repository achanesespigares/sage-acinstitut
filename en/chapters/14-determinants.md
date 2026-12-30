---
title: Determinants and inverses
subtitle: A number that decides whether a matrix can be undone
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

In chapter 13, the system with *A* had a unique solution and the one with *B* didn't. Sage gave det(*A*) = 7 and det(*B*) = 0. That number, the **determinant**, sums up in a single figure whether a square matrix “loses information”: if it's 0, the matrix flattens space (one dimension disappears) and what it has done can't be undone. If it isn't 0, there is a matrix that undoes it, its **inverse**.

For a 2×2 matrix, the determinant is *ad* − *bc*: the (signed) area of the parallelogram formed by its columns.

## The question

How do you calculate the determinant and the inverse in Sage, and what are they good for? Can a matrix have an inverse in one ring and not in another?

## The idea

- **`A.det()`** (or `A.determinant()`) gives the determinant. With matrices over `QQ`, **FLINT** calculates it; with matrices over GF(*p*), **LinBox** does.
- **`A.inverse()`**, `A^-1` or `~A` gives the inverse *A*⁻¹, the one that satisfies *A*·*A*⁻¹ = I. FLINT calculates this one too.
- With the inverse, the system *A*·*x* = *b* is solved in one stroke: *x* = *A*⁻¹·*b*.

But first comes **Cramer's** rule: a 2×2 system is solved with three determinants and two divisions.

## Building it

### 1 · Cramer by hand

For *x* + 2*y* = 5, 3*x* − *y* = 1: *D* is the determinant of the coefficients; *D*ₓ is the same determinant with the *x* column replaced by the constant terms, and *D*ᵧ is the same with the *y* column replaced. Then *x* = *D*ₓ/*D* and *y* = *D*ᵧ/*D*.

:::{tip} Predict
*D* = 1·(−1) − 2·3. What is its value? What would happen if it were 0?
:::

```{code-cell} sage
def det2(a, b, c, d):
    return a*d - b*c

D = det2(1, 2, 3, -1)
Dx = det2(5, 2, 1, -1)
Dy = det2(1, 5, 3, 1)
x = Dx/D
y = Dy/D
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/14-determinants-1.json","config":{"titulo":"Three determinants and two divisions","etiqueta":"Cramer's rule · fractions","idea":"D = −7, Dx = −7 and Dy = −14. Dividing, x = 1 and y = 2: the solution of exercise 1 in chapter 13, without making zeros.","columnas":["D","Dx","Dy","x","y"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `D` is `-7`: 1·(−1) − 2·3 = −1 − 6.
- `Dx` is `-7`: the *x* column, (1, 3), replaced by (5, 1): 5·(−1) − 2·1.
- `Dy` is `-14`: the *y* column, (2, −1), replaced by (5, 1): 1·1 − 5·3.
- `x` is `1` and `y` is `2`, both in `QQ`: dividing Sage integers gives fractions, even when they divide exactly.

If *D* were 0, the divisions would give a `ZeroDivisionError`: there is no unique solution. Cramer's rule is good for 2×2 and 3×3; for large matrices it's much slower than Gaussian elimination. This program uses only integers and fractions, and the lab runs all of it in the browser.

### 2 · `det()` and its rules

```{code-cell} sage
A = matrix(QQ, [[1, 1, 1], [2, -1, 1], [1, 2, -1]])
d = A.det()
S = copy(A)
S.swap_rows(0, 1)
s = S.det()
B = matrix(QQ, [[1, 2], [3, 4]])
C = matrix(QQ, [[0, 1], [1, 0]])
(B*C).det() == B.det()*C.det()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/14-determinants-2.json","config":{"titulo":"A number with rules","etiqueta":"det · properties","idea":"det(A) = 7. When you swap two rows, the determinant changes sign: −7. And the determinant of a product is the product of the determinants: the console prints True.","columnas":["d","s"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `d` is `7`, in `QQ`. The **Who does the calculation** box says FLINT: the documentation of `determinant` for matrices over `QQ` says that, by default, it “uses flint”.
- `copy(A)` makes a copy: `swap_rows` changes the matrix, and this way *A* is left alone.
- `s` is `-7`: swapping two rows changes the **sign** of the determinant.
- `(B*C).det() == B.det()*C.det()` prints `True`: det(*B*·*C*) = 2 and det(*B*)·det(*C*) = (−2)·(−1) = 2.

Other rules, checked with Sage: the determinant of the transpose is the same (`A.transpose().det()` gives `7`); the determinant of a triangular matrix is the product of its diagonal entries; and multiplying a 3×3 matrix by 2 multiplies the determinant by 2³ = 8 (`(2*A).det()` gives `56`).

### 3 · The inverse

```{code-cell} sage
A = matrix(QQ, [[1, 1, 1], [2, -1, 1], [1, 2, -1]])
b = vector(QQ, [6, 3, 2])
Ai = A.inverse()
A*Ai == identity_matrix(QQ, 3)
x = Ai*b
R = A.augment(identity_matrix(QQ, 3)).rref()
R.submatrix(0, 3) == Ai
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/14-determinants-3.json","config":{"titulo":"Undoing a matrix","etiqueta":"inverse · Gauss–Jordan","idea":"A⁻¹ has sevenths in every entry: it is 1/7 times a matrix of integers, and 7 is det(A). A⁻¹·b gives the solution (1, 2, 3). Gaussian elimination on [A | I] leaves [I | A⁻¹]: the right half is the inverse.","columnas":["Ai","x"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `Ai` is `[-1/7 3/7 2/7]` / `[3/7 -2/7 1/7]` / `[5/7 -1/7 -3/7]`. All the denominators are 7, the determinant: the inverse of a matrix of integers is 1/det times a matrix of integers.
- The **Who does the calculation** box says FLINT again: in Sage's code, the inverse of a matrix over `QQ` calls `fmpq_mat_inv`.
- `A*Ai == identity_matrix(QQ, 3)` prints `True`.
- `x` is `(1, 2, 3)`: the solution of the system, with a single multiplication.
- `R` is the reduced row echelon form of [*A* | I], a 3×6 matrix. Gaussian elimination leaves the identity on the left and the inverse on the right. `R.submatrix(0, 3)` (from row 0 and column 3 onward) is that half, and `== Ai` prints `True`.

`A^-1` and `~A` give the same matrix. Calculating the inverse costs more than solving with `solve_right`: if you only want to solve **one** system, Gaussian elimination is faster. The inverse pays off when you solve many systems with the same *A*.

### 4 · When there is no inverse

:::{tip} Predict
The matrix `[1 2]` / `[3 1]` has determinant 1 − 6 = −5. Will it have an inverse in QQ? What about in GF(5)?
:::

```{code-cell} sage
B = matrix(QQ, [[1, 1, 1], [1, -1, 2], [2, 0, 3]])
d = B.det()
C = matrix(QQ, [[1, 2], [3, 1]])
Ci = C.inverse()
M = matrix(GF(5), [[1, 2], [3, 1]])
e = M.det()
M.inverse()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/14-determinants-4.json","config":{"titulo":"Det = 0, no way back","etiqueta":"singular matrices · QQ versus GF(5)","idea":"det(B) = 0: B has no inverse. C has det −5 and can be inverted in QQ, with fifths. The same matrix in GF(5) has det 0, because −5 leaves remainder 0 when divided by 5: there it has no inverse, and Sage gives an error.","columnas":["d","Ci","e"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `d` is `0`. `B.inverse()` would give `ZeroDivisionError: input matrix must be nonsingular`: *B* is **singular**.
- `Ci` is `[-1/5 2/5]` / `[3/5 -1/5]`, with denominator 5 = |det(*C*)|.
- `e` is `0`, in GF(5). The box says LinBox: in Sage's code, the determinant of these matrices calls `linbox_det` when *p* is prime and greater than 2.
- The last line gives `ZeroDivisionError: input matrix must be nonsingular`. To invert, you have to divide by the determinant, and in GF(5), −5 = 0.

A matrix is invertible if its determinant has an inverse **in its ring**. In `QQ`, it just has to be different from 0. The same goes for GF(5), but there −5 **is** 0. In `ZZ`, it would have to be ±1 (although the `inverse` of a matrix over `ZZ` is always a matrix over `QQ`: exercise 8 explains why).

::::{div}
:class: afondo
### 5 · The Hilbert matrix

The Hilbert matrix has 1/(*i* + *j* − 1) in row *i*, column *j*: `[1 1/2 1/3]` / `[1/2 1/3 1/4]` / `[1/3 1/4 1/5]` for 3×3. Its rows are so much alike that it's “almost” singular. Sage creates it with `matrix.hilbert(n)`.

```{code-cell} sage
H = matrix.hilbert(10)
d = H.det()
g = H.inverse()[9, 9]
HR = matrix(RR, H)
gR = HR.inverse()[9, 9]
e = (gR - g)/g
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/14-determinants-5.json","config":{"titulo":"Almost singular","etiqueta":"Hilbert · QQ versus RR","idea":"The determinant of the 10×10 Hilbert matrix has 53 digits in its denominator. Its exact inverse has integers of up to 13 digits. In RR, the last entry comes back with a relative error of about one ten-thousandth, even though every number has 16 digits.","columnas":["g","gR","e"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `d` is 1 divided by a 53-digit integer: it isn't 0, but it's very close.
- `g` is `44914183600`: the last entry of the exact inverse. All the entries of *H*⁻¹ are **integers**, the largest with 13 digits.
- `gR` is `4.49089405783196e10`: the same entry calculated in `RR`. It's close, but not equal.
- `e` is `-0.000116734208664518`: a relative error of more than one ten-thousandth, even though every number in `RR` has about 16 digits.

When you invert an almost singular matrix, the small rounding errors are **amplified** enormously: here about 12 of the 16 digits are lost. With 12×12, the error is already 6%. With exact fractions nothing is lost: `QQ` gives the exact integers, even if it takes longer.
::::

:::{admonition} The same idea in three languages
:class: seealso
Determinant and inverse of the matrix *A* in this chapter, the singular matrix *B* and the last entry of the inverse of the 10×10 Hilbert matrix (checked with Sage 10.8, SymPy 1.14 and Julia 1.13):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| det(*A*) | `A.det()` gives `7` | `A.det()` gives `7` | `det(A)` gives `7.000000000000001`; with `Rational{Int}.(A)`, `7//1` |
| *A*⁻¹ | `A.inverse()`, with sevenths | `A.inv()`, with sevenths | `inv(Rational{Int}.(A))`, with sevenths |
| *B*⁻¹ (det 0) | `ZeroDivisionError: input matrix must be nonsingular` | `NonInvertibleMatrixError` | `SingularException` |
| Hilbert 10×10 | exact `44914183600`; in `RR`, `4.49089405783196e10` | `44914183600` | with fractions, `44914183600//1`; with `Float64`, `4.4910393592051476e10` |

By default Julia calculates the determinant with decimals (by LU factorization) and gives `7.000000000000001` for a matrix of integers. With the decimals of the Hilbert matrix, Julia and Sage go wrong **differently** (4.49104·10¹⁰ versus 4.49089·10¹⁰): each one piles up its own rounding errors, and neither gets the fifth digit right.
:::

## Connections

- The determinant settles the Rouché–Capelli case in chapter 13 for square matrices: det ≠ 0 is the same as full rank and a unique solution.
- The inverse with `rref` on [*A* | I] is the Gaussian elimination from chapter 13, applied to three systems at once (one for each column of I).
- In GF(*p*) from chapter 12, a matrix is invertible if its determinant isn't a multiple of *p*.
- The Hilbert matrix repeats the lesson from chapter 1: the decimals in `RR` have about 16 digits, and an ill-conditioned calculation eats them up.

## What is still missing

A singular matrix flattens space: *B* takes all of space to a plane, because its rank is 2. Which vectors are lost along the way (the ones that end up at 0)? And which vectors come out (the ones that make up that plane)? Those are the **kernel** and the **image**, two vector spaces with their bases. That is chapter 15, **Kernel, image and bases**.

## Exercises

1. **An inverse with integers.** What are the determinant and the inverse of `matrix(QQ, [[2, 1], [5, 3]])`? Why does the inverse have no fractions?

2. **Triangular.** What does `matrix(QQ, [[2, 5, 7], [0, 3, 1], [0, 0, 4]]).det()` give?

3. **Times two.** With *A* from section 2, `(2*A).det()` gives `56`. Why 56 and not 14?

4. **Rotating backward.** What does `matrix(QQ, [[0, -1], [1, 0]]).inverse()` give? That matrix rotates by 90°; what does its inverse do?

5. **In GF(7).** What do `M.det()` and `M.inverse()` give with `M = matrix(GF(7), [[1, 2], [3, 1]])`? Check that `M*M.inverse()` is the identity.

6. **Trace by hand.** With the program from section 1, solve 2*x* + *y* = 5, *x* + 3*y* = 5. What are `D`, `Dx`, `Dy`, `x` and `y`?

::::{div}
:class: afondo
7. **The determinant of the inverse.** With `Ai` from section 3, what does `Ai.det()` give? Why?

8. **From ZZ to QQ.** What does `matrix(ZZ, [[2, 1], [1, 1]]).inverse()` give, and which ring does it live in, if its determinant is 1?
::::

## Answers

1. `1` and `[ 3 -1]` / `[-5  2]`. The determinant is 1, so dividing by it doesn't create fractions: the inverse of a 2×2 matrix is [*d* −*b*; −*c* *a*]/det.
2. `24` = 2·3·4, the product of the diagonal entries.
3. Multiplying the matrix by 2 multiplies **each of the 3 rows** by 2, and each row multiplies the determinant by 2: 2³·7 = 56.
4. `[ 0  1]` / `[-1  0]`: it rotates by 90° in the opposite direction, undoing the rotation.
5. `2` and `[4 6]` / `[2 4]`. In GF(7), −5 = 2, which isn't 0, and 1/2 = 4 (because 2·4 = 8 leaves remainder 1). `M*M.inverse()` gives `[1 0]` / `[0 1]`.
6. `D` = 2·3 − 1·1 = `5`, `Dx` = 5·3 − 1·5 = `10`, `Dy` = 2·5 − 5·1 = `5`; `x` = `2` and `y` = `1`.

::::{div}
:class: afondo
7. `1/7`. Since *A*·*A*⁻¹ = I, det(*A*)·det(*A*⁻¹) = det(I) = 1, and det(*A*⁻¹) = 1/det(*A*).
8. `[ 1 -1]` / `[-1  2]`, in `Full MatrixSpace of 2 by 2 dense matrices over Rational Field`. The entries are integers, but Sage's documentation says that the inverse is given “over the **fraction field**” of the ring, and the fraction field of `ZZ` is `QQ`: Sage doesn't check whether the determinant is ±1. To get the inverse in `ZZ`, you convert it: `matrix(ZZ, M.inverse())`.
::::
