# GATE 2017 GA Q63: last digit of 2171^7 + 2172^9 + 2173^11 + 2174^13
terms = [(2171, 7), (2172, 9), (2173, 11), (2174, 13)]
for b, e in terms: print(f"{b}^{e} ends in {pow(b, e, 10)}")
s = sum(pow(b, e, 10) for b, e in terms)
print(f"sum of last digits = {s}, last digit = {s % 10}; direct check = {sum(b**e for b, e in terms) % 10}")
