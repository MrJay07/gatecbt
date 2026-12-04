# GATE 2016 MN Q32 - payment from plan area at 1:1000
plan_cm2 = 50.0; scale = 1000; thick = 10.0; rate = 40.0
area_m2 = plan_cm2 * scale**2 / 1e4
vol = area_m2 * thick
pay = vol * rate
print("ground area =", area_m2, "m2; volume =", vol, "m3; payment = Rs", pay, "=", pay / 1e5, "lakh")
print("mistake (scale not squared):", plan_cm2 * scale / 1e4 * thick * rate / 1e5, "lakh")
