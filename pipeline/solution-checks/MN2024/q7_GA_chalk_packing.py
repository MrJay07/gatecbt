# GATE 2024 GA Q7: 7 sticks of radius r (hexagonal: 1 centre + 6 around) in a container of radius 3r
from fractions import Fraction
r = 1
R = 3 * r
occupied = 7 * r**2          # in units of pi*L
container = R**2
empty = container - occupied
print("container =", container, " occupied =", occupied, " empty =", empty)
print("occupied/empty =", Fraction(occupied, empty), "=", occupied / empty)
print("occupied/container =", Fraction(occupied, container))
