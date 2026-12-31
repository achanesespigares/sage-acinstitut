# QQ() elige la fracción más sencilla de las que se redondean al decimal
for x in [0.1, 3.14, 1/3.0, -0.75, 1e-5, 123456.789]:
    q = QQ(x)
    print(x, q)
