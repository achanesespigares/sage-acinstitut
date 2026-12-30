---
title: Symbolic variables and expressions
subtitle: When x has no value and Sage still does algebra
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

In Python, in the Python book or in any interpreter, type this:

```python
p = (x + 1)**2
```

Python answers with an error: `NameError: name 'x' is not defined`. For Python, a variable is a name with a stored value, and `x` has none.

Now type it in Sage, with `^`: `p = (x + 1)^2`. There's no error, and `p` is `(x + 1)^2`. Then ask for `expand(p)` and Sage answers `x^2 + 2*x + 1`: it has done algebra with an `x` that has no value.

## The question

What is that `x` with no value? What does Sage do with it on its own, and what does it do only when you ask?

## The idea

In Sage, `x` is a **symbolic variable**: an object that stands for a letter, the *x* on the board. It doesn't store any number, and that is why every calculation with it gives an **expression**, another object that stores the whole formula.

- **`x` is built in.** Any other letter has to be created with `var`: `var('y')`.
- **They all live in the same parent, SR,** the **symbolic ring** (Sage prints it as *Symbolic Ring*). That goes for the variables, the expressions and also `pi` and `sqrt(2)`.
- **Calculations with expressions are done by Pynac,** the symbolic math library built into Sage. For some transformations, Sage calls **Maxima**, a computer algebra system descended from Macsyma, which started at MIT in the late sixties.

When it builds an expression, Pynac puts it in order and combines what is obvious: `x + x` becomes `2*x`. What takes work, like expanding a square or factoring, it does only when you ask.

## Building it

### 1 · The x on the board

In the viewer, look at the parent label of each variable: they all say `SR`. And look at the **Who does the calculation** box: from now on, Pynac shows up there.

```{code-cell} sage
p = 2*x + 3*x
q = x*x
r = p + q - 5*x
var('y')
s = x + y
parent(s)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/03-symbolic-1.json","config":{"titulo":"Algebra with an x that has no value","etiqueta":"x · var · SR","idea":"Every calculation with x gives an expression in SR. Pynac combines like terms as it builds the expression: 2*x + 3*x is already 5*x, and in r the 5*x terms cancel. y doesn't exist until var('y') creates it.","columnas":["p","q","r","s"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `p` is `5*x`, not `2*x + 3*x`. Pynac combines like terms at the moment it builds the expression.
- `q` is `x^2`. A letter multiplied by itself is also grouped automatically.
- `r` is `x^2`. The `5*x` from `p` and the `- 5*x` cancel, and only the square is left.
- `var('y')` does two things: it creates the symbolic variable `y` and stores it under the name `y`. Since the line isn't an assignment, the console prints what it returns: `y`.
- `s` is `x + y`, and `parent(s)` answers `Symbolic Ring`: the symbolic ring, SR.

Without the `var` line, `s = x + y` would give the same error as Python: `NameError: name 'y' is not defined`. Only `x` is built in. To create several variables at once, `var('a b c')` returns `(a, b, c)` and leaves all three ready to use.

:::{important} A symbolic variable is not a Python variable
`s` is a Python variable: a name that stores a value, the expression `x + y`. `x` and `y` are symbolic variables: letters inside that expression. With `x = 5`, the name `x` now stores the number 5 and is no longer the letter. To get it back, use `var('x')`.
:::

### 2 · Exact numbers inside SR

In chapter 1, `pi` didn't turn into a decimal, and neither does `sqrt(2)`. Now you can see why: they are expressions in SR, like `x + 1`, and Sage stores them as exact numbers.

:::{tip} Predict
`sqrt(8)` is `2*sqrt(2)`, and its square is 8. Which parent is that 8 in: `ZZ`, with the integers, or `SR`?
:::

```{code-cell} sage
a = sqrt(8)
b = a^2
c = pi + pi
d = n(c)
t = sin(pi/6)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/03-symbolic-2.json","config":{"titulo":"Exact roots, π and sines","etiqueta":"sqrt · pi · n()","idea":"sqrt(8), pi and sin(pi/6) are expressions in SR. Sage simplifies what it knows without losing exactness: sqrt(8) is 2*sqrt(2) and sin(pi/6) is 1/2. But the 8 in b is still in SR: a number that comes from an expression stays in the symbolic ring. Only n() switches to decimals, in RR.","columnas":["a","b","c","d","t"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a` is `2*sqrt(2)`. Sage takes the perfect-square factor, 4, out of the square root, but it doesn't give any decimals.
- `b` is `8`, with the label `SR`. That 8 is an expression that, once simplified, has come down to a number.
- `c` is `2*pi`, with an exact π.
- `d` is `6.28318530717959`, in `RR`. `n()` is the only thing in this program that switches to decimals.
- `t` is `1/2`, also in `SR`. Sage knows the exact values of the sine at the angles you use on the board.

