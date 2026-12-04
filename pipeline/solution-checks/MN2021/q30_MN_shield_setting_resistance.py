# GATE 2021 MN Q30 - shield setting resistance at max and min span
yield_t, setting_frac = 460.0, 0.80
tip_face, web, canopy, width = 0.15, 0.60, 3.25, 1.5
setting = yield_t * setting_frac
span_max = canopy + tip_face + web
span_min = canopy + tip_face
print("setting load = %.1f t" % setting)
print("span max = %.2f m, area = %.3f m2" % (span_max, span_max * width))
print("span min = %.2f m, area = %.3f m2" % (span_min, span_min * width))
print("resistance at max span = %.4f t/m2" % (setting / (span_max * width)))
print("resistance at min span = %.4f t/m2" % (setting / (span_min * width)))
print("yield-load version: %.4f and %.4f" % (yield_t / (span_max * width), yield_t / (span_min * width)))
print("no tip-face version: %.4f and %.4f" % (setting / ((canopy + web) * width), setting / (canopy * width)))
print("per-metre (width ignored): %.4f and %.4f" % (setting / span_max, setting / span_min))
