# GATE 2021 GA Q10: equilateral side divisible into 4, 6 and 8 integer parts
import math
L = math.lcm(4, 6, 8)
area = math.sqrt(3) / 4 * L**2
print(f"minimum side = lcm(4,6,8) = {L} cm; parts = {L//4}, {L//6}, {L//8} cm")
print(f"area = sqrt(3)/4 * {L}^2 = {L**2/4} sqrt(3) = {area:.4f} cm^2")
print(f"48 sqrt3 would need side^2 = {48*4} -> side = {math.sqrt(192):.4f} (not an integer multiple of 24)")
