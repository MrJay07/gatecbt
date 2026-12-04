# GATE 2010 GA Q64 (review): all m with (base-2 digits read in decimal) - (base-3 digits read in decimal) = 990
def as_dec(m, b):
    s = ""
    while m:
        s = str(m % b) + s
        m //= b
    return int(s)
sol = [m for m in range(1, 200000) if as_dec(m, 2) - as_dec(m, 3) == 990]
print("solutions up to 200000:", sol)
print("min of p - q for 16 <= m < 200000:", min(as_dec(m, 2) - as_dec(m, 3) for m in range(16, 200000)))
