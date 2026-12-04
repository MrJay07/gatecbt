# Q15 (MN2017): PERT three-time estimate
a, m, b = 2.0, 4.0, 12.0
te = (a + 4*m + b) / 6
sd = (b - a) / 6
print(f"te = (2 + 4*4 + 12)/6 = {te:.4f} days")
print(f"sigma = (12 - 2)/6 = {sd:.4f} days")
print(f"variance = {sd**2:.4f} days^2")
print(f"simple mean (a+m+b)/3 = {(a+m+b)/3:.4f}")
