---
title: The preparser
subtitle: What Sage does to your code before Python sees it
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Copy these two lines into Python, in the Python book or in any interpreter:

```python
7^2
1/3
```

Python answers `5` and `0.3333333333333333`. Now type them in Sage: it answers `49` and `1/3`. And yet Sage is Python on the inside: every Sage program ends up being run by Python. How can the same text give different results?

## The question

What happens to your code between the moment you write it and the moment Python runs it? And what are the consequences?

## The idea

Before running anything, Sage passes your code through the **preparser**: a text-to-text translator that turns the way we write math on the board into Python. The four rules you'll notice most:

| You write | The preparser writes | Why |
|---|---|---|
| `7` | `Integer(7)` | every whole number becomes a Sage integer, in `ZZ` |
| `0.5` | `RealNumber('0.5')` | every decimal becomes a Sage decimal, in `RR` |
| `7^2` | `Integer(7)**Integer(2)` | `^` is the power operator, which in Python is written `**` |
| `[1..5]` | `(ellipsis_range(Integer(1),Ellipsis,Integer(5)))` | the list of numbers from 1 to 5 |

Then Python runs the translated text. `1/3` reaches Python as `Integer(1)/Integer(3)`: a division between two Sage integers, which gives the exact fraction.

:::{important} The preparser doesn't calculate
The preparser only changes text: it doesn't know the value of any variable, and it doesn't run anything. That is why it translates `7^2` and `a^b` the same way: both become `**`. What happens next is up to Python, with the Sage numbers the preparser has put there.
:::

## Building it

### 1 · Seeing the translation

The viewers in the book show the translation of each line in the box **The Sage preparser rewrites it like this**. But you don't need a viewer to see it: the preparser is a Sage function, `preparse()`. You give it a string and it returns another string, the translated code.

```{code-cell} sage
a = preparse("2^10 + 1/3")
b = preparse("x = 0.5")
c = preparse("[1..5]")
d = preparse("print('2^10')")
a
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/02-preparser-1.json","config":{"titulo":"The translator, in full view","etiqueta":"preparse() · string to string","idea":"preparse() takes a string and returns the translated code, also as a string: notice that a, b, c and d are str. Look at d: whatever is inside quotes is left alone.","columnas":["a","b"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

All four results are strings (`str`): `preparse()` doesn't run the code, it only translates it. In `d`, what is inside the quotes stays the same: `'2^10'` is a string, not a calculation, and the preparser leaves it alone. That is why `print('2^10')` prints `2^10` just as it is.

### 2 · Powers, and Python's `^`

In Python, `^` isn't the power operator: it's the **bitwise exclusive or**, an operation on the binary digits of the numbers. `7` in binary is `111` and `2` is `010`; the exclusive or puts a 1 where the digits are different and gives `101`, which is `5`. That is why Python answers `5` to `7^2`.

In math, `^` is used for powers, so Sage changes its meaning: the preparser turns `^` into `**`. And in case you ever need the exclusive or, in Sage it's written `^^`.

:::{tip} Predict
`7r` is a “raw” 7: the `r` tells the preparser not to turn it into a Sage integer. What will `1r/3r` give: the fraction `1/3` or the Python decimal `0.3333333333333333`?
:::

```{code-cell} sage
p = 7^2
q = 7^^2
r = 7**2
s = 7r^2
t = 1r/3r
u = 7r/2
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/02-preparser-2.json","config":{"titulo":"Powers, exclusive or and raw numbers","etiqueta":"^ · ^^ · r","idea":"^ and ** both calculate powers; ^^ is Python's exclusive or. With the r, the number stays in Python: 1r/3r is a Python division and gives a float. But a single Sage number, like the 2 in 7r/2, is enough to go back to the fraction.","columnas":["p","q","s","t","u"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `p` and `r` are `49`: `^` and `**` are the same operation.
- `q` is `5`: the usual exclusive or, with `^^`.
- `s` is `49`, but with the gray label `int`: the 7 was raw, and when a Python number is raised to a Sage integer, Sage leaves the calculation to Python.
- `t` is `0.3333333333333333`, a Python `float`. Without Sage numbers, `/` goes back to being Python's division.
- `u` is `7/2`, in `QQ`. The 7 was raw, but the 2 wasn't: the preparser turned it into `Integer(2)`, and when a Python integer is divided by a Sage one, Sage converts the Python one and gives the fraction.

