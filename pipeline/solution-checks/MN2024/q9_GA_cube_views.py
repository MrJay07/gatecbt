# GATE 2024 GA Q9: orthographic views of the assembly read from Figure A.
# Axes: u = along the right-hand front face (towards the right corner), v = along the left-hand
# front face (towards the left corner), z = up. Unit = edge of a large cube.
# Boxes (u0,u1, v0,v1, z0,z1):
boxes = {
    'bottom-front': (0, 1, 0, 1, 0, 1), 'bottom-right': (1, 2, 0, 1, 0, 1),
    'bottom-left': (0, 1, 1, 2, 0, 1), 'bottom-back': (1, 2, 1, 2, 0, 1),
    'top cube': (1, 2, 1, 2, 1, 2), 'small cube': (1.5, 2, 0.5, 1, 1, 1.5),
}
# Check: the small cube's front-bottom corner (u=1.5, v=0.5, z=1) projects onto the drawn corner.
# In Figure A (pixels): front-top corner of the bottom layer (259,489); +1 u = (+54,-31); +1 v = (-54,-31)
px = lambda u, v: (259 + 54*u - 54*v, 489 - 31*u - 31*v)
print("small-cube front-bottom corner ->", px(1.5 - 0, 0.5))
print("small-cube left/right bottom corners ->", px(1.5, 1), px(2, 0.5))
# Top view (from X): rectangles in (u, v)
print("Top view (u across, v up):")
for k, b in boxes.items():
    print(f"  {k:13s} u {b[0]}-{b[1]}, v {b[2]}-{b[3]}")
# View from Y (looking along +v): viewer's right is +u, rectangles in (u, z), nearest v first
print("View from Y (u to the right, z up), nearest face v0:")
for k, b in sorted(boxes.items(), key=lambda kv: kv[1][2]):
    print(f"  {k:13s} u {b[0]}-{b[1]}, z {b[4]}-{b[5]}, front face at v = {b[2]}")
