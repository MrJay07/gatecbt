# GATE 2016 MN Q44 - incremental stripping ratio for 30 m deepening (per metre of strike)
# Section: current floor at y = 0 from x = 0 to 100 m; ore y = 0..30 and y = -30..0; overburden y = 30..150.
# Left wall is extended downward; the right wall is pushed back so the new floor (y = -30) is 100 m wide.
import math
c = 1 / math.tan(math.radians(30))   # horizontal run per metre of height for a 30 deg wall
H_total, t_ore, dz, wf, rho = 150.0, 30.0, 30.0, 100.0, 2.4
H_ob = H_total - t_ore
run = dz * c
xl_bot, xr_bot = run, run + wf       # new floor at y = -30
xl_top, xr_top = 0.0, xr_bot + run   # new pit at y = 0
shift = xr_top - wf                  # right-wall push-back (old right toe at x = 100)
print("run per 30 m = %.4f m, right-wall push-back = %.4f m" % (run, shift))
low = dz * ((xr_bot - xl_bot) + (xr_top - xl_top)) / 2
ore_strip = shift * t_ore
waste = shift * H_ob
ore_area = low + ore_strip
ore_t = ore_area * rho
print("lower ore trapezoid = %.3f m2 (widths %.3f and %.3f m)" % (low, xr_bot - xl_bot, xr_top - xl_top))
print("upper ore strip = %.3f m2, total ore = %.3f m2 = %.3f t per m" % (ore_strip, ore_area, ore_t))
print("waste = %.3f m3 per m (overburden %.0f m thick)" % (waste, H_ob))
print("ISR = %.4f m3/t" % (waste / ore_t))
print("mistakes: 150 m as overburden %.4f; m3/m3 %.4f; upper ore strip as waste %.4f" % (
    shift * H_total / ore_t, waste / ore_area, (waste + ore_strip) / (low * rho)))
