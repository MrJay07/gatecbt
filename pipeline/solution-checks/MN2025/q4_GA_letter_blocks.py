# GATE 2025 GA Q4: each block = two letters over two numbers; the number under a letter
# is the alphabet position of the OTHER letter in the block.
pos = lambda c: ord(c) - 64
letter = lambda n: chr(n + 64)
print("N, U ->", pos('N'), pos('U'), "(printed 21, 14: swapped)")
print("H, L ->", pos('H'), pos('L'), "(printed 12 under H)")
# block 2: F over 9, (i) over 6
print("(i) = letter", 9, "=", letter(9), "; check pos(F) =", pos('F'))
# block 3: (iv) = pos(H)
print("(iv) =", pos('H'))
# block 4: (ii) over 15, O over (iii)
print("number under (ii) must be pos(O) =", pos("O"), "(given 15); (iii) must be pos((ii)) -> test options")
opts = {'A': ('Q', 'M', 12, 8), 'B': ('K', 'L', 10, 14), 'C': ('I', 'J', 10, 8), 'D': ('L', 'K', 12, 8)}
for k, (i, ii, iii, iv) in opts.items():
    ok = (pos(i) == 9) and (iii == pos(ii)) and (iv == pos('H'))
    print(k, i, ii, iii, iv, "pos(i)=", pos(i), "pos(ii)=", pos(ii), "consistent" if ok else "fails")
