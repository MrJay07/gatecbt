"""List margin-line candidates with their label scores for scanned pages (and which were chosen)."""
import sys, json
sys.path.insert(0, "pipeline")
import import_paper as ip
import pymupdf
year = int(sys.argv[1]); pages = [int(x) for x in sys.argv[2:]]
cfg = json.load(open(f"pipeline/config/MN{year}.json"))
survey = json.load(open(f"sources/survey/MN{year}.json", encoding="utf-8"))
doc = pymupdf.open(cfg["paperPdf"])
for p in pages:
    els = sorted(ip.image_elements(doc, p - 1, cfg), key=lambda e: e.y0)
    k = sum(1 for q in survey["questions"] if int(q["page"]) == p)
    H = doc[p - 1].rect.height
    print(f"=== page {p}: survey questions {k} -> {[q['qno'] for q in survey['questions'] if int(q['page']) == p]}")
    ranked = sorted([e for e in els if e.kind == "margin"], key=lambda e: (-ip.scan_score(e), e.y0))
    chosen = set(id(e) for e in ranked[:k])
    for e in els:
        if e.kind in ("margin", "heading"):
            print(f"   {'*' if id(e) in chosen else ' '} {e.kind:8s} y {e.y0 / H:.3f} score {ip.scan_score(e)} token {'yes' if e.label_box else 'no'}")
