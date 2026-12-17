with open("cipherText.txt") as file:
    cipher = file.read()
cipher=cipher.split(" ")
print(cipher)
S=""
for i in cipher:
    S+=str(int(i,2))
    S+=" "
print(S)