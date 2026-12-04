"""Per-line diagnostics for scanned pages: margin fit, label token, gap, paragraph gap, classification."""
import sys, json
sys.path.insert(0, "pipeline")
import import_paper as ip
import numpy as np, pymupdf
year = int(sys.argv[1]); pages = [int(x) for x in sys.argv[2:]]
cfg = json.load(open(f"pipeline/config/MN{year}.json")); ic = cfg["image"]
doc = pymupdf.open(cfg["paperPdf"])
for p in pages:
    bands, s, w, h, ink = ip.scan_lines(doc, p - 1, cfg)
    els = ip.image_elements(doc, p - 1, cfg)
    kinds = {round(e.y0 / s): e.kind for e in els}
    heights = sorted(b["y1"] - b["y0"] for b in bands if b["y1"] - b["y0"] > 3); med = heights[len(heights) // 2]
    print(f"=== page {p}  w {w} med {med}")
    for i, b in enumerate(bands):
        if b["x0"] > 0.24 * w: continue
        cols = ink[b["y0"]:b["y1"] + 1].any(axis=0)
        seg = cols[b["x0"]:b["x0"] + 90].astype(int)
        rl, cur, n = [], seg[0], 0
        for v in seg:
            if v == cur: n += 1
            else: rl.append(("I" if cur else "_") + str(n)); cur, n = v, 1
        rl.append(("I" if cur else "_") + str(n))
        gap_above = b["y0"] - bands[i - 1]["y1"] if i else 999
        print(f"  y{b['y0']:4d} h{b['y1']-b['y0']:3d} gapAbove {gap_above:3d} x0 {b['x0']/w:.3f} {kinds.get(round(b['y0']), '?'):9s} {' '.join(rl[:12])}")
