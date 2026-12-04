# GATE 2013 MN Q32 (review) - volumetric strain of a core under uniaxial load, unit check
# The question asks for the value "represented in micro-strain"; the key is 0.000875 to 0.000885.
ea, nu = 2000e-6, 0.28
el = -nu * ea
ev = ea + 2 * el
print(f"axial = {ea:.6f} = {ea*1e6:.0f} microstrain; lateral = -{nu} x {ea*1e6:.0f} = {el*1e6:.0f} microstrain")
print(f"volumetric = {ea*1e6:.0f} x (1 - 2 x {nu}) = {ev*1e6:.1f} microstrain")
print(f"as a pure number: {ev*1e6:.0f} x 1e-6 = {ev:.6f} = {ev:.2e}")
print(f"ratio microstrain value / pure strain = {(ev*1e6)/ev:.0e}")
print(f"key 0.000875-0.000885 contains pure strain {ev:.5f}: {0.000875 <= ev <= 0.000885}")
print(f"key contains microstrain value {ev*1e6:.0f}: {0.000875 <= ev*1e6 <= 0.000885}")
# exact-volume check on the 54 mm x 108 mm core (small-strain result should match)
import math
d, L = 54.0, 108.0
V0 = math.pi * d**2 / 4 * L
V1 = math.pi * (d * (1 + el))**2 / 4 * (L * (1 + ea))  # ea taken as extension-positive in this check
print(f"exact dV/V with these strains = {(V1 - V0)/V0*1e6:.1f} microstrain (small-strain value {ev*1e6:.0f})")
print(f"mistakes: ea(1 - nu) = {ea*(1-nu)*1e6:.0f}; ea(1 + 2nu) = {ea*(1+2*nu)*1e6:.0f}")
