---
title: Kernel, image and bases
subtitle: What a matrix flattens, what it reaches and how to describe it
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

The matrix *B* from chapters 13 and 14 has determinant 0: it **flattens** space. Each vector (*x*, *y*, *z*) goes in and *B*·(*x*, *y*, *z*) comes out, but the outputs don't fill all of space, only a plane. And there are vectors that go in and come out as 0: they are lost along the way.

Those two collections have names:

- the **kernel**: the vectors that *B* sends to 0;
- the **image**: the vectors that *B* reaches.

Both are **vector spaces**: lines, planes or the whole space, passing through the origin. And a vector space is described with a **basis**: a few vectors from which you get all the others by adding and multiplying by numbers.

## The question

How does Sage calculate the kernel and the image of a matrix? What is a basis, and how do you write a vector in it?

## The idea

- **`B.right_kernel()`** is the kernel: the *x* with *B*·*x* = 0.
- **`B.column_space()`** is the image: all the *B*·*x*, that is, the combinations of the columns of *B*.
- **`dimension()`** and **`basis()`** give you the dimension and a basis of either one. And `v in K` asks whether a vector is in a subspace *K*.

What ties it all together is the **rank–nullity theorem**: the rank (the dimension of the image) plus the dimension of the kernel is the number of columns. Whatever doesn't reach the image has been lost in the kernel.

## Building it

### 1 · Does it end up at 0?

Checking that a vector is in the kernel means multiplying: you multiply each row of *B* by *v* and add up.

:::{tip} Predict
*v* = (3, −1, −2). What do you get when you multiply it by the first row of *B*, (1, 1, 1)?
:::

```{code-cell} sage
B = [[1, 1, 1], [1, -1, 2], [2, 0, 3]]
v = [3, -1, -2]
for i in [0..2]:
    s = 0
    for j in [0..2]:
        s = s + B[i][j]*v[j]
    print(i, s)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/15-kernel-1.json","config":{"titulo":"Three zeros","etiqueta":"row-by-row product · lists","idea":"Each row of B times v gives 0: 3 − 1 − 2 = 0, 3 + 1 − 4 = 0 and 6 + 0 − 6 = 0. B sends v to 0: v is in the kernel.","columnas":["i","j","s"],"fila_en":"cada_linea","mostrar_tipos":true,"matriz":"B","fila":"i","col":"j"}}
```

- The grid marks the entry `B[i][j]` that is being multiplied by `v[j]`.
- Row 0: 1·3 + 1·(−1) + 1·(−2) = 0. Row 1: 1·3 + (−1)·(−1) + 2·(−2) = 0. Row 2: 2·3 + 0·(−1) + 3·(−2) = 0.
- The console prints `0 0`, `1 0` and `2 0`: *B*·*v* = (0, 0, 0).

And not only *v*: 2*v*, −*v* and *v*/3 go to 0 too, because *B*·(*t*·*v*) = *t*·(*B*·*v*) = 0. The kernel is the whole **line** through *v*. This program uses only lists and integers, and the lab runs all of it in the browser.

### 2 · `right_kernel`: the kernel

```{code-cell} sage
B = matrix(QQ, [[1, 1, 1], [1, -1, 2], [2, 0, 3]])
K = B.right_kernel()
n = K.dimension()
k = K.basis()[0]
B*k
vector(QQ, [3, -1, -2]) in K
B.rank() + n == B.ncols()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/15-kernel-2.json","config":{"titulo":"A line that is lost","etiqueta":"right_kernel · dimension · basis","idea":"The kernel of B is a line: dimension 1, with basis (1, −1/3, −2/3). The v from section 1 is 3 times that vector, so it is in K. Rank 2 plus a kernel of dimension 1 gives the 3 columns.","columnas":["n","k"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `K` is a **subspace**: Sage prints it as *Vector space of degree 3 and dimension 1 over Rational Field*, with its basis matrix below. *Degree* 3 means that its vectors have 3 components; *dimension* 1 means that it's a line.
- `n` is `1`.
- `k` is `(1, -1/3, -2/3)`, with the label `⊂ QQ^3`: a vector in a subspace of `QQ^3`. Sage chooses the basis with a 1 in the first position, as in echelon form.
- `B*k` prints `(0, 0, 0)`.
- `vector(QQ, [3, -1, -2]) in K` prints `True`: the *v* from section 1 is 3·*k*.
- `B.rank() + n == B.ncols()` prints `True`: 2 + 1 = 3, the rank–nullity theorem.

### 3 · `column_space`: the image

The image of *B* is the set of all vectors *B*·*x*. Since *B*·*x* is *x*·(column 1) + *y*·(column 2) + *z*·(column 3), the image is the space spanned by the **columns**.

```{code-cell} sage
B = matrix(QQ, [[1, 1, 1], [1, -1, 2], [2, 0, 3]])
I = B.column_space()
m = I.dimension()
b = I.basis()
vector(QQ, [3, 2, 5]) in I
vector(QQ, [3, 2, 6]) in I
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/15-kernel-3.json","config":{"titulo":"How far B reaches","etiqueta":"column_space · membership","idea":"The image is a plane (dimension 2). (3, 2, 5) is in it: B·x = (3, 2, 5) has a solution. (3, 2, 6) isn't: the system has no solution. It is Rouché–Capelli, asked in a different way.","columnas":["m","b"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `m` is `2`: the image is a **plane**: its dimension is the rank.
- `b` is `[(1, 0, 1), (0, 1, 1)]`: a basis of the plane. They aren't columns of *B*, but an **echelon** basis that Sage calculates; the three columns of *B* are combinations of these two vectors.
- `vector(QQ, [3, 2, 5]) in I` prints `True`, and with (3, 2, 6) it prints `False`.

