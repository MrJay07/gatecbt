# GATE 2020 MN Q19 (review): coefficient of variation of a sample, using the statistics module
import statistics as st
x = [11, 14, 15, 13, 12]
m = st.mean(x)
s = st.stdev(x)      # sample standard deviation (n - 1)
sp = st.pstdev(x)    # population standard deviation (n)
print("mean =", m, " s =", round(s, 6), " CV =", round(s/m, 6), "->", f"{s/m:.3f}")
print("population sd =", round(sp, 6), " CV =", f"{sp/m:.3f}", "(outside the key range 0.120-0.125)")
