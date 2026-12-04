# GATE 2008 MN Q21: powder factor in tonnes broken per kg of explosive
H, B, S, J = 12.0, 4.0, 5.0, 2.0   # bench height, burden, spacing, sub-drill (m)
Q = 120.0                          # kg explosive per hole
rho = 2.6                          # t/m^3
V = B * S * H
T = V * rho
print(f"volume per hole = {B}*{S}*{H} = {V:.0f} m^3; tonnage = {T:.0f} t")
print(f"powder factor = {T:.0f}/{Q:.0f} = {T/Q:.2f} t/kg")
print(f"volume yield = {V/Q:.2f} m^3/kg")
print(f"(wrong) including sub-drill: {B*S*(H+J)*rho:.0f} t -> {B*S*(H+J)*rho/Q:.2f} t/kg")
