---
title: Functions
subtitle: The f on the board, Python's def and how they differ
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

The previous chapter ended with an error. With `p = x^2 + 1`, `p(x=2)` gave `5`, but `p(2)` complained: an expression doesn't know what its variable is.

On the board we write *f*(*x*) = *x*² + 1 and then *f*(2) = 5, without a second thought. Write it like that in Sage:

```sage
f(x) = x^2 + 1
f(2)
```

Sage answers `5`. In Python, the first line would be a syntax error: you can't assign a value to a function call. What has Sage done with it?

## The question

What is a function in Sage? Is the `f` on the board the same thing as a Python function, the kind you write with `def`?

## The idea

Two kinds of functions live side by side in Sage, and they look so much alike that it's easy to mix them up:

- **The symbolic function**, `f(x) = x^2 + 1`. It's an expression in SR that knows what its variable is: Sage prints it as `x |--> x^2 + 1`, “*x* goes to *x*² + 1”. When you call it, it replaces the `x` with the value, and the result is always an expression in SR.
- **The Python function**, with `def` or with `lambda`. It's a piece of code: when you call it, Python runs its lines with the value you give it. The result is whatever those calculations give, and its parent depends on the value that goes in.

The first is a formula; the second is a set of instructions. With numbers both give the same thing, but they don't behave the same way.

## Building it

### 1 · The f on the board

Look at the box **The Sage preparser rewrites it like this** on the first line: that's where the trick is.

```{code-cell} sage
f(x) = x^2 + 1
a = f(2)
b = f(1/2)
c = f(x + 1)
f
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/04-functions-1.json","config":{"titulo":"A function that is a formula","etiqueta":"f(x) = …","idea":"The preparser turns f(x) = x^2 + 1 into an expression that knows its variable is x. Calling it means substituting: f(2) replaces the x with 2, and that is why Pynac does it. The result is always in SR, even when it is a number.","columnas":["a","b","c"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

The preparser turns the first line into two Python statements:

```text
__tmp__=var("x"); f = symbolic_expression(x**Integer(2) + Integer(1)).function(x)
```

First it makes sure that `x` is a symbolic variable, with `var("x")`. Then it builds the expression `x^2 + 1` and, with `.function(x)`, tells it what its variable is. That is why `f` has the label `x ↦ SR`: it's the short form this book uses for the parent of symbolic functions, which Sage calls *Callable function ring with argument x*. The full name appears when you move the mouse over the label.

- `a` is `5` and `b` is `5/4`, both in `SR`, as when we substituted in chapter 3.
- `c` is `(x + 1)^2 + 1`. If you give it an expression, `f` puts it where the `x` was, without expanding anything.
- The last line prints `f` in the console: `x |--> x^2 + 1`.

The variable doesn't have to be `x`: `g(t) = t^3` creates the symbolic variable `t` and the function at the same time. And an expression you already have becomes a function with `.function`: if `p = x^2 - 1`, then `p.function(x)` is `x |--> x^2 - 1`.

### 2 · Python's def

`def` defines a Python function: a name, some parameters and some lines that run every time you call it. `lambda` is the same thing on a single line, for functions that only return the result of a calculation.

:::{tip} Predict
`g` does the same calculation as the `f` from before. Which parent will `g(2)` be in: `SR`, like `f(2)`, or a different one?
:::

```{code-cell} sage
def g(n):
    return n^2 + 1

h = lambda t: t^2 + 1
a = g(2)
b = g(1/2)
c = h(0.5)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/04-functions-2.json","config":{"titulo":"A function that is a program","etiqueta":"def · lambda","idea":"When g is called, the program goes into the function with n equal to 2, does the calculation and comes back with the result. The parent is decided by the number that goes in: g(2) is in ZZ, g(1/2) in QQ and h(0.5) in RR. No SR anywhere.","columnas":["a","b","c"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `a` is `5`, in `ZZ`. Inside `g`, `n` is the integer 2, and `n^2 + 1` is a calculation with Sage integers.
- `b` is `5/4`, in `QQ`: the same calculation, with a fraction.
- `c` is `1.25000000000000`, in `RR`: with a decimal, the calculation is done in decimals.

