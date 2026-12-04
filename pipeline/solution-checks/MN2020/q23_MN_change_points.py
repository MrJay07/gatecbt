# GATE 2020 MN Q23: count change points in consecutive staff readings on continuously sloping ground
r = [0.405, 1.035, 1.654, 0.240, 0.615, 1.125, 0.800, 1.125]
diffs = [round(b - a, 3) for a, b in zip(r, r[1:])]
print("successive differences:", diffs)
# Ground slopes one way, so readings should keep rising; a fall means the level was shifted.
cps = [(i, r[i], r[i + 1]) for i in range(len(r) - 1) if r[i + 1] < r[i]]
for i, fs, bs in cps:
    print(f"change point after reading {i+1}: FS = {fs}, BS = {bs}")
print("number of change points =", len(cps))
