---
title: Eigenvalues, diagonalization and Jordan
subtitle: The directions that a matrix only stretches
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Chapter 15 ended with a question. The kernel of *B* is the set of vectors that *B* sends to 0, that is, to 0 times themselves. Are there vectors that *B* sends to 2 times themselves, or to −1 times?

In general, a matrix **turns and stretches** each vector at the same time: *B*·(1, 1, 1) is (3, 2, 5), which points in a different direction. But there may be special directions that *B* doesn't turn, only stretches or shrinks:

*B*·*v* = λ·*v*

If that happens with a *v* that isn't 0, we say that *v* is an **eigenvector** of *B* and that λ is its **eigenvalue**. The kernel is the case λ = 0.

## The question

How does Sage find the eigenvalues and eigenvectors of a matrix? And what are they good for?

## The idea

- **`B.charpoly()`** is the **characteristic polynomial**, det(*x*·I − *B*). Its roots are the eigenvalues, and **`B.eigenvalues()`** gives them.
- For each eigenvalue λ, the eigenvectors are the kernel of *B* − λ·I: something we already know how to calculate from chapter 15.
- If there are enough eigenvectors to form a basis, the matrix can be **diagonalized**: in that basis, *B* only stretches each axis.
- If there aren't, the closest you can get to a diagonal matrix is the **Jordan form**.

## Building it

### 1 · Turned, or just stretched?

To find out whether *v* is an eigenvector, you calculate *w* = *B*·*v* and compare it with *v* component by component. If all the quotients *w*ᵢ / *v*ᵢ are the same number λ, then *w* = λ·*v*.

:::{tip} Predict
*v* = (1, 1, 2). What do you get when you multiply it by the first row of *B*, (1, 1, 1)? What about the third, (2, 0, 3)?
:::

```{code-cell} sage
B = [[1, 1, 1], [1, -1, 2], [2, 0, 3]]
for v in [[1, 1, 1], [1, 1, 2], [2, -3, -1]]:
    w = [0, 0, 0]
    for i in [0..2]:
        w[i] = B[i][0]*v[0] + B[i][1]*v[1] + B[i][2]*v[2]
    print(v, w, [w[k]/v[k] for k in [0..2]])
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/16-eigenvalues-1.json","config":{"titulo":"Three candidates","etiqueta":"B·v row by row · quotients","idea":"B turns (1, 1, 1): the quotients 3, 2 and 5 don't match. But it multiplies (1, 1, 2) by 4 and (2, −3, −1) by −1: those two are eigenvectors, with eigenvalues 4 and −1.","columnas":["v","i","w"],"fila_en":"cada_linea","mostrar_tipos":true,"matriz":"B","fila":"i"}}
```

- The grid marks the row `B[i]`, which is multiplied by *v* entry by entry to give `w[i]`.
- (1, 1, 1) gives (3, 2, 5), with quotients 3, 2 and 5: it's **not** an eigenvector. *B* turns it.
- (1, 1, 2) gives (4, 4, 8), with quotients 4, 4 and 4: it's an **eigenvector** with eigenvalue **4**.
- (2, −3, −1) gives (−2, 3, 1), with quotients −1, −1 and −1: an eigenvector with eigenvalue **−1**.

The quotients `w[k]/v[k]` are Sage fractions, in QQ (here they all turn out to be integers). This program uses only lists, integers and fractions: the lab runs all of it in the browser.

Now we have the answer to half of the question: −1, yes. What about 2? Trying candidates at random is no way to prove that there are **none**. We need another tool.

### 2 · The characteristic polynomial

*B*·*v* = λ·*v* is the same as (*B* − λ·I)·*v* = 0. There is a *v* that isn't 0 exactly when *B* − λ·I has a nonzero kernel, that is, when its determinant is 0 (chapter 14). So the eigenvalues are the roots of det(*x*·I − *B*), a polynomial in *x*.

