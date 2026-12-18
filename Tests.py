import itertools
with open("cipherText.txt") as f:
    cipher = f.read()
print(len(cipher)  )
Cols=["" for _ in range(18)]
for i in range(0,len(cipher),18):
    for j in range(0,18):
        Cols[j]+="".join((str(cipher[i+j])))
print(Cols)
Ein=[]
Enot=[]
for i in Cols:
    if "E" in i:
        Ein.append(i)
    else:
        Enot.append(i)
perms=list(itertools.permutations(Enot))
for i in range(len(perms)):
    dict1={}
    dict2={}
    for j in range(len(Ein)):
        dict1.update({Ein[j]:perms[i][j]})
    for j in range(9):
        for k in range(len(Cols)):
            if Cols[int(Ein[j])]+Cols[dict1[Ein[j]]][k] in dict2:
                dict2[Cols[int(Ein[j])]+Cols[dict1[Ein[j]]][k]]+=1
            else:
                dict2[Cols[int(Ein[j])]+Cols[dict1[Ein[j]]][k]]=1
    if len(dict2)==26:
        print(dict2)
