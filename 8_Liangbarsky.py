import matplotlib.pyplot as plt

def liang_barsky(x1, y1, x2, y2, x_min, y_min, x_max, y_max):
    dx = x2 - x1
    dy = y2 - y1

    p = [-dx, dx, -dy, dy]
    q = [x1 - x_min, x_max - x1, y1 - y_min, y_max - y1]

    t1, t2 = 0.0, 1.0

    for i in range(4):
        if p[i] == 0:
            if q[i] < 0:
                return None  # Line is parallel and outside
        else:
            t = q[i] / p[i]
            if p[i] < 0:
                t1 = max(t1, t)
            else:
                t2 = min(t2, t)

    if t1 > t2:
        return None  # Line is outside

    # Compute clipped line coordinates
    x1_clip = x1 + t1 * dx
    y1_clip = y1 + t1 * dy
    x2_clip = x1 + t2 * dx
    y2_clip = y1 + t2 * dy

    return x1_clip, y1_clip, x2_clip, y2_clip


# Example usage
x_min, y_min = 2, 2
x_max, y_max = 8, 8

x1, y1 = 1, 5
x2, y2 = 10, 7

clipped = liang_barsky(x1, y1, x2, y2, x_min, y_min, x_max, y_max)
print("Clipped Line Coordinates:", clipped)

# Plotting
plt.figure()

# Original line
plt.plot([x1, x2], [y1, y2], 'r--', label="Original Line")

# Clipped line
if clipped:
    x1c, y1c, x2c, y2c = clipped
    plt.plot([x1c, x2c], [y1c, y2c], 'g', linewidth=2, label="Clipped Line")

# Clipping window
plt.plot([x_min, x_max, x_max, x_min, x_min],
         [y_min, y_min, y_max, y_max, y_min], 'b', label="Window")

plt.legend()
plt.title("Liang-Barsky Line Clipping")
plt.grid()
plt.show()