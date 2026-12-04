"""Print text-line bands of a scanned page (fractions of page width) to tune the image layout settings."""
import sys, json
sys.path.insert(0, "pipeline")
import import_paper as ip
import pymupdf
year, page = int(sys.argv[1]), int(sys.argv[2])
cfg = {"image": {"dpi": 100, "threshold": int(sys.argv[3]) if len(sys.argv) > 3 else 140, "top": 0.03, "bottom": 0.97, "left": 0.02, "right": 0.98}}
doc = pymupdf.open(f"sources/pdf/papers/MN{year}.pdf")
bands, s, w, h, ink = ip.scan_lines(doc, page - 1, cfg)
for b in bands:
    r = b["runs"]
    first = (r[0][0] / w, r[0][1] / w)
    second = r[1][0] / w if len(r) > 1 else None
    print(f"y {b['y0']/h:.3f}-{b['y1']/h:.3f} h{b['y1']-b['y0']:3d} x0 {b['x0']/w:.3f} first-run-w {(r[0][1]-r[0][0])/w:.3f} gap {(second - first[1]) if second else 0:.3f} second {second if second else 0:.3f} runs {len(r)} x1 {b['x1']/w:.3f}")
