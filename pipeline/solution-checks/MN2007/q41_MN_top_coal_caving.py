# Q41: top coal caving production per cycle (one web)
L, web, rho = 120.0, 0.70, 1.3     # m, m, t/m3
seam, bottom = 12.0, 3.0
top = seam - bottom
bot_t = L*web*bottom*rho*0.95
top_t = L*web*top*rho*0.70
print(f"top coal thickness = {top} m")
print(f"bottom slice: {L}*{web}*{bottom}*{rho}*0.95 = {bot_t:.2f} t")
print(f"top coal:     {L}*{web}*{top}*{rho}*0.70 = {top_t:.2f} t")
print(f"total = {bot_t+top_t:.2f} t")
print(f"whole seam in situ = {L*web*seam*rho:.1f} t")
print(f"option 1008 implies effective thickness {1008/(L*web*rho):.3f} m vs {(bot_t+top_t)/(L*web*rho):.3f} m")
