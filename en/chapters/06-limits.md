---
title: Limits and continuity
subtitle: Getting close to a point without ever stepping on it
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

The function *f*(*x*) = (*x*² − 1)/(*x* − 1) isn't defined at *x* = 1: you get 0/0. But in the picture you don't notice anything. It's the line *y* = *x* + 1, with a hole so small that you can't see it, right at the point (1, 2).

Ask Sage for `f(1)` and it answers with an error. Ask it for `limit(f(x), x=1)` and it answers `2`. Both answers are correct, and they don't contradict each other: the first one is about the function's value **at** 1; the second one says what value the function **gets close to** when *x* gets close to 1.

## The question

What does “getting close” mean for a program that only knows how to calculate values? How does Sage find the exact limit, and when does it say that it doesn't exist?

## The idea

There are two ways to look for a limit with Sage, and it helps to know both:

- **Getting close with numbers.** Evaluate *f* at points closer and closer to the one you want, for example 1.1, 1.01, 1.001…, and see what value the results approach. It's what you would do with a calculator. It gives you a clue, but not a proof.
- **Asking for the exact limit** with `limit`. Sage doesn't try numbers: it passes the expression to **Maxima**, which applies the rules of calculus (factoring, comparing rates of growth, using known limits) and returns the exact value or says that it doesn't exist.

When the limit exists and matches the value of the function at the point, the function is **continuous** there.

## Building it

### 1 · Getting close without arriving

To see the approach with exact fractions, we stick to Sage numbers: *t* = 1 + 1/10, 1 + 1/100… That way, no decimals interfere.

