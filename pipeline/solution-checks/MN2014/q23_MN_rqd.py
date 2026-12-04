# GATE 2014 MN Q23 - RQD from core pieces (Deere: pieces >= 100 mm)
pieces = [20, 8, 15, 8, 8, 4, 3, 9, 10, 1, 5, 10]  # cm
run = 120.0  # cm
total = sum(pieces)
sound = [p for p in pieces if p >= 10]
print("total core recovered (cm) =", total, " core recovery % =", round(100 * total / run, 2))
print("pieces >= 10 cm:", sound, " sum =", sum(sound))
print("RQD % =", round(100 * sum(sound) / run, 2))
strict = [p for p in pieces if p > 10]
print("mistake, pieces > 10 cm only:", strict, " RQD % =", round(100 * sum(strict) / run, 2))
print("mistake, denominator 110 cm: ", round(100 * 55 / 110, 2), round(100 * 35 / 110, 2))
