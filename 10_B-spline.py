import numpy as np
import matplotlib.pyplot as plt

# Cox–de Boor recursion
def N(i, p, u, U):
    if p == 0:
        return 1.0 if U[i] <= u < U[i+1] else 0.0

    d1 = U[i+p] - U[i]
    d2 = U[i+p+1] - U[i+1]

    t1 = ((u - U[i]) / d1) * N(i, p-1, u, U) if d1 != 0 else 0
    t2 = ((U[i+p+1] - u) / d2) * N(i+1, p-1, u, U) if d2 != 0 else 0

    return t1 + t2


# Open uniform knot vector
def knot_vector(n, p):
    m = n + p + 1
    U = [0]*(p+1)

    inner = m + 1 - 2*(p+1)
    for i in range(1, inner+1):
        U.append(i/(inner+1))

    U += [1]*(p+1)
    return U


# B-spline curve
def bspline(ctrl, p=3, samples=200):
    n = len(ctrl) - 1
    U = knot_vector(n, p)

    curve = []

    for s in range(samples):
        u = s / (samples - 1)

        x = y = 0
        for i in range(n+1):
            b = N(i, p, u, U)
            x += b * ctrl[i][0]
            y += b * ctrl[i][1]

        curve.append((x, y))

    return curve


# ---------------- MAIN ----------------
ctrl = [(0,0), (1,3), (3,5), (6,4), (8,0)]
curve = bspline(ctrl, p=3)

cx, cy = zip(*curve)
px, py = zip(*ctrl)

plt.plot(px, py, 'o--', label="Control Polygon")
plt.plot(cx, cy, '-', label="B-spline Curve")
plt.legend()
plt.grid()
plt.axis("equal")
plt.show()