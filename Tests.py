import itertools
with open("cipherText.txt") as f:
    cipher = f.read()
Cols=["" for _ in range(18)]
for i in range(0,len(cipher),18):
    for j in range(0,18):
        Cols[j]+="".join((str(cipher[i+j])))
Ein=[]
Enot=[]
for i in range(len(Cols)):
    if "E" in Cols[i]:
        Ein.append(i)
    else:
        Enot.append(i)
perms=list(itertools.permutations(Enot))
for i in range(1):
    dict1={}
    dict2={}
    for j in range(len(Ein)):
        dict1.update({Ein[j]:perms[i][j]})
    dict1={0: 2, 3: 1, 4: 5, 6: 8, 9: 17, 10: 14, 12: 11, 15: 13, 16: 7}
    for j in range(9):
        for k in range(len(Cols[0])): # Changed len(Cols) to len(Cols[0]) for row count
            pair = Cols[Ein[j]][k] + Cols[dict1[Ein[j]]][k] # Added [k] to first Cols lookup
            if pair in dict2:
                dict2[pair]+=1
            else:
                dict2[pair]=1
    if i % 10000 == 0:
        print(f"Progress: {i} / {len(perms)}")

    if len(dict2)==26:
        print("Permutation found: ", dict1)
        print("Pair counts: ", dict2)
        