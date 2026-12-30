---
title: Lab
subtitle: Your own Sage, step by step, in the browser (under construction)
---

In the other books in the collection, the lab runs your code in the browser itself and draws it step by step, like the viewers in the chapters. With Sage there is nothing ready-made for that: full Sage doesn't fit in a browser. So this lab brings together **as much as you can have today**: a small Sage that runs right here and is drawn step by step, and full Sage one button away. It will grow along with the book.

:::{important} What there is today
| | What it is | Status |
|---|---|---|
| **Sage in the browser** | Your program, run and drawn right here, as in the chapters | Works with integers, fractions and decimals; it grows with the book |
| **Real Sage on the page** | Full Sage in SageMathCell, Sage's public server, without leaving this page | Works |
| **Sage in the cloud with a notebook** | CoCalc, for saving your work | Works, with an account |
| **Sage on your computer** | Sage installed on your own machine: the way to do serious work | Works |
:::

## 1 · Sage in the browser

Write your program, or pick an example, and press **Run and watch**. The **Real Sage** button runs that same program with full Sage, just below.

```{anywidget} ../widgets/traza-sage.mjs
{"config":{"tipo":"laboratorio"}}
```

:::{note} How it works internally
Sage is Python plus hundreds of compiled programs (PARI, FLINT, Maxima, GAP…), and that doesn't fit in a browser. What runs here is real Python, thanks to [Pyodide](https://pyodide.org/), with a **mini-Sage** written for this book. It does the same thing Sage does with integers (`ZZ`), fractions (`QQ`) and 53-bit decimals (`RR`): each value with its parent, the coercion between them and the same way of printing them. Before that, your program goes through the **Sage preparser**, the very one Sage uses, copied as is. The tracer is also the same one that draws the chapters.

To keep it from straying even a hair from Sage, a test suite runs each program with mini-Sage and with real Sage, and compares the two traces step by step: values, parents, console, errors and who does the calculation. When there is something it can't do, such as a symbolic variable or an integral, **it says so** and sends you to real Sage, instead of making up a result.
:::

## 2 · Real Sage on the page

Below every viewer in the chapters, and here in the lab, the **Real Sage** button opens the program in [SageMathCell](https://sagecell.sagemath.org/), Sage's public server. The program travels there, runs with full Sage and the answer comes back. You can change it and press **Run in Sage** again as many times as you like.

Keep three things in mind:

- **It needs a connection.** The calculation isn't done on your computer but on the server.
- **It only shows the last line.** SageMathCell prints the value of the last line of the program, not of every line as the console does. To see anything else, use `print()`.
- **We didn't make it.** SageMathCell is a public service of the Sage project. Treat it with care.

## 3 · Sage in the cloud with a notebook

To save what you do and come back another day, [CoCalc](https://cocalc.com/features/sage) offers Jupyter notebooks with Sage. All you need is a free account. Free accounts have limits on memory and disk space, and the paid ones give you more resources.

## 4 · Sage on your computer

This is the way to do serious work. The [official installation guide](https://doc.sagemath.org/html/en/installation/index.html) recommends:

- **macOS**: the Sage app prepared by the 3-manifolds project, signed and ready to install, or conda as on Linux.
- **Linux**: conda. With [Miniforge](https://github.com/conda-forge/miniforge) installed, type in the terminal:

  ```text
  conda create -n sage sage python=3.13
  conda activate sage
  sage
  ```

- **Windows**: the official guide installs Sage inside Ubuntu, which runs on Windows thanks to WSL 2, and uses conda in there.

There is another, lighter way, the one this book uses to check its traces: [passagemath](https://github.com/passagemath/passagemath), a variant of Sage split into packages that are installed with `pip`, on Linux and macOS.

```text
pip install passagemath-standard
```

Then, in Python, `from sage.all import *` loads Sage.
