# GATE 2020 MN Q19: coefficient of variation of 11, 14, 15, 13, 12
import statistics as st
d = [11, 14, 15, 13, 12]
m = st.mean(d)
ss = sum((v - m) ** 2 for v in d)
s = st.stdev(d)       # n-1
sp = st.pstdev(d)     # n
print(f"mean = {m}, sum of squared deviations = {ss}")
print(f"sample sd (n-1) = {s:.6f}, CV = {s/m:.6f} -> {s/m:.3f}")
print(f"population sd (n) = {sp:.6f}, CV = {sp/m:.6f} -> {sp/m:.3f}")
print(f"as percent: {100*s/m:.3f} %")
print(f"slip variance/mean (n-1) = {s**2/m:.6f} -> {s**2/m:.3f}")
