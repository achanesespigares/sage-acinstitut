---
title: An exercise maker with clean solutions
subtitle: A guided project, step by step. Exercises built backward, from the solution, and checked by Sage
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## The project

In chapter 26, the challenges you did by hand had clean numbers: *n* = 187, φ = 160, *d* = 23. It wasn't luck: the numbers were chosen by working backward from the solution.

We're going to build an **exercise maker** that works like that. By the end:

- `sheet(2026r, 4)` prints four different quadratic equations, with integer roots and no trivial cases, and the solutions **separately, at the end**;
- another seed gives another sheet, and the same seed always gives the same one;
- Sage checks each exercise, and a file with doctests checks the maker.

Almost everything you need is already in the book:

- Python's `random` module, which makes its first appearance here, and the preparser's `r` suffix, from chapter 2;
- determinants and inverses, from chapter 14; `solve`, from chapter 10; and `integrate`, from chapter 8;
- doctests, from chapter 25.

## The idea

- You make an exercise **backward**: first the solution, then the question. If the roots are 2 and 3, the equation is (*x* − 2)(*x* − 3) = *x*² − 5*x* + 6 = 0.
- To get a different exercise each time, you choose the solutions **at random**. But with a fixed **seed**, randomness repeats itself: the same seed always gives the same exercises, and the teacher can recreate any student's sheet.
- Not every random result is a good exercise: a double root, a root of 0 or a coefficient of 0 makes it trivial. The maker **filters**.
- Sage **checks** everything the maker produces by actually solving it.

## Step 1 · Equations with integer roots

**Goal:** make equations *a*·*x*² + *b*·*x* + *c* = 0 from their roots.

If the roots are *r*₁ and *r*₂, the equation is *a*(*x* − *r*₁)(*x* − *r*₂) = 0, that is, *b* = −*a*(*r*₁ + *r*₂) and *c* = *a*·*r*₁·*r*₂.

:::{tip} Predict
If the roots are integers, what is special about the discriminant *b*² − 4*ac*?
:::

```{code-cell} sage
import random
random.seed(2026r)
def equation(a, r1, r2):
    return (a, -a*(r1 + r2), a*r1*r2)
for k in [1..4]:
    a = random.choice([1, 2, 3])
    r1 = random.randint(-6, 6)
    r2 = random.randint(-6, 6)
    a, b, c = equation(a, r1, r2)
    print(a, b, c, '|', r1, r2, '|', b^2 - 4*a*c)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/27-exercise-maker-1.json","config":{"titulo":"From the roots to the equation","etiqueta":"random.seed · randint · backward","idea":"Each time around, the loop chooses a, r1 and r2 at random and prints the coefficients. The discriminant is always a perfect square: 9, 729, 0, 324. But the third equation has a double root and the fourth has a root of 0: the maker does not filter yet.","columnas":["k","a","r1","r2","b","c"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `random.seed(2026r)` sets the seed. If you leave out the `r`, the preparser turns `2026` into a Sage integer, and `random.seed` gives `TypeError: The only supported seed types are: None, int, float, str, bytes, and bytearray.` The `r` from chapter 2 leaves it as a Python `int`.
- The four equations are (1, −1, −2), (3, 3, −60), (1, −6, 9) and (3, −18, 0).
- The discriminants are `9`, `729`, `0` and `324`: 3², 27², 0² and 18². The discriminant is always a perfect square, because *b*² − 4*ac* = *a*²(*r*₁ − *r*₂)².
- The third one has the double root 3, and the fourth has the root 0 and *c* = 0. They're valid, but they aren't good exercises.

`randint` returns Python `int`s, but `choice` picks `a` from a list of Sage integers. That makes `b`, `c` and the discriminant Sage integers too: look at the labels of `b` and `c` in the viewer. All of this program runs in the lab.

**Check:** `random.seed(2026r)` and the same lines always give these four equations, here and in the lab in the browser.

## Step 2 · Systems with an integer solution

**Goal:** a system of three equations with solution (2, −1, 3) that you can solve by hand without fractions.

You choose the solution first, and the right-hand sides come from multiplying: *b* = *A*·*s*. So that you can use Cramer's rule or Gaussian elimination without fractions, you look for matrices with determinant ±1.

```{code-cell} sage
import random
random.seed(66r)
def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2] - A[1][2]*A[2][1])
            - A[0][1]*(A[1][0]*A[2][2] - A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1] - A[1][1]*A[2][0]))
