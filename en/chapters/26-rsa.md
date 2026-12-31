---
title: Toy RSA for the classroom
subtitle: A guided project, step by step. Encrypt a message with what you already know, and then break it
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## The project

We're going to build a real encryption system: **RSA**, one of the systems that protect secure connections on the internet, scaled down for the classroom. Each step is a short program you can run and look inside. By the end:

- the message “HELLO CLASS” turns into the number `19047920503023317300051066640304707447943`;
- whoever has the private key turns it back into “HELLO CLASS”;
- and anyone who doesn't have the key can still find it with `factor`, if the primes are small.

Almost everything you need is already in the book:

- `gcd`, `inverse_mod` and `power_mod`, from chapter 17;
- `factor`, from chapters 17 and 24, and `next_prime`, which makes its first appearance here;
- doctests, from chapter 25.

## The idea of RSA

- You choose two primes, *p* and *q*, and multiply them: *n* = *p*·*q*. You also calculate φ = (*p* − 1)(*q* − 1).
- You choose a number *e* coprime to φ, and its inverse modulo φ: *d*, with *e*·*d* ≡ 1 (mod φ).
- The **public key** is (*n*, *e*), and you can give it to anyone. The **private key** is *d*, and you keep it secret.
- To **encrypt** a number *m* less than *n*: *c* = *m*^*e* mod *n*. Anyone can do it.
- To **decrypt**: *m* = *c*^*d* mod *n*. Only the person with *d* can do it.
- To get *d* you need φ, and for φ you need *p* and *q*. Anyone who only has *n* has to **factor it**. With large primes, nobody knows how to do it in time.

## Step 1 · The keys

**Goal:** make a public key and a private one with two small primes.

:::{tip} Predict
With *p* = 61 and *q* = 53, what are *n* and φ?
:::

```{code-cell} sage
p = 61
q = 53
n = p*q
phi = (p - 1)*(q - 1)
e = 17
gcd(e, phi)
d = inverse_mod(e, phi)
e*d % phi
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/26-rsa-1.json","config":{"titulo":"Making the keys","etiqueta":"n = p·q · φ · inverse_mod","idea":"n = 3233 and φ = 3120. Since gcd(17, 3120) = 1, 17 has an inverse modulo 3120: d = 2753. The check, 17·2753 mod 3120 = 1, confirms that d really is the inverse.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `n` is `3233` and `phi` is `3120`.
- `gcd(e, phi)` prints `1`: 17 and 3120 have no common divisor other than 1, so 17 works.
- `d = inverse_mod(e, phi)` is `2753`.
- `e*d % phi` prints `1`: 17 · 2753 = 46801 = 15 · 3120 + 1.

**Check:** the public key is (3233, 17) and the private one is 2753. If *e* isn't coprime to φ, there is no inverse: with *e* = 3, `inverse_mod(3, 3120)` gives `ZeroDivisionError: inverse of Mod(3, 3120) does not exist`.

## Step 2 · Encrypting and decrypting a number

**Goal:** check that what the public key encrypts, the private one decrypts.

```{code-cell} sage
p = 61
q = 53
n = p*q
e = 17
d = 2753
for m in [65, 7, 3000]:
    c = power_mod(m, e, n)
    print(m, c, power_mod(c, d, n))
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/26-rsa-2.json","config":{"titulo":"There and back","etiqueta":"power_mod · encrypt with e · decrypt with d","idea":"power_mod(m, e, n) calculates m^e mod n without ever calculating m^e itself. 65 turns into 2790, and 2790 raised to d is 65 again. The same goes for 7 and 3000.","columnas":["m","c"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- 65 is encrypted as `2790`, and 2790 is decrypted as `65`.
- 7 is encrypted as `2369`, and 3000 as `1780`. Both come back.
- The encrypted number looks nothing like the original: 7 turns into 2369, which is much larger, and 3000 turns into 1780, which is smaller.

`power_mod`, the function from chapter 17, never calculates 65¹⁷ itself, which has 31 digits, or 2790²⁷⁵³, which would have almost 9,500. It squares and reduces modulo *n* at each step.

**Check:** a number greater than or equal to *n* doesn't come back. You'll see it in challenge 6.

## Step 3 · From text to number

**Goal:** turn a message into a number, and back again.

Each letter is replaced with its position in an alphabet, plus 10, so that they all take up two digits: the space is 10, A is 11, N is 24 and Z is 36.