```{code-cell} sage
B = matrix(QQ, [[1, 1, 1], [1, -1, 2], [2, 0, 3]])
p = B.charpoly()
p.factor()
e = B.eigenvalues()
(B - 2*identity_matrix(QQ, 3)).det()
(B + identity_matrix(QQ, 3)).right_kernel().basis()[0]
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/16-eigenvalues-2.json","config":{"titulo":"The roots of the polynomial","etiqueta":"charpoly · factor · eigenvalues","idea":"The characteristic polynomial of B is x³ − 3x² − 4x = (x − 4)·x·(x + 1). The eigenvalues are 4, 0 and −1, and no others. That is why B − 2I has determinant 12: its kernel is just 0, and no nonzero vector ends up at 2 times itself.","columnas":["p","e"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `p` is `x^3 - 3*x^2 - 4*x`, with the label `QQ[x]`: a **polynomial** in *x* with rational coefficients. It doesn't live in SR but in a polynomial ring of its own. **FLINT** calculates it: Sage clears the denominators of the matrix and calls `fmpz_mat_charpoly`.
- `p.factor()` prints `(x - 4) * x * (x + 1)`. To factor a polynomial in QQ[x], Sage calls **PARI** (chapter 18).
- `e` is `[4, 0, -1]`: the eigenvalues, one for each root.
- `(B - 2*identity_matrix(QQ, 3)).det()` prints `12` (FLINT calculates the determinant too). Since it isn't 0, *B* − 2I is invertible and its kernel is just 0: **no** nonzero vector ends up at 2 times itself.
- The kernel of *B* + I (that is, of *B* − (−1)·I) is a line, and the vector in its basis is `(1, -3/2, -1/2)`: half of the (2, −3, −1) from section 1.

The complete answer to the question left open: *B* sends vectors to 4, to 0 and to −1 times themselves, and to no other multiple. We already knew about the 0: its eigenvector, which spans the kernel from chapter 15, is (1, −1/3, −2/3).

### 3 · Diagonalizing

*B* has three different eigenvalues, so it has three independent eigenvectors: a **basis** of QQ³. If you put them as the columns of a matrix *P*, the change of basis turns *B* into a **diagonal** matrix *D*, with the eigenvalues on the diagonal:

*P*⁻¹·*B*·*P* = *D*

```{code-cell} sage
B = matrix(QQ, [[1, 1, 1], [1, -1, 2], [2, 0, 3]])
D, P = B.eigenmatrix_right()
B*P == P*D
P^-1*B*P == D
D^10
B^10 == P*D^10*P^-1
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/16-eigenvalues-3.json","config":{"titulo":"The basis that simplifies everything","etiqueta":"eigenmatrix_right · P⁻¹BP = D","idea":"In the basis of eigenvectors, B is the diagonal matrix with 4, 0 and −1. Raising it to the power 10 means raising each number on the diagonal: 4¹⁰ = 1048576, 0 and 1. And B¹⁰ is P·D¹⁰·P⁻¹.","columnas":["D","P"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `D` is the diagonal matrix with 4, 0 and −1. Its label says `sparse`: Sage stores it as a *sparse* matrix, which only writes down the entries that aren't 0.
- `P` has the eigenvectors as its **columns**: (1, 1, 2), (1, −1/3, −2/3) and (1, −3/2, −1/2). Sage scales them so that the first component is 1.
- `B*P == P*D` prints `True`: it's *B*·*v* = λ·*v* for all three columns at once.
- `P^-1*B*P == D` prints `True`.
- `D^10` is the diagonal matrix with `1048576`, `0` and `1`: raising a diagonal matrix to a power means raising each number on the diagonal.
- `B^10 == P*D^10*P^-1` prints `True`.

That is what diagonalizing is good for. The powers of *B* are hard to predict, but the powers of *D* aren't: *B*ⁿ = *P*·*D*ⁿ·*P*⁻¹. As *n* grows, 4ⁿ beats everything else, and for almost any vector *v*, *B*ⁿ·*v* ends up pointing toward the eigenvector (1, 1, 2).

### 4 · When it can't be done

Not every matrix can be diagonalized. There are two ways to fall short.

