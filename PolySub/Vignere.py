import re
import math
import random

KEYLEN=int(input("KeyLen: "))
text=str(input("Cipher Text: ")).upper()
cipherStr=re.sub(r'[^A-Z]','',text)
L=len(cipherStr)
cipher=[ord(c)-65 for c in cipherStr]

QuadCount={}
Total=0
with open("english_quadgrams.txt") as file:
    for line in file:
        parts=line.strip().split()
        QuadCount[parts[0]]=int(parts[1])
        Total+=int(parts[1])

Default=math.log10(0.1/Total)
QUAD_TABLE=[Default]*(26**4)
for Quads,Count in QuadCount.items():
    idx=((ord(Quads[0])-65)*17576+(ord(Quads[1])-65)*676+(ord(Quads[2])-65)*26+(ord(Quads[3])-65))
    QUAD_TABLE[idx]=math.log10(Count/Total)

def FullScore(plain):
    s=0.0
    for i in range(L-3):
        s+=QUAD_TABLE[plain[i]*17576+plain[i+1]*676+plain[i+2]*26+plain[i+3]]
    return s

# Precompute which quadgram indices touch each column Row
ROW_QUADS=[]
for r in range(KEYLEN):
    qset=set()
    for pos in range(r,L,KEYLEN):
        for start in range(max(0,pos-3),min(L-3,pos+1)):
            qset.add(start)
    ROW_QUADS.append(sorted(qset))

ROW_POS=[list(range(r,L,KEYLEN)) for r in range(KEYLEN)]

def PartialScore(plain,qIndices):
    s=0.0
    for i in qIndices:
        s+=QUAD_TABLE[plain[i]*17576+plain[i+1]*676+plain[i+2]*26+plain[i+3]]
    return s

ETAOIN=[ord(c)-65 for c in "ETAOINSHRDLCUMWFGYPBVKJXQZ"]
BestOverallNgram=-999999999.0
BestOverallPlain=[]
BestOverallMappings=[]

Restarts=8
N=250000

for run in range(Restarts):
    Mappings=[]
    for i in range(KEYLEN):
        col=cipher[i::KEYLEN]
        freqChars=sorted(range(26),key=lambda c:col.count(c),reverse=True)
        rowMap=[0]*26
        for j in range(26):
            rowMap[freqChars[j]]=ETAOIN[j]
        if run>0:
            for _ in range(12):
                a,b=random.sample(range(26),2)
                rowMap[a],rowMap[b]=rowMap[b],rowMap[a]
        Mappings.append(rowMap)

    plain=[Mappings[i%KEYLEN][cipher[i]] for i in range(L)]
    Ngram=FullScore(plain)
    bestNgram=Ngram
    bestPlain=plain[:]
    bestMappings=[row[:] for row in Mappings]

    T=12.0
    cooling=(0.05/T)**(1.0/N)
    accepts=0

    for i in range(N):
        Row=random.randrange(KEYLEN)
        pos1=random.randrange(26)
        pos2=random.randrange(25)
        if pos2>=pos1:
            pos2+=1

        rowMap=Mappings[Row]
        v1,v2=rowMap[pos1],rowMap[pos2]
        qIdx=ROW_QUADS[Row]

        oldPart=PartialScore(plain,qIdx)
        rowMap[pos1],rowMap[pos2]=v2,v1
        for pos in ROW_POS[Row]:
            c=cipher[pos]
            if c==pos1:
                plain[pos]=v2
            elif c==pos2:
                plain[pos]=v1

        newPart=PartialScore(plain,qIdx)
        diff=newPart-oldPart

        if diff>0 or 10**(diff/T)>random.random():
            Ngram+=diff
            accepts+=1
            if Ngram>bestNgram:
                bestNgram=Ngram
                bestPlain=plain[:]
                bestMappings=[row[:] for row in Mappings]
        else:
            rowMap[pos1],rowMap[pos2]=v1,v2
            for pos in ROW_POS[Row]:
                c=cipher[pos]
                if c==pos1:
                    plain[pos]=v1
                elif c==pos2:
                    plain[pos]=v2

        T*=cooling
        if i%50000==0:
            print(f"Run {run+1}/{Restarts} | {i:6d} | Best: {bestNgram:.2f} | Acc: {accepts/50000:.3f}")
            accepts=0

    if bestNgram>BestOverallNgram:
        BestOverallNgram=bestNgram
        BestOverallPlain=bestPlain[:]
        BestOverallMappings=[row[:] for row in bestMappings]

# Deterministic polish: check every possible swap in every row until converged
improved=True
while improved:
    improved=False
    for Row in range(KEYLEN):
        rowMap=BestOverallMappings[Row]
        qIdx=ROW_QUADS[Row]
        for pos1 in range(26):
            for pos2 in range(pos1+1,26):
                v1,v2=rowMap[pos1],rowMap[pos2]
                oldPart=PartialScore(BestOverallPlain,qIdx)
                rowMap[pos1],rowMap[pos2]=v2,v1
                for pos in ROW_POS[Row]:
                    c=cipher[pos]
                    if c==pos1:
                        BestOverallPlain[pos]=v2
                    elif c==pos2:
                        BestOverallPlain[pos]=v1
                newPart=PartialScore(BestOverallPlain,qIdx)
                if newPart>oldPart+1e-9:
                    BestOverallNgram+=(newPart-oldPart)
                    improved=True
                else:
                    rowMap[pos1],rowMap[pos2]=v1,v2
                    for pos in ROW_POS[Row]:
                        c=cipher[pos]
                        if c==pos1:
                            BestOverallPlain[pos]=v1
                        elif c==pos2:
                            BestOverallPlain[pos]=v2

print("\nPolished Score:",round(BestOverallNgram,2))
print("".join(chr(x+65) for x in BestOverallPlain))
print("\nRecovered Key Rows (Cipher A-Z -> Plain):")
for r in range(KEYLEN):
    print(f"Row {r:2d}:","".join(chr(x+65) for x in BestOverallMappings[r]))
