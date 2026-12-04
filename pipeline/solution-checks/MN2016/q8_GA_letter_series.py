# GATE 2016 GA Q8: B, FH, LNP, ____
pos = lambda s: [ord(c) - 64 for c in s]
for t in ["B", "FH", "LNP"]:
    print(t, pos(t))
# rule: first letter of each term jumps 4 from the last letter of the previous term,
# letters inside a term are 2 apart, and each term has one more letter
last = pos("LNP")[-1]
start = last + 4
nxt = "".join(chr(64 + start + 2 * i) for i in range(4))
print("next term:", nxt, pos(nxt))
for o in ["SUWY", "TUVW", "TVXZ", "TWXZ"]:
    print(o, pos(o), "match" if o == nxt else "")
