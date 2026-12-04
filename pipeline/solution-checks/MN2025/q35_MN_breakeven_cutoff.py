# GATE 2025 MN Q35: break-even cut-off grade = (mining + processing cost) / (price * recovery)
price = 900 * 1000      # Rs per tonne of copper
mine, proc, rec = 500.0, 2000.0, 0.70
g = (mine + proc) / (price * rec)
print(f"cut-off = {mine + proc} / ({price} * {rec}) = {g:.6f} = {100 * g:.4f}% -> {100 * g:.2f}%")
print(f"processing only (mill cut-off): {100 * proc / (price * rec):.4f}%")
print(f"ignoring recovery: {100 * (mine + proc) / price:.4f}%")
