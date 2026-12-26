---
title: Mirar y ver · SageMath
subtitle: cómo piensa tu código
---

Un libro para aprender SageMath viendo cómo piensa cada programa: línea a línea, con la memoria a la vista. Es el cuarto de la colección, después de los de Python, R y Julia, y está hecho con el mismo método. Cada idea parte de una situación cotidiana, se construye con código y se comprueba visualizando la ejecución.

SageMath, o Sage a secas, es un sistema de matemáticas libre. Por fuera se escribe casi como Python. Por dentro reúne cientos de programas libres especializados que trabajan juntos: uno factoriza, otro integra, otro guarda los números enormes. Este libro cuenta las dos cosas: cómo se le pide algo a Sage y quién lo hace por dentro.

## Un libro, dos rutas

Como los programas del IB con su nivel medio y su nivel superior, este libro tiene **dos rutas** que conviven en las mismas páginas.

- La **ruta base** es la que sigue todo el mundo: la idea con un ejemplo hecho, el código visualizado paso a paso y los ejercicios. Sirve para clase y para aprender solo.
- Los apartados **A fondo** llevan una cápsula negra. Cuentan cómo funciona Sage por dentro y cómo se trabaja con él como profesional. Se pueden saltar sin perder el hilo.

Elige aquí tu ruta. La elección se recuerda en todo el libro, y puedes cambiarla cuando quieras desde cualquier capítulo.

```{anywidget} ./widgets/rutas.mjs
{}
```

## Lo que hay ahora

El libro está completo: cinco partes y dos proyectos. Empieza por [Cómo leer este libro](capitulos/00-como-leer.md) y sigue con [Sage como calculadora exacta](capitulos/01-calculadora.md). En el [laboratorio](capitulos/laboratorio.md) puedes escribir tu propio programa de Sage y verlo ejecutarse paso a paso, aquí mismo, en el navegador, o pasarlo a Sage completo con un botón. El plan completo:

| Parte | Capítulos |
|---|---|
| I · Primeros pasos | [Sage como calculadora exacta](capitulos/01-calculadora.md) · [El preparador](capitulos/02-preparador.md) · [Variables simbólicas y expresiones](capitulos/03-simbolicas.md) · [Funciones](capitulos/04-funciones.md) · [Gráficos en 2D y 3D](capitulos/05-graficos.md) |
| II · Cálculo | [Límites y continuidad](capitulos/06-limites.md) · [Derivadas](capitulos/07-derivadas.md) · [Integrales exactas y numéricas](capitulos/08-integrales.md) · [Series, Taylor y sumas](capitulos/09-series.md) · [Ecuaciones y sistemas](capitulos/10-ecuaciones.md) · [Ecuaciones diferenciales](capitulos/11-diferenciales.md) |
| III · Álgebra lineal | [Vectores y matrices sobre ℚ, ℝ y GF(p)](capitulos/12-matrices.md) · [Sistemas, rango y Gauss paso a paso](capitulos/13-gauss.md) · [Determinantes e inversas](capitulos/14-determinantes.md) · [Núcleo, imagen y bases](capitulos/15-nucleo.md) · [Autovalores, diagonalización y Jordan](capitulos/16-autovalores.md) |
| IV · Números y estructuras | [Primos, mcd y congruencias](capitulos/17-primos.md) · [Polinomios y anillos](capitulos/18-polinomios.md) · [Combinatoria y probabilidad](capitulos/19-combinatoria.md) · [Grafos](capitulos/20-grafos.md) |
| V · Sage por dentro | [Padres y elementos](capitulos/21-padres.md) · [Coerción](capitulos/22-coercion.md) · [Exacto frente a aproximado](capitulos/23-exacto-aproximado.md) · [Qué hay debajo](capitulos/24-debajo.md) · [Doctests, cuadernos Jupyter y Cython](capitulos/25-doctests-cython.md) |
| Proyectos | [RSA de juguete para el aula](capitulos/26-rsa.md) · [Un fabricante de ejercicios](capitulos/27-fabricante.md) |

:::{note} Cómo citar este libro
Chanes Espigares, A. (2026). *Mirar y ver · SageMath · cómo piensa tu código* (versión 0.1.0). AC Institut. [https://doi.org/10.5281/zenodo.25641594](https://zenodo.org/records/25641594)

Esa versión está guardada en Zenodo y no cambia. Para recomendar el libro, usa [https://doi.org/10.5281/zenodo.25641592](https://zenodo.org/records/25641592), que lleva siempre a la última.
:::

:::{note} Licencia
Texto, diagramas, diseño y laboratorio: [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) © Antonio Chanes Espigares. Además, los programas de ejemplo del libro y del laboratorio pueden copiarse, modificarse y compartirse libremente para aprender o enseñar.
:::
