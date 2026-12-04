# GATE 2015 MN Q36: pull per round from powder factor
W, H = 4.2, 3.0
holes, cart_per_hole, cart_kg = 12, 2, 0.435
pf_t_per_kg = 2.2
sg = 1.4
charge = holes * cart_per_hole * cart_kg
tonnes = charge * pf_t_per_kg
vol = tonnes / sg
pull = vol / (W * H)
print("charge per round, kg =", round(charge, 4))
print("coal broken, t =", round(tonnes, 4))
print("volume broken, m3 =", round(vol, 4))
print("face area, m2 =", W * H)
print("pull, m =", round(pull, 4))
print("mistake - forgetting SG (tonnes/area):", round(tonnes / (W * H), 4))
print("mistake - one cartridge per hole:", round(pull / 2, 4))
for opt, p in {"A": 1.45, "B": 1.70, "C": 1.30, "D": 4.06}.items():
    t = p * W * H * sg
    print(f"option {opt}: pull {p} m needs {t:.3f} t -> powder factor {t / charge:.3f} t/kg")
