---
title: Systems, rank and Gauss step by step
subtitle: Making zeros, counting pivots and knowing whether there is a solution
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

In chapter 10, `solve` solved systems without saying how. Behind it is a centuries-old idea that today bears Gauss's name: **making zeros**. If you multiply one equation by a number and subtract it from another, the solutions don't change. If you choose the number well, one unknown disappears. If you repeat, the system ends up **in echelon form**, like a staircase, and you solve it from the bottom up.

The system in this chapter is

*x* + *y* + *z* = 6, 2*x* − *y* + *z* = 3, *x* + 2*y* − *z* = 2,

and its solution is (1, 2, 3).

## The question

How does Sage solve a system written with matrices, and what steps does it take? How can you tell, before solving it, whether a system has one solution, infinitely many or none?

## The idea

A linear system is *A*·*x* = *b*: the matrix *A* of coefficients, the vector *x* of unknowns and the vector *b* of constant terms.

- **`A.solve_right(b)`** solves *A*·*x* = *b*. It's called “right” because the unknown is to the right of *A*.
- **Row operations** (`add_multiple_of_row`, `swap_rows`, `rescale_row`) carry out Gaussian elimination by hand, one at a time, on the **augmented matrix** [*A* | *b*].
- **The rank** counts the steps of the staircase that are left at the end. Comparing the rank of *A* with the rank of [*A* | *b*] tells you how many solutions there are: this is the **Rouché–Capelli** theorem.

## Building it

### 1 · Making zeros with lists

We write the augmented matrix as a list of three rows. To turn the first number in row *i* into zero, you subtract *m* times row 0 from row *i*, with *m* = `F[i][0]/F[0][0]`.

:::{tip} Predict
Row 1 is [2, −1, 1, 3]. By what number do you have to multiply row 0, [1, 1, 1, 6], before subtracting it?
:::

```{code-cell} sage
F = [[1, 1, 1, 6], [2, -1, 1, 3], [1, 2, -1, 2]]
for i in [1, 2]:
    m = F[i][0]/F[0][0]
    for j in [0..3]:
        F[i][j] = F[i][j] - m*F[0][j]
    print(i, m, F[i])
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/13-gauss-1.json","config":{"titulo":"Zeros in the first column","etiqueta":"Gauss · lists of lists","idea":"For row 1, m = 2: twice row 0 is subtracted from it, entry by entry, and [0, −3, −1, −9] is left. For row 2, m = 1, and [0, 1, −2, −4] is left. The x has disappeared from the two equations below.","columnas":["i","m","j"],"fila_en":"cada_linea","mostrar_tipos":true,"matriz":"F","fila":"i","col":"j"}}
```

- `F[i][j]` is the entry in row *i* and column *j*. The grid in the viewer marks the entry that is being changed.
- For row 1, `m` is `2`: 2 − 2·1 = 0. Entry by entry, [2, −1, 1, 3] − 2·[1, 1, 1, 6] = `[0, -3, -1, -9]`.
- For row 2, `m` is `1`, and [1, 2, −1, 2] − [1, 1, 1, 6] = `[0, 1, -2, -4]`.
- The two equations below no longer have an *x*: −3*y* − *z* = −9 and *y* − 2*z* = −4.

`m` is a Sage fraction (`QQ`): if the first number in one row doesn't divide the first numbers in the others, you get exact fractions, with no decimals. This program uses only lists and fractions, and the lab runs all of it in the browser.

### 2 · `solve_right`: the system in one step

