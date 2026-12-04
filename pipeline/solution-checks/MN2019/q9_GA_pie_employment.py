# GATE 2019 GA Q9: 2010 shares P20 Q25 R25 S25 T5 (%), total 600; 2016 total +15%, P+Q+R same, S +40%
share = dict(P=20, Q=25, R=25, S=25, T=5)
n2010 = {k: 600 * v / 100 for k, v in share.items()}
print("2010:", n2010, "sum", sum(n2010.values()))
tot2016 = 600 * 1.15
pqr = n2010['P'] + n2010['Q'] + n2010['R']
s2016 = n2010['S'] * 1.40
t2016 = tot2016 - pqr - s2016
print(f"2016 total = {tot2016}; P+Q+R = {pqr}; S = {s2016}; T = {t2016}")
print(f"T in 2010 = {n2010['T']}; T if grown 15% = {n2010['T']*1.15}")
for opt, t in zip("ABCD", [30, 35, 60, 72]):
    print(f"({opt}) T = {t}: 2016 total would be {pqr + s2016 + t} (required {tot2016})")
