

TAB = [9, 15, 137, 84, 167]

Min = TAB[0]
for i in range(1,  len(TAB)):
    if Min > TAB[i]:
        Min = TAB[i]

print("Le minimum est :", Min)