```{code-cell} sage
alphabet = ' ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def to_number(message):
    m = 0
    for letter in message:
        m = 100*m + alphabet.index(letter) + 10
    return m
def to_text(m):
    message = ''
    while m > 0:
        m, r = divmod(m, 100)
        message = alphabet[r - 10] + message
    return message
h = to_number('HELLO')
h
to_text(h)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/26-rsa-3.json","config":{"titulo":"Two digits per letter","etiqueta":"index · 100·m + code · divmod","idea":"to_number adds two digits per letter: H = 18, E = 15, L = 22, L = 22, O = 25, and you get 1815222225. to_text takes them off two at a time from the right with divmod(m, 100) and rebuilds HELLO.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `alphabet.index(letter)` gives the position of the letter: H is in position 8, and its code is 18.
- `100*m + code` moves the number two digits to the left and adds the new letter: 18, 1815, 181522, 18152222, 1815222225.
- `to_text` does the opposite: `divmod(m, 100)` splits off the last two digits, which are the last letter.
- `h` prints `1815222225`, and `to_text(h)` prints `'HELLO'`.

**Check:** “HELLO CLASS” turns into `1815222225101322112929`, 22 digits. To encrypt it you need an *n* larger than that number: 3233 won't do.

## Step 4 · Bigger keys

**Goal:** encrypt the whole message, with 21-digit primes.

```{code-cell} sage
p = next_prime(10^20)
q = next_prime(3*10^20)
n = p*q
phi = (p - 1)*(q - 1)
e = 65537
gcd(e, phi)
d = inverse_mod(e, phi)
m = 1815222225101322112929
c = power_mod(m, e, n)
c
power_mod(c, d, n)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/26-rsa-4.json","config":{"titulo":"HELLO CLASS, encrypted","etiqueta":"next_prime · e = 65537 · 41 digits","idea":"With two 21-digit primes, n has 41 digits: there is room for messages of up to 20 letters. The number for HELLO CLASS is encrypted as another one, with 41 digits, that looks nothing like it, and the private key brings it back.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `p` is `100000000000000000039` and `q` is `300000000000000000053`: the first primes after 10²⁰ and 3 · 10²⁰.
- `n` has 41 digits. There is room for any message of up to 20 letters, which is 40 digits.
- `e = 65537` is the value used in practice: it's prime, and 65537 = 2¹⁶ + 1, so raising to *e* takes 16 squarings and one multiplication.
- `m` is the number for “HELLO CLASS”, with the code from step 3.
- `c` prints `19047920503023317300051066640304707447943`.
- `power_mod(c, d, n)` prints `1815222225101322112929`, and `to_text` of that number is `'HELLO CLASS'`.

**Check:** this program also runs in the lab in the browser, even with 21-digit primes.

## Step 5 · Why it works

**Goal:** understand why raising to *e* and then to *d* gives back the number.

Since *e*·*d* ≡ 1 (mod φ), there is a *k* with *e*·*d* = 1 + *k*·φ. And Euler's theorem, which generalizes Fermat's little theorem from chapter 17, says that if *m* is coprime to *n*, then *m*^φ ≡ 1 (mod *n*). So *m*^(*e*·*d*) = *m* · (*m*^φ)^*k* ≡ *m*.

```{code-cell} sage
p = 61
q = 53
n = p*q
phi = (p - 1)*(q - 1)
e = 17
d = inverse_mod(e, phi)
k = (e*d - 1) // phi
k
power_mod(65, phi, n)
power_mod(65, e*d, n)
power_mod(61, phi, n)
power_mod(61, e*d, n)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/26-rsa-5.json","config":{"titulo":"Euler's theorem at work","etiqueta":"m^φ ≡ 1 · m^(e·d) ≡ m","idea":"e·d = 1 + 15·φ. Since 65 is coprime to 3233, 65^φ gives 1, and 65^(e·d) gives 65. With 61, which divides n, 61^φ does not give 1, but 61^(e·d) gives 61 again: RSA works with any m less than n.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `k` prints `15`: 17 · 2753 = 1 + 15 · 3120.
- `power_mod(65, phi, n)` prints `1`, as Euler says, and `power_mod(65, e*d, n)` prints `65`.
- `power_mod(61, phi, n)` prints `1220`, not 1: 61 isn't coprime to *n*, because it's one of its factors.
- Even so, `power_mod(61, e*d, n)` prints `61`. RSA works with **every** *m* less than *n*, including the ones that aren't coprime to *n* (challenge 8).

## Step 6 · Packaging the project

**Goal:** save the system in a file, with examples that check themselves, as in chapter 25.

```python
from sage.all import gcd, inverse_mod, power_mod