tries = 0
d = 0
while d not in [1, -1]:
    A = [[random.randint(-3, 3) for j in range(3)] for i in range(3)]
    d = det3(A)
    tries = tries + 1
tries
A
d
s = [2, -1, 3]
b = [A[i][0]*s[0] + A[i][1]*s[1] + A[i][2]*s[2] for i in range(3)]
b
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/27-exercise-maker-2.json","config":{"titulo":"Looking for a determinant of ±1","etiqueta":"while · det3 · b = A·s","idea":"The loop tries random matrices with entries from −3 to 3 until the determinant is 1 or −1. Here it succeeds on the third try. Then, b comes from multiplying A by the chosen solution.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `det3` expands the 3 × 3 determinant along the first row, written with lists.
- The `while` loop tries random matrices until the determinant is 1 or −1. `tries` prints `3`.
- `A` is `[[1, -2, 3], [2, -3, 2], [-1, 2, -2]]`, with determinant `1`.
- `b` is `[13, 13, -10]`. The system is *x* − 2*y* + 3*z* = 13, 2*x* − 3*y* + 2*z* = 13, −*x* + 2*y* − 2*z* = −10, and its solution is (2, −1, 3) by construction.

All of this program runs in the lab too.

## Step 3 · Let Sage check it

**Goal:** use Sage to solve the system we made, and see another way to make matrices with determinant ±1.

```{code-cell} sage
A = matrix(ZZ, [[1, -2, 3], [2, -3, 2], [-1, 2, -2]])
b = vector(ZZ, [13, 13, -10])
A.det()
A.solve_right(b)
B = A.inverse()
B
parent(B)
set_random_seed(2026)
U = random_matrix(ZZ, 3, algorithm='unimodular', upper_bound=4)
U
U.det()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/27-exercise-maker-3.json","config":{"titulo":"The check","etiqueta":"det · solve_right · inverse · unimodular","idea":"Sage confirms the determinant 1 and the solution (2, −1, 3). The inverse has integer entries, even though it lives in QQ. And random_matrix with algorithm='unimodular' makes matrices with determinant 1 directly.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `A.det()` prints `1` and `A.solve_right(b)` prints `(2, -1, 3)`: what we chose.
- `B = A.inverse()` is `[2 2 5; 2 1 4; 1 0 1]`, and all its entries are integers, because the determinant is 1. But `parent(B)` says `Full MatrixSpace of 3 by 3 dense matrices over Rational Field`: the inverse of a matrix over ZZ always lives in QQ, as in chapter 14.
- `random_matrix(ZZ, 3, algorithm='unimodular', upper_bound=4)` makes a matrix with determinant 1 without any trial and error. With `set_random_seed(2026)` you always get `[1 -1 -1; 1 0 -3; -1 3 -2]`, and `U.det()` prints `1`.

Matrices and `random_matrix` aren't in the lab: try it with **Real Sage**.

## Step 4 · Areas that are whole numbers

**Goal:** a parabola that encloses a whole-number area with the *x*-axis.

The area between *y* = *a*(*x* − *r*₁)(*x* − *r*₂) and the axis, from *r*₁ to *r*₂, is |*a*|·*d*³/6, with *d* = *r*₂ − *r*₁. For it to be a whole number, *a*·*d*³ has to be a multiple of 6.

```{code-cell} sage
import random
random.seed(10r)
a = random.randint(1, 3)
d = random.randint(1, 4)
tries = 1
while a*d^3 % 6 != 0:
    a = random.randint(1, 3)
    d = random.randint(1, 4)
    tries = tries + 1
