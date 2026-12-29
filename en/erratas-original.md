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
