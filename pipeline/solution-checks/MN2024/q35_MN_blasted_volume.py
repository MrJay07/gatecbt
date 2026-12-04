# GATE 2024 MN Q35: loose volume of rock blasted per round
w, h, L, pull, swell = 3.0, 2.8, 2.4, 0.95, 1.20
A = w * h
advance = L * pull
insitu = A * advance
loose = insitu * swell
print(f"area = {A:.2f} m2, advance = {advance:.3f} m")
print(f"in-situ volume = {insitu:.4f} m3")
print(f"loose volume = {loose:.4f} m3 -> {loose:.2f}")
print(f"mistakes: no swell {insitu:.2f}; no pull factor {A*L*swell:.2f}; neither {A*L:.2f}")