These are the two systems from chapter 13: *B*·*x* = (3, 2, 5) had a solution and *B*·*x* = (3, 2, 6) didn't. Asking whether a system has a solution means asking whether *b* is in the image. And since the kernel isn't just 0, when there are solutions there are infinitely many: *p* + *t*·*k*.

### 4 · Bases and coordinates

Two vectors span a plane. Is *w* = (2, 5, 3) in it? Which numbers do you need to write it?

```{code-cell} sage
V = QQ^3
u = vector(QQ, [1, 1, 0])
v = vector(QQ, [0, 1, 1])
W = V.span([u, v])
w = vector(QQ, [2, 5, 3])
w in W
W2 = V.subspace_with_basis([u, v])
c = W2.coordinate_vector(w)
r = V.linear_dependence([u, v, u + v])
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/15-kernel-4.json","config":{"titulo":"Writing a vector in a basis","etiqueta":"span · coordinates · dependence","idea":"w is in the plane of u and v, and its coordinates in that basis are (2, 3): w = 2u + 3v. Three vectors where the third is u + v are dependent: 1·u + 1·v − 1·(u + v) = 0.","columnas":["c","r"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `V` is `QQ^3`, the whole space, written as this book writes it.
- `W` is the plane spanned by *u* and *v*. Sage stores it with an echelon basis, (1, 0, −1) and (0, 1, 1), not with *u* and *v*.
- `w in W` prints `True`.
- `W2` is the same plane, but with **the basis you give it**: *u* and *v*, in that order. That is why there are two commands, `span` and `subspace_with_basis`.
- `c` is `(2, 3)`: the **coordinates** of *w* in the basis (*u*, *v*). Check: 2·(1, 1, 0) + 3·(0, 1, 1) = (2, 5, 3).
- `r` is `[(1, 1, -1)]`: the vectors *u*, *v* and *u* + *v* are **linearly dependent**, and the relation is 1·*u* + 1·*v* − 1·(*u* + *v*) = 0.

A basis is exactly that: vectors that span the space and that are **independent** (none of them is redundant). With *u*, *v* and *u* + *v*, the third one is redundant.

::::{div}
:class: afondo
### 5 · The trap: Sage multiplies on the left

Linear algebra books write *B*·*x*, with the vector on the right and as a column. Sage, by tradition, thinks of vectors as **rows** on the left: *x*·*B*. That is why its “short” commands don't do what a student would expect.

```{code-cell} sage
B = matrix(QQ, [[1, 1, 1], [1, -1, 2], [2, 0, 3]])
L = B.kernel()
l = L.basis()[0]
l*B
B*l
B.image() == B.row_space()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/15-kernel-5.json","config":{"titulo":"The kernel that wasn't","etiqueta":"kernel = left_kernel","idea":"B.kernel() gives (1, 1, −1), not (1, −1/3, −2/3). It is the left kernel: l·B = 0, but B·l isn't 0. And B.image() is the row space, not the column space.","columnas":["l"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `l` is `(1, 1, -1)`: the basis of `B.kernel()`.
- `l*B` prints `(0, 0, 0)`: row 0 + row 1 − row 2 = 0. It's the **left** kernel (`left_kernel`).
- `B*l` prints `(1, -2, -1)`: it's **not** 0. `l` isn't in the kernel you find in books.
- `B.image() == B.row_space()` prints `True`: `image()` is the **row** space, not the image of *B*·*x*.

Sage's code spells it out: in `matrix2.pyx` there is a line `kernel = left_kernel`, and the documentation of `image()` explains that it's the image of the map that multiplies rows by the matrix on the right, “that is, the row-space”. For the convention in books (vector on the right), you have to ask for `right_kernel()` and `column_space()` explicitly, as in this chapter. For *B* the dimensions match (the row rank always equals the column rank, and *B* is square), but the bases don't.
::::

