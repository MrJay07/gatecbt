# Q8 (MN2017): uncorrected point load index Is = P / De^2 (diametral test, De = D)
import math
P = 6000.0   # N
D = 45.0     # mm
Is = P / D**2
print(f"De^2 = {D**2:.0f} mm^2")
print(f"Is = {P:.0f}/{D**2:.0f} = {Is:.4f} N/mm^2 (MPa) -> {Is:.2f}")
# Common mistakes
F = (D / 50.0) ** 0.45
print(f"size-corrected Is(50) = F*Is = {F:.4f}*{Is:.4f} = {F*Is:.4f}")
print(f"using circular area P/(pi D^2/4) = {P/(math.pi*D**2/4):.4f}")