```{code-cell} sage
M = matrix(QQ, [[3, 1], [-1, 1]])
M.charpoly().factor()
N = M - 2*identity_matrix(QQ, 2)
N.right_kernel().dimension()
M.is_diagonalizable()
J, Q = M.jordan_form(transformation=True)
Q^-1*M*Q == J
R = matrix(QQ, [[0, -1], [1, 0]])
r = R.eigenvalues()
R.is_diagonalizable()
R.change_ring(QQbar).is_diagonalizable()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/16-eigenvalues-4.json","config":{"titulo":"Not enough eigenvectors","etiqueta":"jordan_form · QQbar","idea":"M has the eigenvalue 2 twice, but only one line of eigenvectors: not enough for a basis, and the best you can get is the Jordan form [2 1; 0 2]. The rotation R has no eigenvalues in QQ: they are i and −i, which live in QQbar, and there it can be diagonalized.","columnas":["J","Q","r"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

**There aren't enough eigenvectors.**

- The polynomial of *M* is `(x - 2)^2`: the eigenvalue 2 appears **twice** (algebraic multiplicity 2). FLINT calculates the polynomial and PARI factors it.
- But the kernel of *N* = *M* − 2I has dimension `1`: only **one** line of eigenvectors (geometric multiplicity 1). One line isn't enough for a basis of the plane.
- `M.is_diagonalizable()` prints `False`.
- `J` is `[2 1; 0 2]`: the **Jordan form**. It's almost diagonal; the 1 at the top is what keeps it from being diagonal. A piece like this is called a **Jordan block**.
- `Q` is the change-of-basis matrix, `[1 1; -1 0]`, and `Q^-1*M*Q == J` prints `True`.

**The eigenvalues aren't in QQ.**

- *R* is the 90° rotation: it doesn't leave any direction in place, so it has no real eigenvalues. Its polynomial is *x*² + 1.
- `r` is `[-1*I, 1*I]`, in `QQbar`: the **algebraic numbers**, the roots of polynomials with rational coefficients. Sage stores them exactly.
- `R.is_diagonalizable()` prints `False`: Sage checks over the matrix's own ring, QQ, and there are no eigenvalues there.
- `R.change_ring(QQbar).is_diagonalizable()` prints `True`: in QQbar, with *i* and −*i*, it can be diagonalized.

::::{div}
:class: afondo
### 5 · A speck changes the form

What happens if the 0 at the bottom of the Jordan matrix [2 1; 0 2] is replaced by a tiny number, 10⁻²⁰?

```{code-cell} sage
J = matrix(QQ, [[2, 1], [0, 2]])
G = matrix(QQ, [[2, 1], [1/10^20, 2]])
J.is_diagonalizable()
G.is_diagonalizable()
G.eigenvalues()
H = matrix(RR, [[2, 1], [1/10^20, 2]])
H.charpoly()
H.eigenvalues()
H.jordan_form()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/16-eigenvalues-5.json","config":{"titulo":"A speck of 10⁻²⁰","etiqueta":"exact Jordan · RR and PARI","idea":"In QQ, an entry of 10⁻²⁰ splits the double eigenvalue into 2 ± 10⁻¹⁰, and the matrix becomes diagonalizable. In RR, the 10⁻²⁰ is lost when 4 − 10⁻²⁰ is rounded: the polynomial is (x − 2)² again and PARI gives 2 twice. With decimals, Sage doesn't calculate the Jordan form.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `J.is_diagonalizable()` prints `False`, and `G.is_diagonalizable()` prints `True`.
- `G.eigenvalues()` prints `[20000000001/10000000000, 19999999999/10000000000]`: 2 + 10⁻¹⁰ and 2 − 10⁻¹⁰, **exactly**. The polynomial is (*x* − 2)² − 10⁻²⁰, and its roots are 2 ± √(10⁻²⁰).
- `H.charpoly()` prints `x^2 - 4.00000000000000*x + 4.00000000000000`. The constant term should be 4 − 10⁻²⁰, but with 53 bits 4 − 10⁻²⁰ is rounded to 4: the speck has disappeared.
- `H.eigenvalues()` prints `[2.00000000000000000, 2.00000000000000000]`. With matrices over RR, Sage passes the matrix to **PARI**, which calculates the characteristic polynomial and its roots (`polroots`). That is why they come back in `ComplexField(64)`: PARI's complex numbers, with 64 bits.
- `H.jordan_form()` ends in `ValueError: Jordan normal form not implemented over inexact rings.`

