# GATE 2023 MN Q19: max Z = 4x1 + 2x2, 2x1 - 2x2 <= 20, 4x1 <= 80, x >= 0
def feasible(x1, x2):
    return 2 * x1 - 2 * x2 <= 20 and 4 * x1 <= 80 and x1 >= 0 and x2 >= 0

for x2 in [0, 10, 100, 1000, 10**6]:
    x1 = 20
    print(f"x1 = {x1}, x2 = {x2:>7}: feasible = {feasible(x1, x2)}, Z = {4 * x1 + 2 * x2}")
# the recession direction d = (0, 1) keeps every constraint satisfied and raises Z by 2 per unit
d = (0, 1)
print("direction (0,1): 2*0-2*1 =", 2 * d[0] - 2 * d[1], "<= 0 ; 4*0 =", 4 * d[0], "<= 0 ; dZ =", 4 * d[0] + 2 * d[1])
