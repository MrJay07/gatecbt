"""Diagnose how question labels appear in a paper's text layer and compare with the survey (pages, counts)."""
import json, re, sys, collections
import pymupdf
PATTERNS = {
    "Q.n": re.compile(r"^\s*Q\.?\s*(\d{1,2})(?!\d)(?!\s*[–\-])"),
    "Q.No. n": re.compile(r"^\s*Q\.?\s*No\.?\s*[:.]?\s*(\d{1,2})"),
    "Question Number : n": re.compile(r"^\s*Question\s+Number\s*:\s*(\d{1,2})"),
}
def main(year):
    doc = pymupdf.open(f"sources/pdf/papers/MN{year}.pdf")
    sv = json.load(open(f"sources/survey/MN{year}.json", encoding="utf-8"))
    per_page = collections.Counter(q.get("page") for q in sv["questions"])
    found = {k: collections.Counter() for k in PATTERNS}
    xs = {k: [] for k in PATTERNS}
    for pno, pg in enumerate(doc, 1):
        for line_block in pg.get_text("dict")["blocks"]:
            for line in line_block.get("lines", []):
                t = "".join(s["text"] for s in line["spans"])
                for k, p in PATTERNS.items():
                    if p.match(t):
                        found[k][pno] += 1; xs[k].append(round(line["bbox"][0]))
    print(f"== {year}: pages {doc.page_count}, survey questions {len(sv['questions'])}")
    for k in PATTERNS:
        tot = sum(found[k].values())
        if tot:
            diff = {p: (found[k][p], per_page[p]) for p in sorted(set(found[k]) | set(per_page)) if found[k][p] != per_page[p]}
            print(f"   {k:22s} total {tot:3d} | label x {sorted(collections.Counter(xs[k]).most_common(3))} | page mismatches (found, survey): {dict(list(diff.items())[:8])}")
for y in sys.argv[1:]:
    main(int(y))
