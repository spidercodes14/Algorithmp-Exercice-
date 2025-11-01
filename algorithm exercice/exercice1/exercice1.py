
A = float(input("Donner le premier nombre : "))
B = float(input("Donner le deuxieme nombre: "))

s = A + B
dif = A - B
p = A * B

print(f"{A} + {B} = {s}")
print(f"{A} - {B} = {dif}")
print(f"{A} * {B} = {p}")

if B == 0:
    print("Erreur : Division n'est pas possible par zero")
else:
    div = A / B
    print(f"{A} / {B} = {div}")

