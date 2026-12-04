# GATE 2024 MN Q28: 24-h activity of a mobile crusher
idle = [(0, 1), (8, 9), (16, 17)]
breakdown = [(6, 7), (19, 20)]
sched = [(23, 24)]
hrs = lambda L: sum(b - a for a, b in L)
I, B, M = hrs(idle), hrs(breakdown), hrs(sched)
Wk = 24 - I - B - M
avail = 24 - B - M
print("working =", Wk, " idle =", I, " breakdown =", B, " scheduled maintenance =", M)
print(f"available hours = {avail}")
print(f"utilization (use of availability) = {Wk}/{avail} = {100*Wk/avail:.4f} % -> {100*Wk/avail:.2f}")
print(f"physical availability = {100*avail/24:.2f} %; effective utilization = {100*Wk/24:.2f} %")
print(f"mechanical availability = {Wk}/({Wk}+{B+M}) = {100*Wk/(Wk+B+M):.2f} %")