ALPHABET = ' ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def make_keys(p, q, e):
    r"""
    The public key ``(n, e)`` and the private key ``d``.

    EXAMPLES::

        sage: make_keys(61, 53, 17)
        ((3233, 17), 2753)
        sage: make_keys(61, 53, 3)
        Traceback (most recent call last):
        ...
        ValueError: e and phi are not coprime
    """
    phi = (p - 1)*(q - 1)
    if gcd(e, phi) != 1:
        raise ValueError("e and phi are not coprime")
    return (p*q, e), inverse_mod(e, phi)


def encrypt(m, public):
    r"""
    EXAMPLES::

        sage: encrypt(65, (3233, 17))
        2790
    """
    n, e = public
    return power_mod(m, e, n)


def decrypt(c, n, d):
    r"""
    EXAMPLES::

        sage: decrypt(2790, 3233, 2753)
        65
    """
    return power_mod(c, d, n)
```

The functions `to_number` and `to_text` from step 3 go in the file too, each one with its own examples. An example that expects an error is written with `Traceback (most recent call last):`, a line with `...` and the error, and the doctest checks that you get that error.

With the file saved as `classroom_rsa.py`, `sage -t classroom_rsa.py` prints, among other lines:

```text
    [7 tests, 0.01s wall]
----------------------------------------------------------------------
All tests passed!
```

**Check:** if someone changes the alphabet, or makes a mistake in a formula, `sage -t` says so right away.

::::{div}
:class: afondo
## In depth · Breaking the key

**Goal:** read a message without the private key, using only the public one.

We've intercepted an encrypted message, `250391786898`, and we know the public key: *n* = 999985999949 and *e* = 65537.

```{code-cell} sage
n = 999985999949
e = 65537
c = 250391786898
f = factor(n)
f
p = f[0][0]
q = f[1][0]
d = inverse_mod(e, (p - 1)*(q - 1))
power_mod(c, d, n)
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/26-rsa-6.json","config":{"titulo":"Without the private key","etiqueta":"factor(n) · φ · d · the message","idea":"factor(n) gives 999983 · 1000003. With p and q you calculate φ, and with φ you calculate the private key d, just as in step 1. Then you get the message: 292529, which is SOS.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- `factor(n)` prints `999983 * 1000003`, and **FLINT** calculates it, because *n* has only 12 digits.
- With *p* and *q*, you get `d` just as in step 1: it's `83020476125`.
- `power_mod(c, d, n)` prints `292529`: 29, 25 and 29 are S, O and S. “SOS”.

All of RSA's security lies in `factor`. With larger numbers, like the ones in this table, PARI does the work. These are the times it takes to factor *n* = *p*·*q*, with *p* and *q* the first primes after 10^*k* and 3 · 10^*k*, measured on the author's computer:

| Digits of *n* | 21 | 31 | 41 | 51 | 61 | 71 |
|---|---|---|---|---|---|---|
| Time | 0.003 s | 0.004 s | 0.03 s | 0.4 s | 4 s | 41 s |

From 41 digits on, every 10 extra digits multiply the time by 10. A 2048-bit RSA key has 617 digits: at this rate, not even all the computers in the world working together could do it. And the key from step 4, with 41 digits, falls in three hundredths of a second: it was a toy key.
::::

:::{admonition} In the classroom
:class: tip
An activity for groups of three, with the program from step 4 and primes that each group chooses:

1. Person A makes their keys and posts (*n*, *e*) on the board.
2. Person B writes a short message, encrypts it with A's public key and gives A only the encrypted number.
3. A decrypts it with their *d*.
4. Person C, who has seen the board and the number, tries to break it with `factor`, as in the In depth section.

With 3-digit primes, C wins right away. With 30-digit primes, PARI still breaks the key in seconds. The conclusion is the same as in the table: the security isn't in the method, which is public, but in the size of the primes.
:::

:::{admonition} The same idea in three languages
:class: seealso
RSA with what each language gives you (checked with Sage 10.8, Python 3.13 with SymPy 1.14 and Julia 1.13 with Primes.jl):