:::{admonition} The same idea in three languages
:class: seealso
Kernel and image of *B* (checked with Sage 10.8, SymPy 1.14 and Julia 1.13):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| Kernel | `B.right_kernel().basis()` gives `(1, -1/3, -2/3)` | `B.nullspace()` gives `(-3/2, 1/2, 1)` | `nullspace(B)` gives `[0.8017837257372733, -0.2672612419124241, -0.5345224838248487]` |
| Image | `B.column_space().basis()` gives `(1, 0, 1)` and `(0, 1, 1)` | `B.columnspace()` gives the columns `(1, 1, 2)` and `(1, -1, 0)` | `rank(B)` gives `2`; there is no command for an exact basis |
| Left kernel | `B.kernel()` gives `(1, 1, -1)` | `B.T.nullspace()` gives `(-1, -1, 1)` | `nullspace(B')` |

The three kernels are the **same line**, with different vectors: (1, −1/3, −2/3), (−3/2, 1/2, 1) and Julia's, which has length 1 and is (3, −1, −2)/√14. A basis isn't unique. Julia calculates it with decimals even if the matrix has fractions.
:::

## Connections

- The kernel is the *t*·*k* part of the infinitely many solutions in chapter 13: they are all *p* + *t*·*k*.
- The image answers the Rouché–Capelli question: *A*·*x* = *b* has a solution if and only if *b* is in `column_space()`.
- det(*A*) ≠ 0 (chapter 14) is the same as having kernel {0}: `A.right_kernel().dimension()` gives `0`.
- The solutions of the spring equation in chapter 11, *K*₁ sin *x* + *K*₂ cos *x*, form a space of dimension 2 with basis {sin *x*, cos *x*}, and (*K*₁, *K*₂) are their coordinates.

## What is still missing

The kernel is the set of vectors that *B* sends to 0, that is, to 0 times themselves. Are there vectors that *B* sends to 2 times themselves, or to −1 times? A matrix that only stretches certain directions, without turning them, is much easier to understand in a basis made of those directions. Those are the **eigenvectors** and their **eigenvalues**: chapter 16, **Eigenvalues, diagonalization and Jordan**.

## Exercises

1. **A line.** What does `matrix(QQ, [[1, 2], [2, 4]]).right_kernel().basis()` give? Why isn't the kernel just 0?

2. **Trivial kernel.** With the matrix *A* from chapters 13 and 14, what does `A.right_kernel().dimension()` give?

3. **The rank–nullity theorem.** For `M = matrix(QQ, [[1, 2, 3], [4, 5, 6]])`, what do `M.rank()` and `M.right_kernel().basis()` give? Does the theorem hold?

4. **Independent?** What does `(QQ^3).linear_dependence([vector(QQ, [1, 2, 3]), vector(QQ, [4, 5, 6]), vector(QQ, [7, 8, 9])])` give?

5. **Coordinates.** With `W2` from section 4, what does `W2.coordinate_vector(vector(QQ, [5, 7, 2]))` give?

6. **Trace by hand.** In the program from section 1, change `v` to `[1, 1, 1]`. What does it print? Is it in the kernel? Have you seen that result before?

::::{div}
:class: afondo
7. **Left and right.** What does `B.right_kernel() == B.transpose().left_kernel()` give? Why?

8. **A kernel with two vectors.** In GF(2), with `K = matrix(GF(2), [[1, 1, 0], [0, 1, 1]]).right_kernel()`, what do `K.basis()` and `list(K)` give?
::::

## Answers

1. `[(1, -1/2)]`. The second row is twice the first, the rank is 1, and with 2 columns that leaves a kernel of dimension 2 − 1 = 1: the line through (1, −1/2), or through (2, −1).
2. `0`. *A* has determinant 7, rank 3 and kernel {0}: only the vector 0 ends up at 0.
3. `2` and `[(1, -2, 1)]`. Rank 2 plus a kernel of dimension 1 gives the 3 columns.
4. `[(1, -2, 1)]`: they are dependent, because 1·(1, 2, 3) − 2·(4, 5, 6) + 1·(7, 8, 9) = (0, 0, 0). The middle one is the average of the other two.
5. `(5, 2)`: 5·(1, 1, 0) + 2·(0, 1, 1) = (5, 7, 2).
6. `0 3`, `1 2` and `2 5`. It isn't 0, so (1, 1, 1) isn't in the kernel. And (3, 2, 5) is the *c* from chapter 13: *B*·(1, 1, 1) = *c*, so (1, 1, 1) is also a solution of that system.

::::{div}
:class: afondo
7. `True`. The left kernel of *Bᵀ* is the *x* with *x*·*Bᵀ* = 0, and if you transpose, *B*·*x* = 0: the right kernel of *B*.
8. `K.basis()` gives `[(1, 1, 1)]` and `list(K)` gives `[(0, 0, 0), (1, 1, 1)]`. In GF(2), a line has only **two** points, because the only multiples are 0·*k* and 1·*k*. Over a finite field, a subspace has a finite number of vectors: `K.cardinality()` gives `2`.
::::
