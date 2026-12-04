# GATE 2014 MN Q1: block 100 kN on floor, mu_s = 0.5, horizontal push 45 kN
W, mu, P = 100.0, 0.5, 45.0
N = W
F_lim = mu * N
print("normal reaction N =", N, "kN")
print("limiting static friction mu*N =", F_lim, "kN")
print("applied force P =", P, "kN; P < F_lim ->", P < F_lim)
print("friction actually mobilised (equilibrium) =", min(P, F_lim), "kN")
print("other options: mu*P =", mu * P, "; W - P =", W - P, "; W =", W)
