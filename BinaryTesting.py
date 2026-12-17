with open("cipherText.txt") as file:
    cipher = file.read()
cipher=cipher.split(" ")
S=""
for i in range(len(cipher)):
    num=hex(int(cipher[i],2))[2:]
    total=1
    for j in str(num):
        total+=int(j,16)
    S+=chr(total%26+65)
print(S)    