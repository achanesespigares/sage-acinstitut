---
title: Plots in 2D and 3D
subtitle: What lies behind a curve on the screen
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

With `f(x) = x^2 - 1`, Sage calculates `f(2) = 3`, `f(0) = -1`, `f(1/2) = -3/4`… But on the board, a function isn't a list of values: it's a **curve**, the parabola that goes down to −1 and back up. To see it at a glance, you have to draw it.

In Sage, one line is enough: `plot(f, (x, -2, 2))`. The interesting part is what you don't see: to draw that curve, Sage evaluates the function more than two hundred times.

## The question

What is a plot to Sage: a picture or an object? What does it do internally to draw a curve, and who paints the picture in the end?

## The idea

`plot()` doesn't draw anything yet. It evaluates the function at many points in the interval and stores the result in a **graphics object**, of type `Graphics`. It's a value like any other: you can store it in a variable, add it to other plots and look inside it.

The picture appears at the end, when the console has to **show** that object. As in a Jupyter notebook with Sage, a line that is just a plot isn't printed: it's drawn. In the viewers in this chapter, the **Sage console** shows the picture, and the **Who does the calculation** box says who painted it:

- **matplotlib**, Python's plotting library, paints the 2D plots.
- **Tachyon**, a ray tracing program, takes the photo of the 3D plots.

## Building it

### 1 · Drawing a function

```{code-cell} sage
f(x) = x^2 - 1
p = plot(f, (x, -2, 2))
p
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/05-plots-1.json","config":{"titulo":"From a function to a curve","etiqueta":"plot · Graphics","idea":"plot() evaluates the function at many points and stores the result in a Graphics object: in memory, p isn't a picture. The picture appears on the last line, when the console has to show p, and matplotlib paints it.","columnas":["p"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `plot(f, (x, -2, 2))` takes the function and the interval: `x` goes from −2 to 2. An expression works just as well: `plot(x^2 - 1, (x, -2, 2))`.
- In memory, `p` is `Graphics object consisting of 1 graphics primitive`: a graphics object with one piece, the curve. Its label is `Graphics`, the type of the object: plots have no parent.
- The last line is `p`, by itself. It doesn't store anything: the console shows its value, and since it's a plot, it draws it. Matplotlib appears in the **Who does the calculation** box.

Anywhere other than the last line, you show a plot with `show(p)` or `p.show()`. And you save it to a file with `p.save("parabola.png")`; with the extension `.pdf` or `.svg`, it's saved in those formats.

### 2 · Adding plots

Plots can be **added**: `p + q` puts both in the same picture. That is how you overlay curves, points and text.

```{code-cell} sage
q = plot(sin(x), (x, 0, 2*pi), color='red')
r = plot(cos(x), (x, 0, 2*pi), color='green')
c = point((pi/4, sqrt(2)/2), size=60, color='black')
g = q + r + c
g
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/05-plots-2.json","config":{"titulo":"A picture made of pieces","etiqueta":"plot + plot + point","idea":"Each plot and each point is a Graphics object with one piece. When you add them, g has all three in the same picture: the console says “3 graphics primitives” and draws the sine, the cosine and a point where they cross.","columnas":["g"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `color='red'` is an **option**: a value passed to `plot` by name. There are many: `thickness=2` for the thickness, `linestyle='--'` for a dashed line, `legend_label='sin x'` for the legend.
- `point((pi/4, sqrt(2)/2), size=60)` draws a point. The coordinates can be exact: Sage turns them into decimals when it draws.
- `g` has **3 graphics primitives**, the three pieces. The point marks the first place where the two curves cross, at *x* = π/4.

### 3 · What is inside the curve

:::{tip} Predict
To draw the parabola between −2 and 2, how many points does Sage use: about ten, about two hundred or thousands?
:::

You can look inside a graphics object. `p[0]` is its first piece, the curve, and `len(p[0])` is the number of points that make it up.

