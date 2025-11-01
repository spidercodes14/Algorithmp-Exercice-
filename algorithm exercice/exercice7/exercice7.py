

n = int(input("Enter un number n :  "))
j = 1
S = 0
for i in range(1, n):
    S = S+(j^2)
    j = i + 1
print(" La somme est :" ,S)
