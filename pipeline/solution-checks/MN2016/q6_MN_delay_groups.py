# GATE 2016 MN Q6: group holes by delay (positions 1..8 left to right)
front = [50, 25, 0, 0, 0, 0, 25, 50]      # row next to the free face
back = [100, 75, 50, 25, 25, 50, 75, 100]
for t in sorted(set(front + back)):
    f = [i + 1 for i, d in enumerate(front) if d == t]
    b = [i + 1 for i, d in enumerate(back) if d == t]
    print(f"{t:3d} ms: front {f}, back {b}")
print("symmetric about the centre:", front == front[::-1] and back == back[::-1])
print("holes firing first (0 ms):", front.count(0) + back.count(0))
