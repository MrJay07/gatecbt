# GATE 2025 GA Q7: 12 letters on a clock face, O at 12 o'clock, clockwise O..Z
ring = list("OPQRSTUVWXYZ")
idx = {c: i for i, c in enumerate(ring)}
def offsets(seq):
    s = seq.split()
    return [(idx[c] - idx[s[0]]) % 12 for c in s]
print("O* offsets:", offsets("O Q S Z P R T"))
print("X* offsets:", offsets("X Z P W Y O Q"))
pat = offsets("O Q S Z P R T")
P_star = " ".join(ring[(idx['P'] + d) % 12] for d in pat)
print("P* =", P_star)
for k, s in {'A': "P U W R T V X", 'B': "P R T O Q S U", 'C': "P T V Q S U W", 'D': "P S U P R T V"}.items():
    print(k, s, offsets(s), "match" if offsets(s) == pat else "")
