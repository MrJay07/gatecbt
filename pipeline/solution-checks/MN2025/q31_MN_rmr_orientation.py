# GATE 2025 MN Q31: RMR adjustment for joint orientation (strike perpendicular to tunnel axis)
rmr_basic = 64
dip = 40  # degrees, in the 20-45 band
# joints rise towards the face (dip direction points back along the tunnel) -> drive against dip
adj = {'with dip': -2, 'against dip': -10}
for k, v in adj.items():
    print(f"drive {k}: RMR = {rmr_basic} + ({v}) = {rmr_basic + v}")
print("answer (against dip):", rmr_basic + adj['against dip'])
