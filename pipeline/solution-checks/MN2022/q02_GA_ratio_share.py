# GATE 2022 MN GA Q2: shares in ratio 5:2:4:3; R gets Rs 1000 more than S; find Q's share
ratio = {"P": 5, "Q": 2, "R": 4, "S": 3}
part = 1000 / (ratio["R"] - ratio["S"])          # value of one ratio part
shares = {k: v * part for k, v in ratio.items()}
print("one part =", part)
print("shares =", shares, "total =", sum(shares.values()))
print("Q share =", shares["Q"])
