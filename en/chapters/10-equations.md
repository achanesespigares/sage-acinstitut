---
title: Equations and systems
subtitle: Exact solutions when they exist, and numbers when they don't
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

*x*² − 2 = 0 has two solutions, √2 and −√2. A quadratic equation can always be solved with the formula you learn in high school. For cubic and quartic equations there are formulas too, much longer ones.

For the fifth-degree equation *x*⁵ − *x* − 1 = 0 there is no formula. It isn't that nobody has found it: two centuries ago, Abel and Galois proved that there can't be a general formula with radicals. And yet the equation has a solution, near 1.17, that can be calculated with as many digits as you like.

## The question

When does Sage give the exact solution of an equation, and what does it do when it can't? How do you solve a system of several equations?

## The idea

Sage has two tools, and it helps to know which one to use in each case:

- **`solve`** looks for the **exact** solutions: √2, *i*, π/6… It asks **Maxima**, as with integrals and limits. It also solves systems of equations.
- **`find_root`** looks for a **numerical** solution inside an interval, with about 16 digits. It asks **SciPy**, Python's scientific library.

Before we use them, the chapter begins with the simplest idea for finding a root: splitting an interval in half over and over.

## Building it

### 1 · Bisection: splitting in half

*f*(*t*) = *t*² − 2 is −1 at *t* = 1 and 2 at *t* = 2. It changes sign, so there is a root between 1 and 2. We look at the midpoint *m*: if *f*(*m*) is positive, the root is to its left and *m* becomes the right end, `b`; if not, it becomes the left end, `a`.

:::{tip} Predict
Each step splits the interval in half. After 6 steps, how long is the interval [`a`, `b`]?
:::

```{code-cell} sage
def f(t):
    return t^2 - 2

a = 1
b = 2
for k in [1..6]:
    m = (a + b)/2
    if f(m) > 0:
        b = m
    else:
        a = m
    print(k, a, b)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/10-equations-1.json","config":{"titulo":"Cornering the root","etiqueta":"bisection · fractions","idea":"On each pass, the if decides which half to keep: the root is always between a and b. After 6 passes, the interval goes from 45/32 to 91/64, and it is 1/64 long. √2 ≈ 1.4142 is inside.","columnas":["k","m","a","b"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- On the first pass, *m* = 3/2 and *f*(3/2) = 1/4 > 0: the root is to the left and `b` becomes `3/2`.
- On the second, *m* = 5/4 and *f*(5/4) = −7/16 < 0: the root is to the right and `a` becomes `5/4`.
- After 6 passes, `a` is `45/32` = 1.40625 and `b` is `91/64` = 1.421875. The interval is 1/2⁶ = 1/64 long, and √2 = 1.41421… is inside.

Each pass gains one bit, and ten passes gain about three decimal digits (2¹⁰ = 1024). It's slow, but it never fails: if the function is continuous and changes sign, the root can't escape. With fractions, everything is exact: the lab runs all of this program in the browser.

### 2 · `solve`: the exact solutions

`solve(equation, x)` returns a list with the solutions. Each solution is an **equation** `x == value`, and `rhs()` (short for *right-hand side*) gets the value.

```{code-cell} sage
s = solve(x^2 - 2 == 0, x)
r = s[1].rhs()
c = solve(x^2 + 1 == 0, x)
t = solve(x^3 - 6*x^2 + 11*x - 6 == 0, x)
m = solve(x^2 - 2*x + 1 == 0, x, multiplicities=True)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/10-equations-2.json","config":{"titulo":"Exact solutions","etiqueta":"solve · rhs","idea":"solve returns equations x == value, not numbers. It looks for the solutions among the complex numbers: x² + 1 = 0 has two, −i and i. With multiplicities=True it also says how many times each solution counts.","columnas":["r","t","m"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `s` is `[x == -sqrt(2), x == sqrt(2)]`: a list of two equations.
- `r` is `sqrt(2)`: `s[1]` is the second equation, and `rhs()` gets its right-hand side. It's an expression in the symbolic ring, `SR`, and you can go on using it: `r^2` gives `2`.
- `c` is `[x == -I, x == I]`. `solve` looks for the solutions among the **complex numbers**, and `I` is the imaginary unit *i*, with *i*² = −1.
- `t` is `[x == 1, x == 2, x == 3]`: the cubic is (*x* − 1)(*x* − 2)(*x* − 3).
- `m` is `([x == 1], [2])`: *x*² − 2*x* + 1 = (*x* − 1)², and 1 is a **double** solution.

On every line with `solve`, the **Who does the calculation** box says Maxima. `solve` also accepts an expression without `== 0`: `solve(x^2 - 2, x)` gives the same as `s`.

### 3 · Systems of equations

A system is written as a **list** of equations, followed by the unknowns. *x* already exists; *y* has to be created with `var`.

