# Q51: displacement of top of a jointed specimen
sig, E, L, kn = 20e6, 10e9, 0.100, 5e9
d_rock = sig * L / E
d_joint = sig / kn
print("rock =", d_rock * 1000, "mm; joint =", d_joint * 1000, "mm; total =", round((d_rock + d_joint) * 1000, 4), "mm")
