# Cohen–Sutherland Line Clipping (Lab Version)
import matplotlib.pyplot as plt

INSIDE, LEFT, RIGHT, BOTTOM, TOP = 0, 1, 2, 4, 8


def outcode(x, y, xmin, ymin, xmax, ymax):
    code = INSIDE
    if x < xmin: code |= LEFT
    elif x > xmax: code |= RIGHT
    if y < ymin: code |= BOTTOM
    elif y > ymax: code |= TOP
    return code


def cohen_clip(x1, y1, x2, y2, xmin, ymin, xmax, ymax):

    c1 = outcode(x1, y1, xmin, ymin, xmax, ymax)
    c2 = outcode(x2, y2, xmin, ymin, xmax, ymax)

    while True:

        # Accept
        if c1 == 0 and c2 == 0:
            return True, x1, y1, x2, y2

        # Reject
        if c1 & c2:
            return False, x1, y1, x2, y2

        c = c1 if c1 else c2

        # Find intersection
        if c & TOP:
            x = x1 + (x2 - x1) * (ymax - y1) / (y2 - y1)
            y = ymax
        elif c & BOTTOM:
            x = x1 + (x2 - x1) * (ymin - y1) / (y2 - y1)
            y = ymin
        elif c & RIGHT:
            y = y1 + (y2 - y1) * (xmax - x1) / (x2 - x1)
            x = xmax
        elif c & LEFT:
            y = y1 + (y2 - y1) * (xmin - x1) / (x2 - x1)
            x = xmin

        # Update point
        if c == c1:
            x1, y1 = x, y
            c1 = outcode(x1, y1, xmin, ymin, xmax, ymax)
        else:
            x2, y2 = x, y
            c2 = outcode(x2, y2, xmin, ymin, xmax, ymax)


# ---------------- Main (Lab Input) ---------------- #

print("Cohen–Sutherland Line Clipping (Lab Version)\n")

xmin = float(input("xmin: "))
ymin = float(input("ymin: "))
xmax = float(input("xmax: "))
ymax = float(input("ymax: "))

x1 = float(input("x1: "))
y1 = float(input("y1: "))
x2 = float(input("x2: "))
y2 = float(input("y2: "))

accept, cx1, cy1, cx2, cy2 = cohen_clip(x1, y1, x2, y2, xmin, ymin, xmax, ymax)

if accept:
    print("\nLine ACCEPTED after clipping:")
    print(f"({cx1:.2f}, {cy1:.2f}) -> ({cx2:.2f}, {cy2:.2f})")
else:
    print("\nLine REJECTED")