```{code-cell} sage
var('y')
s = solve([x + y == 5, x - y == 1], x, y)
d = solve([x + y == 5, x - y == 1], x, y, solution_dict=True)
p = d[0][x]
c = solve([x^2 + y^2 == 1, y == x], x, y)
v = solve([x + y == 1, 2*x + 2*y == 3], x, y)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/10-equations-3.json","config":{"titulo":"Several equations at once","etiqueta":"solve · systems · solution_dict","idea":"A system gives a list of solutions, and each solution is another list, one equation per unknown. With solution_dict=True, each solution is a dictionary, and you get the value with d[0][x]. A system with no solution gives the empty list.","columnas":["d","p","v"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `s` is `[[x == 3, y == 2]]`: a single solution, which is a list with one equation per unknown.
- `d` is `[{x: 3, y: 2}]`: the same solution as a Python **dictionary**, which stores key → value pairs: here, each unknown with its value.
- `p` is `3`: `d[0]` is the first solution and `[x]` gets the value of *x*. Dictionaries are more convenient than `rhs()`.
- `c` is `[[x == -1/2*sqrt(2), y == -1/2*sqrt(2)], [x == 1/2*sqrt(2), y == 1/2*sqrt(2)]]`: the line *y* = *x* crosses the circle at two points.
- `v` is `[]`. The lines *x* + *y* = 1 and 2*x* + 2*y* = 3 are parallel: they don't cross, and the system has no solution.

### 4 · When there is no formula

Now let's go back to the equation from the beginning, *x*⁵ − *x* − 1 = 0.

:::{tip} Predict
What will `solve` do with a fifth-degree equation that can't be solved with radicals?
:::

```{code-cell} sage
s = solve(x^5 - x - 1 == 0, x)
r = find_root(x^5 - x - 1, 1, 2)
v = r^5 - r - 1
plot(x^5 - x - 1, (x, 0, 1.5)) + point((r, 0), color='red', size=40)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/10-equations-4.json","config":{"titulo":"No formula, but there is a number","etiqueta":"solve · find_root","idea":"solve doesn't give an error: it returns the equation as it was, unsolved. find_root looks for the root between 1 and 2 with SciPy and gives a Python float. When you substitute it, you don't get exactly 0, but something on the order of 10⁻¹².","columnas":["r","v"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `s` is `[0 == x^5 - x - 1]`. It isn't an error: it's the equation, returned as it was. It's Maxima's way of saying that it doesn't know how to solve it. You have to look at the result, because there is no other warning.
- `r` is `1.1673039782615173`. SciPy appears in the **Who does the calculation** box: internally, `find_root` uses `scipy.optimize.brentq`, **Brent's method**, which combines the bisection from section 1 with tricks to go faster.
- The label of `r` is `float`, in gray: it's a Python decimal, not a Sage `RR` number. `find_root` works with the machine's precision, about 16 digits, and you can't ask it for more.
- `v` is `8.169021015191902e-13`: substituting `r` in the equation doesn't give 0, but a bit less than one trillionth. That small error is the price of working with decimals.
- In the picture, the curve crosses the axis at the red point. Between 0 and 1 it never reaches the axis, and for negative *x*, which the picture doesn't show, it doesn't either: that is the only real root.

To use `find_root` you have to give it an interval where the function changes sign. Plotting the function first is the easiest way to find one.

::::{div}
:class: afondo
### 5 · `solve` misses solutions

sin *x* = 1/2 has infinitely many solutions: π/6, 5π/6, and all the others you get by adding full turns to them: 2π, 4π…

