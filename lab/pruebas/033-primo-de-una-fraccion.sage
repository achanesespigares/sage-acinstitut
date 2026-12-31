# En un cuerpo no hay primos: 4/2 vale 2, pero su padre es QQ
a = 4/2
p = is_prime(a)
q = is_prime(ZZ(a))
f = factor(a)
print(p, q, f)
