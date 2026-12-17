import re
text=str(input("Cipher Text: ")).upper()
text=re.sub(r'[^A-Z]','',text)
L=len(text)

Probs={}
for i in range(0,26):
    C=
    Probs.update({})