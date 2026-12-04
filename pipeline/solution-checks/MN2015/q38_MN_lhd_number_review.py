# Review check, GATE 2015 MN Q38 (key B)
import math
payload = 0.9*1.4
cycle = 2*60/0.5 + 40
out1 = 3600/cycle*payload
print(payload, cycle, out1, 30/out1, math.ceil(30/out1))
