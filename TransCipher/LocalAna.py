import math
import random
import re
import itertools

cipher=input("Cipher Text: ").upper()
cleanCipher=re.sub(r'[^A-Z]', '', cipher.upper())
cipher=cipher.split()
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

print(list(QuadProbs.items())[:3])
Default=math.log10(0.1/Total)
print(f"Default={Default}")
def NgramAnalysis(cleanCipher,QuadProbs):
    cleanText = cleanCipher
    TotalScore=0
    Evaled=0
    for i in range(len(cleanText)-3):
        if cleanText[i:i+4] in QuadProbs:
            TotalScore+=QuadProbs[cleanText[i:i+4]]
        else:
            TotalScore+=Default
        Evaled+=1
    try:
        return TotalScore/Evaled
    except:
        return TotalScore

def Map(Mapping,WIDTH,cipher):
    Rows=[]
    for i in range(0,len(cipher),WIDTH):
        Rows.append(cipher[i:i+WIDTH])
    Mapped=[[] for _ in range(len(Rows))]
    for i in range(len(Rows)):
        for j in Mapping:
            Mapped[i].append(Rows[i][j])
    Val=""
    for i in Mapped:
        Val+= "".join(i)
    return Val

WIDTHS=[24]
testCipher=""
tempCipher=""

workingScore = NgramAnalysis(tempCipher, QuadProbs)
globalBestScore = workingScore
globalBestCipher = tempCipher
overallBestScore = float("-inf")
overallBestCipher = None
overallBestMapping = None
for j in WIDTHS:
    for k in range(0,10):
        ROWS=len(cleanCipher)//j
        Mapping=list(range(j))
        tempCipher = Map(Mapping, j, cleanCipher)
        workingScore = NgramAnalysis(tempCipher, QuadProbs)
        if k==0:
            print(f"LEN={len(Mapping)}")
        temp = 0.2
        failed=0
        accepts=0
        globalBestScore = workingScore
        globalBestCipher = tempCipher
        globalBestMapping = Mapping[:]
        for i in range(50000):
            pos1, pos2 = random.sample(range(j), 2)
            Mapping[pos1],Mapping[pos2]=Mapping[pos2],Mapping[pos1]
            testCipher=Map(Mapping,j,cleanCipher)
            currentScore = NgramAnalysis(testCipher, QuadProbs)
            diff=currentScore-workingScore
            if i%2000==0:
                print(i,currentScore,pos1,pos2,tempCipher[:24],temp)
            if diff > 0:
                workingScore = currentScore
                tempCipher = testCipher
                accepts+=1
                if currentScore > globalBestScore:
                    globalBestScore = currentScore
                    globalBestCipher = testCipher
                    globalBestMapping = Mapping[:]
                    failed=0
                else:
                    failed+=1
            elif 10 ** (diff / temp) > random.random():
                workingScore = currentScore 
                tempCipher = testCipher
                accepts+=1
            else:
                Mapping[pos2],Mapping[pos1]=Mapping[pos1],Mapping[pos2]
                failed+=1
                #if failed>=100:
                #    temp=min(0.015,temp+0.01)
                #    failed=0
            temp = max(0.0001, temp * 0.9998)
        if globalBestScore > overallBestScore:
            overallBestScore = globalBestScore
            overallBestCipher = globalBestCipher
            overallBestMapping = globalBestMapping
        print(f"Loop {k}={globalBestScore}, Accept Rate={accepts/100000}")
print(overallBestCipher,overallBestScore,overallBestMapping)
