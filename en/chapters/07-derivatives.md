---
title: Derivatives
subtitle: From the secant to the tangent, and what diff does internally
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Take the parabola *y* = *x*² and two of its points: (1, 1) and (1 + *h*, (1 + *h*)²). The line that joins them is a **secant line**, and its slope is

$$\frac{(1 + h)^2 - 1}{h}.$$

As *h* gets smaller, the second point moves toward the first one and the secant turns until it touches the parabola at a single point: the **tangent line**. But at *h* = 0 the formula gives 0/0. That's what was still missing in the previous chapter, and the answer has a name: the **derivative**.

## The question

How does Sage calculate a derivative: by getting close with numbers, as in chapter 6, or some other way? And what happens if we try to differentiate with decimals?

## The idea

The derivative of *f* at *a* is the limit of the slope of the secant:

$$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}.$$

Sage could calculate it that way, with `limit`. But `diff` doesn't: it applies the **differentiation rules** (the power rule, the product rule, the chain rule…) directly to the expression, as on the board. The work is done by **Pynac**, Sage's library for expressions, without going through Maxima, and the result is exact.

Getting close with numbers is good for understanding the idea. To calculate a derivative, use `diff`.

## Building it

### 1 · From the secant to the tangent

We calculate the slope of the secant with *h* = 1/10, 1/100…, with exact fractions.

```{code-cell} sage
def slope(h):
    return ((1 + h)^2 - 1)/h

for k in [1..4]:
    h = 1/10^k
    print(h, slope(h))
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/07-derivatives-1.json","config":{"titulo":"The secant that turns","etiqueta":"slope(h) · fractions","idea":"With exact fractions, the slope of the secant is exactly 2 + h: 21/10, 201/100, 2001/1000… As h tends to 0, the slope of the secant tends to 2, the slope of the tangent at x = 1.","columnas":["k","h"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- With `h = 1/10`, the slope is `21/10`; with `1/100`, `201/100`; with `1/1000`, `2001/1000`…
- You can see the rule in the fractions: ((1 + *h*)² − 1)/*h* = (2*h* + *h*²)/*h* = 2 + *h*. As *h* tends to 0, the slope tends to **2**.
- That 2 is the derivative of *x*² at *x* = 1. With what we saw in the previous chapter, `limit(((1 + x)^2 - 1)/x, x=0)` gives `2`.

This program uses only fractions, so the lab runs all of it in the browser.

### 2 · diff: the exact derivative

`diff(f, x)` differentiates with respect to `x`. You can also write `derivative(f, x)` or `f.diff(x)`; all three forms do the same thing.

```{code-cell} sage
f(x) = x^3 - 2*x
d = diff(f, x)
d2 = diff(f, x, 2)
a = d(1)
p = diff(x^3 - 2*x, x)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/07-derivatives-2.json","config":{"titulo":"Differentiating with the rules","etiqueta":"diff · derivative","idea":"diff applies the differentiation rules to the expression: it doesn't get close with numbers, and it doesn't call Maxima. Pynac does it. If you differentiate a function, x ↦ SR, you get another function; if you differentiate an expression, you get an expression.","columnas":["d","d2","a","p"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `d` is `x |--> 3*x^2 - 2`: the derivative of a **function** is another function, with the label `x ↦ SR`.
- `d2` is `x |--> 6*x`. The third argument, `2`, asks for the **second derivative**: differentiating twice.
- `a` is `1`, in `SR`: the slope of the tangent at *x* = 1, because 3 · 1² − 2 = 1.
- `p` is `3*x^2 - 2`, without the arrow: the derivative of an **expression** is another expression, in `SR`. To evaluate it, you would have to write `p(x=1)`.

On every line with `diff`, the **Who does the calculation** box says Pynac. Sage's code shows why: the derivative of an expression ends in a call to Pynac's `diff`, without going through Maxima.

### 3 · The tangent line, drawn

The tangent to *f* at *a* is the line that passes through (*a*, *f*(*a*)) with slope *f* ′(*a*):

$$t(x) = f(a) + f'(a)\,(x - a).$$

In Sage you write it almost the same way, and you draw it together with the parabola, by adding plots as in chapter 5.

:::{tip} Predict
The tangent to *x*² at *x* = 1 has slope 2 and passes through (1, 1). What is its equation, *y* = 2*x* − 1 or *y* = 2*x* + 1?
:::

