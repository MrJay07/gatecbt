# GATE 2013 GA Q62: Bayes' theorem, defective item from M2
p1, p2, d1, d2 = 0.6, 0.4, 0.02, 0.03
pd = p1 * d1 + p2 * d2
post2 = p2 * d2 / pd
print(f"P(D) = {p1*d1:.3f} + {p2*d2:.3f} = {pd:.3f}")
print(f"P(M2|D) = {p2*d2:.3f}/{pd:.3f} = {post2:.4f}")
