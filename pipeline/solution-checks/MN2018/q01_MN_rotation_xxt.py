# GATE 2018 MN Q1: X = [[cos t, sin t], [-sin t, cos t]]; X X^T
import numpy as np
for t in (0.3, 1.1, 2.7):
    X = np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])
    print(f"theta={t}: XX^T =", np.round(X @ X.T, 12).tolist())
