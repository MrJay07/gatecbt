# GATE 2007 MN Q69: missing F.S. and B.S. from rise/fall entries
BS1 = 4.550
fall2 = 0.750
FS2 = BS1 + fall2            # fall = previous reading - current reading
BS2 = 2.125
IS3 = 2.225
FS4 = 1.975
IS5 = 2.445
rise5 = 1.500
BS4 = IS5 + rise5            # rise = previous reading - current reading
print("FS at 2 = %.3f" % FS2)
print("BS at 4 = %.3f" % BS4)
print("check 2->3: %.3f (negative = fall)" % (BS2 - IS3))
print("check 3->4: %.3f (positive = rise)" % (IS3 - FS4))
print("check 4->5: %.3f (rise)" % (BS4 - IS5))
print("wrong sign: FS2 = %.3f, BS4 = %.3f" % (BS1 - fall2, IS5 - rise5))
# arithmetic check: sum BS - sum FS = last RL - first RL = sum rise - sum fall
sBS = BS1 + BS2 + BS4
sFS = FS2 + FS4 + IS5   # last point treated as the closing sight
rises = (IS3 - FS4) + rise5
falls = fall2 + (IS3 - BS2)
print("sum BS - sum FS = %.3f; sum rise - sum fall = %.3f" % (sBS - sFS, rises - falls))
