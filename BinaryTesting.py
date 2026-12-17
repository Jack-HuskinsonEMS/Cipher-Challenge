with open("cipherText.txt") as file:
    cipher = file.read()
cipher=cipher.split(" ")
print(cipher)
for i in range(len(cipher)):
    cipher[i]=cipher[i]
    