Raw numbers are useful for only a few things, but they explain a lot. They are the way to see, inside Sage, how Python would behave without the preparser.

### 3 · Ranges that include both ends

In math, “from 1 to 5” includes the 5. In Python, `range(1, 5)` stops at 4. Sage adds a notation that is closer to what we write on the board:

- `[a..b]` is the list of integers from `a` to `b`, **both included**.
- `[a, b..c]` starts at `a`, moves in steps of `b - a` and doesn't go past `c`.

```{code-cell} sage
L = [1..5]
M = [2, 4..12]
N = [10, 7..0]
n = len([1..100])
p = sum([1..100])
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/02-preparser-3.json","config":{"titulo":"From 1 to 5, including the 5","etiqueta":"[a..b] · [a, b..c]","idea":"[1..5] includes the 5. [2, 4..12] goes up by 2 and [10, 7..0] goes down by 3 without going past 0, so it ends at 1.","columnas":["n","p"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

`M` goes up by 2 as far as 12. `N` goes down by 3 from 10: 10, 7, 4 and 1, because the next one, −2, would go past 0. And Gauss's sum takes care of itself: `sum([1..100])` gives `5050`.

The items in `L` are Sage integers: in the preparser box you can see that the ends reach Python as `Integer(1)` and `Integer(5)`, and `ellipsis_range` builds the list with Sage integers. On the other hand, `n`, which comes from `len()`, has the gray label `int`: it's a Python integer, as in the previous chapter.

With parentheses, `(1..5)`, the preparser writes `ellipsis_iter` instead of `ellipsis_range`: the numbers are generated one at a time, as they are asked for, without storing the whole list. To see them all, `list((1..5))` gives `[1, 2, 3, 4, 5]`.

::::{div}
:class: afondo
### 4 · Where the preparser works

The preparser works everywhere you write Sage: the console, Jupyter notebooks with Sage, SageMathCell and files with the **`.sage`** extension. When you run a `.sage` file, Sage translates all of it, and it does so in a slightly different way: each number is created only once, at the beginning, even if it is repeated.

```{code-cell} sage
from sage.repl.preparse import preparse_file
code = "a = 2^10\nb = a + 1\n"
print(preparse_file(code))
```

`preparse_file()` isn't loaded by default, which is why the first line imports it. The program prints this:

```text
_sage_const_2 = Integer(2); _sage_const_10 = Integer(10); _sage_const_1 = Integer(1)
a = _sage_const_2 **_sage_const_10 
b = a + _sage_const_1 
```

On the other hand, the preparser **doesn't touch** `.py` files. If you write a Python module that uses Sage, you start with `from sage.all import *` and you write Python: `Integer(2)**10` instead of `2^10`, and `QQ(1)/3` instead of `1/3`. That is how you use Sage from a Python program, for example with passagemath, the version of Sage that is installed with `pip`.

The preparser has a few more options. The most curious one is **implicit multiplication**: with `implicit_multiplication(True)`, the preparser accepts `2x + 3y` and translates it to `Integer(2)*x + Integer(3)*y`, as on the board. It's off by default, because it's easy to make mistakes with it, and you turn it back off with `implicit_multiplication(False)`.
::::

:::{admonition} The same idea in three languages
:class: seealso
How to write a power, one third and a range that includes both ends:

| | Sage | Python | Julia |
|---|---|---|---|
| 2 to the power of 10 | `2^10` or `2**10` | `2**10` (`2^10` gives `8`) | `2^10` |
| One third, exact | `1/3` | `Fraction(1, 3)` | `1//3` |
| Just `1/3` | the fraction `1/3` | `0.3333333333333333` | `0.3333333333333333` |
| From 1 to 5 | `[1..5]` | `list(range(1, 6))` | `collect(1:5)` |

