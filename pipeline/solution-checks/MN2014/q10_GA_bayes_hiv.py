# GATE 2014 GA Q10: Bayes theorem, P(HIV+ | test +)
prev, sens, spec = 0.10, 0.95, 0.89
tp = prev * sens
fp = (1 - prev) * (1 - spec)
print("P(+ and HIV+) =", round(tp, 4))
print("P(+ and HIV-) =", round(fp, 4))
print("P(+) =", round(tp + fp, 4))
print("P(HIV+ | +) =", round(tp / (tp + fp), 6))
print("mistake: sensitivity only =", sens)
print("mistake: using 0.89 as false-positive rate:", round(tp / (tp + (1 - prev) * spec), 4))
print("mistake: prevalence ignored, 0.95/(0.95+0.11) =", round(sens / (sens + (1 - spec)), 4))
