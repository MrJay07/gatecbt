# GATE 2022 MN Q31: staff tilted; reading 2.25 m on the inclined staff, 0.20 m off vertical at the sight line
import math
l, d = 2.25, 0.20
true = math.sqrt(l**2 - d**2)
print("true reading = sqrt(2.25^2 - 0.20^2) =", round(true, 5))
print("error =", round(l - true, 5), "m; approx d^2/(2l) =", round(d**2 / (2 * l), 5))
print("mistakes: 2.25 - 0.20 =", round(l - d, 2), "; sqrt(2.25^2 + 0.20^2) =", round(math.sqrt(l**2 + d**2), 5))