```{code-cell} sage
s = solve(sin(x) == 1/2, x)
r = find_root(sin(x) - 1/2, 2, 3)
a = n(5*pi/6)
c = sin(5*pi/6)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/10-equations-5.json","config":{"titulo":"One solution out of infinitely many","etiqueta":"solve · trigonometric equations","idea":"solve gives only π/6. find_root, looking between 2 and 3, finds 2.6179…, which is 5π/6: it is a solution too, and solve didn't give it.","columnas":["s","r","a","c"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `s` is `[x == 1/6*pi]`. A single solution, with no warning that there are more.
- `r` is `2.6179938779914944`, and `a` is `2.61799387799149`: the root that `find_root` finds between 2 and 3 is 5π/6.
- `c` is `1/2`, exactly: 5π/6 is a solution, and `solve` didn't give it.

Maxima solves sin *x* = 1/2 with the inverse function, the arcsine, and the arcsine only gives one angle. With `to_poly_solve='force'`, Sage asks Maxima for a more complete method, which gives both families: `5/6*pi + 2*pi*z…` and `1/6*pi + 2*pi*z…`. The *z* followed by a number is a new variable that stands for **any integer**, and its number changes every time. SymPy, on the other hand, gives the two solutions in the first turn, π/6 and 5π/6, without being asked.

The lesson: the result of `solve` isn't necessarily the complete list of solutions. With periodic functions, or with equations that mix different kinds of functions, you have to check, for example with a plot.
::::

:::{admonition} The same idea in three languages
:class: seealso
Solving *x*² − 2 = 0, a system, the quintic and sin *x* = 1/2 (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with Symbolics 7.49, Nemo 0.57 and Roots 3.0):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| *x*² − 2 = 0 | `solve(x^2 - 2 == 0, x)` gives `[x == -sqrt(2), x == sqrt(2)]` | `solve(x**2 - 2, x)` gives `[-sqrt(2), sqrt(2)]` | `symbolic_solve(x^2 - 2, x)` gives `[√(2), -√(2)]` |
| System | `solve([x + y == 5, x - y == 1], x, y)` gives `[[x == 3, y == 2]]` | `solve([x + y - 5, x - y - 1], [x, y])` gives `{x: 3, y: 2}` | `[1 1; 1 -1] \ [5, 1]` gives `[3.0, 2.0]` |
| *x*⁵ − *x* − 1 = 0 | `solve` returns it unsolved; `find_root(…, 1, 2)` gives `1.1673039782615173` | `solve` gives five `CRootOf(…)`; `nsolve(…, x, 1.5)` gives `1.16730397826142` | `symbolic_solve` gives `roots_of(…)`; `find_zero(…, (1, 2))` gives `1.1673039782614187` |
| sin *x* = 1/2 | `[x == 1/6*pi]` | `[pi/6, 5*pi/6]` | — |

All three tools recognize that the quintic has no formula, each in its own way: Sage returns the equation, SymPy names the roots without calculating them (`CRootOf`) and Symbolics writes `roots_of`. The numerical values match in the first 12 decimal digits and differ at the end: each program stops when the root is “close enough”. Julia solves the linear system with a matrix and the backslash `\`; matrices are Part III of the book.
:::

## Connections

- Bisection is a `for` loop, like those in chapter 6, with an `if` inside, like the one in chapter 4. A change of sign guarantees a root: that is Bolzano's theorem (a case of the intermediate value theorem), a consequence of the continuity in chapter 6.
- `solve` works with the symbolic ring `SR` from chapter 3, and its solutions are expressions you can go on calculating with.
- `find_root` with *f*′ instead of *f* finds the maximums and minimums of chapter 7, where the derivative is zero.
- Linear systems come back in Part III, written with matrices: chapter 13 solves them step by step with Gaussian elimination.

## What is still missing

`solve` solves equations where the unknown is a number. What if the unknown is a **function**? The equation *y*′ = *y* asks for a function that is equal to its own derivative, and the answer is *y* = *C*·e^*x*. Solving equations like that is chapter 11, **Differential equations**, with `desolve`.

## Exercises

1. **Linear.** What does `solve(2*x + 3 == 7, x)` give?

2. **Quadratic.** What does `solve(x^2 - 5*x + 6 == 0, x)` give? In what order do the solutions come?

3. **Complex.** What does `solve(x^2 + x + 1 == 0, x)` give? What is the discriminant?

4. **Three unknowns.** With `var('y z')`, what does `solve([x + y + z == 6, x - y == 0, z == 2], x, y, z)` give?

5. **A fixed point.** What does `find_root(cos(x) - x, 0, 1)` give? What does that number mean?

6. **Trace by hand.** In the program from section 1, change `t^2 - 2` to `t^2 - 3` and `[1..6]` to `[1..3]`. What does it print?

::::{div}
:class: afondo
7. **Infinitely many solutions.** What does `solve([x + y == 1, 2*x + 2*y == 2], x, y)` give? What is the `r` that appears?

8. **When neither works.** What does `solve(cos(x) == x, x)` give? What about `find_root(x^2 + 1, -1, 1)`?
::::

## Answers

1. `[x == 2]`.
2. `[x == 3, x == 2]`: the larger one first. `solve` doesn't promise any order; if you need one, sort them afterward.
3. `[x == -1/2*I*sqrt(3) - 1/2, x == 1/2*I*sqrt(3) - 1/2]`. The discriminant is 1 − 4 = −3, negative: the two solutions are complex conjugates.
4. `[[x == 2, y == 2, z == 2]]`.
5. `0.7390851332151559`. It's the number that satisfies cos *x* = *x*: if you press the cosine key on a calculator (in radians) over and over, you end up at this number.
6. `1 3/2 2`, `2 3/2 7/4` and `3 13/8 7/4`. √3 ≈ 1.732 is between 13/8 = 1.625 and 7/4 = 1.75.

::::{div}
:class: afondo
7. `[[x == -r1 + 1, y == r1]]`. The two equations are the same line (the second is the first multiplied by 2), and all its points are solutions. `r1` is a **parameter**: a new variable that can be any number. Each value of `r1` gives a point on the line. The number after the `r` may change if you have already solved other systems.
8. `solve` gives `[x == cos(x)]`: it isolates the *x*, but the *x* is still on both sides. It isn't a solution, it's the equation rearranged. `find_root(x^2 + 1, -1, 1)` gives an error: `RuntimeError: f appears to have no zero on the interval`. *x*² + 1 has no real roots, and `find_root` only looks among the real numbers.
::::
