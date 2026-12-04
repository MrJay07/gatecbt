# Q28 (MN2017): coefficient of determination of the given line y = 4.88x
x = [7, 10, 13, 16]
y = [35, 45, 60, 80]
n = len(x)
ybar = sum(y) / n
xbar = sum(x) / n
yhat = [4.88 * xi for xi in x]
res = [yi - yh for yi, yh in zip(y, yhat)]
ss_res = sum(r * r for r in res)
ss_tot = sum((yi - ybar) ** 2 for yi in y)
print("fitted:", [round(v, 2) for v in yhat])
print("residuals:", [round(r, 2) for r in res])
print(f"SS_res = {ss_res:.4f}, SS_tot = {ss_tot:.4f}, ybar = {ybar}")
R2 = 1 - ss_res / ss_tot
print(f"R^2 = 1 - SS_res/SS_tot = {R2:.4f}")
# Pearson r^2
sxy = sum((a - xbar) * (b - ybar) for a, b in zip(x, y))
sxx = sum((a - xbar) ** 2 for a in x)
print(f"Sxy = {sxy}, Sxx = {sxx}, Syy = {ss_tot}")
r2 = sxy**2 / (sxx * ss_tot)
print(f"Pearson r^2 = {r2:.4f}")
# Least-squares slope through origin and with intercept
b0 = sum(a*b for a, b in zip(x, y)) / sum(a*a for a in x)
print(f"LS slope through origin = {b0:.4f}")
print(f"LS line with intercept: y = {sxy/sxx:.4f}x + {ybar - sxy/sxx*xbar:.4f}")
ss_res0 = sum((yi - b0*xi)**2 for xi, yi in zip(x, y))
print(f"R^2 with slope {b0:.4f}: {1 - ss_res0/ss_tot:.4f}")
print(f"uncentred R^2 = 1 - SS_res/sum(y^2) = {1 - ss_res/sum(v*v for v in y):.4f}")
