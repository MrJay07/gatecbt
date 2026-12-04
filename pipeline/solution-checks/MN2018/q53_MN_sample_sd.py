# GATE 2018 MN Q53: sample standard deviation
import statistics as st
x = [40, 45, 50, 55]
m = sum(x)/len(x)
ss = sum((v-m)**2 for v in x)
print("mean =", m, " SS =", ss, " s^2 =", round(ss/3, 5), " s =", round(st.stdev(x), 5))
print("population sigma =", round(st.pstdev(x), 5))
