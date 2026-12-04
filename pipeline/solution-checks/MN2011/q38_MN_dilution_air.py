# GATE 2011 MN Q38 - intake air needed to dilute a gas to its TLV
q, c0, tlv = 2.52, 0.0025, 0.01
Q_exact = q * (1 - tlv) / (tlv - c0)   # mass balance: q + c0*Q = tlv*(Q+q)
Q_approx = q / (tlv - c0)
print("exact Q =", round(Q_exact, 3), "m3/min;  approx q/(TLV-c0) =", round(Q_approx, 3))
print("ignoring intake gas: q(1-TLV)/TLV =", round(q * (1 - tlv) / tlv, 3), "; q/TLV =", round(q / tlv, 3))
for Qo in (123, 252, 295, 333):
    print(f"option Q = {Qo}: return concentration = {100*(c0*Qo + q)/(Qo + q):.4f} %")