Julia and Sage write powers as on the board, each in its own way: Julia because its `^` has been used for powers from the start, and Sage because the preparser translates it. Python keeps `^` for the exclusive or.
:::

## Connections

- The preparser does much more than what you've seen here. `f(x) = x^2` defines a mathematical function, and `R.<t> = PolynomialRing(QQ)` creates a polynomial ring with its variable. You'll see them in chapters 4 and 18.
- The Sage integers that the preparser puts in are what make the calculations in chapter 1 exact. Part V explains what they are internally.
- The ranges `[a..b]` will be back in the loops and sums of Parts II and IV.

## What is still missing

In chapter 1, `pi` didn't turn into a decimal: Sage stored it as the number π, exact. It does the same with `sqrt(2)`, the square root of 2. And the preparser translates `f(x) = x^2` by creating a “variable” `x` that has no value at all. What kind of object is that `x`, and what can you do with it? In the next chapter, **Symbolic variables and expressions**, Sage starts doing algebra.

## Exercises

1. **Read the translation.** What does `preparse("2^3^2")` return? What is `2^3^2`: 64 or 512?

2. **The exclusive or.** What does `2^10` give in Python? What about `2^^10` in Sage? Explain why they match.

3. **Ranges.** Write the list of multiples of 5 from 0 to 30 with `[a, b..c]`. How many items does `[1..100]` have?

4. **Whose number is it?** What do `type(2)` and `type(2r)` give? What about `2r/4` and `2r/4r`?

5. **Trace by hand.** What are `b` and `c`, and what type are they?

   ```sage
   a = 10r
   b = a / 4
   c = a / 4r
   ```

6. **What isn't translated.** What does `print("1/3 is", 1/3)` print? Why doesn't the first `1/3` turn into a fraction?

::::{div}
:class: afondo
7. **The whole file.** What is the difference between what `preparse("a = 2 + 2")` and `print(preparse_file("a = 2 + 2"))` show? (Remember to import `preparse_file` first.)

8. **Implicit multiplication.** With `implicit_multiplication(True)`, what does `preparse("2x + 1")` return? Turn it off afterward with `implicit_multiplication(False)`.
::::

## Answers

1. `'Integer(2)**Integer(3)**Integer(2)'`, and `2^3^2` is `512`. Powers are grouped from right to left: it's `2^(3^2)` = `2^9`, not `(2^3)^2`.
2. `8` in both. In binary, 2 is `0010` and 10 is `1010`; the exclusive or gives `1000`, which is 8. In Python it's written `^`; in Sage, `^^`, because `^` is already used for powers.
3. `[0, 5..30]`, which gives `[0, 5, 10, 15, 20, 25, 30]`. And `len([1..100])` gives `100`: both ends count.
4. `<class 'sage.rings.integer.Integer'>` and `<class 'int'>`. `2r/4` gives the fraction `1/2`, because the 4 is Sage's; `2r/4r` gives `0.5`, a `float`, because both are Python's.
5. `b` is `5/2`, in `QQ`: the preparser turns the 4 into a Sage integer. `c` is `2.5`, a Python `float`: both numbers are raw.
6. It prints `1/3 is 1/3`. The first `1/3` is inside quotes: it's a string, and the preparser doesn't touch strings. The second one is code, and gives the fraction.

::::{div}
:class: afondo
7. `preparse("a = 2 + 2")` gives `'a = Integer(2) + Integer(2)'`. `preparse_file` creates the 2 only once, on the first line, `_sage_const_2 = Integer(2)`, and on the second it writes `a = _sage_const_2  + _sage_const_2`.
8. `'Integer(2)*x + Integer(1)'`.
::::
