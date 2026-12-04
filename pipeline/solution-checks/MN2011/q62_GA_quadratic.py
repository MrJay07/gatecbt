# GATE 2011 GA Q62 - roots from two faulty attempts
import numpy as np
s = 4 + 3      # sum correct in attempt 1 (only constant wrong)
p = 3 * 2      # product correct in attempt 2 (only x-coefficient wrong)
print("sum =", s, " product =", p, " roots of x^2 - 7x + 6:", np.roots([1, -s, p]))
