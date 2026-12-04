# Q34 review: DERDS production per cycle, both readings of 'cycle'
h, web, L, rho = 3.0, 0.5, 150.0, 1.4
V = h * web * L
print(f"volume per web = {V:.1f} m3; one web = {V * rho:.1f} t; two webs (bi-directional round trip) = {2 * V * rho:.1f} t")