| | Sage | Python | Julia |
|---|---|---|---|
| *m*^*e* mod *n* | `power_mod(65, 17, 3233)` gives `2790` | `pow(65, 17, 3233)` gives `2790` | `powermod(65, 17, 3233)` gives `2790` |
| Inverse of *e* modulo φ | `inverse_mod(17, 3120)` gives `2753` | `pow(17, -1, 3120)` gives `2753` | `invmod(17, 3120)` gives `2753` |
| No inverse | `ZeroDivisionError` | `ValueError: base is not invertible for the given modulus` | `DomainError` |
| Next prime | `next_prime(10^20)` | `sympy.nextprime(10**20)` | `nextprime(big(10)^20)` |
| Factoring 999985999949 | `999983 * 1000003` (FLINT) | `sympy.factorint` gives `{999983: 1, 1000003: 1}` | `factor` (Primes.jl) gives `999983 => 1, 1000003 => 1` |

**A Julia trap:** `10^20` doesn't fit in an `Int64`, and `nextprime(10^20)` would work with a number that has wrapped around. You have to write `big(10)^20`.
:::

## Connections

- In chapter 17, Fermat's little theorem said that *a*^(*p* − 1) ≡ 1 (mod *p*), and `power_mod` and `inverse_mod` did the calculations. RSA is Fermat with two primes: Euler's theorem.
- In chapter 17, `inverse_mod` came from Bézout. Here it makes the private key.
- In chapter 24, PARI factored 2⁶⁴ + 1. Here, with the large numbers, PARI is the attacker.
- In chapter 25, doctests checked one function. Here they check the whole project.

## What is still missing

For challenge 1 you have to do the calculations by hand, so it helps if the numbers are small and work out nicely: *n* = 187, φ = 160, *d* = 23. The numbers in a good exercise don't come out that way by chance: you choose them by working backward from the solution.

Can you ask Sage to make exercises like that, with small values and clean solutions, and to check them as well? That is chapter 27, **An exercise maker with clean solutions**.

## Challenges

1. **Keys by hand.** With *p* = 11, *q* = 17 and *e* = 7, what are *n*, φ and *d*?

2. **Encrypting by hand.** With the public key (187, 7), what is *m* = 88 encrypted as? Decrypt it with the *d* from challenge 1.

3. **An e that doesn't work.** With *p* = 61 and *q* = 53, what happens with *e* = 3?

4. **Encoding.** What number does `to_number('SAGE')` give?

5. **Decoding.** What text does `to_text(1819)` give?

6. **A message that is too long.** With the key from step 1 (*n* = 3233), you encrypt `to_number('LOCK')` and decrypt it. What number do you get? What text?

::::{div}
:class: afondo
7. **Breaking the key from step 4.** What does `factor(n)` print with the 41-digit *n* from step 4?

8. **An m that isn't coprime to n.** In step 5, 61^φ doesn't give 1 modulo 3233, and yet 61^(*e*·*d*) gives 61. Why?
::::

## Answers

1. *n* = 187, φ = 10 · 16 = 160 and *d* = `inverse_mod(7, 160)` = 23. Check: 7 · 23 = 161 = 160 + 1.
2. `power_mod(88, 7, 187)` gives `11`, and `power_mod(11, 23, 187)` gives `88`.
3. `gcd(3, 3120)` gives 3, not 1, and `inverse_mod(3, 3120)` gives `ZeroDivisionError: inverse of Mod(3, 3120) does not exist`. Without *d*, there is no private key.
4. `29111715`: S = 29, A = 11, G = 17, E = 15.
5. `'HI'`: 18 is H and 19 is I.
6. You get `1815`, which is 22251321 mod 3233, and `to_text(1815)` gives `'HE'`. RSA works modulo *n*: a number larger than *n* can't be recovered. That is why step 4 uses larger primes.

::::{div}
:class: afondo
7. `100000000000000000039 * 300000000000000000053`, in a few hundredths of a second. With *p* and *q*, you get the private key as in the In depth section.
8. Modulo 61, the number 61 is 0, and 0 raised to any positive power is 0. Modulo 53, 61 is coprime to 53, and Fermat gives 61^(*e*·*d*) ≡ 61, because *e*·*d* = 1 + 15 · 52 · 60 is 1 more than a multiple of 52. Since 61^(*e*·*d*) and 61 match modulo 61 and modulo 53, they match modulo 61 · 53 = 3233. It's the Chinese remainder theorem.
::::
