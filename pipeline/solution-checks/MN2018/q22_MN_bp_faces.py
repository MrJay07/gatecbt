# GATE 2018 MN Q22: maximum faces in a B&P district with n strike headings, barriers on dip and rise sides
n = 6
heading_faces = n
crosscut_faces = 2 * (n - 1)            # each of the n-1 gaps between headings worked from both sides
print("heading faces =", heading_faces, " cross-cut faces =", crosscut_faces, " total =", heading_faces + crosscut_faces)
print("per-heading count: 2 outer x 2 + (n-2) inner x 3 =", 2 * 2 + (n - 2) * 3)
print("without barriers (3n) =", 3 * n, "; headings only =", n)
