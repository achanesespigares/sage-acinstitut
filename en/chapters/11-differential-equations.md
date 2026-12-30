---
title: Differential equations
subtitle: When the unknown is a function
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

The bigger a population of bacteria is, the faster it grows: with twice as many bacteria, twice as many are born every minute. Written with derivatives, the growth rate *y*′ is proportional to the amount *y*. In the simplest case, *y*′ = *y*.

That is a **differential equation**: an equation in which the unknown isn't a number but a **function**, and in which its derivatives appear. Solving it means finding the function. Here we've known the answer since chapter 7: the derivative of e^*x* is e^*x*.

## The question

How do you solve a differential equation with Sage? And what can you do when the solution has no formula?

## The idea

As in chapter 10, there are two paths:

- **`desolve`** looks for the **exact** solution, a formula with constants. It asks **Maxima**.
- **`desolve_rk4`** calculates the **numerical** solution point by point, with the Runge–Kutta method. Maxima does this one too.

Before that, the chapter begins with the simplest numerical method, **Euler's**: moving forward in little steps, following the slope that the equation gives you.

## Building it

### 1 · Euler: moving forward in little steps

We know that *y*(0) = 1 and that the slope at each point is *y*′ = *y*. Euler's method takes a step of size *h* in the direction of that slope: the new value is *y* + *h*·*y*′. And it repeats.

:::{tip} Predict
With steps of 1/4, in 4 steps you reach *t* = 1. The exact solution there is *e* ≈ 2.718. Will Euler fall short or go too far?
:::

```{code-cell} sage
def f(t, y):
    return y

h = 1/4
t = 0
y = 1
for k in [1..4]:
    y = y + h*f(t, y)
    t = t + h
    print(k, t, y)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/11-differential-equations-1.json","config":{"titulo":"Following the slope","etiqueta":"Euler's method · fractions","idea":"On each pass, y grows by a quarter of its value: it is multiplied by 5/4. After 4 passes it is (5/4)⁴ = 625/256 ≈ 2.44, below e ≈ 2.72.","columnas":["k","t","y"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- On the first pass, *y* goes from `1` to `1 + 1/4·1 = 5/4`.
- Each pass adds to *y* a quarter of its value, so *y* is multiplied by 5/4. After 4 passes, *y* is (5/4)⁴ = `625/256` = 2.44140625.
- Euler **falls short**. The curve *y* = e^*x* bends upward (it's concave up, ∪), and each step follows the tangent line, which stays below the curve.

With *n* steps of size 1/*n*, Euler gives (1 + 1/*n*)^*n*: the limit that defines *e*, from chapter 6. With 100 steps you get 2.7048. The error goes down, but slowly: it's almost halved each time the number of steps doubles. The program uses only fractions, and the lab runs all of it in the browser.

### 2 · `desolve`: the exact solution

To write the equation, you have to tell Sage that *y* is a **function** of *x*, not a number: that is what `function('y')(x)` does. After that, `diff(y, x)` is *y*′.

```{code-cell} sage
y = function('y')(x)
eq = diff(y, x) == y
g = desolve(eq, y)
s = desolve(eq, y, ics=[0, 1])
v = s(x=1)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/11-differential-equations-2.json","config":{"titulo":"All the solutions, and the one we want","etiqueta":"desolve · ics","idea":"Without an initial condition, desolve gives all the solutions at once, with a constant _C. With ics=[0, 1], that is, y(0) = 1, it picks one: e^x.","columnas":["g","s","v"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `y` is `y(x)`: a function of *x* with no formula yet, in the symbolic ring `SR`.
- `eq` is `diff(y(x), x) == y(x)`: the equation, with the derivative left unevaluated.
- `g` is `_C*e^x`. There are **infinitely many** solutions, one for each value of the constant `_C`: 2·e^*x*, −e^*x*, 0… They all satisfy *y*′ = *y*.
- `s` is `e^x`. `ics` (short for *initial conditions*) fixes *y*(0) = 1, and of all the solutions only the one that passes through that point is left.
- `v` is `e`: the exact value at *x* = 1, the one that Euler's method approximated as 2.44.