r1 = random.randint(-4, 2)
r2 = r1 + d
area = a*d^3 // 6
area
integrate(a*(x - r1)*(x - r2), x, r1, r2)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/27-exercise-maker-4.json","config":{"titulo":"Looking for a whole-number area","etiqueta":"a·d³ a multiple of 6 · integrate","idea":"The loop tries a and d at random until a·d³ is a multiple of 6: on the fifth try it gets a = 2 and d = 3, and the area is 2·27/6 = 9. integrate gives −9, because between the roots the parabola is below the axis.","columnas":["tries","a","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- The loop discards (*a*, *d*) until *a*·*d*³ is a multiple of 6: it succeeds on the fifth try, with *a* = 2 and *d* = 3.
- With *r*₁ = 1 and *r*₂ = 4, the parabola is *y* = 2(*x* − 1)(*x* − 4) = 2*x*² − 10*x* + 8, and `area` prints `9`.
- `integrate(a*(x - r1)*(x - r2), x, r1, r2)` prints `-9`, and **Maxima** calculates it. The minus sign means that, between the roots, the parabola is below the axis: the area is 9.

Up to `area`, the program runs in the lab; `integrate` and the symbolic `x` don't.

## Step 5 · The sheet, with a separate answer key

**Goal:** a sheet of equations with no trivial or repeated cases, and with the solutions at the end.

```{code-cell} sage
import random
def with_sign(k, letter=''):
    sign = '+' if k > 0 else '-'
    k = abs(k)
    if k == 1 and letter:
        return f'{sign} {letter}'
    return f'{sign} {k}{letter}'
def sheet(seed, how_many):
    random.seed(seed)
    problems = []
    solutions = []
    while len(problems) < how_many:
        r1 = random.randint(-6, 6)
        r2 = random.randint(-6, 6)
        if r1 >= r2 or r1*r2 == 0 or r1 + r2 == 0:
            continue
        e = f'x^2 {with_sign(-(r1 + r2), "x")} {with_sign(r1*r2)} = 0'
        if e in problems:
            continue
        problems.append(e)
        solutions.append(f'x = {r1}, x = {r2}')
    for k in range(how_many):
        print(f'{k + 1}. {problems[k]}')
    print('Solutions')
    for k in range(how_many):
        print(f'{k + 1}. {solutions[k]}')
sheet(2026r, 4)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/27-exercise-maker-5.json","config":{"titulo":"A whole sheet","etiqueta":"filters · continue · solutions at the end","idea":"sheet discards double roots, the root 0, opposite roots (they would give b = 0) and equations it has already written. It stores problems and solutions separately, and prints the solutions at the end.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `with_sign` writes each coefficient with its sign: `+ 6x`, `- 11x`, `+ x` and not `+ 1x`.
- The first `continue` discards *r*₁ ≥ *r*₂ (a double root, or the same pair in another order), *r*₁·*r*₂ = 0 (a root of 0) and *r*₁ + *r*₂ = 0 (it would give *b* = 0).
- The second `continue` discards an equation that is already on the sheet.
- The problems and the solutions go in two lists, and the solutions are printed at the end:

```text
1. x^2 + 6x + 5 = 0
2. x^2 - 11x + 30 = 0
3. x^2 + 7x + 10 = 0
4. x^2 + 4x - 5 = 0
Solutions
1. x = -5, x = -1
2. x = 5, x = 6
3. x = -5, x = -2
4. x = -5, x = 1
```

All of this program runs in the lab.

**Check:** `sheet(2026r, 4)` always gives this sheet. With another seed, you get another one.

## Step 6 · Packaging the maker

**Goal:** save the functions in a file, with examples that check themselves.

```python
def equation(a, r1, r2):
    r"""
    The coefficients of a quadratic equation with roots ``r1`` and ``r2``.

    EXAMPLES::

        sage: equation(1, 2, 3)
        (1, -5, 6)
        sage: a, b, c = equation(2, -1, 4)
        sage: b^2 - 4*a*c
        100
        sage: solve(a*x^2 + b*x + c == 0, x)
        [x == 4, x == -1]
    """
    return (a, -a*(r1 + r2), a*r1*r2)


def with_sign(k, letter=''):
    r"""
    EXAMPLES::

        sage: with_sign(5, 'x'), with_sign(-1, 'x'), with_sign(-3)
        ('+ 5x', '- x', '- 3')
    """
    sign = '+' if k > 0 else '-'
    k = abs(k)
    if k == 1 and letter:
        return f'{sign} {letter}'
    return f'{sign} {k}{letter}'


