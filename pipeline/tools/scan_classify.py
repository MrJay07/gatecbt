"""Show how scanned-page lines are classified with a year's image settings (for tuning)."""
import sys, json
sys.path.insert(0, "pipeline")
import import_paper as ip
import pymupdf
year = int(sys.argv[1]); pages = [int(x) for x in sys.argv[2:]]
cfg = json.load(open(f"pipeline/config/MN{year}.json"))
doc = pymupdf.open(cfg["paperPdf"])
for p in pages:
    els = ip.image_elements(doc, p - 1, cfg)
    H = doc[p - 1].rect.height; W = doc[p - 1].rect.width
    print(f"--- page {p}: anchors {sum(e.kind == 'anchor' for e in els)}")
    for e in els:
        if e.kind != "content":
            print(f"   {e.kind:9s} y {e.y0 / H:.3f} x0 {e.x0 / W:.3f} x1 {e.x1 / W:.3f}")