A perturbation of 10⁻²⁰ in one entry moves the eigenvalues by 10⁻¹⁰, its **square root**: a far bigger change. And it changes the whole Jordan form, from a block [2 1; 0 2] to a diagonal matrix. The Jordan form isn't continuous: it can't be calculated with decimals, because any rounding can change it. That is why Sage refuses with RR and leaves it for exact rings.

Programs that work with decimals don't detect the Jordan form, and they don't escape the problem either. Julia (and Sage with `RDF`) use LAPACK, which doesn't go through the polynomial: with *G* they get 1.9999999999 and 2.0000000001 right. But with the matrix *M* from section 4, whose Jordan form really is a single block, they give two different eigenvalues, 1.9999999789265754 and 2.000000021073424, and two almost parallel eigenvectors. With decimals, you can't tell a Jordan matrix from an almost-Jordan matrix.
::::

:::{admonition} The same idea in three languages
:class: seealso
Eigenvalues of *B* (checked with Sage 10.8, SymPy 1.14 and Julia 1.13):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| Polynomial | `B.charpoly()` gives `x^3 - 3*x^2 - 4*x` | `B.charpoly()` gives `lambda**3 - 3*lambda**2 - 4*lambda` | `LinearAlgebra` has no command for the polynomial |
| Eigenvalues | `B.eigenvalues()` gives `[4, 0, -1]` | `B.eigenvals()` gives `{4: 1, -1: 1, 0: 1}` (with their multiplicity) | `eigvals(B)` gives `[-1.0000000000000004, -6.938893903907228e-18, 3.999999999999999]` |
| Diagonalizing | `D, P = B.eigenmatrix_right()` | `P, D = B.diagonalize()` (the other way around) | `E = eigen(B)`: `E.values` and `E.vectors` |
| Jordan | `M.jordan_form()` gives `[2 1; 0 2]` | `M.jordan_form()` gives `(P, J)` | `LinearAlgebra` doesn't have it: with decimals it makes no sense |
| The rotation *R* | not diagonalizable over QQ, but diagonalizable over QQbar | `R.is_diagonalizable()` gives `True` (it checks over the complex numbers) | `eigvals(R)` gives `0.0 - 1.0im` and `0.0 + 1.0im` |

Julia always calculates with decimals, even with `Rational{Int}`: the eigenvalue 0 comes back as −6.9·10⁻¹⁸ and 4 as 3.999999999999999. Its eigenvectors have length 1. SymPy scales them in its own way: (−2, 3, 1) for −1 and (1/2, 1/2, 1) for 4.
:::

## Connections

- The eigenvectors for λ are the kernel of *B* − λ·I (chapter 15). The eigenvalue 0 is exactly the kernel of *B*.
- det(*B*) is the product of the eigenvalues, 4·0·(−1) = 0, and that is why *B* had no inverse (chapter 14).
- The 30° rotation in chapter 12 satisfied *R*¹² = I. Its eigenvalues are complex numbers *z* with *z*¹² = 1.
- The spring equation in chapter 11, *y*″ + *y* = 0, has solutions cos *x* and sin *x* because its matrix, [0 1; −1 0], has eigenvalues ±*i*: like the rotation *R* in this chapter.

## What is still missing

The matrix *F* = [1 1; 1 0] holds the Fibonacci numbers: inside its powers *F*ⁿ are 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89… (exercise 5). They are integers, but its eigenvalues are (1 ± √5)/2. Which Fibonacci numbers are prime? Why does *F*₆ = 8 divide *F*₁₂ = 144? And what happens to the sequence if you only look at the remainders when dividing by 7? These are questions about **integers**: chapter 17, **Primes, gcd and congruences**, opens Part IV.

