import numpy as np
import matplotlib.pyplot as plt
import math

# ----------------------------
# Bernstein basis function
# ----------------------------
def bernstein(n, i, t):
    # Combination * blending powers
    return math.comb(n, i) * (1 - t)**(n - i) * t**i


# ----------------------------
# Compute a point on Bezier curve
# ----------------------------
def bezier_point(points, t):
    n = len(points) - 1  # degree
    x, y = 0, 0

    for i, (px, py) in enumerate(points):
        b = bernstein(n, i, t)
        x += b * px
        y += b * py

    return x, y


# ----------------------------
# Generate full curve
# ----------------------------
def generate_curve(points, step=0.01):
    curve = []

    t = 0
    while t <= 1:
        curve.append(bezier_point(points, t))
        t += step

    return np.array(curve)


# ----------------------------
# MAIN PROGRAM
# ----------------------------
print("Enter 4 control points (x y):")

P0 = tuple(map(float, input("P0: ").split()))
P1 = tuple(map(float, input("P1: ").split()))
P2 = tuple(map(float, input("P2: ").split()))
P3 = tuple(map(float, input("P3: ").split()))

# Control point sets
linear = [P0, P1]
quadratic = [P0, P1, P2]
cubic = [P0, P1, P2, P3]

# Generate curves
L = generate_curve(linear)
Q = generate_curve(quadratic)
C = generate_curve(cubic)

# ----------------------------
# Plot
# ----------------------------
plt.plot(L[:,0], L[:,1], label="Linear (2 points)")
plt.plot(Q[:,0], Q[:,1], label="Quadratic (3 points)")
plt.plot(C[:,0], C[:,1], label="Cubic (4 points)")

# Show control points
for i, p in enumerate([P0, P1, P2, P3]):
    plt.scatter(p[0], p[1])
    plt.text(p[0], p[1], f"P{i}")

plt.title("Bezier Curves")
plt.legend()
plt.grid()
plt.axis("equal")
plt.show()