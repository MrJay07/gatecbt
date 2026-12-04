# GATE 2020 GA Q8: Delhi-Agra 233 km; Q starts 1 h after P; they cross 75 min after Q starts; vP = vQ + 10
D = 233.0
tQ = 75 / 60          # h travelled by Q
tP = 1 + tQ           # h travelled by P
# tP*(v+10) + tQ*v = D
v = (D - 10 * tP) / (tP + tQ)
print(f"tP = {tP} h, tQ = {tQ} h")
print(f"speed of Q = {v:.6f} km/h, speed of P = {v+10:.6f} km/h")
print(f"distance by Q = {v*tQ:.4f} km, distance by P = {(v+10)*tP:.4f} km, sum = {v*tQ+(v+10)*tP:.4f}")
# common slip: both travel 75 min
v2 = (D - 10 * tQ) / (2 * tQ)
print(f"slip (ignore 1 h head start): Q distance = {v2*tQ:.4f}")
# test each option: if Q covered d km in 1.25 h, total covered by both must be 233 km
for opt, d in zip("ABCD", [66.6, 75.2, 88.2, 116.5]):
    vq = d / tQ
    total = d + (vq + 10) * tP
    print(f"option {opt}: Q = {d} km -> vQ = {vq:.2f}, P covers {(vq+10)*tP:.2f}, total = {total:.2f} km")
