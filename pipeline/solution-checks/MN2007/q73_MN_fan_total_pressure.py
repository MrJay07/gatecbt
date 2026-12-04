# GATE 2007 MN Q73: fan total pressure
rho, v = 1.1, 8.0
pv = 0.5 * rho * v**2
shock = 1.2 * pv
pt_in = -(shock + 3.0 * 50)
pt_out_fan = pv + 3.0 * 150      # total pressure just downstream of the fan
ftp = pt_out_fan - pt_in
print("TP at fan outlet = %.2f Pa" % pt_out_fan)
print("TP at fan inlet = %.2f Pa" % pt_in)
print("FTP = %.2f Pa" % ftp)
print("check: friction 600 + shock %.2f + exit VP %.2f = %.2f" % (shock, pv, 600 + shock + pv))
print("friction only = 600.0; friction + exit VP = %.2f" % (600 + pv))
