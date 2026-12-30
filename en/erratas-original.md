# Erratas del original (SageMath)

Lo que está mal o despista en el libro en español, visto al traducirlo. El español no se toca: se corrige cuando Tony lo diga.
En inglés ya está bien donde se dice.

## Capítulo 1 · Sage como calculadora exacta

- **Solucionario, ejercicio 5.** Dice que la última línea escribe `0.500000000000000`. Escribe `1.00000000000000`: `b` vale `3/4` y se le suma `0.25`. (En inglés, corregido).

## Capítulo 2 · El preparador

- **La idea.** «Las tres reglas que más se notan», y la tabla tiene cuatro filas. (En inglés, *four*).
- **Ejercicio 1.** `3^2^2` no sirve para distinguir: `3^(2^2)` y `(3^2)^2` valen los dos 81, y el 6561 no sale de ninguna de las dos formas. Con `2^3^2` sí: 512 o 64. (En inglés, con `2^3^2`).
- **La grieta.** «En el capítulo 1, `pi` y `sqrt(2)` no se convertían en decimales»: `sqrt(2)` no sale en el capítulo 1. (En inglés, solo `pi`, y `sqrt(2)` como otro ejemplo).
- **Apartado 2, `s = 7r^2`.** «Los dos números eran de Python, porque el 7 era crudo»: el 2 no es crudo, y el preparador lo convierte en `Integer(2)`, como se ve en el visualizador. Da un `int` porque, si la base de la potencia es de Python, Sage pasa el exponente a `int` y deja la cuenta a Python (`Integer.__pow__` en `integer.pyx`). (En inglés, corregido).

## Capítulo 3 · Variables simbólicas y expresiones

- **Apartado 2.** «En el capítulo 1, `sqrt(2)` y `pi` no se convertían en decimales»: `sqrt(2)` no sale en el capítulo 1. (En inglés, solo `pi`).

## Capítulo 7 · Derivadas

- **Ejercicio 4.** Se titula «Cadena» y la respuesta dice (bien) que se usa la regla del producto: `exp(x)*cos(x)`. (En inglés, el título se cambia por *Which rule?*).

## Capítulo 9 · Series, Taylor y sumas

- **Apartado 1.** «Cada suma parcial es 2 − 1/2^k: le falta siempre la mitad del último término para llegar a 2». Le falta justo el último término (1/2^k), como dice bien el Punto de partida. (En inglés, corregido).
- **Apartado 3, texto y visualizador.** `0.841468253968254` y `0.841470984807897` coinciden en cuatro cifras decimales, no en cinco (la quinta es 6 en uno y 7 en el otro). (En inglés, corregido).

## Capítulo 10 · Ecuaciones y sistemas

- **Conexiones.** «Un bucle `for` con un `if` dentro, como los del capítulo 2»: en el capítulo 2 no hay ni bucles ni `if`. El primer `for` sale en el capítulo 6 y el `if`, en el 4. (En inglés, corregido).

## Capítulo 12 · Vectores y matrices

- **Conexiones.** «Las listas y el `for` del capítulo 2»: las listas, sí; el primer `for` sale en el capítulo 6. (En inglés, corregido).

## Capítulo 20 · Grafos

- **Apartado 4.** «`p = A.charpoly()` … Lo calcula LinBox, como en el capítulo 16»: en el capítulo 16 la matriz es de `QQ` y lo calcula FLINT (allí se dice bien). Aquí es de `ZZ`, y sí es LinBox. (En inglés, corregido).
- **Ejercicio 6.** «El grafo es simétrico»: quiere decir que las aristas van en los dos sentidos. Dicho así se confunde con las simetrías del apartado 5. (En inglés, *edges work in both directions*).

## Capítulo 22 · Coerción

- **La idea.** «Antes de sumar, multiplicar o comparar… Si no lo encuentra, da un `TypeError`»: al comparar no da error, da `False`, como dice bien el apartado 4. (En inglés, el error es solo al sumar o multiplicar).
- **Ejercicio 7.** Se titula «Tres precisiones» y solo hay dos (200 y 30 bits). (En inglés, *Two precisions*).

## Capítulo 23 · Exacto frente a aproximado

- **Apartado 1, Predice.** «Las dos sumas se escriben igual»: una se escribe `1` y la otra `1.00000000000000`. (En inglés, *Both sums look like 1*).

## Capítulo 24 · Qué hay debajo

- **Apartado 1.** «Cada línea la hace un programa distinto»: el entero y la fracción los calcula GMP los dos, como dice bien el visualizador. (En inglés, *three different programs do the work*).

## Capítulo 26 · RSA de juguete para el aula

- **El proyecto.** «RSA, el que protege las conexiones seguras de internet»: es uno de los que las protegen. En TLS 1.3, RSA ya no cifra las claves: solo firma. (En inglés, *one of the systems that protect secure connections*; la misma frase, en La grieta del capítulo 25).
- **Paso 6, Comprueba.** «Si alguien cambia… el orden de *p* y *q* en una fórmula, `sage -t` lo dice en el acto»: cambiar *p* por *q* no cambia nada, porque las fórmulas son simétricas. (En inglés, *makes a mistake in a formula*).
- **Paso 1.** «17 y 3120 no tienen ningún divisor común»: tienen el 1. (En inglés, *other than 1*).

## Capítulo 27 · Un fabricante de ejercicios

- **Reto 7.** Se titula «¿Cuántas hojas?», y lo que se cuenta son ecuaciones. (En inglés, *How many equations?*).
- **El final del libro.** «Lean 4, el último libro de la colección»: conviene mirarlo ahora que están también Haskell, Mojo y Rattle. (En inglés, sin «último»).

## Visualizador (widgets/traza-sage.mjs)

- **Capítulo 27, `hoja`.** Cuando `con_signo` se llama por segunda vez en la misma línea, el visualizador dice que `signo` «es lo que la función recuerda del sitio donde se creó (un cierre)». No hay cierre: es una variable local que ya se ha calculado. (En inglés, la frase vale para los dos casos).
- **Errores que acaban en punto** (capítulos 9, 11 y 16): la narración escribe dos puntos seguidos, «Sum is divergent..». (En inglés, corregido).
- **Las dos rutas** (`widgets/rutas.mjs`). Con un solo apartado «A fondo» (capítulo 0) dice «los 1 apartados «A fondo» llevan su cápsula negra». (En inglés, corregido).
- **Laboratorio, sangría.** Con un bloque sin sangrar, dice «Error en la línea 2: después de esta línea falta un bloque con sangría»; el bloque falta después de la línea 1 (la 2 es donde Python lo esperaba). (En inglés, *an indented block is missing here*).

## La web en español

- La cabecera se sale de la pantalla en 86 de los 225 anchos entre 320 y 1440 px (de 320 a 910, a tramos).
- `sitemap.xml` y `robots.txt` llevan `http://pre.render` en vez de `https://sage.antonychanes.com`: el workflow no tiene el paso «Mapa del sitio».
- Las páginas dicen `<html lang="en">`.
