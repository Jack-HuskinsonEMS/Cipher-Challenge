import itertools

with open("cipherText.txt") as file:
    bitstream = "".join(file.read().split())

syms_5 = [bitstream[i:i+5] for i in range(0, len(bitstream), 5)]
unique_5 = sorted(set(syms_5))
mapping = {u: ch for u, ch in zip(unique_5, "ADFGVX")}
adfgvx = "".join(mapping[s] for s in syms_5)

def pair_ioc(seq):
    pairs = [seq[i:i+2] for i in range(0, len(seq)-1, 2)]
    n = len(pairs)
    freqs = {}
    for p in pairs:
        freqs[p] = freqs.get(p, 0) + 1
    return sum(v*(v-1) for v in freqs.values()) / (n*(n-1)), pairs

cols = 6
rows = len(adfgvx) // cols
grid_cols = [adfgvx[c*rows : (c+1)*rows] for c in range(cols)]
grid_rows = [adfgvx[r*cols : (r+1)*cols] for r in range(rows)]

# Test all 3 transposition layouts across all 720 permutations
best_A = max((pair_ioc("".join(grid_cols[c][r] for r in range(rows) for c in p))[0], p, "Method A (Standard Columnar)") for p in itertools.permutations(range(cols)))
best_B = max((pair_ioc("".join(grid_rows[r][c] for c in p for r in range(rows)))[0], p, "Method B (Inverse Columnar)") for p in itertools.permutations(range(cols)))
best_C = max((pair_ioc("".join(grid_rows[r][c] for r in range(rows) for c in p))[0], p, "Method C (6-Char Block Perm)") for p in itertools.permutations(range(cols)))

for score, perm, name in [best_A, best_B, best_C]:
    print(f"{name}: Best IoC = {score:.5f} | Order = {perm}")

# Automatically pick the highest-scoring method and print the recovered substitution text
winner_score, winner_perm, winner_name = max([best_A, best_B, best_C])
if "Method A" in winner_name:
    untransposed = "".join(grid_cols[c][r] for r in range(rows) for c in winner_perm)
elif "Method B" in winner_name:
    untransposed = "".join(grid_rows[r][c] for c in winner_perm for r in range(rows))
else:
    untransposed = "".join(grid_rows[r][c] for r in range(rows) for c in winner_perm)

_, top_pairs = pair_ioc(untransposed)
unique_pairs = [p for p, _ in sorted({p: top_pairs.count(p) for p in set(top_pairs)}.items(), key=lambda x: x[1], reverse=True)]
alphabet = "ETAOINSHRDLCUMWFGYPBVKJXQZ0123456789"
pair_to_char = {p: alphabet[i] for i, p in enumerate(unique_pairs)}
mono_cipher = "".join(pair_to_char[p] for p in top_pairs)

print(f"\nWinner: {winner_name} with order {winner_perm}")
print("First 300 characters (mapped by English letter frequency):")
print(mono_cipher[:300])
import random

# Common English bigrams for automatic substitution solving
COMMON_BIGRAMS = {
    "TH": 35, "HE": 30, "IN": 24, "ER": 20, "AN": 19, "RE": 18, "ON": 17,
    "AT": 15, "EN": 14, "ND": 14, "TI": 13, "ES": 13, "OR": 13, "TE": 12,
    "OF": 12, "ED": 12, "IS": 11, "IT": 11, "AL": 11, "AR": 11, "ST": 10,
    "TO": 10, "NT": 10, "NG": 9,  "SE": 9,  "HA": 9,  "AS": 9,  "OU": 9,
    "IO": 8,  "LE": 8,  "VE": 8,  "CO": 8,  "ME": 8,  "DE": 8,  "HI": 8,
    "RI": 8,  "RO": 7,  "IC": 7,  "NE": 7,  "EA": 7,  "RA": 7,  "CE": 7,
    "LI": 6,  "CH": 6,  "LL": 6,  "BE": 6,  "MA": 6,  "SI": 6,  "OM": 6,
    "UR": 6,  "CA": 5,  "EL": 5,  "TA": 5,  "LA": 5,  "NS": 5,  "DI": 5,
    "FO": 5,  "HO": 5,  "PE": 5,  "EC": 5,  "PR": 5,  "NO": 5,  "CT": 5,
    "US": 5,  "AC": 5,  "OT": 5,  "IL": 5,  "TR": 5,  "LY": 5,  "NC": 5,
    "ET": 5,  "UT": 5,  "SS": 5,  "SO": 5,  "RS": 5,  "UN": 5,  "LO": 5,
    "WA": 5,  "GE": 5,  "IE": 5,  "WH": 5,  "EE": 5,  "WI": 5,  "EM": 5,
    "AD": 5,  "OL": 5,  "RT": 5,  "PO": 5,  "WE": 5,  "NA": 5,  "UL": 5,
    "NI": 5,  "TS": 5,  "MO": 5,  "OW": 5,  "PA": 5,  "IM": 5,  "MI": 5,
    "AI": 5,  "SH": 5,  "IR": 5,  "SU": 5,  "ID": 5,  "OS": 5,  "IV": 5,
    "IA": 5,  "AM": 5,  "FI": 5,  "CI": 5,  "VI": 5,  "PL": 5,  "IG": 5
}

def score_text(txt):
    return sum(COMMON_BIGRAMS.get(txt[i:i+2], 0) for i in range(len(txt) - 1))

# Test all 6 permutations of the 3 winning pairs: [(5,3), (2,0), (1,4)]
pair_blocks = [(5, 3), (2, 0), (1, 4)]
best_overall = (-1, None, "")

for bp_order in itertools.permutations(pair_blocks):
    perm = [x for pair in bp_order for x in pair]
    untrans = "".join(grid_rows[r][c] for r in range(rows) for c in perm)
    _, pairs = pair_ioc(untrans)
    
    # Initial frequency mapping
    u_pairs = [p for p, _ in sorted({p: pairs.count(p) for p in set(pairs)}.items(), key=lambda x: x[1], reverse=True)]
    alpha = list("ETAOINSHRDLCUMWFGYPBVKJXQZ0123456789")
    p_map = {p: alpha[i] for i, p in enumerate(u_pairs)}
    
    # Hill-climb key swaps (3,000 iterations)
    best_key = list(alpha[:len(u_pairs)])
    cur_txt = "".join(best_key[u_pairs.index(p)] for p in pairs)
    cur_score = score_text(cur_txt)
    
    for _ in range(3000):
        i, j = random.sample(range(len(best_key)), 2)
        best_key[i], best_key[j] = best_key[j], best_key[i]
        cand_txt = "".join(best_key[u_pairs.index(p)] for p in pairs)
        cand_score = score_text(cand_txt)
        if cand_score >= cur_score:
            cur_score, cur_txt = cand_score, cand_txt
        else:
            best_key[i], best_key[j] = best_key[j], best_key[i]
            
    if cur_score > best_overall[0]:
        best_overall = (cur_score, perm, cur_txt)

print(f"Best Block Order: {best_overall[1]} (Bigram Score: {best_overall[0]})")
print("\n--- DECRYPTED PLAINTEXT (FIRST 600 CHARS) ---")
print(best_overall[2][:600])
