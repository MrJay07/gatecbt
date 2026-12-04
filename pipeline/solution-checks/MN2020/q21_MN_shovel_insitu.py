# GATE 2020 MN Q21: in-situ volume = bucket * fill * passes * days / swell
q, ff, passes, days, swell = 4.2, 0.8, 900, 24, 1.4
loose_day = q * ff * passes
insitu = loose_day * days / swell
print(f"loose per day = {loose_day:.1f} m3, in-situ per day = {loose_day/swell:.1f} m3, month in-situ = {insitu:.1f} m3")
print(f"slip multiply by swell: {loose_day*days*swell:.1f}; slip loose volume: {loose_day*days:.1f}; slip ignore fill: {q*passes*days/swell:.1f}")
