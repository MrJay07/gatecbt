# GATE 2013 MN Q32: volumetric strain under uniaxial loading
ea, nu = 2000e-6, 0.28
el = -nu * ea
ev = ea + 2 * el
print(f"lateral strain = {el*1e6:.1f} microstrain")
print(f"volumetric strain = {ea*1e6:.0f}(1 - 2x{nu}) = {ev*1e6:.1f} microstrain")
print(f"wrong: ea(1 - nu) = {ea*(1-nu)*1e6:.1f}; ea(1+2nu) = {ea*(1+2*nu)*1e6:.1f}; one lateral only = {ea*(1-nu)*1e6:.1f}")
