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

# Encontradas en la relectura

Las vieron los seis revisores, ejecutando con Sage lo que dice el texto. Salvo donde se diga, en inglés ya están corregidas.

- Capítulo 0 · La misma idea en tres lenguajes. «En algunos capítulos hay un recuadro… en Python con SymPy y en Julia con Symbolics»: el recuadro está en los 27 capítulos (del 1 al 27); Symbolics solo sale en el 3, el 9 y el 11, y Python va sin SymPy en el 2, el 20 (NetworkX) y del 23 al 27. Evidencia: las cabeceras de las 27 tablas.

- Capítulo 1 · Apartado 2 (Fracciones exactas). «Hay operaciones que solo tienen sentido con enteros, como factorizar»: Sage factoriza también los racionales. Evidencia: `factor(4/2)` da `2` y `factor(7/2)` da `2^-1 * 7`. Un ejemplo que sí cambia es preguntar si es primo: `is_prime(4/2)` da `False` (con un aviso: QQ es un cuerpo) e `is_prime(ZZ(4/2))` da `True`.
- Capítulo 1 · Conexiones. «El anillo simbólico `SR` en la parte II»: SR sale en el capítulo 3, que es de la parte I (La idea y todos sus visualizadores).

- Capítulo 2 · Apartado 4 (Dónde actúa el preparador). «Cada número que se repite se crea una sola vez, al principio»: se crean al principio todos los números, se repitan o no. Evidencia: en la salida del propio apartado, `_sage_const_10` y `_sage_const_1` están en la primera línea y solo se usan una vez.

- Capítulo 3 · Apartado 4, idea del visualizador. «Con x = sqrt(2) sale 3 - 3*sqrt(2)»: Sage escribe `-3*sqrt(2) + 3`, como dicen bien el visualizador y la lista de debajo (es el mismo número, en otro orden).
- Capítulo 3 · Apartado 5, idea del visualizador. «bool() comprueba si es cierta para todo x, y para eso Sage llama a Maxima»: solo la llama cuando no puede descartar la igualdad antes. Evidencia: con `bool(x^2 == 4)` no se ejecuta ninguna función de Maxima, y en el visualizador esa línea no lleva motor; con `bool(ec)`, sí.

- Capítulo 4 · Conexiones: «Las funciones de Python, con def, son las que escribirás para los algoritmos de las partes III y IV: Gauss paso a paso, el algoritmo de Euclides, RSA». No es así: Gauss (cap. 13) va con listas y dos for y Euclides (cap. 17) con un while, los dos sin def; en las partes III y IV el único def es det2 (cap. 14), y RSA no está en la parte IV, sino en los proyectos (cap. 26). Evidencia: grep de «def » en los capítulos 12-20.
- Capítulo 4 · Solucionario, ejercicio 4 (menor): «Pynac junta la expresión en cuanto la construye» no explica por qué doble(x + 1) da 2*x + 2: ahí no se junta nada, se reparte el 2 (2*(x + 1) sale ya como 2*x + 2, mientras que (x + 1)*(x + 2) se queda igual).

- Capítulo 5 · Apartado 2 y su visualizador: «el punto donde se cortan», «El punto marca dónde se cortan las dos curvas, en x = π/4». Entre 0 y 2π el seno y el coseno se cortan dos veces, en π/4 y en 5π/4: el punto marca el primero de los dos cortes.
- Capítulo 5 · Apartado 3 (Predice y viñeta de m) y tabla de los tres lenguajes («Puntos que calcula»): «Para dibujar la parábola, Sage ha calculado f en 235 valores de x». 235 son los puntos que se quedan en la curva, no las veces que se calcula f. Para decidir si parte un tramo, plot() calcula siempre el punto medio y lo tira si la curva no se dobla. Evidencia: con una función de Python que cuenta sus llamadas, plot(ff, (-2, 2)) la llama 475 veces y se queda con 238 puntos (200 + 199 + 2·38); con 235 puntos son unas 470. «Más de doscientas veces», en el Punto de partida, sí es verdad.
- Capítulo 5 · Apartado 5: «cada parámetro con un valor por defecto se convierte en un deslizador». Depende del valor: en el cuaderno de Sage 10.8, True da una casilla (Checkbox), un texto da un cuadro de texto (Text) y una lista, un desplegable (Dropdown); el deslizador sale con un número, con un intervalo o con slider(). Evidencia: sage_interactive.widget_from_abbrev(...).
- Capítulo 5 · Conexiones: «point, line y polygon dibujan vectores y regiones en la parte III». En los capítulos 12 a 16 no hay ningún dibujo: ni point, ni line, ni polygon, ni plot (grep sin resultados).
- Capítulo 5 · Solucionario, ejercicio 7 (menor): «a … es su amplitud». La amplitud es |a|; la misma respuesta habla a continuación de a negativo.

