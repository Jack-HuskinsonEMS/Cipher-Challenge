with open("cipherText.txt") as f:
    cipher = f.read()
print(len(cipher)  )
Cols=["" for _ in range(18)]
for i in range(0,len(cipher),18):
    for j in range(0,18):
        Cols[j]+="".join((str(cipher[i+j])))
print(Cols)
for i in Cols:
    if "E" not in i:
        print(Cols.index(i))