```{code-cell} sage
A = matrix(QQ, [[1, 1, 1], [2, -1, 1], [1, 2, -1]])
b = vector(QQ, [6, 3, 2])
s = A.solve_right(b)
A*s == b
r = A.rank()
d = A.det()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/13-gauss-2.json","config":{"titulo":"A·x = b","etiqueta":"solve_right · rank","idea":"solve_right returns the solution vector, (1, 2, 3). Multiplying A by it gives back b: the check gives True. The rank is 3: the staircase has as many steps as there are unknowns, so the solution is unique.","columnas":["s","r","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `s` is `(1, 2, 3)`, a vector in `QQ^3`.
- `A*s == b` prints `True` in the console: checking a solution means multiplying.
- `r` is `3`: the matrix has rank 3, the maximum for 3 rows.
- `d` is `7`. A nonzero determinant is another way of saying that there is a unique solution; chapter 14 explains it.

In Julia and MATLAB, you solve the system with a backslash, `A \ b`. In Sage 10.8 that backslash gives a `SyntaxError`: the preparser no longer translates it, and you have to write `A.solve_right(b)`.

### 3 · Gaussian elimination with row operations

Now we do the whole method with a Sage matrix, the augmented matrix [*A* | *b*]. Each operation **changes the matrix** and doesn't return anything.

:::{tip} Predict
After the first two steps, row 2 has a 1 in the second column and row 1 has a −3. Why would you want to swap them?
:::

```{code-cell} sage
M = matrix(QQ, [[1, 1, 1, 6], [2, -1, 1, 3], [1, 2, -1, 2]])
M.add_multiple_of_row(1, 0, -2)
M.add_multiple_of_row(2, 0, -1)
M.swap_rows(1, 2)
M.add_multiple_of_row(2, 1, 3)
M.rescale_row(2, -1/7)
E = M.echelon_form()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/13-gauss-3.json","config":{"titulo":"The staircase","etiqueta":"row operations · echelon_form","idea":"Each line changes M. After the swap, the 1 in the second column acts as the pivot, and row 2 becomes 0 0 −7 −21. Dividing it by −7 gives z = 3. echelon_form finishes the job: the last column is the solution.","columnas":["M","E"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `M.add_multiple_of_row(1, 0, -2)` adds −2 times row 0 to row 1: that's what section 1 did. The rows are counted from 0.
- After the first two lines, `M` is `[1 1 1 6]` / `[0 -3 -1 -9]` / `[0 1 -2 -4]`, as in section 1.
- `M.swap_rows(1, 2)` swaps rows 1 and 2: that way the **pivot** of the second column is a 1, and making zeros below it doesn't need fractions.
- `M.add_multiple_of_row(2, 1, 3)` leaves row 2 as `[0 0 -7 -21]`: −7*z* = −21.
- `M.rescale_row(2, -1/7)` divides it by −7: `[0 0 1 3]`, that is, *z* = 3. From the bottom up: *y* − 2·3 = −4 gives *y* = 2, and *x* + 2 + 3 = 6 gives *x* = 1.
- `E` is `[1 0 0 1]` / `[0 1 0 2]` / `[0 0 1 3]`: the **reduced row echelon form**, with ones on the diagonal and zeros above and below. The last column is the solution.

The lines that change `M` don't print anything in the console: these methods modify the matrix and return `None`, which the Sage console doesn't show.

### 4 · One, infinitely many or none

Here is another system, *B*·*x* = *c*. Its third equation is the sum of the other two.

