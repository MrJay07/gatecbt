# GATE 2025 MN Q17: |tau_max| = sigma1 = -sigma3 (pure shear); normal stress on tau_max plane
s1 = 10.0; s3 = -10.0   # any value with s1 = -s3
tau_max = (s1 - s3) / 2
sigma_n = (s1 + s3) / 2
print(f"sigma1={s1}, sigma3={s3}: tau_max={tau_max}, normal stress on that plane={sigma_n}")
print(f"(D) (s1-s3)/2 = {(s1 - s3) / 2} equals tau_max, not the normal stress")
