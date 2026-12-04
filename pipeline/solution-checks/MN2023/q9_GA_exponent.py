# GATE 2023 GA Q9: 4^(8^x) = 256
import math

x = math.log(4) / math.log(8)          # 8^x = 4
print(f"8^x = log_4 256 = {math.log(256, 4):.6f}")
print(f"x = log_8 4 = {x:.6f}  (2/3 = {2/3:.6f})")
print(f"check 4^(8^x) = {4 ** (8 ** x):.6f}")
for name, v in [("1/2", 0.5), ("log16 8", math.log(8, 16)), ("2/3", 2 / 3), ("log4 8", math.log(8, 4))]:
    print(f"{name:8s} = {v:.6f} -> 4^(8^x) = {4 ** (8 ** v):.4f}")
