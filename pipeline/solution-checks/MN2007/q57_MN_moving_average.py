# Q57: 3-week simple moving average forecast for week 6
g = [62.1, 61.0, 60.5, 62.5, 62.0]
f6 = sum(g[2:5])/3
print(f"F6 = (60.5+62.5+62.0)/3 = {f6:.4f}")
print(f"5-week mean = {sum(g)/5:.4f}; weeks 2-4 = {sum(g[1:4])/3:.4f}")
w = (3*g[4] + 2*g[3] + g[2])/6
print(f"weighted 3-2-1 = {w:.4f}")
