# GATE 2023 MN Q14: scalar projection of A = 3i + 2j on B = i + j
import math

A = (3, 2)
B = (1, 1)
dot = A[0] * B[0] + A[1] * B[1]
magA = math.hypot(*A)
magB = math.hypot(*B)
print(f"A.B = {dot}, |A| = sqrt(13) = {magA:.4f}, |B| = sqrt(2) = {magB:.4f}")
print(f"projection of A on B = A.B/|B| = {dot / magB:.4f}  (5/sqrt2 = {5 / math.sqrt(2):.4f})")
print(f"wrong: A.B/|A| = 5/sqrt13 = {dot / magA:.4f}; 5/sqrt26 = {5 / math.sqrt(26):.4f}")
