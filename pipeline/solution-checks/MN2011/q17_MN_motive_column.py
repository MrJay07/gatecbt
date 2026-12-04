# GATE 2011 MN Q17: height of motive column, depth 450 m, Td = 29 C, Tu = 37 C
D, td, tu = 450.0, 29.0, 37.0
for K in (273.0, 273.15):
    Td, Tu = td+K, tu+K
    H_d = D*(Tu-Td)/Tu      # expressed as a column of downcast-density air
    H_u = D*(Tu-Td)/Td      # expressed as a column of upcast-density air
    print(f"K={K}: Td={Td}, Tu={Tu}; H (downcast air) = {H_d:.3f} m ; H (upcast air) = {H_u:.3f} m")
print(f"mistake: D*(tu-td)/tu in Celsius = {D*(tu-td)/tu:.2f} m")
