# GATE 2025 MN Q44 - continuous miner serving two shuttle cars (event simulation)
load = 8.0
cycle = {"I": 12.0, "II": 15.0}
away = {c: cycle[c] - load for c in cycle}     # travel + unload time away from the miner
print("time away from miner per trip (min):", away)
ready = {"I": 0.0, "II": 0.0}
t = 0.0; loads = 0; idle = 0.0; log = []
order = ["I", "II"]
T_END = 600.0
k = 0
while True:
    car = order[k % 2]; k += 1
    start = max(t, ready[car])
    idle += start - t
    end = start + load
    if end > T_END: break
    loads += 1
    if loads <= 6: log.append((car, start, end, ready[car]))
    ready[car] = end + away[car]
    t = end
for row in log:
    print("car %-2s loaded %5.1f-%5.1f (was back at %5.1f)" % row)
rate = loads * 12 / (T_END / 60)
print("loads in", T_END, "min =", loads, " miner idle (min) =", idle)
print("production (t/h) =", round(rate, 2))
print("miner-limited rate 12 t per 8 min =", round(12 * 60 / load, 2), "t/h")
print("naive sum of car rates =", 12 * 60 / 12 + 12 * 60 / 15, "t/h; loading time needed per hour =", (60/12 + 60/15) * load, "min")
print("naive mean-cycle formula 2*12*60/13.5 =", round(2 * 12 * 60 / 13.5, 2))
