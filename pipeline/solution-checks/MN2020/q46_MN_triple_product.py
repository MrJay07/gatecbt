# GATE 2020 MN Q46: volume of parallelepiped = |A . (B x C)|
A = (-4, -10, -1); B = (7, 9, -2); C = (3, 9, 4)
cross = (B[1]*C[2]-B[2]*C[1], B[2]*C[0]-B[0]*C[2], B[0]*C[1]-B[1]*C[0])
trip = sum(a*b for a, b in zip(A, cross))
print("B x C =", cross, "; A.(BxC) =", trip, "; volume =", abs(trip))
print("mistake, +34 in the j term:", abs(A[0]*cross[0] + A[1]*(-cross[1]) + A[2]*cross[2]))
