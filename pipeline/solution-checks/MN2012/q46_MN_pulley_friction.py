# GATE 2012 MN Q46: rope over two pulleys with friction (capstan), hoisting W = 10 kN
import math
mu, W, V, Hh = 0.2, 10.0, 25.0, 16.0
alpha = math.atan2(Hh, V)
th_top = math.pi - alpha
th_bot = alpha
T3 = W
T2 = T3 * math.exp(mu * th_top)
T1 = T2 * math.exp(mu * th_bot)
print("alpha =", round(math.degrees(alpha), 3), "deg; wrap top =", round(math.degrees(th_top), 3), "deg; wrap bottom =", round(math.degrees(th_bot), 3), "deg")
print("T2 =", round(T2, 3), "kN; T1 =", round(T1, 3), "kN; total wrap = pi -> 10 e^(0.2 pi) =", round(10 * math.exp(0.2 * math.pi), 3))
print("lowering case: T2 =", round(W / math.exp(mu * th_top), 3), "; T1 =", round(W / math.exp(mu * math.pi), 3))
