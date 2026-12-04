# GATE 2025 MN Q45 - metal in recovered muck with under-break, dilution and recovery
from decimal import Decimal, ROUND_HALF_UP
ore_design, g_ore = 2500.0, 0.08
broken_frac = 0.90
waste, g_waste = 250.0, 0.005
rec = 0.95
ore_broken = broken_frac * ore_design
m_ore = ore_broken * g_ore
m_waste = waste * g_waste
muck = ore_broken + waste
metal_blasted = m_ore + m_waste
metal_rec = rec * metal_blasted
print("ore broken (t) =", ore_broken, " metal in ore (t) =", m_ore)
print("metal in overbreak (t) =", m_waste)
print("muck (t) =", muck, " grade (%) =", round(metal_blasted / muck * 100, 4))
print("metal recovered (t) =", metal_rec, "->", Decimal(str(metal_rec)).quantize(Decimal("0.01"), ROUND_HALF_UP))
print("mistake 100% breakage:", round(rec * (ore_design * g_ore + m_waste), 4))
print("mistake ignore waste metal:", round(rec * m_ore, 4))
print("mistake no recovery factor:", metal_blasted)
