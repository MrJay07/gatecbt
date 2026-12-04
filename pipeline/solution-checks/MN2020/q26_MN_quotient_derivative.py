# GATE 2020 MN Q26: derivative of w = (e^t - t)/(e^t + t), numerical check of each option
import math
w = lambda t: (math.exp(t) - t) / (math.exp(t) + t)
opts = {
    "A": lambda t: 2*math.exp(t)*(t**2 + 1) / (math.exp(t) - t**2)**2,
    "B": lambda t: 2*math.exp(t)*(t - 1) / (math.exp(t) + t)**2,
    "C": lambda t: 2*math.exp(t)*(t**2 - 1) / (math.exp(t) + t**2)**2,
    "D": lambda t: 2*math.exp(t)*(t + 1) / (math.exp(t) - t)**2,
}
h = 1e-6
for t in [0.3, 1.0, 2.5]:
    num = (w(t + h) - w(t - h)) / (2 * h)
    print(f"t={t}: numeric dw/dt = {num:.8f}; " + ", ".join(f"{k}={f(t):.8f}" for k, f in opts.items()))