def area(a, r1, r2):
    r"""
    The area between the parabola `y = a(x - r1)(x - r2)` and the x-axis.

    EXAMPLES::

        sage: area(2, 1, 4)
        9
        sage: bool(area(2, 1, 4) == abs(integrate(2*(x - 1)*(x - 4), x, 1, 4)))
        True
    """
    return abs(a)*(r2 - r1)**3/6
```

With the file saved as `maker.py`, `sage -t maker.py` prints `[7 tests, …]` and `All tests passed!`. But not the first time: the doctests found two mistakes in the first draft, and both are worth a look.

- **The `^` inside the file.** The first version of `area` said `(r2 - r1)^3/6`. The examples are preparsed, but the code in a `.py` file isn't: there, `^` is Python's *exclusive or*, and `area(2, 1, 4)` gave a `TypeError`. Inside a file you have to write `**`.
- **Comparing with a symbolic expression.** The example `area(2, 1, 4) == abs(integrate(...))` expected `True` and got `9 == 9`: with a symbolic expression, `==` builds an equation, as in chapter 3. With `bool(...)` it turns into `True` or `False`.

**Check:** whenever you change the maker, `sage -t maker.py` tells you in a second whether it still works properly.

::::{div}
:class: afondo
## In depth · Twelve equations, twelve checks

**Goal:** get Sage to solve each equation we make and compare the results with the chosen roots.

```{code-cell} sage
import random
random.seed(1r)
correct = 0
for k in range(12):
    r1 = random.randint(-9, 0)
    r2 = random.randint(1, 9)
    sol = solve(x^2 - (r1 + r2)*x + r1*r2 == 0, x)
    roots = sorted([s.rhs() for s in sol])
    if roots == [r1, r2]:
        correct = correct + 1
correct
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/27-exercise-maker-6.json","config":{"titulo":"Verified with Sage","etiqueta":"solve · rhs · sorted · counting matches","idea":"For each equation we make, solve finds the solutions with Maxima, rhs gets each root and sorted puts them in order. If they match the chosen ones, correct goes up by one: you get 12 out of 12.","columnas":["k","r1","r2","roots","correct"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- Each time around, the loop chooses one root that is negative or 0 and another that is positive, and makes *x*² − (*r*₁ + *r*₂)*x* + *r*₁*r*₂ = 0.
- `solve` solves it, with **Maxima**, and `[s.rhs() for s in sol]` gets the roots, as in chapter 10.
- `sorted` puts them in order, because `solve` doesn't promise any order.
- `correct` prints `12`: all twelve equations have exactly the chosen roots.

This is what the chapter is about. The maker builds backward, and Sage solves forward, by an independent route. If the two agree, the exercise is right, and you don't have to check it by hand.
::::

:::{admonition} In the classroom
:class: tip
A different sheet for each student, with the same difficulty:

1. Each student gets the sheet for their seed: their number on the class list. `sheet(7r, 6)` is the one for student 7.
2. The teacher doesn't store the solutions: if a student asks, the teacher runs `sheet` again with that student's seed and has the answer key.
3. Since all the sheets come from the same maker, they all ask for the same thing: two different integer roots, with no zeros, and with *b* and *c* different from 0.

There's no point in copying from a classmate: their numbers are different.
:::

:::{admonition} The same idea in three languages
:class: seealso
Seeded randomness and checking (checked with Sage 10.8, Python 3.13 with SymPy 1.14 and Julia 1.13 with Nemo):

| | Sage | Python | Julia |
|---|---|---|---|
| Setting the seed | `random.seed(2026r)` (with the `r`) or `set_random_seed(2026)` | `random.seed(2026)` | `Random.seed!(2026)` |
| First numbers (`choice([1, 2, 3])` and two from −6 to 6) | `1`, `-1`, `2` | `1`, `-1`, `2`: it's the same `random` | `2`, `-3`, `1` |
| Roots of *x*² − *x* − 2 | `solve(x^2 - x - 2 == 0, x)` gives `[x == 2, x == -1]` | `sympy.solve(x**2 - x - 2, x)` gives `[-1, 2]` | `roots(x^2 - x - 2)` (Nemo) gives `[2, -1]` |
| Random matrix with determinant 1 | `random_matrix(ZZ, 3, algorithm='unimodular')` | by hand, by trial and error | by hand, by trial and error |

