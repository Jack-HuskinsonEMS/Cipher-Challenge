import re
import math

text=str(input("Cipher Text: ")).upper()
text=re.sub(r'[^A-Z]','',text)
L=len(text)

Probs={}
for i in range(0,26):
    C=chr(i+65)
    Probs.update({C:text.count(C)/L})
Ks=[]
for k in range(1,7):
    Pairs={}
    for i in range(L-k):
        ab=text[i]+text[i+k]
        if ab not in Pairs:
            Pairs.update({ab:1})
        else:
            Pairs[ab]+=1
    MI=0.0
    for i in Pairs:
        Pab=Pairs[i]/(L-k)
        MI+=Pab*math.log2(Pab/(Probs[i[0]]*Probs[i[1]]))
    Ks.append([k,MI])
for i in Ks:
    print(i)

