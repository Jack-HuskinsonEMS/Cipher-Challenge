import re

text=re.sub(r'[^A-Z]','',input("Cipher: "))
bi=[]
for i in range(0,len(text),2):
    bi.append(text[i]+text[i+1])
bis=[]
for i in bi:
    if i not in bis:
        bis.append(i)
summ=0
for i in bis:
    ni=bi.count(i)
    summ+=ni*(ni-1)
N=len(bi)
DIOC=summ/(N*(N-1))
print(DIOC)