The viewer shows the difference from the symbolic `f`: in the call to `g`, the program **goes into** the function, runs its line with the value of `n` and **comes back** with the result. A symbolic function has no lines to run, only a formula to substitute into.

This program doesn't use `x`, so the lab can run all of it, even in the browser. And if you pass `x` to `g`, that also works: `g(x)` gives the expression `x^2 + 1`, because `x^2 + 1` is a calculation like any other. The difference shows up when the function does more than a calculation, as you'll see in section 4.

:::{important} Two functions, two parents
`f(2)` and `g(2)` have the same value, 5, but `f(2)` is in `SR` and `g(2)` in `ZZ`. A symbolic function always gives expressions. A Python function gives whatever its calculations give, and that depends on what you pass to it.
:::

### 3 · Several variables, and composition

A symbolic function can have several variables, and a function can be applied to the result of another one, as on the board.

```{code-cell} sage
F(x, y) = x^2 + y^2
a = F(3, 4)
f(x) = x^2
u(x) = x + 1
c = f(u(x))
d = f(u(2))
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/04-functions-3.json","config":{"titulo":"Two variables and a function inside another","etiqueta":"F(x, y) · f(u(x))","idea":"F(x, y) = … also creates the symbolic variable y. The values are assigned in order: x = 3, y = 4. f(u(x)) is the composition f ∘ u: first u, then f.","columnas":["a","c","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `F(x, y) = x^2 + y^2` defines a function of two variables. The preparser writes `var("x,y")`, so it also creates the symbolic variable `y` without being asked.
- `F(3, 4)` assigns the values in the order of the definition, `x = 3` and `y = 4`, and gives `25`.
- `f(u(x))` is the composition *f* ∘ *u*: `u(x)` gives `x + 1`, and `f` squares it. Result: `(x + 1)^2`.
- `f(u(2))` first calculates `u(2) = 3` and then `f(3) = 9`.

Every time you define `f(x) = …`, the name `f` starts storing the new function: the `f` in this program is no longer the one from section 1. And the same goes for the variables: `F(x, y) = …` turns `y` into a symbolic variable, even if it stored something else before.

::::{div}
:class: afondo
### 4 · An if that doesn't know what to do with x

Python functions can make decisions with `if`. This one is the absolute value: if `t` is positive or zero, the function returns it as is; if not, it changes the sign.

```{code-cell} sage
def av(t):
    if t >= 0:
        return t
    return -t

a = av(-3)
b = av(x)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/04-functions-4.json","config":{"titulo":"The absolute value of a letter","etiqueta":"def · if · x","idea":"With -3, the condition -3 >= 0 is false and av returns 3. With x, the condition x >= 0 is neither true nor false: Sage can't be sure of it, so the if treats it as false and av(x) returns -x, without any warning.","columnas":["a","b"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `av(-3)` gives `3`, in `ZZ`. The condition `-3 >= 0` is false and the function returns `-t`, that is, `3`.
- `av(x)` gives `-x`. And this is wrong: the absolute value of `x` isn't `-x`.

What happened? With `x`, `t >= 0` isn't a question that has an answer: it's the inequality `x >= 0`, an object in SR, like the equations in chapter 3. The `if` needs a yes or a no, so it asks Sage for the truth value of the inequality, just as `bool(x >= 0)` does. Sage can't be sure that `x >= 0` is true for every `x`, and it answers `False`. The function goes down the “no” path and returns `-x`, without any error to warn you.

The correct symbolic function exists, and it's called `abs`: `abs(x)` gives `abs(x)`, the absolute value on the board, and `abs(-3)` gives `3`. The lesson holds for any `def` with an `if`: with numbers it works; with letters, the `if` decides something that can't be decided.
::::

