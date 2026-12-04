# Q33: regulator (thin-plate orifice) area for an added resistance of 1.5 N s^2 m^-8
import math
R = 1.5          # N s^2 m^-8
rho = 1.2        # kg/m^3, standard air
Cc = 0.65        # coefficient of contraction of a sharp-edged orifice
# shock loss through the orifice (airway much larger than the opening):
# p = rho/2 * (Q/(Cc*Ar))^2  ->  R = rho/(2*Cc^2*Ar^2)
Ar = 1.0 / (Cc * math.sqrt(2 * R / rho))
print("sqrt(2R/rho) =", round(math.sqrt(2 * R / rho), 5))
print("Ar = 1/(Cc*sqrt(2R/rho)) =", round(Ar, 4), "m^2 ->", f"{Ar:.2f}")
print("equivalent-orifice constant 1/(Cc*sqrt(2/rho)) =", round(1 / (Cc * math.sqrt(2 / rho)), 4))
# sensitivity
print("with 1.2/sqrt(R):", round(1.2 / math.sqrt(R), 4))
print("Cc = 0.61:", round(1.0 / (0.61 * math.sqrt(2 * R / rho)), 4))
print("no contraction (Cc=1):", round(1.0 / math.sqrt(2 * R / rho), 4))