On the lines with `desolve`, the **Who does the calculation** box says Maxima. The constant is called `_C`, with an underscore, so that it doesn't clash with any of your variables.

### 3 · Second order: the spring

A mass hanging from a spring, with no friction, satisfies *y*″ = −*y*: the acceleration is opposite to the displacement. `diff(y, x, 2)` is the second derivative.

```{code-cell} sage
y = function('y')(x)
eq = diff(y, x, 2) + y == 0
g = desolve(eq, y)
s = desolve(eq, y, ics=[0, 1, 0])
plot(s, (x, 0, 4*pi))
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/11-differential-equations-3.json","config":{"titulo":"A spring that oscillates","etiqueta":"desolve · second order","idea":"The general solution of a second-order equation has two constants, _K1 and _K2, so you need two conditions: where the mass starts (y = 1) and with what velocity (y′ = 0). Here the solution is cos(x): the mass oscillates and never stops.","columnas":["g","s"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `g` is `_K2*cos(x) + _K1*sin(x)`: all the solutions are combinations of cosine and sine, with **two** constants.
- For a second-order equation, `ics` has three numbers: the point *x*₀ = 0, the value *y*(0) = 1 and the derivative *y*′(0) = 0. The mass is released from 1 with zero velocity.
- `s` is `cos(x)`. The picture shows two complete oscillations between 0 and 4π.

The general solution of an equation of order *n* has *n* constants, and you need *n* conditions to fix them.

### 4 · `desolve_rk4`: the numerical solution

Euler follows the slope at the beginning of each step. The **Runge–Kutta method of order 4** (RK4) looks at the slope at four points of the step and takes a weighted average. With the same step of 1/4, the difference is enormous.

```{code-cell} sage
y = function('y')(x)
p = desolve_rk4(diff(y, x) == y, y, ics=[0, 1], step=1/4, end_points=1)
u = p[-1][1]
d = u - n(e)
list_plot(p, plotjoined=True, marker='o') + plot(exp(x), (x, 0, 1), color='red')
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/11-differential-equations-4.json","config":{"titulo":"Four slopes per step","etiqueta":"desolve_rk4 · Runge–Kutta","idea":"desolve_rk4 returns a list of points [x, y]. With 4 steps of 1/4, it reaches 2.71821: it is 7 hundred-thousandths short of e. Euler, with the same steps, only got to 2.44.","columnas":["d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `p` is `[[0, 1], [0.25, 1.2840169270833333], [0.5, 1.648699469036526], [0.75, 2.1169580259162033], [1.0, 2.718209939201323]]`: a list of points [*x*, *y*].
- Maxima appears in the **Who does the calculation** box. The documentation of `desolve_rk4` confirms it: it's a wrapper around the `rk` command in Maxima's `dynamics` package.
- `u` is `2.718209939201323`, the last value. Its label is `SR`, not `RR`: the numbers that come from Maxima stay as Sage expressions.
- `d` is `-7.188925772227961e-05`, that is, −0.0000719: RK4 falls short by about 7 hundred-thousandths. Euler's error was 0.28, almost 4,000 times larger.
- In the picture, the RK4 points land right on the red curve e^*x*.

The error of RK4 goes down by a factor of almost **16** each time you halve the step (2⁴ = 16: hence the “order 4”; as you move on to steps of 1/8 and 1/16, the error goes 7·10⁻⁵ → 5·10⁻⁶ → 3·10⁻⁷). Euler's goes down by a factor of only about 2.

::::{div}
:class: afondo
### 5 · When there is no formula, or you can't solve for y

Not every differential equation has a solution in terms of known functions, and not every solution can be solved for *y*.