:::{admonition} The same idea in three languages
:class: seealso
The function *f*(*x*) = *x*² + 1, applied to 2 and to the letter *x* (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with Symbolics 7.49):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| Defining it | `f(x) = x^2 + 1` | `f = Lambda(x, x**2 + 1)` | `f(x) = x^2 + 1` |
| `f(2)` | `5`, in SR | `5`, a SymPy integer | `5`, an `Int64` |
| `f` applied to the letter *x* | `f(x)` gives `x^2 + 1` | `f(x)` gives `x**2 + 1` | `f(x)` gives `1 + x^2` (with `@variables x`) |
| Function as a program | `def g(n): return n^2 + 1` | `def g(n): return n**2 + 1` | `function g(n) n^2 + 1 end` |

In Julia, `f(x) = x^2 + 1` is an ordinary function of the language: the same line as in Sage, but with no preparser and no stored formula. With a number it calculates, and with a Symbolics variable it builds the expression. Sage is the only one of the three that distinguishes between two kinds of functions, with two different parents.
:::

## Connections

- Symbolic functions are what you'll differentiate and integrate in Part II: `diff(f, x)` and `integral(f, x)` work with the formula, not with a program.
- Python functions, with `def`, are what you'll write for your own calculations: the slope of a secant, Riemann sums and, in the projects, RSA.
- The composition *f* ∘ *u* will be back with the chain rule, in the chapter on derivatives.

## What is still missing

Now you have functions: `f(x) = x^2 + 1` gives `f(2) = 5`, `f(3) = 10`, `f(4) = 17`… But a function on the board isn't a list of values: it's a **curve**. How do you draw it in Sage? In the next chapter, **Plots in 2D and 3D**, `plot(f, (x, -2, 2))` draws the parabola, and once again Sage does many calculations internally.

## Exercises

1. **Evaluating.** With `f(x) = 3*x - 1`, what are `f(2)` and `f(1/3)`? Which parent are they in?

2. **What the preparser writes.** What does `preparse("f(x) = 3*x - 1")` return?

3. **One def with three parents.** With

   ```sage
   def cubed(n):
       return n^3
   ```

   what are `cubed(2)`, `cubed(2/3)` and `cubed(x)`, and which parent is each one in?

4. **A lambda.** With `double = lambda t: 2*t`, what do `double(5)` and `double(x + 1)` give?

5. **The area of a triangle.** Define `A(b, h) = b*h/2`. What is `A(3, 4)`? What has happened to the name `b`?

6. **Trace by hand.** What are `a` and `b`?

   ```sage
   f(x) = x^2
   g(x) = x - 3
   a = f(g(5))
   b = g(f(5))
   ```

::::{div}
:class: afondo
7. **What bool() can be sure of.** What do `bool(x >= 0)` and `bool(x^2 >= 0)` give? What would `av(x^2)` return, with the `av` from section 4?

8. **From expression to function.** With `p = x^2 - 1`, what does `p(3)` give? What about `p.function(x)(3)`?
::::

## Answers

1. `5` and `0`, both in `SR`: the results of a symbolic function are always expressions.
2. `'__tmp__=var("x"); f = symbolic_expression(Integer(3)*x - Integer(1)).function(x)'`.
3. `8` in `ZZ`, `8/27` in `QQ` and `x^3` in `SR`. The parent is decided by what goes in.
4. `10` and `2*x + 2`. Pynac distributes the 2 over the sum as soon as it builds the expression.
5. `6`, in `SR`. The preparser has written `var("b,h")`, so `b` is now the symbolic variable `b`, and whatever it stored before is lost. `A` is printed as `(b, h) |--> 1/2*b*h`.
6. `a` is `4`: `g(5) = 2` and `f(2) = 4`. `b` is `22`: `f(5) = 25` and `g(25) = 22`. Both are in `SR`, and the order matters: *f* ∘ *g* isn't *g* ∘ *f*.

::::{div}
:class: afondo
7. `False` and `True`: Sage can't be sure that `x` is positive, but it can be sure that `x^2` isn't negative. That is why `av(x^2)` returns `x^2`, which is correct this time.
8. `p(3)` gives an error, because an expression doesn't know what its variable is: you have to write `p(x=3)`. `p.function(x)(3)` gives `8`: `.function(x)` turns the expression into the function `x |--> x^2 - 1`.
::::
