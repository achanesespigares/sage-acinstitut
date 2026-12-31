---
title: How to read this book
---

Every chapter follows the same path, the steps of the genetic-constructive method:

1. An everyday **starting point**.
2. The **question** that generalizes it.
3. The smallest **idea** that holds it up.
4. **Building it** with code.
5. The **connections** to other topics.
6. **What is still missing**: something the chapter leaves open, which leads to the next one.

## The two routes

What isn't essential goes in sections marked **In depth**, with their black label and a line down the left side. If you follow the core route, you can hide them with the switch at the start of every chapter. That way, what you read never skips a step.

```{anywidget} ../widgets/rutas.mjs
{}
```

:::{div}
:class: afondo
This is an “In depth” section. If you choose the core route, it disappears from the page.
:::

## The viewers

Below the key programs there is a viewer. The traces are not hand-made drawings: they come from running the program with real Sage, line by line. This is the first one:

```{code-cell} sage
a = 2^10
b = a / 3
c = b + 0.5
n = len([1, 2, 3])
factor(a)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/00-how-to-read-1.json","config":{"titulo":"What the viewer sees","etiqueta":"parents · preparser · engine","idea":"Each value carries the label of its parent: ZZ, QQ, RR… or int if it comes from Python. Also look at how Sage rewrites each line before running it, and who does the calculation.","columnas":["a","b","c","n"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

This is how you use it:

- **Step ▶** runs the next line; **◀** goes back; **Play** moves forward on its own.
- The line marked with **▶** is the one that just ran.
- **Memory** shows each variable with the label of its **parent**, the set of numbers it belongs to. `a` is 1024 and lives in `ZZ`, the integers. `b` is 1024/3 and lives in `QQ`, the rational numbers: Sage doesn't round, it stores the exact fraction. `c` lives in `RR`, the real numbers with 53 bits of precision, which is what Sage calls decimals. If you hold your finger or the mouse over the label, you see the parent's full name: *Integer Ring*, *Rational Field*… Whatever just changed is highlighted in burgundy.
- A gray label, like the one on `n`, warns you that the value **is not from Sage but from Python**. `len()` is a Python function and returns a Python `int`, not a Sage integer. Most of the time it makes no difference, but sometimes it does, and then it helps to see it.
- The box **The Sage preparser rewrites it like this** shows what Sage does to your line before running it. Sage is Python on the inside, and Python doesn't read `2^10` as a power or `1/3` as a fraction. So Sage translates: `2^10` becomes `Integer(2)**Integer(10)` and `0.5` becomes `RealNumber('0.5')`.
- The box **Who does the calculation** says which program inside Sage did the work on that line: GMP for integers and fractions, MPFR for decimals, FLINT for factoring an integer, Maxima for integrating… It only appears when we can be sure. When we can't, nothing is made up.
- The **local** variables of a function appear in their own frame, and disappear when the call ends.
- When the program evaluates a condition, you see it in three stages: the expression, the expression with the values it has at that moment, and the result (`True` or `False`).
- The **trace table** fills itself in, one row per line or per pass of the loop.
- **Prediction mode** covers with “?” whatever is about to change in the next step, so you can think about it before you see it. **Present** makes the viewer full screen, for class.
- **Real Sage** opens the same program below the viewer in SageMathCell, Sage's public server, so you can run it with full Sage and change it however you like.

The programs run as they would in the Sage console, the window where you type line by line. That is why the viewer's **console** shows the value of every line that isn't an assignment: in this program, the `2^10` that `factor(a)` returns. Keep in mind that the positions in a list start at **0**, as in Python. If you're coming from the Julia book, remember that positions started at 1 there.

## The same idea in three languages

Every chapter after this one has a box with the same problem solved in Sage, in Python (usually with SymPy) and in Julia (sometimes with Symbolics). It lets you see what is special to Sage and what they all have in common, and it connects this book with the others in the collection.
