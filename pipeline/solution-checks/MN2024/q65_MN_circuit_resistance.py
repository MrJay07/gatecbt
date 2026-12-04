# GATE 2024 MN Q65: total resistance of a series blasting circuit
n = 12
Rdet = 1.48
leg_len, r_leg = 1.5, 0.04
cable_len, r_cable = 120.0, 0.009
dets = n * Rdet
legs2 = n * 2 * leg_len * r_leg
legs1 = n * leg_len * r_leg
cable = 2 * cable_len * r_cable
print(f"detonators = {dets:.4f} ohm")
print(f"leg wires (2 x 1.5 m per detonator) = {legs2:.4f} ohm")
print(f"blasting cable (2 conductors x 120 m) = {cable:.4f} ohm")
print(f"total = {dets + legs2 + cable:.4f} ohm -> {dets + legs2 + cable:.2f}")
print(f"alternative (one 1.5 m lead per detonator) = {dets + legs1 + cable:.4f} -> {dets + legs1 + cable:.2f}")
print(f"mistake (single cable conductor) = {dets + legs2 + cable/2:.2f}")
