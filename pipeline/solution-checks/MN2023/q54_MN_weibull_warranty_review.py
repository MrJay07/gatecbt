# Q54 review: Weibull R(t) = exp(-(t/1000)^0.5), six-month warranty, reliability 0.9
import math
R = lambda t: math.exp(-(t / 1000) ** 0.5)
T0 = 0.5
target = 0.9 * R(T0)
age = 1000 * (-math.log(target)) ** 2
print(f"R(0.5) = {R(T0):.6f}; R(T0+t) target = {target:.6f}; -ln = {-math.log(target):.6f}")
print(f"age at which R(age)/R(0.5) = 0.9: {age:.4f} -> {age:.2f}")
print(f"time after warranty: {age - T0:.4f} -> {age - T0:.2f}")
print(f"check: {R(age) / R(T0):.6f}")
plain = 1000 * (-math.log(0.9)) ** 2
print(f"warranty ignored: {plain:.4f} -> {plain:.2f}; minus warranty {plain - T0:.2f}")
lo, hi = 14.50, 17.00
for name, v in (("after warranty", age - T0), ("total age", age), ("ignored", plain), ("ignored-0.5", plain - T0)):
    print(f"  {name}: {v:.2f} in key range? {lo <= round(v, 2) <= hi}")
