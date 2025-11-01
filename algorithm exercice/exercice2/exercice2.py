
N1 = float(input("Donner la 1ère note de l'étudiant : "))
N2 = float(input("Donner la 2ème note de l'étudiant : "))
N3 = float(input("Donner la 3ème note de l'étudiant : "))
N4 = float(input("Donner la 4ème note de l'étudiant : "))
N5 = float(input("Donner la 5ème note de l'étudiant : "))

M = (N1 + N2 + N3 + N4 + N5) / 5

if M >= 16 :
   mention = " Tres bien ";
elif M >=14 and M < 16 :
    mention = " Bien";
elif M >=12 and M < 14:
    mention = " Assez bien ";
elif M >=10 and M < 12:
    mention = " Passable";
else:
    mention = " insuffisant";

print(" Bonjour , le moyenne de l'etudiant est : " + str(M) + " et la mention est  : " + mention)