## Exercises

1. **Symmetric.** With `A = matrix(QQ, [[2, 1], [1, 2]])`, what do `A.eigenvalues()` and `A.eigenmatrix_right()` give?

2. **Triangular.** What does `matrix(QQ, [[2, 5, 7], [0, 3, 1], [0, 0, 4]]).eigenvalues()` give? Why don't you need to calculate anything?

3. **Trace and determinant.** With the *B* in this chapter, what do `B.trace()` and `B.det()` give? How are they related to 4, 0 and −1?

4. **The polynomial of the matrix.** What does `B.charpoly()(B)` give, that is, substituting the matrix itself for *x* in *x*³ − 3*x*² − 4*x*?

5. **Fibonacci.** With `F = matrix(QQ, [[1, 1], [1, 0]])`, what do `F^10`, `F.eigenvalues()` and `F.is_diagonalizable()` give? What do the `?` in the answer mean?

6. **Trace by hand.** In the program from section 1, change the list of candidates to `[[3, -1, -2]]`. What does it print? What is its eigenvalue?

::::{div}
:class: afondo
7. **Two blocks.** With `M3 = matrix(QQ, [[2, 1, 0], [0, 2, 0], [0, 0, 2]])`, what do `M3.is_diagonalizable()` and `M3.jordan_form()` give?

8. **A rotation in GF(5).** What do `matrix(GF(5), [[0, -1], [1, 0]]).eigenvalues()` and `.is_diagonalizable()` give? What about in GF(3)?
::::

## Answers

1. `[3, 1]`, and `D` = `[3 0; 0 1]`, `P` = `[1 1; 1 -1]`. The eigenvectors (1, 1) and (1, −1) are perpendicular: in a symmetric matrix, the eigenvectors for different eigenvalues always are.
2. `[4, 3, 2]`: the numbers on the diagonal. For a triangular matrix, det(*x*·I − *T*) is the product of the diagonal entries, (*x* − 2)(*x* − 3)(*x* − 4).
3. `3` and `0`. The trace (the sum of the diagonal, 1 − 1 + 3) is the sum of the eigenvalues, 4 + 0 − 1 = 3. The determinant is their product, 4·0·(−1) = 0. Careful: `trace(B)`, without the dot, is a different Sage command (a debugger that follows the execution step by step), not the trace of the matrix.
4. The 3×3 matrix of zeros. It's the **Cayley–Hamilton theorem**: every matrix is a root of its own characteristic polynomial.
5. `F^10` = `[89 55; 55 34]`. `F.eigenvalues()` = `[-0.618033988749895?, 1.618033988749895?]`, in QQbar. `F.is_diagonalizable()` gives `False`, because its eigenvalues aren't rational (in QQbar it gives `True`). The `?` warns you that the last digit shown may not be exact, but Sage stores the exact number: it's a root of *x*² − *x* − 1, and `F.eigenvalues()[1].radical_expression()` gives `1/2*sqrt(5) + 1/2`.
6. `[3, -1, -2] [0, 0, 0] [0, 0, 0]`. Eigenvalue 0: it's the vector in the kernel from chapter 15.

::::{div}
:class: afondo
7. `False`, and the Jordan form has two blocks: one that is 2×2, [2 1; 0 2], and another that is 1×1, [2]. Sage separates them with lines. The eigenvalue 2 appears three times, but its eigenvectors form a plane: dimension 2, one less than you would need.
8. In GF(5), `[3, 2]` and `True`: *x*² + 1 = (*x* + 2)(*x* + 3), because 2² = 4 = −1 in GF(5). In GF(3), *x*² + 1 has no roots: Sage looks for them in a larger field, GF(9), and prints `[z2 + 1, 2*z2 + 2]`. `is_diagonalizable()` gives `False`, because it checks over GF(3).
::::
