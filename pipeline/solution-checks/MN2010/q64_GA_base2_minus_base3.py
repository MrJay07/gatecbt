# GATE 2010 GA Q64: p = digits of m in base 2 read as decimal, q = digits in base 3 read as decimal; p - q = 990
def digits(m, b):
    s = ""
    while m:
        s = str(m % b) + s
        m //= b
    return int(s)
for m in range(1, 20):
    p, q = digits(m, 2), digits(m, 3)
    print(m, p, q, p - q, "<-- 990" if p - q == 990 else "")
print("solutions:", [m for m in range(1, 200) if digits(m, 2) - digits(m, 3) == 990])
