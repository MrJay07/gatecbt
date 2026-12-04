# GATE 2022 MN Q34 - friction winder: deceleration time from the torque-time diagram
T_acc, T_run, T_dec = 70.0, 50.0, 20.0   # kNm, read from figure
t_acc = 15.0                              # s
I_alpha_acc = T_acc - T_run   # inertia torque while accelerating
I_alpha_dec = T_run - T_dec   # inertia torque while decelerating (motor torque falls below static torque)
t_dec = t_acc * I_alpha_acc / I_alpha_dec  # same top speed: alpha_a*t_a = alpha_d*t_d
print("inertia torque acc = %.1f kNm, dec = %.1f kNm" % (I_alpha_acc, I_alpha_dec))
print("alpha_dec/alpha_acc = %.4f" % (I_alpha_dec / I_alpha_acc))
print("deceleration time = %.4f s -> %.1f" % (t_dec, t_dec))
# common mistakes
print("mistakes: retardation = acceleration -> %.1f s; ratio inverted 15*30/20 -> %.1f s" % (t_acc, 15 * 30 / 20))
