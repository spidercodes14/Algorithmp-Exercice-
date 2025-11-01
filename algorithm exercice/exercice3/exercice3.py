
N = input("Donner le nombre pour calculer la factorielle : ")
N = int(N)
F = 1
for i in range(1, N + 1):
    F = F * i
    i = i + 1
print("La factorielle de", N, "est", F)
 