- Capítulo 6 · Apartado 2 (menor): «Para el infinito, Sage escribe oo». Se lo escribes tú: Sage escribe +Infinity (al pedir oo, la consola contesta +Infinity, como se ve en el apartado 3).
- Capítulo 6 · Conexiones: «oo es… un padre más de Sage (The Infinity Ring). La parte V cuenta cómo convive con los demás». La parte V no habla ni de oo ni de The Infinity Ring; lo único que sale es ZZ.cardinality() = +Infinity (cap. 21). Cuenta cómo conviven los padres en general.

- Capítulo 7 · Conexiones: «Las derivadas sucesivas en un punto son los coeficientes del polinomio de Taylor». Falta dividir por el factorial: el coeficiente es f⁽ᵏ⁾(a)/k!, como dice bien el capítulo 9 («Los coeficientes de Taylor son las derivadas del capítulo 7 divididas por factoriales»).

- Capítulo 8 · La idea: «La segunda [la numérica] funciona siempre, pero aproxima». Siempre contesta, pero no siempre vale: numerical_integral(1/x, 1, oo) da (65.94931131932763, 8.156214940519742), y esa integral es divergente (lo dice el ejercicio 5 del mismo capítulo).
- Capítulo 8 · La idea (menor): «el área entre a y b es F(b) − F(a)» solo vale si f no es negativa; en general, eso es la integral.
- Capítulo 8 · Apartado 4 (menor): «x^x no tiene primitiva conocida de ninguna clase». Tiene primitiva (es continua para x > 0) y se conoce como serie, como dice luego la caja de los tres lenguajes con el «sueño del estudiante de segundo». Lo que no tiene es una fórmula cerrada, ni con funciones especiales.

