# GATE 2008 MN Q67: SDL output in 5 h at different faces
import math
faces = {"Development": (16, 1.25), "Splitting": (17, 1.20),
         "Slicing": (18, 1.30), "Heightening": (20, 1.50)}
for f, (t, hr) in faces.items():
    rate = t / hr
    whole = math.floor(5 / hr + 1e-9)
    print(f"{f:12s}: {t}/{hr} = {rate:.2f} t/h -> {5*rate:.1f} t in 5 h; "
          f"complete cycles {whole} -> {whole*t} t")
