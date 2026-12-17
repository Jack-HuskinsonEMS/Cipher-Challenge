import re
import math
import random

KEYLEN=int(input("KeyLen: "))
text=str(input("Cipher Text: ")).upper()
cipher=re.sub(r'[^A-Z]','',text)

QuadCount={}
Total=0
with open("english_quadgrams.txt") as file:
    for line in file:
        parts=line.strip().split()
        QuadCount[parts[0]]=int(parts[1])
        Total+=int(parts[1])

QuadProbs={}
for Quads,Count in QuadCount.items():
    QuadProbs[Quads]=math.log10(Count/Total)

Default=math.log10(0.1/Total)

def NgramAnalysis(cipher,QuadProbs):
    TotalScore=0
    for i in range(len(cipher)-3):
        quad=cipher[i:i+4]
        if quad in QuadProbs:
            TotalScore+=QuadProbs[quad]
        else:
            TotalScore+=Default
    return TotalScore

def Map(cipher,Mappings,KEYLEN):
    return "".join(Mappings[i%KEYLEN][cipher[i]] for i in range(len(cipher)))

ETAOIN="ETAOINSHRDLCUMWFGYPBVKJXQZ"
BestOverallNgram=-999999999
BestOverallCipher=""
BestOverallMappings=[]

Restarts=5
N=150000

for run in range(Restarts):
    Mappings=[]
    for i in range(KEYLEN):
        col=cipher[i::KEYLEN]
        freqChars=sorted([chr(j+65) for j in range(26)],key=lambda c:col.count(c),reverse=True)
        Mappings.append({freqChars[j]:ETAOIN[j] for j in range(26)})
        if run>0:
            for _ in range(12):
                a,b=random.sample(range(26),2)
                a,b=chr(a+65),chr(b+65)
                Mappings[i][a],Mappings[i][b]=Mappings[i][b],Mappings[i][a]

    tempCipher=Map(cipher,Mappings,KEYLEN)
    Ngram=NgramAnalysis(tempCipher,QuadProbs)
    bestNgram=Ngram
    bestCipher=tempCipher
    bestMappings=[row.copy() for row in Mappings]

    T=12.0
    accepts=0
    for i in range(N):
        Row=random.randint(0,KEYLEN-1)
        pos1=random.randint(0,25)
        pos2=pos1
        while pos1==pos2:
            pos2=random.randint(0,25)
        pos1=chr(pos1+65)
        pos2=chr(pos2+65)

        Mappings[Row][pos1],Mappings[Row][pos2]=Mappings[Row][pos2],Mappings[Row][pos1]
        testCipher=Map(cipher,Mappings,KEYLEN)
        newNgram=NgramAnalysis(testCipher,QuadProbs)
        diff=newNgram-Ngram

        if diff>0 or 10**(diff/T)>random.random():
            tempCipher=testCipher
            Ngram=newNgram
            accepts+=1
            if Ngram>bestNgram:
                bestNgram=Ngram
                bestCipher=tempCipher
                bestMappings=[row.copy() for row in Mappings]
        else:
            Mappings[Row][pos2],Mappings[Row][pos1]=Mappings[Row][pos1],Mappings[Row][pos2]

        T=max(0.05,T*0.99996)
        if i%10000==0:
            print(f"Run {run+1} | {i} | Best: {bestNgram:.2f} | Curr: {Ngram:.2f} | Acc: {accepts/10000:.3f}")
            accepts=0

    if bestNgram>BestOverallNgram:
        BestOverallNgram=bestNgram
        BestOverallCipher=bestCipher
        BestOverallMappings=[row.copy() for row in bestMappings]

print("\nBest Score:",BestOverallNgram)
print(BestOverallCipher)
