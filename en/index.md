---
title: Mirar y ver · SageMath
subtitle: how your code thinks
---

A book for learning SageMath by watching how each program thinks: line by line, with the memory in full view. *Mirar y ver* is Spanish for “to look and to see”. This is the fourth book in the collection, after the ones on Python, R and Julia, and it follows the same method. Each idea starts from an everyday situation, is built with code and is checked by watching the program run.

SageMath, or just Sage, is a free, open-source mathematics system. On the outside, it looks almost like Python. On the inside, it brings together hundreds of specialized programs, also open source, that work as a team: one factors, another integrates, another stores the huge numbers. This book tells you about both sides: how to ask Sage for something, and who does the work internally.

## One book, two routes

Like the IB courses, with their standard level and their higher level, this book has **two routes** that live side by side on the same pages.

- The **core route** is the one everybody follows: the idea with a worked example, the code visualized step by step and the exercises. It works for class and for learning on your own.
- The **In depth** sections have a black label. They explain how Sage works internally and how professionals work with it. You can skip them without losing the thread.

Choose your route here. Your choice is remembered throughout the book, and you can change it whenever you like from any chapter.

```{anywidget} ./widgets/rutas.mjs
{}
```

## What's here now

The book is complete: five parts and two projects. Start with [How to read this book](chapters/00-how-to-read.md) and go on to [Sage as an exact calculator](chapters/01-calculator.md). In the [lab](chapters/lab.md) you can write your own Sage program and watch it run step by step, right here in the browser, or send it to full Sage with one button. The complete plan:

| Part | Chapters |
|---|---|
| I · First steps | [Sage as an exact calculator](chapters/01-calculator.md) · [The preparser](chapters/02-preparser.md) · [Symbolic variables and expressions](chapters/03-symbolic.md) · [Functions](chapters/04-functions.md) · [Plots in 2D and 3D](chapters/05-plots.md) |
| II · Calculus | [Limits and continuity](chapters/06-limits.md) · [Derivatives](chapters/07-derivatives.md) · [Exact and numerical integrals](chapters/08-integrals.md) · [Series, Taylor and sums](chapters/09-series.md) · [Equations and systems](chapters/10-equations.md) · [Differential equations](chapters/11-differential-equations.md) |
| III · Linear algebra | [Vectors and matrices over ℚ, ℝ and GF(p)](chapters/12-matrices.md) · [Systems, rank and Gauss step by step](chapters/13-gauss.md) · [Determinants and inverses](chapters/14-determinants.md) · [Kernel, image and bases](chapters/15-kernel.md) · [Eigenvalues, diagonalization and Jordan](chapters/16-eigenvalues.md) |
| IV · Numbers and structures | [Primes, gcd and congruences](chapters/17-primes.md) · [Polynomials and rings](chapters/18-polynomials.md) · [Combinatorics and probability](chapters/19-combinatorics.md) · [Graphs](chapters/20-graphs.md) |
| V · Inside Sage | [Parents and elements](chapters/21-parents.md) · [Coercion](chapters/22-coercion.md) · [Exact versus approximate](chapters/23-exact-and-approximate.md) · [What lies underneath](chapters/24-under-the-hood.md) · [Doctests, Jupyter notebooks and Cython](chapters/25-doctests-cython.md) |
| Projects | [Toy RSA for the classroom](chapters/26-rsa.md) · [An exercise maker](chapters/27-exercise-maker.md) |

:::{note} How to cite this book
Chanes Espigares, A. (2026). *Mirar y ver · SageMath · cómo piensa tu código* (version 0.1.0). AC Institut. [https://doi.org/10.5281/zenodo.25641594](https://zenodo.org/records/25641594)

That reference is for the original Spanish edition; you're reading its English translation. The version cited is stored on Zenodo and doesn't change. To recommend the book, use [https://doi.org/10.5281/zenodo.25641592](https://zenodo.org/records/25641592), which always leads to the latest one.
:::

:::{note} License
Text, diagrams, design and lab: [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.en) © Antonio Chanes Espigares. In addition, the example programs in the book and in the lab may be freely copied, changed and shared for learning or teaching.
:::