```{code-cell} sage
g(x) = x^2
m = diff(g, x)(1)
t(x) = g(1) + m*(x - 1)
t
plot(g, (x, -1, 3)) + plot(t, (x, -1, 3), color='red')
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/07-derivatives-3.json","config":{"titulo":"The tangent at x = 1","etiqueta":"diff · plot","idea":"m is the derivative at 1, the slope of the tangent. t(x) = g(1) + m·(x − 1) is the tangent line, and Sage simplifies it to 2*x - 1. In the picture, the red line touches the parabola at (1, 1) without crossing it.","columnas":["m"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `m` is `2`: `diff(g, x)` is `x |--> 2*x`, and at 1 it is 2.
- `t` is `x |--> 2*x - 1`. Sage has expanded `1 + 2*(x - 1)` and combined the terms.
- The last line adds the two plots and the console draws them: the parabola in blue and the tangent in red, touching it at (1, 1).

It's the line from exercise 3 in chapter 5, and now you know where it comes from.

### 4 · The rules, in full view

You can recognize the differentiation rules in Sage's answers, even if it writes them in its own order.

```{code-cell} sage
var('y')
a = diff(sin(x^2), x)
b = diff(x^2*sin(x), x)
c = diff(x^x, x)
d = diff(x^2*y + y^3, y)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/07-derivatives-4.json","config":{"titulo":"Chain, product and partial derivatives","etiqueta":"diff · rules","idea":"a is the chain rule: the derivative of the outside, cos(x^2), times the derivative of the inside, 2x. b is the product rule. c, x^x, needs logarithms. d differentiates with respect to y and treats x as a number: it is a partial derivative.","columnas":["a","b","c","d"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `a` is `2*x*cos(x^2)`: the **chain rule**. The cosine of the inside times the derivative of the inside.
- `b` is `x^2*cos(x) + 2*x*sin(x)`: the **product rule**, *u* ′*v* + *uv* ′, written in a different order.
- `c` is `x^x*(log(x) + 1)`. *x*^*x* isn't one of the powers or exponentials in a table of derivatives: you differentiate it by writing it as *e*^(*x* log *x*). In Sage, `log` is the **natural** logarithm.
- `d` is `x^2 + 3*y^2`: the **partial derivative** with respect to `y`. The `x` is treated as a fixed number.

To differentiate with respect to two variables in a row, you write both: `diff(x^2*y + y^3, x, y)` gives `2*x`.

::::{div}
:class: afondo
### 5 · Differentiating with decimals

Let's go back to the secant from section 1, but now with decimals in `RR` instead of fractions. It looks like the same thing: *h* = 10⁻⁴, 10⁻⁸, 10⁻¹², 10⁻¹⁶, closer and closer to 0.