```{code-cell} sage
y = function('y')(x)
s = desolve(diff(y, x) == x/y, y)
q = desolve_rk4(diff(y, x) == x^2 + y^2, y, ics=[0, 0], step=1/4, end_points=1)
r = q[-1]
desolve(diff(y, x) == x^2 + y^2, y)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/11-differential-equations-5.json","config":{"titulo":"Implicit, numerical or nothing","etiqueta":"desolve · NotImplementedError","idea":"y′ = x/y has a solution, but desolve gives it without solving for y: an equation with y(x). It doesn't know how to solve y′ = x² + y²: it gives an error. desolve_rk4 can calculate it, point by point.","columnas":["s","r"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `s` is `1/2*y(x)^2 == 1/2*x^2 + _C`. It's an **implicit** solution: an equation that *y* satisfies, not solved for *y*. If you do solve it for *y*, you get *y* = ±√(*x*² + 2*C*): hyperbolas. You have to check whether the result contains `==`.
- `r` is `[1.0, 0.35028929428543765]`: RK4 calculates *y*(1) ≈ 0.350 for *y*′ = *x*² + *y*², *y*(0) = 0, without any formula. With steps of 0.1 you get 0.35023: the first three decimal digits no longer change.
- The last line gives an error: `NotImplementedError: Maxima was unable to solve this ODE. Consider to set option contrib_ode to True.` Maxima doesn't know how to solve this equation with its usual methods.

The error suggests `contrib_ode=True`, a wider set of methods in Maxima. With it, `desolve` does give a formula, but one of more than 200 characters, with Bessel functions (`bessel_J`), special functions that appear in physics. It's a **Riccati** equation, and its exact solution exists, but not in terms of high school functions.

Other programs don't have it easy either: SymPy 1.14 gives an internal error (`TypeError`) with this equation, and Symbolics, in Julia, returns `1 / (C₁*exp(0))`, a constant, which is **not** a solution (its derivative is 0, and *x*² + *y*² isn't). That is why you should always check: substitute the solution into the equation, or compare it with the numerical one.
::::

:::{admonition} The same idea in three languages
:class: seealso
Solving *y*′ = *y*, with and without an initial condition, *y*″ + *y* = 0 and the Riccati equation (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with Symbolics 7.49 and Nemo 0.57):

| | Sage | Python with SymPy | Julia with Symbolics |
|---|---|---|---|
| *y*′ = *y* | `desolve(diff(y, x) == y, y)` gives `_C*e^x` | `dsolve(y(x).diff(x) - y(x))` gives `Eq(y(x), C1*exp(x))` | `symbolic_solve_ode(Dx(y(x)) ~ y(x), y(x), x)` gives `C₁*exp(x)` |
| *y*(0) = 1 | `ics=[0, 1]` gives `e^x` | `ics={y(0): 1}` gives `Eq(y(x), exp(x))` | `symbolic_solve_ode` doesn't accept initial conditions |
| *y*″ + *y* = 0 | `_K2*cos(x) + _K1*sin(x)` | `Eq(y(x), C1*sin(x) + C2*cos(x))` | `C₁*cos(x)*exp(0) + C₂*exp(0)*sin(x)` |
| *y*′ = *x*² + *y*² | `NotImplementedError` (with `contrib_ode=True`, Bessel functions) | `TypeError` | `1 / (C₁*exp(0))`, which isn't a solution |

The three tools agree on linear equations with constant coefficients. Symbolics doesn't simplify `exp(0)` to 1, and it needs `using Nemo` to solve equations. With the Riccati equation, each one fails in its own way, and Julia's failure is the worst: it gives a wrong answer without any warning.
:::

## Connections

- *y*′ = 2*x* is simply an integral: `desolve` gives `x^2 + _C`, the antiderivative from chapter 8 with its constant.
- Euler's method with *n* steps gives (1 + 1/*n*)^*n*, the limit from chapter 6 that defines *e*.
- Euler follows the tangent line from chapter 7: that is why it falls short when the curve is concave up (∪).
- The solutions of *y*″ + *y* = 0 are combinations `_K1*sin(x) + _K2*cos(x)`: you can add them and multiply them by numbers, like vectors.

## What is still missing

Every solution of the spring equation is written with **two numbers**, *K*₁ and *K*₂. Choosing a solution means choosing a pair of numbers, like a point in the plane or an arrow. That structure, objects that can be added and multiplied by numbers, is a **vector space**, and it works just as well for arrows, polynomials or solutions of equations. Part III starts there: chapter 12, **Vectors and matrices**.

## Exercises

1. **Decay.** What does `desolve(diff(y, x) == -2*y, y, ics=[0, 3])` give? What happens to the solution as *x* grows?

2. **An integral in disguise.** What does `desolve(diff(y, x) == 2*x, y)` give?

3. **Free fall.** A stone thrown upward at 20 m/s, with *g* = 10 m/s², satisfies *y*″ = −10, *y*(0) = 0, *y*′(0) = 20. What does `desolve(diff(y, x, 2) == -10, y, ics=[0, 0, 20])` give? What maximum height does it reach?

4. **Two exponentials.** What does `desolve(diff(y, x, 2) - 3*diff(y, x) + 2*y == 0, y)` give?

5. **Another spring.** What does `desolve(diff(y, x, 2) + 4*y == 0, y, ics=[0, 0, 2])` give? What is the period of its oscillation?

6. **Trace by hand.** In the program from section 1, change `h = 1/4` to `h = 1/2` and `[1..4]` to `[1..2]`. What does it print?

::::{div}
:class: afondo
7. **Euler and *e*.** With *n* steps of 1/*n*, Euler gives (1 + 1/*n*)^*n*. What do `(9/8)^8` and `n((1 + 1/100)^100)` give? Where are they heading?

8. **The logistic equation.** A population with limited growth satisfies *y*′ = *y*(1 − *y*). What does `desolve(diff(y, x) == y*(1 - y), y)` give? Is it explicit or implicit?
::::

## Answers

1. `3*e^(-2*x)`. It starts at 3 and gets close to 0 without ever reaching it: it decays exponentially, like a radioactive material.
2. `x^2 + _C`. Solving *y*′ = 2*x* means looking for an antiderivative of 2*x*: `integrate(2*x, x)` gives `x^2`, and `desolve` adds the constant.
3. `-5*x^2 + 20*x`. The height is greatest when the velocity is zero: *y*′ = −10*x* + 20 = 0 at *x* = 2 s, and then *y* = −20 + 40 = 20 m.
4. `_K1*e^(2*x) + _K2*e^x`. The roots of *r*² − 3*r* + 2 = 0 are 2 and 1, and each one gives an exponential.
5. `sin(2*x)`. Its period is 2π/2 = π: it oscillates twice as fast as the spring in section 3.
6. `1 1/2 3/2` and `2 1 9/4`. Each step multiplies by 1 + 1/2 = 3/2, and (3/2)² = 9/4 = 2.25, even farther from *e* than with steps of 1/4.

::::{div}
:class: afondo
7. `43046721/16777216` (≈ 2.5658) and `2.70481382942153`. They are heading for *e* = 2.71828…, because `limit((1 + 1/x)^x, x=oo)` is `e` (chapter 6). But slowly: with 100 steps, the third digit is still wrong.
8. `-log(y(x) - 1) + log(y(x)) == _C + x`. It's implicit: it has `y(x)` inside logarithms, and `desolve` doesn't solve for it. By hand, log(*y*/(*y* − 1)) = *C* + *x* leads to *y* = 1/(1 − e^(−*C* − *x*)), and with a different constant it's usually written *y* = 1/(1 + *A*·e^(−*x*)): the S-shaped curve of a population that gets closer and closer to 1.
::::