```{code-cell} sage
f(x) = x^2 - 1
p = plot(f, (x, -2, 2))
n = len(p)
L = p[0]
m = len(L)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/05-plots-3.json","config":{"titulo":"A curve made of points","etiqueta":"p[0] · len","idea":"The curve is a broken line: about 230 points joined by segments so short that they look like a curve. plot() starts with 200 points spread out and adds more where the curve bends.","columnas":["n","m"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `n` is `1`: the plot has a single piece.
- `L` is that piece, a line: `Line defined by 235 points`.
- `m` is `235`. To draw the parabola, Sage has joined 235 points.

`plot()` starts with **200 points** spread over the interval, with a bit of randomness so that they don't always fall in the same places. Then it looks for the stretches where the curve bends and splits them with points in between, over and over, up to five times in a row. That is why the number isn't round, and why in your Sage it will be a little different every time: 229, 232, 240… (this book fixes the randomness so that the viewer always gives the same result). With `plot_points=20` it starts with 20, but for the parabola Sage ends up adding many more: you get about 60.

A curious effect: `plot()` calculates with numbers, not with letters. That is why it draws a Python function with an `if` correctly, like the absolute value `av` from chapter 4: `plot(av, (-2, 2))` gives the correct V, because `av` never receives `x`, only numbers.

### 4 · A surface in 3D

A function of two variables, *z* = *f*(*x*, *y*), is a surface. `plot3d` draws it, given the interval of each variable.

```{code-cell} sage
var('y')
s = plot3d(x^2 - y^2, (x, -1, 1), (y, -1, 1))
s
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/05-plots-4.json","config":{"titulo":"The saddle","etiqueta":"plot3d","idea":"plot3d calculates z = x^2 - y^2 on a grid of points and stores a surface. This book shows a still photo, taken by Tachyon. With “Real Sage”, the same surface appears in real 3D: you can turn it with the mouse or with your finger.","columnas":["s"],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `var('y')` creates the second variable. The console prints `y`, which is what `var` returns.
- `s` is a `Graphics3d Object`. Its label is its type, `ParametricSurface`: a surface.
- The surface goes up in the direction of *x* and down in the direction of *y*: it's the **saddle**, with a saddle point at the origin.

In a Sage notebook or in SageMathCell, a 3D plot isn't a photo: it's drawn with **three.js**, a 3D library for the browser, and you can turn it, zoom in and zoom out. Press **Real Sage** in the viewer and turn it.

::::{div}
:class: afondo
### 5 · Plots with controls: interact

In a Sage notebook, `@interact` turns a function into a small program with controls: every parameter with a default value becomes a control (here, a slider), and when you move it, Sage runs the function again and redraws.

```{anywidget} ../widgets/traza-sage.mjs
{"config":{"tipo":"sagereal","titulo":"The parabola with a slider","etiqueta":"@interact · only in real Sage","idea":"interact needs a Sage notebook or SageMathCell: the viewer can't run it step by step. Press the button, move the slider and watch how the parabola changes with a.","codigo":"@interact\ndef _(a=slider(-2, 2, 1/2, default=1)):\n    show(plot(a*x^2, (x, -2, 2), ymin=-4, ymax=4))"}}
```

- `slider(-2, 2, 1/2, default=1)` is a slider from −2 to 2, in steps of one half, that starts at 1.
- Every time you move it, Sage calls the function with the new value of `a` and runs `show(...)`, which draws the parabola *a*·*x*².
- `ymin=-4, ymax=4` fixes the height of the picture. Without that, Sage would adjust it to each curve, and when you moved the slider it would look as if the parabola didn't change.
- The function is called `_`, a name that isn't going to be used: what matters is what it draws.

With a negative *a*, the parabola opens downward; with *a* = 0, it's the line *y* = 0.
::::

:::{admonition} The same idea in three languages
:class: seealso
The parabola *y* = *x*² − 1 between −2 and 2 (checked with Sage 10.8, SymPy 1.14 and Julia 1.13 with Plots 1.41):

