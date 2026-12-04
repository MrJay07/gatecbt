# GATE 2020 MN Q52: block on 45 deg incline pulled through a fixed pulley and three movable pulleys
import math
W, mu, th = 10.0, 0.2, math.radians(45)
T = W*(math.sin(th) + mu*math.cos(th))   # rope tension to start the block up the plane
# Force flow: P hangs from the lowest pulley (P4). Each movable pulley hangs in a loop whose
# other strand is fixed, so tension doubles at each pulley going down: T, 2T, 4T, 8T.
tensions = [T]
for _ in range(3):
    tensions.append(2*tensions[-1])
P = tensions[-1]
print("T (rope to block) =", round(T, 5), "N")
print("rope tensions top to bottom:", [round(t, 4) for t in tensions])
print("P =", round(P, 5), "N ->", f"{P:.2f}")
# virtual work check: P moves x, block moves 8x
print("virtual work: P*x =", round(P*1, 5), " T*8x =", round(T*8, 5))
print("mistake, pulleys as force multiplier (P = T/8):", f"{T/8:.2f}", "; no friction:", f"{8*W*math.sin(th):.2f}",
      "; friction down the plane (P for lowering):", f"{8*W*(math.sin(th)-mu*math.cos(th)):.2f}")