**Trap:** the same seed doesn't give the same numbers in different languages. Sage and Python share the `random` module, and they match; Julia has its own generator. A sheet made in one language can only be made again in that same language.
:::

## Connections

- In chapter 2, `7r` left a number as a Python `int`. Here `random.seed` needs it.
- In chapter 14, the inverse of a matrix over ZZ lived in QQ. It does here too, even though all its entries are integers.
- In chapter 3, `==` between symbolic expressions built an equation, and `bool` decided it. Here a doctest reminded us of that.
- In chapter 25, Python's `^` was the *exclusive or*. Here a doctest caught it.
- In chapter 26, the numbers in the challenges were chosen by working backward. Here we've built the machine that does it.

## The end of the book

This is the last chapter. You've seen Sage from the outside, as a calculator that knows mathematics, and from the inside: parents, coercion, the programs that do the calculations, doctests and Cython. And you've used it to build two complete projects.

One thing is still missing, the deepest one. Sage checks: twelve equations out of twelve, seven doctests out of seven. But checking many cases isn't **proving** that something holds for all of them. The maker says that the discriminant is always a perfect square, and we've seen it in four examples and justified it in one line. Can a computer check that argument, step by step, without taking anyone's word for it? That is the job of Lean 4, and of the book about it in this collection, *Mirar y ver · how your code thinks*.

## Challenges

1. **Backward.** What does `equation(1, 3, -7)` print?

2. **Fractional roots.** What does `equation(2, 1/2, 3)` print? What roots does that equation have?

3. **The discriminant.** Why is *b*² − 4*ac* always a perfect square? Check it with *a* = 3, *r*₁ = 4 and *r*₂ = −5.

4. **A hidden bug.** What does `with_sign(0)` print? Why does `sheet` never call it with 0?

5. **Another solution.** With the matrix *A* from step 2, what right-hand sides do you need for the solution to be (1, 1, 1)?

6. **Another area.** What area do *y* = 3(*x* + 1)(*x* − 1) and the *x*-axis enclose?

::::{div}
:class: afondo
7. **How many equations?** With roots from −6 to 6 and the filters from step 5, how many different equations can `sheet` make?

8. **Integer inverses.** If the determinant of a matrix of integers is 1 or −1, why are all the entries of its inverse integers?
::::

## Answers

1. `(1, 4, -21)`: *x*² + 4*x* − 21 = (*x* − 3)(*x* + 7).
2. `(2, -7, 3)`: 2*x*² − 7*x* + 3 = 0, with roots 1/2 and 3. With *a* equal to the denominator, fractional roots give integer coefficients.
3. Because *b*² − 4*ac* = *a*²(*r*₁ + *r*₂)² − 4*a*²*r*₁*r*₂ = *a*²(*r*₁ − *r*₂)². With *a* = 3, 4 and −5: 9 · 81 = 729 = 27².
4. `'- 0'`: since 0 isn't greater than 0, you get the minus sign. `sheet` discards *r*₁·*r*₂ = 0 and *r*₁ + *r*₂ = 0, so *b* and *c* are never 0.
5. The sum of each row: `[2, 1, -1]`.
6. With *a* = 3 and *d* = 2: 3 · 8/6 = 4.

::::{div}
:class: afondo
7. There are 12 possible roots (from −6 to 6, without 0), which form C(12, 2) = 66 pairs with *r*₁ < *r*₂. Taking away the 6 opposite pairs (−6 and 6, …, −1 and 1), **60** are left. Each pair gives a different equation, because *b* and *c* determine the roots.
8. The inverse is the adjugate matrix divided by the determinant. The entries of the adjugate are determinants of submatrices of integers, up to sign, so they're integers. If the determinant is ±1, dividing doesn't produce fractions.
::::
