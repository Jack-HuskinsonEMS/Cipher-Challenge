from itertools import permutations

with open("cipherText.txt") as f:
    cipher = f.read().strip()

Rows=[]
for i in range(0,len(cipher),18):
    Rows.append(cipher[i:i+18])

Pairs = {0: 2, 3: 5, 4: 1, 6: 8, 9: 17, 10: 14, 12: 11, 15: 13, 16: 7}

for i in range(len(Rows)):
    PairList=[]
    for j in Pairs:
        pair=Rows[i][j]+Rows[i][Pairs[j]]
        PairList.append(pair)
    Rows[i]=PairList

Tokens=[]
for i in range(len(Rows)):
    for j in range(9):
        if Rows[i][j] not in Tokens:
            Tokens.append(Rows[i][j])
Tokens.sort()

NumberRows=[]
for i in range(len(Rows)):
    NumberRow=[]
    for j in range(9):
        NumberRow.append(Tokens.index(Rows[i][j]))
    NumberRows.append(NumberRow)

def Score(Order):
    Seen={}
    Total=0
    Prev2=-1
    Prev1=-1
    for i in range(len(NumberRows)):
        for j in range(9):
            Current=NumberRows[i][Order[j]]
            if Prev2!=-1:
                Triple=(Prev2,Prev1,Current)
                Old=Seen.get(Triple,0)
                Total+=Old
                Seen[Triple]=Old+1
            Prev2=Prev1
            Prev1=Current
    return Total

BestOrder=None
BestScore=-1

for Order in permutations(range(9)):
    CurrentScore=Score(Order)
    if CurrentScore>BestScore:
        BestScore=CurrentScore
        BestOrder=Order
        print(BestOrder,BestScore)

print("Best",BestOrder,BestScore)

OutputTokens=[]
for i in range(len(Rows)):
    for j in range(9):
        OutputTokens.append(Rows[i][BestOrder[j]])

Letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
TokenToLetter={}
for i in range(len(Tokens)):
    TokenToLetter[Tokens[i]]=Letters[i]

Output=""
for i in range(len(OutputTokens)):
    Output+=TokenToLetter[OutputTokens[i]]

with open("tokens.txt","w") as f:
    f.write(Output)

print(Output[:100])