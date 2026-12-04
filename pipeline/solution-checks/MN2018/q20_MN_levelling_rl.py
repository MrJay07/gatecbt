# GATE 2018 MN Q20: RL(last) = RL(first) + sum BS - sum FS
rl0, sbs, sfs = 200.0, 1.54, 0.45
print(f"RL last = {rl0 + sbs - sfs:.2f} m")
print(f"wrong sign: {rl0 - sbs + sfs:.2f} m")
