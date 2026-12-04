# GATE 2018 GA Q5: 2, 12, 60, 240, 720, 1440, ?, 0  (multipliers 6,5,4,3,2,1,0)
seq = [2]
for m in (6, 5, 4, 3, 2, 1, 0):
    seq.append(seq[-1] * m)
print(seq)
print("missing term =", seq[6])
