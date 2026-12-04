# GATE 2019 MN Q20: sigma1 = 25 MPa, sigma3 = -5 MPa (tension negative)
s1, s3 = 25.0, -5.0
tau = (s1 - s3) / 2
print(f"tau_max = (s1 - s3)/2 = ({s1} - ({s3}))/2 = {tau} MPa")
print(f"centre of Mohr circle = {(s1+s3)/2} MPa; wrong (s1 + s3)/2 = {(s1+s3)/2}; wrong s1/2 = {s1/2}")
