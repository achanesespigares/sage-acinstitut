# Por debajo de 2^63, factor() es de FLINT; por encima, de PARI. is_prime() mira una tabla hasta 1000
a = factor(4181)
b = factor(2^64 + 1)
c = is_prime(561)
d = is_prime(1009)
e = is_prime(10^6)
f = next_prime(100)
g = factor(1)
