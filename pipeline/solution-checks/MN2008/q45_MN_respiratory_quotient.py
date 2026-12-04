# GATE 2008 MN Q45: respiratory quotient
O2_in, O2_out, CO2_out, CO2_in = 21.0, 16.0, 4.5, 0.03
print("O2 consumed = %.2f %%" % (O2_in - O2_out))
print("RQ = %.4f" % (CO2_out / (O2_in - O2_out)))
print("RQ with 0.03%% CO2 in intake = %.4f" % ((CO2_out - CO2_in) / (O2_in - O2_out)))
print("inverted ratio = %.4f" % ((O2_in - O2_out) / CO2_out))