A number in SR almost always behaves like the integer or the fraction it looks like, but it isn't the same as the `8` in `ZZ`. To move it to the integers, you convert it: `ZZ(b)` gives `8`, now in `ZZ`.

### 3 · What Sage doesn't do on its own

When it builds an expression, Pynac combines like terms, but it doesn't expand powers, it doesn't factor and it doesn't simplify fractions. For that, you have to ask.

```{code-cell} sage
p = (x + 1)^2
q = expand(p)
r = factor(x^2 - 1)
f = (x^2 - 1)/(x - 1)
g = f.simplify_full()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/03-symbolic-3.json","config":{"titulo":"Expand, factor, simplify","etiqueta":"expand · factor · simplify_full","idea":"You have to ask for each transformation. expand and factor are done by Pynac; simplify_full is handed to Maxima. Look at the “Who does the calculation” box on the last line.","columnas":["p","q","r","f","g"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `p` stays as `(x + 1)^2`. Building the power doesn't expand it.
- `expand(p)` expands it: `x^2 + 2*x + 1`. Pynac does it.
- `factor(x^2 - 1)` gives `(x + 1)*(x - 1)`. With a polynomial that has rational coefficients, `factor` is Pynac's job too. According to Sage's documentation, the heavy lifting is done by Singular, a program that specializes in polynomials.
- `f` stays as `(x^2 - 1)/(x - 1)`: Pynac doesn't simplify the fraction.
- `f.simplify_full()` gives `x + 1`. This time, Maxima appears in the **Who does the calculation** box: Sage passes it the expression, Maxima simplifies it and hands back the result.

`simplify_full` only exists as a method: you write `f.simplify_full()`, with the dot. `expand` and `factor`, on the other hand, can be written both ways: `expand(p)` or `p.expand()`.

:::{warning} A simplification isn't equally valid everywhere
`x + 1` and `(x^2 - 1)/(x - 1)` aren't exactly the same thing: the fraction isn't defined at `x = 1`, but `x + 1` is. `simplify_full` cancels the factor `x - 1` without telling you. On the board you would write: *for x ≠ 1*.
:::

### 4 · Substituting

An expression has no value, but you can give one to each letter: that is **substituting**. There are two ways to write it, and both do the same thing: `p.subs(x=2)` and `p(x=2)`.

```{code-cell} sage
p = x^2 - 3*x + 1
a = p.subs(x=2)
b = p(x=1/2)
c = p(x=sqrt(2))
d = n(c)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/03-symbolic-4.json","config":{"titulo":"Giving x a value","etiqueta":"subs · p(x=…)","idea":"Substituting replaces the letter with the value and simplifies. The result is still in SR even if it is a number, and it is exact: with x = sqrt(2) you get -3*sqrt(2) + 3, with no decimals, until n() asks for them.","columnas":["a","b","c","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a` is `-1`: 4 − 6 + 1. It's a number, but in `SR`, like the 8 from before.
- `b` is `-1/4`. With `x = 1/2`, the calculation is done with exact fractions.
- `c` is `-3*sqrt(2) + 3`. The square of `sqrt(2)` is 2, which leaves 2 − 3√2 + 1, exact.
- `d` is `-1.24264068711929`, the decimal value of `c`, in `RR`.

Pynac handles both forms, as you can see in the **Who does the calculation** box. You have to name the letter: `p(2)`, without saying which one, gives an error. Sage's message explains it: substituting with a function call and unnamed arguments is no longer allowed; use named arguments instead, like `EXPR(x=..., y=...)`.

::::{div}
:class: afondo
### 5 · Equations and assumptions

In Python, `==` asks a question: `2 == 3` answers `False`. With symbolic expressions, `==` **builds an equation**: `x^2 == 4` doesn't answer anything, it's an object in SR that stores the equality. To find out whether it's true, you ask with `bool()`.

```{code-cell} sage
eq = (x + 1)^2 == x^2 + 2*x + 1
v = bool(eq)
w = bool(x^2 == 4)
r = sqrt(x^2)
assume(x > 0)
s = sqrt(x^2)
forget()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/03-symbolic-5.json","config":{"titulo":"Equalities that are built and checked","etiqueta":"== · bool · assume","idea":"== builds an equation in SR; bool() checks whether it is true for every x, and to confirm that it is, Sage calls Maxima. sqrt(x^2) isn't x, because x could be negative, until assume(x > 0) promises it isn't.","columnas":["v","w","r","s"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `eq` is the equation `(x + 1)^2 == x^2 + 2*x + 1`, with the label `SR`.
- `bool(eq)` gives `True`, with the gray label `bool`: it's true for any `x`. To check it, Sage calls Maxima.
- `bool(x^2 == 4)` gives `False`, even though `x = 2` satisfies it. `bool()` doesn't solve the equation: it answers `True` only if it can be sure the equation is true for **every** `x`, and `False` otherwise. To solve it, there is `solve`, in Part II.
- `r` is `sqrt(x^2)`, not simplified. If `x` were −3, `sqrt(x^2)` would be 3, not −3, and Sage doesn't take the risk.
- `assume(x > 0)` promises Sage that `x` is positive. With that, `s` really is `x`. `r`, on the other hand, stays as it was: the assumption applies to expressions built afterward, but it doesn't change the ones already stored.
- `forget()` deletes the assumptions. Otherwise, they would stay active for the rest of the session.

