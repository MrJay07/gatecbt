# GATE 2012 MN Q5: E, G, K for Poisson's ratio 0.25 (in units of E)
nu = 0.25
E = 1.0
G = E / (2 * (1 + nu))
K = E / (3 * (1 - 2 * nu))
print(f"G = {G:.4f} E, K = {K:.4f} E")
print("E > K > G:", E > K > G)