```{code-cell} sage
def slope(h):
    return ((1 + h)^2 - 1)/h

for k in [4, 8, 12, 16]:
    print(k, slope(10.0^-k))
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/07-derivatives-5.json","config":{"titulo":"When h is too small","etiqueta":"RR · 53 bits","idea":"With decimals, the slope gets closer to 2 until h = 10^-8, and then it gets worse. With h = 10^-16, 1 + h is already exactly 1 in RR: the numerator is 0, and so is the slope. Subtracting two almost equal numbers loses the good digits.","columnas":["k"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- With *k* = 4 you get `2.00009999999917`: almost 2.0001, as it should be.
- With *k* = 8 you get `1.99999998784506`: very close to 2, but now with an error in the eighth digit.
- With *k* = 12 you get `2.00017780116468`: **worse** than with *k* = 4, even though *h* is much smaller.
- With *k* = 16 you get `0.000000000000000`. The derivative of *x*² at 1 isn't 0: the calculation has broken down.

A decimal in `RR` stores about 16 significant digits (53 bits). `1 + 10.0^-16` would need 17 digits to store the 1 at the end, and it's rounded to exactly `1`. So the numerator is 1² − 1 = 0, and the slope is 0. With *h* = 10⁻¹² not everything is lost, but most of the digits are: (1 + *h*)² − 1 subtracts two almost equal numbers, and the digits that are left are mostly rounding error. This is **cancellation**.

With fractions, on the other hand, `slope(1/10^16)` gives `20000000000000001/10000000000000000`, exact. And with `diff` there is no *h*: there is no cancellation. The lab also runs all of this program: the mini-Sage does the same 53-bit calculations as Sage.
::::

:::{admonition} The same idea in three languages
:class: seealso
The derivative of sin(*x*²) and the derivative of *x*² at 1 (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with Symbolics 7.49 and ForwardDiff 1.5):

| | Sage | Python with SymPy | Julia |
|---|---|---|---|
| Differentiating sin(*x*²) | `diff(sin(x^2), x)` | `diff(sin(x**2), x)` | `expand_derivatives(Differential(x)(sin(x^2)))` |
| Result | `2*x*cos(x^2)` | `2*x*cos(x**2)` | `2cos(x^2)*x` |
| Second derivative of *x*³ − 2*x* | `diff(f, x, 2)` gives `x \|--> 6*x` | `diff(x**3 - 2*x, x, 2)` gives `6*x` | `expand_derivatives((Differential(x)^2)(x^3 - 2x))` gives `6x` |
| Derivative of *x*² at 1.0, without a formula | — | — | `ForwardDiff.derivative(t -> t^2, 1.0)` gives `2.0` |

All three differentiate with rules, without getting close with numbers. Julia also has a third way that is widely used in science: ForwardDiff's **automatic differentiation**. It calculates the derivative of a program with decimals, but without secants or *h*, and that is why it gives exactly `2.0`, without the cancellation from section 5.
:::

## Connections

- The derivative tells you where the function goes up and down, and where its extrema are: where `diff(f, x)` is positive, *f* increases. With `solve`, from chapter 10, you can find the points where the derivative is zero.
- The second derivative, `diff(f, x, 2)`, gives the concavity: ∩ is *concave down* (*f* ″ < 0) and ∪ is *concave up* (*f* ″ > 0). Watch out if you read AC Institut's materials in Spanish: there, ∩ is called *convexa* and ∪ is called *cóncava*.
- The successive derivatives at a point, divided by factorials, are the coefficients of the Taylor polynomial, in chapter 9.
- The cancellation from section 5 comes back in Part V, in the chapter **Exact versus approximate**.

## What is still missing

Differentiating gives the slope of a function at every point. Can we go the other way? If you know that the slope of a function is 2*x* at every point, which function is it? And what is the area under the parabola between 0 and 1? That's the **integral**, chapter 8, with its exact version and its numerical version.

## Exercises

1. **Powers.** What do `diff(x^5, x)` and `diff(1/x, x)` give?

2. **Function or expression.** With `f(x) = x^3 - 2*x`, what is the difference between `diff(f, x)` and `diff(f(x), x)`? Which of the two can be evaluated by writing `(2)`?

3. **Second derivative.** What is the second derivative of `x^4` at *x* = 1?

4. **Name the rule.** What does `diff(exp(x)*cos(x), x)` give? Which rule is used?

5. **Tangent.** Use Sage to calculate the tangent line to `x^3` at *x* = 1. What equation do you get?

6. **Trace by hand.** What does this program print?

   ```sage
   def slope(h):
       return ((2 + h)^2 - 4)/h

   for k in [1..3]:
       print(slope(1/10^k))
   ```

::::{div}
:class: afondo
7. **The best h.** With the `slope` from section 5, try `slope(10.0^-k)` for *k* from 1 to 16. Which *k* gets closest to 2?

8. **No cancellation.** What does `slope(1/10^16)` give with the `slope` from section 5? Why is there no cancellation?
::::

## Answers

1. `5*x^4` and `-1/x^2`.
2. `diff(f, x)` is the function `x |--> 3*x^2 - 2`, with the label `x ↦ SR`; `diff(f(x), x)` is the expression `3*x^2 - 2`, in `SR`. Only the first one can be evaluated with `(2)`: it gives `10`. The second one needs `(x=2)`.
3. `12`. `diff(x^4, x, 2)` gives `12*x^2`, which at 1 is 12.
4. `cos(x)*e^x - e^x*sin(x)`. It's the **product rule**: the derivative of *e*^*x* is *e*^*x*, and the derivative of cos *x* is −sin *x*.
5. `t(x) = 3*x - 2`: *f*(1) = 1 and *f* ′(1) = 3, so *t*(*x*) = 1 + 3(*x* − 1).
6. `41/10`, `401/100` and `4001/1000`. The slope is 4 + *h*, and it tends to 4, the derivative of *x*² at 2.

::::{div}
:class: afondo
7. With *k* = 8, which gives `1.99999998784506`. Before that, *h* is still large; after it, cancellation wins. For this calculation, the best *h* is around the square root of the precision, about 10⁻⁸.
8. `20000000000000001/10000000000000000`, that is, exactly 2 + 10⁻¹⁶. With fractions there is no rounding: (1 + *h*)² − 1 is calculated without losing a single digit.
::::