- Capítulo 9 · Apartado 2. «En todas las líneas con `sum`, el recuadro Quién hace el cálculo dice Maxima»: en la última, `sum(1/k, k, 1, oo)`, que acaba en error, el recuadro no sale (en `datos/trazas/09-series-2.json`, el último paso no tiene «motor» y el visualizador no lo dibuja). Es verdad en las cuatro líneas en las que `sum` da un resultado.
- Capítulo 9 · Apartado 3. «Sus coeficientes…: el de *x*^*k* es *f*^(*k*)(*a*)/*k*!»: alrededor de *x* = *a* es el coeficiente de (*x* − *a*)^*k*; solo es el de *x*^*k* si *a* = 0. Prueba: `taylor(sin(x), x, 1, 2)` da `-1/2*(x - 1)^2*sin(1) + (x - 1)*cos(1) + sin(1)`.
- Capítulo 9 · Apartado 4. «En *x* = 2, sus términos son 2^*k*/*k*»: falta el signo, que alterna (la misma serie, dos líneas antes, es *x* − *x*²/2 + *x*³/3 − …). 2^*k*/*k* es su tamaño.
- Capítulo 9 · Conexiones. «Las series vuelven en las ecuaciones diferenciales del capítulo 11»: en el capítulo 11 no aparecen ni «serie» ni «Taylor» (buscado en `11-diferenciales.md`).

- Capítulo 10 · Apartado 4. «Entre 0 y 1 la curva no llega a cortar el eje: esa es la única raíz real»: es verdad, pero no se sigue de ahí, porque el dibujo empieza en 0 y no enseña las *x* negativas. Allí el máximo local (en *x* ≈ −0,669) vale −0,465, así que tampoco corta.

- Capítulo 11 · Apartado 4. «Con pasos de 1/8 y 1/16 sale 7·10⁻⁵ → 5·10⁻⁶ → 3·10⁻⁷»: son tres errores para dos pasos; el primero es el del paso 1/4 (calculado: 7,19·10⁻⁵ con 1/4, 4,98·10⁻⁶ con 1/8 y 3,28·10⁻⁷ con 1/16).
- Capítulo 11 · Apartado 5. «Es la ecuación de Riccati»: *y*′ = *x*² + *y*² es *una* ecuación de Riccati; con ese nombre se conoce toda la familia *y*′ = *a*(*x*) + *b*(*x*)·*y* + *c*(*x*)·*y*².

- Capítulo 12 · Apartado 5, texto. «Es el mismo fenómeno…, multiplicado por doce productos»: `N^12` no hace doce productos, sino cuatro, porque Sage eleva al cuadrado repetidamente (`Matrix.__pow__` llama a `generic_power`; contados, 4). Multiplicando de una en una sale otro resto: 3,33·10⁻¹⁶ en vez de 3,89·10⁻¹⁶.

- Capítulo 13 · Apartado 5. «`Q` se escribe igual que la matriz exacta, `0.300000000000000` y `0.600000000000000`»: la matriz exacta `P` se escribe con `3/10` y `3/5`. Se escribe igual que *si fuera* exacta (la de `matrix(RR, [[1, 2], [3/10, 6/10]])`).
- Capítulo 13 · Apartado 5. «Un resto de 10⁻¹⁷ es un número distinto de 0»: el resto que queda al hacer ceros es del orden de 10⁻¹⁶ (0.6 − 2·(0.1·3) = −1,11·10⁻¹⁶, el mismo número que el determinante de ese apartado).

- Capítulo 15, apartado 5 («una matriz cuadrada tiene el mismo rango por filas que por columnas»): lo cumplen todas las matrices, no solo las cuadradas. Ser cuadrada es lo que iguala la dimensión de los dos núcleos: con [1 2 3; 4 5 6], los dos rangos son 2, pero `kernel()` tiene dimensión 0 y `right_kernel()`, 1 (comprobado). (En inglés, propuesto corregido).

- Capítulo 16, apartado 5 («con la matriz M del apartado 4, que sí es un bloque de Jordan»): M = [3 1; −1 1] no es un bloque de Jordan; lo es su forma de Jordan, [2 1; 0 2], como dice bien el apartado 4. (En inglés, propuesto «whose Jordan form really is a single block»).
- Capítulo 16, apartado 5 («mueve los autovalores 10⁻¹⁰: un cuadrado menos de precisión»): no es un cuadrado, es la raíz cuadrada: √(10⁻²⁰) = 10⁻¹⁰, la mitad de las cifras. (En inglés ya está bien: «its square root: a far bigger change»; falta apuntarlo).
- Capítulo 16, apartado 5 («Otros programas no la detectan»): no se sabe qué es «la». Si es la perturbación, es falso: con G, LAPACK da 1.9999999999 y 2.0000000001 (comprobado con RDF). Tiene que ser la forma de Jordan. (En inglés, propuesto «don't detect the Jordan form»).
- Capítulo 16, apartado 2 y visualizador 16-autovalores-2 («no tiene núcleo y ningún vector va a parar a 2 veces él mismo»): el vector 0 sí va a parar a 2 veces él mismo, y toda matriz tiene núcleo (aquí, {0}). Falta «ningún vector que no sea 0» y «su núcleo es solo el 0». (En inglés, propuesto así).

- Capítulo 17, «La idea» («factor(n)… Los hace PARI») y recuadro «Quién hace el cálculo» de los visualizadores 17-primos-3 y 17-primos-5: `is_prime` sí es de PARI, pero `factor(n)` no lo es para ningún número del capítulo. Si el entero cabe en 63 bits, `Integer.factor` llama a `n_factor_to_list`, de FLINT, y solo pasa a PARI con números mayores. Evidencia: `sage/rings/integer.pyx` (rama `mpz_fits_slong_p`), y comprobado interceptando las dos funciones: 4181, 832040, 561, 2^32+1 y 999983·1000003 van a FLINT; 2^64+1 va a PARI. El origen está en `herramientas/trazar.py` (METODOS_PARI), que se fía del «algorithm='pari'» de la documentación. (El inglés dice lo mismo que el español: no se ha tocado).
- Capítulo 17, «La misma idea en tres lenguajes» («Solo Sage tiene un anillo para los restos»): SymPy también lo tiene. Con SymPy 1.14, `GF(7)(3)**6` da `1 mod 7`. Lo cierto es que lo habitual en SymPy es trabajar con enteros. (En inglés, propuesto sin «solo»).

- Capítulo 18, «La misma idea en tres lenguajes», fila «El anillo» (SymPy: «no hay anillo»): sí lo hay, aunque no hace falta. Con SymPy 1.14, `ring('x', QQ)` da `Polynomial ring in x over QQ with lex order` y su variable. (En inglés, propuesto «no ring needed»).
- Capítulo 18, solucionario, ejercicio 2 («en AA, los algebraicos reales del capítulo 16»): en el capítulo 16 no sale AA; sale QQbar. (En inglés ya está adaptado; falta apuntarlo).

- Capítulo 19, apartado 1, visualizador · «Las filas salen una tras otra… Sus restos módulo 5 son [1, 0, 0, 0, 0, 1]»: «sus» parece referirse a todas las filas, y son solo los de la última (la fila 5). (En inglés, propuesto: «The remainders of the last row»).

- Capítulo 20, ejercicio 1 · «¿Qué dan `C = graphs.CycleGraph(6)`, `C.order()` y `C.size()`?»: la asignación no escribe nada, y el solucionario da solo dos valores (`6` y `6`). (En inglés, propuesto: «With `C = …`, what do `C.order()` and `C.size()` give?»).

- Capítulo 21, apartado 5 · «Como cada padre es único, lo apuntado vale para toda la sesión: cualquier `Zmod(11)` que se escriba después ya sale como cuerpo»: solo vale mientras el padre siga existiendo, porque Sage guarda los padres con referencias débiles. Prueba (Sage 10.8): `Z = Zmod(11)`, `Z in Fields()` da True; con `Z` viva, otro `Zmod(11)` ya sale como cuerpo; pero tras `Z = 5` y `gc.collect()`, `Zmod(11).category()` vuelve a empezar por «Join of Category of finite commutative rings». (En inglés, propuesto: mientras exista ese padre).
- Capítulo 21, apartado 5 · «Por eso este programa usa el 11 y no el 7: en el capítulo 17 ya se trabajó con `Zmod(7)`, y Sage ya sabía que era un cuerpo»: solo es así si los dos capítulos se ejecutan en la misma sesión. Prueba: en una sesión nueva, `Zmod(7).category()` empieza por «Join of Category of finite commutative rings»; pasa a «finite enumerated fields» después de ejecutar la celda 4 del capítulo 17. (En inglés, propuesto: «in the same session»).

- Capítulo 22, apartado 5, visualizador · «`QQ(q)` no da el valor exacto que guarda `q`, sino el racional más sencillo que se escribe igual, 1/3»: no es el que se escribe igual, sino el que se redondea al mismo número de RR, como dice bien el texto del apartado. Prueba: `RR(0.1) + RR(0.2)` y `RR(3/10)` se escriben igual (`0.300000000000000`), pero `QQ` del primero da `415716888680356/1385722962267853`, no `3/10`. (En inglés, propuesto: «that rounds to q»).

- Capítulo 23, apartado 2 (texto, Trampa y visualizador) · «RDF escribe 17 cifras»: escribe las que hacen falta para recuperar el número, 17 como mucho. Prueba: en el propio apartado, `RDF(1/3)` da `0.3333333333333333`, `b + a` da `0.6666666666666666` y la suma da `0.9999999999999999`, los tres con 16 cifras («Con 17 cifras, el error del apartado 1 ya se ve»), y `RDF(0.1)` da `0.1`. De 2000 números al azar, solo 505 salen con 17 cifras. La respuesta 1 está bien: `RDF(1/7)` sí tiene 17. (En inglés, propuesto: «up to 17»).
- Capítulo 23, solucionario, ejercicio 6 · «`3.1416`: con 20 bits caben unas 6 cifras»: `3.1416` tiene 5 cifras, y la explicación despista. 20·log₁₀2 = 6,02, pero Sage escribe solo 5, igual que con 53 bits caben casi 16 y escribe 15. (En inglés, propuesto: «and Sage shows 5»).

- Capítulo 24, apartado 1 (visualizador «Tres programas en cuatro líneas», «`f = factor(a)`… e `is_prime(641)`… Los dos los calcula PARI»), tabla («`factor(2^32 + 1)`, con PARI») y Conexiones («`is_prime` y `factor` eran de PARI»): por lo mismo, `factor(2^32 + 1)` lo calcula FLINT. Y `is_prime(641)` no llama a nadie: por debajo de 1000, `Integer.is_prime` mira una tabla propia de Sage (`_small_primes_table`); lo mismo pasa con `is_prime(561)` en el capítulo 17, apartado 5.

- Capítulo 25, apartado 2. Falta de concordancia: «las ejecuta y compara lo que salen con la línea de debajo»; debe decir «lo que sale» (o «lo que escriben»). (En inglés no se nota).
- Capítulo 25, Conexiones. «En el capítulo 22, un entero de Sage por un `float` daba un `float`»: en el capítulo 22 la cuenta es `float(0.5) + b`, con `b = 1/3`, una fracción más un `float`. Con un entero pasa lo mismo, pero no es lo que se vio. (Corrección propuesta en inglés).
- Capítulo 25, La idea y apartado 5. «Un `long` de C tiene 64 bits»: en Linux y macOS de 64 bits, sí, que es donde funciona Sage; en Windows, un `long` de C tiene 32 bits. (Es un matiz; en inglés está igual).

- Capítulo 26 («`factor(n)` escribe `999983 * 1000003`, y lo calcula PARI»): n = 999985999949 cabe en 63 bits, así que lo factoriza FLINT (comprobado como arriba). (La tabla de tiempos está bien: empieza en 21 cifras, y ahí ya trabaja PARI).
- Capítulo 26, Paso 2. «Eleva al cuadrado y reduce módulo n a cada paso, como en el capítulo 17»: el capítulo 17 usa `power_mod`, pero no explica en ningún sitio los cuadrados sucesivos; lo que cuenta allí es el atajo con Fermat (100 = 6·16 + 4). (Corrección propuesta en inglés: «the function from chapter 17»).

- Capítulo 27, Paso 1 (párrafo de después de la lista). «Las cuentas son de enteros de Python, porque `randint` devuelve `int`: por eso el visualizador no dice quién calcula». No es así: `r1` y `r2` son `int`, pero `a = random.choice([1, 2, 3])` sale de una lista que el preparador ha convertido en enteros de Sage, y por eso `b`, `c` y el discriminante son `Integer`. Comprobado: `type(a)`, `type(b)`, `type(c)` y `type(b^2 - 4*a*c)` dan `sage.rings.integer.Integer`, y la traza `27-fabricante-1.json` lleva la etiqueta ZZ en `a`, `b` y `c`. El visualizador no nombra a GMP porque la cuenta va dentro de un `return` con tres valores y de un `print`. (Corrección propuesta en inglés).
- Capítulo 27, Paso 2. «Para que Cramer o Gauss no den fracciones por el camino, se buscan matrices con determinante ±1». Vale para Cramer, pero no para Gauss tal cual: con determinante ±1, el Gauss corriente puede dar fracciones por el camino. Ejemplo: [[3, 3, −1], [0, −1, 1], [−2, 1, −2]], de determinante −1, ya da fracciones en la primera columna. En 2000 matrices al azar con entradas de −3 a 3 y determinante ±1, salieron fracciones en 1479. Lo cierto es que se puede hacer sin fracciones, con operaciones enteras entre filas. (Corrección propuesta en inglés: «so that you can use…»).
- Capítulo 27, A fondo. «Esto es lo que dice el título del capítulo»: el título, «Un fabricante de ejercicios con soluciones redondas», no habla de comprobar; lo dice el subtítulo («y que Sage comprueba»). (En inglés ya está suavizado: «This is what the chapter is about»).
- Capítulo 27, El proyecto. «Lo que hace falta ya está en el libro», y lo primero de la lista es «el módulo `random` de Python, que se estrena aquí»: si se estrena aquí, no estaba en el libro. (Es un matiz; en inglés está igual).

- Laboratorio · Cómo funciona por dentro (lab/minisage.py). «Hace lo mismo que Sage con los enteros, las fracciones…», «para que no se aparte ni un milímetro»: hay al menos dos cuentas en las que se aparta sin avisar. `is_prime(4/2)` da `True` en el mini-Sage y `False` en Sage 10.8; `//` con fracciones redondea hacia abajo en el mini-Sage (`7/2 // 1` da `3` y `(7/2) // 2` da `1`), y en Sage es la división exacta (`7/2` y `7/4`: `FieldElement._floordiv_`). El banco de pruebas no prueba ninguna de las dos. El código es el mismo en los dos idiomas, así que también afecta al laboratorio en inglés.
- Visualizador (widgets/traza-sage.mjs), frase «También cambia…». Cuando una línea crea dos variables a la vez, de la segunda dice que «cambia», aunque acaba de nacer. Pasa en el capítulo 4 con `F(x, y) = …` («Se crea la variable y… También cambia F»), en el capítulo 24, apartado 5, con `R.<x,y> = …` («Se crea la variable R… También cambia x, y», con el estado anterior vacío en la traza) y en cualquier `for e, esperado in …` (capítulo 25). Además, con varias variables el verbo queda en singular. (Corrección propuesta en inglés: «has a new value too», que vale para los dos casos).
- Capítulo 9 · Apartado 4, visualizador. «−34 359»: el valor es −34359,708, que redondea a −34 360.
