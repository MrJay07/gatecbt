# GATE 2025 MN Q21: environmental lapse rates read from the figure, all from O (35 C, 0 km)
pts = {'P': (20, 0.75), 'Q': (25, 1.0), 'R': (35, 1.0), 'S': (47, 1.0)}
DALR = 10.0  # C per km (temperature falls 10 C per km)
for k, (T, z) in pts.items():
    elr = (35 - T) / z    # fall in temperature per km
    state = ("superadiabatic: highly unstable" if elr > DALR else
             "neutral" if elr == DALR else
             "isothermal: stable" if elr == 0 else
             "inversion: very stable" if elr < 0 else "subadiabatic: stable")
    print(f"O{k}: lapse = {elr:+.1f} C/km -> {state}")
# sensitivity: P read anywhere from 0.70 to 0.80 km
for z in (0.70, 0.80):
    print(f"P at {z} km: {(35 - 20) / z:.1f} C/km")