```{code-cell} sage
def f(t):
    return (t^2 - 1)/(t - 1)

for k in [1..4]:
    t = 1 + 1/10^k
    print(t, f(t))
f(1)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/06-limits-1.json","config":{"titulo":"Closer and closer to 1","etiqueta":"for · exact fractions","idea":"With t = 1 + 1/10^k, f(t) gives exactly 2 + 1/10^k: it gets as close to 2 as we like. But at t = 1 the calculation is 0/0, and Sage stops with an error: the function isn't defined right there.","columnas":["k","t"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- On each pass, `t` gets closer to 1: `11/10`, `101/100`, `1001/1000`, `10001/10000`.
- `f(t)` gets closer to 2: `21/10`, `201/100`, `2001/1000`, `20001/10000`. With fractions you can see the rule: *f*(1 + *h*) = 2 + *h*.
- The last line, `f(1)`, gives `ZeroDivisionError: rational division by zero`. At *t* = 1, the numerator and the denominator are 0, and 0/0 isn't any number.

The table suggests that the limit is 2, but it doesn't prove it: four values aren't infinitely many values. This program uses only fractions, so the lab runs all of it in the browser.

### 2 · The exact limit

`limit(expression, x=a)` calculates the limit as `x` approaches `a`. In Sage, you write infinity as `oo`: two letter o's, like an 8 lying on its side.

```{code-cell} sage
f(x) = (x^2 - 1)/(x - 1)
a = limit(f(x), x=1)
b = limit(sin(x)/x, x=0)
c = limit((1 + 1/x)^x, x=oo)
d = limit((2*x^2 + 1)/(x^2 - 3), x=oo)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/06-limits-2.json","config":{"titulo":"Four exact limits","etiqueta":"limit · oo","idea":"limit doesn't try numbers: Sage passes the expression to Maxima, which reasons with the rules of calculus and returns the exact value. Look at the “Who does the calculation” box on each line with limit.","columnas":["a","b","c","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a` is `2`: the hole in the line. Since *x*² − 1 = (*x* − 1)(*x* + 1), away from *x* = 1 the fraction is *x* + 1, which is 2 at *x* = 1.
- `b` is `1`: the fundamental trigonometric limit. Near 0, sin *x* and *x* are almost equal.
- `c` is `e`, the exact number *e*, not 2.718… It's the classic definition of *e*.
- `d` is `2`. At infinity, the highest-degree terms dominate: 2*x*²/*x*².

On all four lines, the **Who does the calculation** box says Maxima. And all four results are in `SR`: they are exact numbers, as in chapter 3. `limit` can also be written `lim`, which is shorter.

### 3 · From the right and from the left

You can get close to a point from both sides. With `dir='+'`, Sage only looks at the values of *x* greater than the point; with `dir='-'`, it only looks at the values less than the point. If the two one-sided limits don't match, there is no limit.

:::{tip} Predict
Near 0, 1/*x* is huge. From the right it's positive, and from the left it's negative. What will Sage answer if you don't tell it which side?
:::

```{code-cell} sage
a = limit(1/x, x=0, dir='+')
b = limit(1/x, x=0, dir='-')
c = limit(1/x, x=0)
d = limit(abs(x)/x, x=0)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/06-limits-3.json","config":{"titulo":"The two sides of a point","etiqueta":"dir='+' · dir='-'","idea":"From the right, 1/x increases without bound (+Infinity); from the left, it decreases without bound (-Infinity). If you don't say which side, Sage answers just Infinity: infinity, but with no sign. With abs(x)/x, the sides give 1 and -1, and Sage answers ind.","columnas":["a","b","c","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a` is `+Infinity` and `b` is `-Infinity`: the two one-sided limits, each with its sign.
- `c` is `Infinity`, with no sign. For Maxima it's **complex infinity**: the size grows without bound, but the sign isn't settled. It isn't the same as `+Infinity`.
- `d` is `ind`. `abs(x)/x` is 1 to the right of 0 and −1 to the left: the one-sided limits exist, but they don't match.

The documentation for `limit` explains the three special words it can return: `ind` means *indefinite but bounded*, that is, there is no limit even though the function doesn't run off to infinity; `und` means *undefined*; and `Infinity` is complex infinity.

### 4 · Continuity

A function is **continuous** at a point *a* if three things are true: *f*(*a*) is defined, the limit as *x* approaches *a* exists, and the two are equal. In Sage you check it with two lines: `f(a)` and `limit(f(x), x=a)`.

| Function at the point | `f(a)` | `limit(f(x), x=a)` | Continuous? |
|---|---|---|---|
| `x^2` at 3 | `9` | `9` | Yes |
| `(x^2 - 1)/(x - 1)` at 1 | error | `2` | No: the value is missing (**removable** discontinuity) |
| `floor(x)` at 2 | `2` | from the left `1`, from the right `2` | No: there is a **jump** |
| `1/x` at 0 | error | `Infinity` | No: the function runs off to infinity (**asymptote**) |

The removable discontinuity gets its name because it can be fixed: all you have to do is define *f*(1) = 2, the value of the limit, and the function becomes continuous. For the jump and the asymptote, no value can fix anything.

`floor(x)` is the **greatest integer function**, which rounds down to an integer: `floor(2.7)` is `2`. It jumps suddenly at every integer.

::::{div}
:class: afondo
### 5 · When numbers deceive

The table in section 1 suggested the right limit. But getting close with numbers can deceive you, and this example does it on purpose.

```{code-cell} sage
g(x) = sin(pi/x)
L = [g(1/10^k) for k in [1..5]]
a = limit(g(x), x=0)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/06-limits-4.json","config":{"titulo":"Five zeros that prove nothing","etiqueta":"sin(pi/x) · ind","idea":"At x = 1/10, 1/100, 1/1000… you get sin(pi·10^k), and the sine of a multiple of π is exactly 0. The list says 0, 0, 0, 0, 0. But between those points, sin(pi/x) swings between -1 and 1 faster and faster: it has no limit, and Maxima answers ind.","columnas":["a"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `L` is `[0, 0, 0, 0, 0]`. At *x* = 1/10^*k*, you get `sin(pi*10^k)`, and the sine of an integer multiple of π is exactly 0. Sage knows this, and the zeros are exact.
- `a` is `ind`: there is no limit. Near 0, `sin(pi/x)` passes through 1 and −1 infinitely many times, faster and faster.

The points we chose fell exactly where the function is 0. With others, such as *x* = 2/(4*k* + 1), you would always get 1. That is why a table of values is good for getting an idea, but the limit has to be calculated. Draw it with `plot(sin(pi/x), (x, -1, 1))` and you'll see the tangle near 0.
::::

:::{admonition} The same idea in three languages
:class: seealso
Three limits with each tool (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with Symbolics 7.49):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| sin *x*/*x* at 0 | `limit(sin(x)/x, x=0)` gives `1` | `limit(sin(x)/x, x, 0)` gives `1` | no exact limits that work: with numbers, `f(1e-8)` gives `1.0` |
| 1/*x* at 0, without saying which side | `Infinity`, with no sign | `oo`: SymPy calculates **from the right** if you don't tell it anything | `1/1e-8` gives `1.0e8` |
| 1/*x* at 0 from the left | `dir='-'` gives `-Infinity` | `limit(1/x, x, 0, '-')` gives `-oo` | `1/-1e-8` gives `-1.0e8` |
| \|*x*\|/*x* at 0 | `ind` | `1` from the right; with `'+-'`, an error: the one-sided limits don't match | — |

Be careful with SymPy: `limit(1/x, x, 0)` gives `oo`, as if the limit existed, because it only looks at the right. For both sides you have to ask for `'+-'`. Symbolics.jl has a `limit` function, but in our test it didn't work with these expressions: it gave a method error.
:::

## Connections

- The derivative in the next chapter is a limit: the limit of the slope of the secant line as its two points come together.
- Limits at infinity come back with the series in chapter 9, to find out whether an infinite sum gives a number.
- `oo` is an element of the extended real line, one more parent in Sage (*The Infinity Ring*). Part V explains how Sage's parents get along with each other.

## What is still missing

The hole in (*x*² − 1)/(*x* − 1) was filled with its limit. Now think of the line through two points of the parabola *y* = *x*², (1, 1) and (1 + *h*, (1 + *h*)²). Its slope is ((1 + *h*)² − 1)/*h*, and at *h* = 0 you get 0/0 again. What happens to that line when the two points come together? That's the **derivative**, in chapter 7.

## Exercises

1. **Straightforward limits.** What are `limit(x^2, x=3)` and `limit((x^2 - 4)/(x - 2), x=2)`?

2. **At infinity.** What are `limit(exp(-x), x=oo)` and `limit(x^2, x=oo)`?

3. **With roots.** What is `limit((sqrt(x + 1) - 1)/x, x=0)`?

4. **Both sides.** What do `limit(floor(x), x=2, dir='-')` and `limit(floor(x), x=2, dir='+')` give? Does `floor(x)` have a limit at 2?

5. **With or without a sign.** What does `limit(1/x^2, x=0)` give? Why does it have a sign this time?

6. **Trace by hand.** What does this program print? (Exact fractions: there are no decimals.)

   ```sage
   def g(t):
       return (t^2 - 4)/(t - 2)

   for k in [1..3]:
       print(g(2 + 1/10^k))
   ```

::::{div}
:class: afondo
7. **Squeezed by a zero.** What is `limit(x*sin(1/x), x=0)`? Why doesn't it give `ind`, like `sin(1/x)`?

8. **Other points.** With `g(x) = sin(pi/x)`, what does the list `[g(2/(4*k + 1)) for k in [1..5]]` give?
::::

## Answers

1. `9` and `4`. The second one is another removable discontinuity: (*x*² − 4)/(*x* − 2) = *x* + 2 away from *x* = 2.
2. `0` and `+Infinity`.
3. `1/2`.
4. `1` and `2`. The one-sided limits don't match, so `floor(x)` has no limit at 2: there is a jump.
5. `+Infinity`. Now both sides run off upward, because *x*² is positive on both sides of 0, so the sign is settled.
6. It prints `41/10`, `401/100` and `4001/1000`: *g*(2 + *h*) = 4 + *h*, and it gets close to 4.

::::{div}
:class: afondo
7. `0`. `sin(1/x)` swings between −1 and 1, but when you multiply it by `x`, which tends to 0, the product is squeezed against 0.
8. `[1, 1, 1, 1, 1]`. With *x* = 2/(4*k* + 1), you get the sine of (4*k* + 1)π/2, which is always 1. Another list that suggests a limit that doesn't exist.
::::
