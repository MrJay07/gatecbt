# GATE 2010 GA Q62: A x1, B x2, C x3, ...; 240th letter
import string
pos = 0
for n, L in enumerate(string.ascii_uppercase, start=1):
    if pos + n >= 240:
        print("letters up to", string.ascii_uppercase[n - 2], "end at position", pos, ";", L, "occupies", pos + 1, "to", pos + n)
        print("240th letter =", L, "(letter number", n, ")")
        break
    pos += n
