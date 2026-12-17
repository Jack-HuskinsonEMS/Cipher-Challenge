with open("cipherText.txt") as file:
    cipher = file.read()
cipher=cipher.split(" ")
for i in range(len(cipher)):
    cipher[i]=int(cipher[i],2)
for j in range(len(cipher)):
    total=0
    for k in str(j):
        total += int(k)
    cipher[j]=total
print(cipher)    