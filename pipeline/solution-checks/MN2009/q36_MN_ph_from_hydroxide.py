# GATE 2009 MN Q36: pH from [OH-]
import math
OH = 1e-11
pOH = -math.log10(OH)
print("pOH = %.2f, pH = 14 - pOH = %.2f" % (pOH, 14 - pOH))
