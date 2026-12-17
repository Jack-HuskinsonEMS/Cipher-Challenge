import re
import math
import random


with open("cipherText.txt") as file:
    cipher = file.read()
cipher = re.sub(r"[^A-Z]","",cipher.upper()).replace("J","I")
QuadCount={}
Total=0

with open("english_quadgrams.txt") as file:
    for line in file:
        parts=line.strip().split()
        QuadCount[parts[0]]=parts[1]
        Total+=int(parts[1])

QuadProbs={}
for Quads,Count in QuadCount.items():
    QuadProbs[Quads]=math.log10(int(Count)/Total)


Default=math.log10(0.1/Total)
def NgramAnalysis(cipher,QuadProbs):
    TotalScore=0
    Evaled=0
    for i in range(len(cipher)-3):
        if cipher[i:i+4] in QuadProbs:
            TotalScore+=QuadProbs[cipher[i:i+4]]
        else:
            TotalScore+=Default
        Evaled+=1
    return TotalScore/Evaled


Mappings=[["" for _ in range(5)] for _ in range(5)]
for i in range(26):
    a=0
    if chr(i+65)!="J":
        if i>9:
            a=1
        Mappings[(i-a)//5][(i-a)%5]=chr(i+65)
print(Mappings)


def Map(cipher,Mappings,period):
    posMap={}
    for Row in range(5):
        for Col in range(5):
            posMap[Mappings[Row][Col]]=(Row,Col)
    Solv=""
    for blockStart in range(0,len(cipher),period):
        block=cipher[blockStart:blockStart+period]
        coords=[]
        for char in block:
            Row,Col=posMap[char]
            coords.append(Row)
            coords.append(Col)
        half=len(block)
        for i in range(half):
            Row=coords[i]
            Col=coords[i+half]
            Solv+=Mappings[Row][Col]
    return Solv




periods=list(range(14,26))+[len(cipher)//2]
print(periods)
for period in periods:
    tempCipher=Map(cipher,Mappings,period)
    bestCipher=tempCipher
    bestNgram=NgramAnalysis(tempCipher,QuadProbs)
    failed=0
    N=5000
    T=0.03
    accepts=0
    for i in range(N):
        Row1=random.randint(0,4)
        Row2=random.randint(0,4)
        pos1=random.randint(0,4)
        pos2=random.randint(0,4)
        while (Row1,pos1)==(Row2,pos2):
            Row2,pos2=random.randint(0,4),random.randint(0,4)
        Mappings[Row1][pos1],Mappings[Row2][pos2]=Mappings[Row2][pos2],Mappings[Row1][pos1]
        testCipher=Map(cipher,Mappings,period)
        Ngram=NgramAnalysis(tempCipher,QuadProbs)
        diff=NgramAnalysis(testCipher,QuadProbs)-Ngram
        if diff>0:
            tempCipher=testCipher
            bestMappings = [row.copy() for row in Mappings]
            accepts+=1
        elif 10 ** (diff/T)>random.random():
            tempCipher=testCipher
            bestMappings = [row.copy() for row in Mappings]
            accepts+=1
        else:
            failed+=1
            Mappings[Row2][pos2],Mappings[Row1][pos1]=Mappings[Row1][pos1],Mappings[Row2][pos2]
            
        Ngram=NgramAnalysis(tempCipher,QuadProbs)
        T=max(0.0001,T*0.9999)
        if i%1000==0:
            print(i,Ngram,accepts/1000)
            accepts=0

    print(tempCipher,Ngram)#,bestMappings)
    print(len(tempCipher),len(cipher))

