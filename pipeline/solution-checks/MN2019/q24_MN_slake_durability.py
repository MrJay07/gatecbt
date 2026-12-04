# GATE 2019 MN Q24: slake durability index Id = (C - D)/(A - D) * 100
A = 1.52   # drum + sample before test, kg
C = 1.48   # drum + oven-dried retained sample after test, kg
D = 1.05   # drum, kg
before = A - D
after = C - D
Id = after / before * 100
print(f"sample before = {before:.2f} kg, retained after = {after:.2f} kg")
print(f"Id = {after:.2f}/{before:.2f} x 100 = {Id:.4f} % -> {Id:.2f}")
print(f"mistake: including drum mass: {C/A*100:.4f} %")
print(f"mistake: loss instead of retained: {(before-after)/before*100:.4f} %")
