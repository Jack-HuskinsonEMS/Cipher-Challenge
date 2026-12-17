with open("cipherText.txt") as file:
    cipher = file.read()
cipher=cipher.replace(" ","")
print(cipher)
