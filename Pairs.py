with open("cipherText.txt") as f:
    cipher = f.read()
Rows=[]
for i in range(0,len(cipher),18):
    Rows.append(cipher[i:i+18])
Pairs = {0: 2, 3: 1, 4: 5, 6: 8, 9: 17, 10: 14, 12: 11, 15: 13, 16: 7}
for i in range(len(Rows)):
    PairList=[]
    for j in Pairs:
        pair=Rows[i][j]+Rows[i][Pairs[j]]
        PairList.append(pair)
    Rows[i]=PairList
for i in range(10):
    print(Rows[i])