```{code-cell} sage
B = matrix(QQ, [[1, 1, 1], [1, -1, 2], [2, 0, 3]])
c = vector(QQ, [3, 2, 5])
r = B.rank()
ra = B.augment(c).rank()
p = B.solve_right(c)
k = B.right_kernel().basis()[0]
B*(p + 3*k) == c
d = vector(QQ, [3, 2, 6])
rd = B.augment(d).rank()
B.solve_right(d)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/13-gauss-4.json","config":{"titulo":"Rouché–Capelli","etiqueta":"rank · augment · right_kernel","idea":"rank of B = rank of [B | c] = 2, less than the 3 unknowns: infinitely many solutions. solve_right gives one, p; adding multiples of k to it gives them all. With d, the rank of the augmented matrix goes up to 3: there is no solution, and Sage gives an error.","columnas":["r","ra","p","k","rd"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `r` is `2`: the staircase of *B* has only two steps, because row 2 is the sum of rows 0 and 1.
- `ra` is `2`: adding the column *c* doesn't create a new step (5 = 3 + 2). The rank is the same as the rank of *B*, but less than the number of unknowns, 3: **infinitely many solutions**.
- `p` is `(5/2, 1/2, 0)`: `solve_right` returns **one** of them, without warning you that there are more.
- `k` is `(1, -1/3, -2/3)`: the basis of the **kernel**, the directions in which *B* gives 0. All the solutions are *p* + *t*·*k*, where *t* can be any number. `B*(p + 3*k) == c` prints `True`.
- With *d* = (3, 2, 6), `rd` is `3`: the augmented matrix has one more step than *B*. The first two equations add up to 5, and the third asks for 6: **there is no solution**.
- The last line gives `ValueError: matrix equation has no solutions`.

The Rouché–Capelli theorem sums it up: if rank(*A*) ≠ rank([*A* | *b*]), there is no solution; if they are equal and match the number of unknowns, there is one; if they are equal but smaller than that number, there are infinitely many.

::::{div}
:class: afondo
### 5 · With decimals, the rank can lie

In the matrix `[1 2]` / `[3/10 6/10]`, the second row is the first one times 3/10: rank 1. What if the second row is calculated with decimals?

```{code-cell} sage
P = matrix(QQ, [[1, 2], [3/10, 6/10]])
r = P.rank()
Q = matrix(RR, [[1, 2], [0.1*3, 0.6]])
s = Q.rank()
d = Q.det()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/13-gauss-5.json","config":{"titulo":"Rank 1 or rank 2","etiqueta":"QQ versus RR","idea":"In QQ, the rank is 1. In RR, 0.1*3 isn't exactly 0.3 but 0.30000000000000004: the second row is no longer proportional to the first, and the rank is 2. The determinant, which should be 0, is −1.1·10⁻¹⁶.","columnas":["r","s","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `r` is `1`, exactly.
- `Q` **is printed** as if it were exact, with `0.300000000000000` and `0.600000000000000`. But internally 0.1·3 is 0.30000000000000004 (chapter 1), and 0.6 isn't exactly twice that.
- `s` is `2`: for Sage, the second row isn't proportional to the first.
- `d` is `-1.11022302462516e-16`: almost 0, but not 0.

With `RR`, Sage counts the pivots of the echelon form (in its code, `len(self.pivots())`), and a leftover of about 10⁻¹⁶ is a nonzero number: one more step. Julia, on the other hand, calculates the rank of a matrix of decimals with a different method (the singular value decomposition) and a **margin of tolerance**: for the same matrix, it gives 1. Neither of them is wrong; they are different decisions. With exact numbers, in `QQ`, the question has only one answer.
::::

:::{admonition} The same idea in three languages
:class: seealso
Solving the system in this chapter, its rank and the matrix from the In depth section (checked with Sage 10.8, SymPy 1.14 and Julia 1.13):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| Solving | `A.solve_right(b)` gives `(1, 2, 3)` | `A.solve(b)` gives `Matrix([[1], [2], [3]])` | `A \ b` gives `[1.0, 2.0, 3.0]`; with `Rational{Int}.(A) \ b`, `[1, 2, 3]` |
| Echelon form | `A.augment(b).rref()` | `A.row_join(b).rref()` | not built in |
| No solution | `ValueError: matrix equation has no solutions` | `NonInvertibleMatrixError` | `SingularException` |
| Rank of `[1 2]` / `[0.1*3 0.6]` | `2` | `2` | `1` (with tolerance) |

By default Julia works with decimals: `A \ b` gives `1.0`, not `1`. For exact calculations you have to convert the matrix to fractions (`Rational`). SymPy and Julia refuse to solve a square system with determinant 0, even if it has infinitely many solutions; Sage, with `solve_right`, returns one.
:::

