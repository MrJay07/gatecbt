# GATE 2021 GA Q4: p (.) q = p - q, p (+) q = p * q
dot = lambda p, q: p - q
plus = lambda p, q: p * q
a = plus(6, 7)          # 6 (+) 7
left = dot(9, a)        # 9 (.) 42
b = dot(6, 5)           # 6 (.) 5
right = plus(7, b)      # 7 (+) 1
print(f"6(+)7 = {a}, 9(.)(6(+)7) = {left}")
print(f"6(.)5 = {b}, 7(+)(6(.)5) = {right}")
print(f"result = {left} (.) {right} = {dot(left, right)}")
