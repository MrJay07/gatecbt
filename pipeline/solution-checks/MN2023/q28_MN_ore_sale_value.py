# GATE 2023 MN Q28: sale value of refined copper from one tonne of ore
ore_kg = 1000.0
grade = 0.9 / 100
recovery = 0.85
price = 640.0          # Rs per kg of refined copper
contained = ore_kg * grade
recovered = contained * recovery
value = recovered * price
print(f"contained Cu = {contained:.2f} kg, recovered Cu = {recovered:.4f} kg")
print(f"sale value = {value:.1f} Rs per tonne of ore")
print(f"no recovery: {contained * price:.1f}; grade read as 0.09%: {ore_kg * 0.0009 * recovery * price:.1f}; "
      f"grade as 9%: {ore_kg * 0.09 * recovery * price:.1f}")