## Connections

- `solve` from chapter 10 and `solve_right` solve the same systems: `solve` gives equations with parameters like `r1`; `solve_right` gives one vector, and you get the kernel separately.
- The lists of lists are the lists from chapter 2, one inside another; `F[i][j]` is row *i*, column *j*.
- The exact fractions in `QQ` from chapter 1 keep the rank from lying the way it does in the In depth section.
- The kernel `right_kernel` is a vector space, like the solutions of the spring equation in chapter 11: all the solutions of *B*·*x* = 0 are multiples of *k*.

## What is still missing

The determinant of *A* was 7, and the determinant of *B* is 0. When the determinant is 0, the system doesn't have a unique solution; when it isn't zero, the system does have one, and there is a matrix *A*⁻¹ that solves it in one stroke: *x* = *A*⁻¹·*b*. What is the determinant, where does it come from, and how do you calculate the inverse? That is chapter 14, **Determinants and inverses**.

## Exercises

1. **Two by two.** Solve *x* + 2*y* = 5, 3*x* − *y* = 1 with `solve_right`.

2. **A famous rank.** What does `matrix(QQ, [[1, 2, 3], [4, 5, 6], [7, 8, 9]]).rank()` give? How are the rows related?

3. **Echelon form.** What does `matrix(QQ, [[2, 4, 6], [1, 3, 5]]).rref()` give?

4. **Equal rows.** What is the rank of `matrix(QQ, [[1, 1], [1, 1]])`?

5. **In GF(2).** What does `matrix(GF(2), [[1, 1], [0, 1]]).solve_right(vector(GF(2), [1, 1]))` give? Check it by hand, remembering that in GF(2), 1 + 1 = 0.

6. **Trace by hand.** In the program from section 1, change row 1 to `[3, 1, 2, 11]`. What does the first pass print?

::::{div}
:class: afondo
7. **Lucky decimals.** What does `matrix(RR, [[1, 2], [3/10, 6/10]]).rank()` give? Why isn't it 2, like the rank in section 5?

8. **The infinitely many solutions with `solve`.** With `var('y z')`, what does `solve([x + y + z == 3, x - y + 2*z == 2, 2*x + 3*z == 5], x, y, z)` give? Which value of `r1` gives the solution `p` from section 4?
::::

## Answers

1. `matrix(QQ, [[1, 2], [3, -1]]).solve_right(vector(QQ, [5, 1]))` gives `(1, 2)`: *x* = 1, *y* = 2.
2. `2`. The middle row is the average of the other two: (1, 2, 3) + (7, 8, 9) = 2·(4, 5, 6). Only two rows contribute steps.
3. `[ 1  0 -1]` / `[ 0  1  2]`.
4. `1`: the second row is equal to the first, and subtracting them leaves a row of zeros.
5. `(0, 1)`. With *x* = 0 and *y* = 1: the first equation, *x* + *y* = 1, is satisfied, and so is the second, *y* = 1.
6. `1 3 [0, -2, -1, -7]`: `m` = 3/1 = 3, and [3, 1, 2, 11] − 3·[1, 1, 1, 6] = [0, −2, −1, −7].

::::{div}
:class: afondo
7. `1`. Turning 3/10 into `RR` gives the nearest binary fraction, and turning 6/10 gives **exactly** twice that (multiplying by 2 in binary means moving the point, with no rounding). The row is still proportional. In section 5, 0.1·3 is rounded **twice** (once when 0.1 is stored and again when it's multiplied), and the result is no longer half of 0.6. `RR(3/10)*2 == RR(6/10)` gives `True`.
8. `[[x == -3/2*r1 + 5/2, y == 1/2*r1 + 1/2, z == r1]]`. With `r1` = 0 you get (5/2, 1/2, 0), which is `p`. `solve` writes the infinitely many solutions with a parameter; `solve_right` gives one of them, and you get the kernel separately.
::::