| | Sage | Python with SymPy | Julia with Plots |
|---|---|---|---|
| Drawing it | `plot(x^2 - 1, (x, -2, 2))` | `plot(x**2 - 1, (x, -2, 2))` | `plot(x -> x^2 - 1, -2, 2)` |
| Who paints it | matplotlib | matplotlib | GR (by default) |
| Points in the curve | about 230: it starts with 200 and adds more where the curve bends | 1,000, evenly spaced | 89: it chooses them by how much the curve bends |
| Putting two curves together | `p + q` | `p.extend(q)` | `plot!(…)` adds to the last picture |

All three turn the curve into a broken line; what changes is how many points they use and how they space them. SymPy, by default, spaces 1,000 points evenly. Sage and Julia look at the shape of the curve and put more points where they are needed.
:::

## Connections

- Plots will be with you all through Part II: the tangent line for derivatives, the area under the curve for integrals, and the Taylor polynomials getting closer and closer to a function.
- With `point`, `line` and `polygon` you can draw vectors and regions, if you want to see what Part III calculates, and `graph.plot()` draws the graphs in Part IV.
- The fact that a curve is a broken line is the first appearance of an idea that comes back in Part V: exact versus approximate. `f` is exact; its picture isn't.

## What is still missing

The parabola of `x^2 - 1` crosses the *x*-axis at two points, and you can see them in the picture: at −1 and at 1. But the picture only suggests: is it exactly 1, or 0.9999? And what about a function like `sin(x)/x` near 0, where it can't be calculated? The picture doesn't say. For that you need the first concept of calculus: the **limit**, in chapter 6, which opens Part II.

## Exercises

1. **Reading the object.** What does Sage show in memory for `plot(x^3, (x, -1, 1))`? What about `plot(x^3, (x, -1, 1)) + plot(x, (x, -1, 1))`?

2. **Options.** Draw `cos(x)` between 0 and 2π in green, with thickness 3 and a dashed line.

3. **Three pieces.** Draw the parabola `x^2`, the line `2*x - 1` and the point `(1, 1)` in the same plot. What is special about the line and the point?

4. **Counting points.** How many points does `plot(x^2, (x, -2, 2), plot_points=20)[0]` have? Why don't you get exactly 20?

5. **plot and def.** With the function `av` from chapter 4, what does `plot(av, (-2, 2))` draw? Why doesn't the `if` go wrong here?

6. **A surface.** Draw `plot3d(x^2 + y^2, (x, -1, 1), (y, -1, 1))`. What shape is it? Where is its lowest point?

::::{div}
:class: afondo
7. **Another slider.** Change the `interact` program so that it draws `a*sin(x)` between 0 and 2π. What does `a` do to the curve?

8. **Saving the picture.** What does `p.save("parabola.svg")` print in the console? Where does the file end up?
::::

## Answers

1. `Graphics object consisting of 1 graphics primitive`, and for the sum, `Graphics object consisting of 2 graphics primitives`.
2. `plot(cos(x), (x, 0, 2*pi), color='green', thickness=3, linestyle='--')`.
3. `plot(x^2, (x, -2, 2)) + plot(2*x - 1, (x, -2, 2)) + point((1, 1), size=60)`. The line is the **tangent** to the parabola at the point (1, 1): it touches the parabola there without crossing it. It will be back in the chapter on derivatives.
4. About 60, different every time (58, 60, 63…). `plot` starts with 20 points and, since with so few the parabola looks jagged, it splits the stretches and adds many more.
5. The V of the absolute value, correct. `plot` calls `av` with numbers (decimals), never with `x`, so the `if` can always decide.
6. A bowl, a paraboloid: it goes up in every direction. Its lowest point is the origin, (0, 0, 0).

::::{div}
:class: afondo
7. `show(plot(a*sin(x), (x, 0, 2*pi), ymin=-2, ymax=2))`. `a` stretches or shrinks the wave vertically, and |*a*| is its **amplitude**. With a negative `a`, the wave is flipped upside down.
8. Nothing: `save` doesn't return any value, so the console prints nothing. The file ends up in the folder Sage is working in, in the format given by the extension: here, SVG.
::::