With `assume(x < 0)`, `sqrt(x^2)` gives `-x`. In both cases, Sage does what you would write on the board as `|x|`.
::::

:::{admonition} The same idea in three languages
:class: seealso
SymPy is Python's symbolic math library, and Symbolics.jl is Julia's. How to write the same calculations (checked with Sage 10.8, SymPy 1.14 and Symbolics 7.49):

| | Sage | Python with SymPy | Julia with Symbolics |
|---|---|---|---|
| Create the variable `y` | `var('y')` (`x` already exists) | `y = symbols('y')` (`x` too) | `@variables y` (`x` too) |
| `x + x` | `2*x` | `2*x` | `2x` |
| Expand `(x + 1)²` | `expand((x + 1)^2)` | `expand((x + 1)**2)` | `expand((x + 1)^2)` |
| Result | `x^2 + 2*x + 1` | `x**2 + 2*x + 1` | `1 + 2x + x^2` |
| `sqrt(8)` | `2*sqrt(2)` | `2*sqrt(2)` | `2.8284271247461903` |
| Substitute `x = 2` in `p` | `p.subs(x=2)` | `p.subs(x, 2)` | `substitute(p, x => 2)` |

All three combine `x + x` as they build the expression, and all three expand only when asked. The difference is in the numbers: in Julia, `sqrt(8)` is the square root of a number, and it's calculated as a decimal; Sage and SymPy keep it exact. And only Sage has `x` built in.
:::

## Connections

- The exact numbers in SR live alongside those in `ZZ`, `QQ` and `RR` from chapter 1. The way a number moves from one parent to another is **coercion**, and Part V explains how it works internally.
- `expand`, `factor` and `simplify_full` are the gateway to the calculus in Part II: limits, derivatives and integrals work with expressions in SR, and Sage hands many of them to Maxima.
- The equations built with `==` are the ones that `solve` solves, in the chapter on equations and systems.

## What is still missing

`p(x=2)` works, but `p(2)` gives an error: an expression doesn't know what its variable is. On the board we write *f*(2) without a second thought, because *f* is a **function**, not an expression. How do you define an actual function in Sage, one that understands `f(2)`? In the next chapter, **Functions**, the preparser is back on stage with `f(x) = x^2`, and Python's `def` appears too.

## Exercises

1. **What cancels.** What does `x + 2*x - 3*x` give? Which parent is the result in?

2. **A letter that doesn't exist.** In a new Sage session, what happens if you type `y + 1`? What do you have to write first to make it work?

3. **There and back.** What do `expand((x - 2)*(x + 2))` and `factor(x^2 - 4)` give?

4. **Exact roots.** What do `sqrt(12)` and `sqrt(12)^2` give? Which parent is the second one in? How do you move it to `ZZ`?

5. **Substituting.** With `p = x^3 - x`, what are `p.subs(x=3)` and `p(x=1/3)`?

6. **Trace by hand.** What are `b` and `c`, and which parent is `c` in?

   ```sage
   a = (x - 1)^2
   b = expand(a)
   c = b.subs(x=1)
   ```

::::{div}
:class: afondo
7. **An identity.** What does `bool(sin(x)^2 + cos(x)^2 == 1)` give? What about `(sin(x)^2 + cos(x)^2).simplify_full()`?

8. **The other assumption.** After `assume(x < 0)`, what does `sqrt(x^2)` give? What do you have to write afterward so that Sage forgets the assumption?
::::

## Answers

1. `0`, in `SR`. Pynac combines the three terms as it builds the expression, and they cancel.
2. An error: `NameError: name 'y' is not defined`. First you have to create the variable with `var('y')`.
3. `x^2 - 4` and `(x + 2)*(x - 2)`. They are the same expression, expanded and factored.
4. `2*sqrt(3)` and `12`. The 12 is in `SR`; `ZZ(sqrt(12)^2)` gives `12` in `ZZ`.
5. `24` and `-8/27`, both in `SR`.
6. `b` is `x^2 - 2*x + 1` and `c` is `0`, in `SR`.

::::{div}
:class: afondo
7. `True` and `1`. Both ways lead to the Pythagorean identity, and in both of them Sage calls Maxima.
8. `-x`: if `x` is negative, the square root of its square is `-x`, which is positive. To forget the assumption, use `forget()`.
::::
