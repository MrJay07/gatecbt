# GATE 2008 MN Q23: break-even stripping ratio
value, cost_ore, cost_ob = 600.0, 400.0, 50.0   # Rs/t, Rs/t, Rs/m^3
SR = (value - cost_ore) / cost_ob
print(f"BESR = ({value:.0f} - {cost_ore:.0f}) / {cost_ob:.0f} = {SR:.1f} m^3/t  -> {SR:.0f}:1")
print(f"(wrong) using value alone: {value/cost_ob:.0f}:1")
