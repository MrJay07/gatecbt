# Review check, GATE 2011 MN Q.22: availability and utilization.
W, R, S = 240.0, 100.0, 400.0
print(f"availability = {(S-R)/S*100:.1f} %; utilization = {W/(S-R)*100:.1f} %; effective utilization = {W/S*100:.1f} %; (W+R)/S = {(W+R)/S*100:.1f} %")
