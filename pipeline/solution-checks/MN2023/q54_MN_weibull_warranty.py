# Q54: Weibull reliability R(t) = exp(-(t/1000)^0.5), 6-month warranty
import math
R = lambda t: math.exp(-(t / 1000) ** 0.5)
T0 = 0.5
# reading 1: reliability measured after the warranty, given survival through it
target = 0.9 * R(T0)
t_total = 1000 * (-math.log(target)) ** 2
t_after = t_total - T0
print("R(0.5) =", round(R(T0), 6), " target R(T0+t) =", round(target, 6))
print("conditional: T0 + t =", round(t_total, 4), " t after warranty =", round(t_after, 4), "->", f"{t_after:.2f}")
print("check R(T0+t)/R(T0) =", round(R(t_total) / R(T0), 6))
# reading 2: ignore the warranty
t_plain = 1000 * (-math.log(0.9)) ** 2
print("unconditional design life =", round(t_plain, 4), "->", f"{t_plain:.2f}")
print("unconditional minus warranty =", round(t_plain - T0, 4))
