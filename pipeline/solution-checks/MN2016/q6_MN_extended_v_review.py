# GATE 2016 MN Q6 (review) - iso-delay lines of the drawn pattern vs a simple V (square pattern, B = S = 1).
import math
front = [50, 25, 0, 0, 0, 0, 25, 50]       # row next to the free face, holes 1..8
back = [100, 75, 50, 25, 25, 50, 75, 100]  # second row
for t in sorted(set(front + back)):
    print("%3d ms: front %s, back %s" % (t, [i + 1 for i, v in enumerate(front) if v == t], [i + 1 for i, v in enumerate(back) if v == t]))
# left wing: back hole j fires with front hole j-2 (offset of 2 spacings per row)
off = [j - i for j in range(8) for i in range(8) if back[j] == front[i] and j < 4 and i < 4]
print("left-wing offsets (back index - front index):", off)
for name, dx in (("simple V (offset 1)", 1), ("drawn pattern (offset 2)", 2)):
    ang = math.degrees(math.atan2(1, dx))          # angle of iso-delay line to the face
    se = math.hypot(dx, 1)                          # hole-to-hole distance along the line
    be = 1 / math.hypot(dx, 1)                      # perpendicular distance between adjacent lines
    print("%-26s line at %.2f deg to face, Se = %.3f S, Be = %.3f B, Se/Be = %.2f" % (name, ang, se, be, se / be))
