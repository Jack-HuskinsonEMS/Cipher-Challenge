with open("cipherText.txt") as f:
    cipher = f.read()
print(len(cipher)  )
for i in range(0,len(cipher)+1,18):
    pass