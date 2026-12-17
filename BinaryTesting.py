with open("cipherText.txt") as file:
    cipher = file.read()
cipher=cipher.replace(" ","")
print(cipher)
s=[]
for i in range(0,len(cipher),8):
    s.append(cipher[i:i+8])
print(s)
S=""
for i in range(0,len(s),2):
    S+=chr(int(s[i],2)%26+65)
    try:
        S+=chr(int(s[i+1],2)%26+65)
    except:
        pass
print(S)