# Sage da formato a lo que escribe el decimal, con sus 15 cifras: 2.675 sale 2.68
x = 2.675
a = f"{x:.2f}"
b = f"{x:>20}"
c = f"{x}"
print(a, b, c)
