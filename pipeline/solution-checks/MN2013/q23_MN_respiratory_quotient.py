# GATE 2013 MN Q23: respiratory quotient = CO2 produced / O2 consumed
O2_in, CO2_in = 20.93, 0.03
O2_out, CO2_out = 16.65, 3.83
co2 = CO2_out - CO2_in
o2 = O2_in - O2_out
print(f"CO2 produced = {co2:.2f}%, O2 consumed = {o2:.2f}%")
print(f"RQ = {co2:.2f}/{o2:.2f} = {co2/o2:.4f}")
# with 21 % O2 and zero CO2 in intake
print(f"RQ (21% O2, 0 CO2) = {CO2_out/(21-O2_out):.4f}")
# Haldane nitrogen correction
N2_in = 100 - O2_in - CO2_in
N2_out = 100 - O2_out - CO2_out
f = N2_out / N2_in
co2h = CO2_out - CO2_in*f
o2h = O2_in*f - O2_out
print(f"N2 correction factor {f:.5f}: RQ = {co2h:.4f}/{o2h:.4f} = {co2h/o2h:.4f}")
print(f"inverted ratio O2/CO2 = {o2/co2:.4f}")
