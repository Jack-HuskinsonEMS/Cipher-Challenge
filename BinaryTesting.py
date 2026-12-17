with open("cipherText.txt") as file:
    tokens = [int(b, 2) for b in file.read().split()]

for col in range(15):
    col_vals = tokens[col::15]
    print(f"Col {col:2d}: min={min(col_vals):3d}, max={max(col_vals):3d}, unique={len(set(col_vals)):2d}, sample={col_vals[:6]}")
