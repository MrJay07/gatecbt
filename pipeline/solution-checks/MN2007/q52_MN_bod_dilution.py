# Q52: BOD5 = (D1 - D2)/P
D1, D2, BOD, V = 8.0, 3.0, 50.0, 300.0
P = (D1-D2)/BOD
Ve = P*V
print(f"P = {P:.3f}, effluent = {Ve:.1f} ml, fresh water = {V-Ve:.1f} ml")
for water in (160.0, 54.0):
    Pw = (V-water)/V
    print(f"water {water} ml: P = {Pw:.3f}, BOD = {(D1-D2)/Pw:.2f} mg/l")
