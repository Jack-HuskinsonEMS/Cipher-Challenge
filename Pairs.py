with open("cipherText.txt") as f:
    cipher = f.read()
Rows=[]
for i in range(0,len(cipher),18):
    Rows.append(cipher[i:i+18])
print(Rows[0])