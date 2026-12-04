# Q16 (MN2017): true bearing = magnetic bearing - westerly declination
mb = 65 + 30/60
dec_w = 4 + 30/60
tb = mb - dec_w
print(f"magnetic bearing = {mb:.2f} deg, declination = {dec_w:.2f} deg W")
print(f"true bearing = {mb:.2f} - {dec_w:.2f} = {tb:.2f} deg")
print(f"wrong sign (adding) = {mb + dec_w:.2f} deg")
