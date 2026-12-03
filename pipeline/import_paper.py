"""
Import one year's question paper + official answer key into data/papers/MN<year>.json,
with an exact snapshot (PNG crop) of every question taken from the source PDF.

Usage (from the repo root; needs PyMuPDF and Pillow — see pipeline/requirements.txt):
    python -P pipeline/import_paper.py 2026

Fidelity rules:
  * Snapshots are rendered straight from the official PDF; nothing is redrawn or edited.
  * The key is read from the key PDF by word position. It is cross-checked against the
    independent survey reading (sources/survey/MN<year>.json); any disagreement stops the import.
  * Each crop's own text must start with the survey's recorded stem; otherwise the import stops.
This script handles born-digital papers with a "Q.n" label column (config: pipeline/config/MN<year>.json).
Scanned years need page boxes recorded by hand/vision (Phase 3).
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ANCHOR = re.compile(r"^Q\.\s*(\d{1,2})(?!\d)(?!\s*[–\-])")  # "Q.17" but not the heading "Q.1 – Q.5 Carry ONE mark Each"
HEADING = re.compile(r"Carry\s+(ONE|TWO)\s+marks?|General Aptitude \(GA\)|Mining Engineering \(MN\)", re.I)


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^0-9A-Za-z]+", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def stem_matches(stem: str, crop_text: str) -> bool:
    """The first three plain words (3+ letters) of the survey stem appear, in order, near the start of the crop.
    Maths is skipped because PDF text layers garble equations."""
    words = [w for w in norm(stem).split() if w.isalpha() and len(w) >= 3][:3]
    if not words:
        return True
    window = crop_text[:300]
    pos = 0
    for w in words:
        i = window.find(w, pos)
        if i < 0:
            return False
        pos = i + len(w)
    return True


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# ---------------------------------------------------------------- key parsing
def parse_key_text(raw: str, qtype: str) -> dict:
    t = raw.strip()
    if re.fullmatch(r"MTA\*?", t, re.I) or re.fullmatch(r"marks\s*to\s*all", t, re.I):
        return {"kind": "mta", "raw": t}
    if qtype in ("MCQ", "MSQ"):
        letters = re.split(r"\s*(?:;|,|\bor\b)\s*", t, flags=re.I)
        if all(re.fullmatch(r"[A-D]", x) for x in letters):
            if qtype == "MCQ" and len(letters) == 1:
                return {"kind": "option", "value": letters[0]}
            return {"kind": "options", "values": sorted(letters)}
    if qtype == "NAT":
        alts = []
        for part in re.split(r"\s+OR\s+", t, flags=re.I):
            m = re.fullmatch(r"(-?\d*\.?\d+)\s*(?:to|:)\s*(-?\d*\.?\d+)", part.strip())
            if m:
                lo, hi = float(m.group(1)), float(m.group(2))
                alts.append({"lo": min(lo, hi), "hi": max(lo, hi)})
            elif re.fullmatch(r"-?\d*\.?\d+", part.strip()):
                v = float(part)
                alts.append({"lo": v, "hi": v})
            else:
                alts = None
                break
        if alts:
            return {"kind": "range", "alternatives": alts}
    raise ValueError(f"Unrecognised key '{raw}' for {qtype}")


def read_key_table(key_pdf: Path) -> list[dict]:
    """Rows of (qno, type, section, key text, marks) read by word position."""
    rows = []
    doc = pymupdf.open(key_pdf)
    for pno, pg in enumerate(doc, 1):
        lines: dict[int, list] = {}
        for w in pg.get_text("words"):
            lines.setdefault(round(w[1] / 3), []).append(w)
        for k in sorted(lines):
            ws = [w[4] for w in sorted(lines[k], key=lambda w: w[0])]
            if len(ws) >= 5 and ws[0].isdigit() and ws[2] in ("MCQ", "MSQ", "NAT") and ws[3] in ("GA", "MN"):
                rows.append({"qno": int(ws[0]), "type": ws[2], "section": ws[3], "key": " ".join(ws[4:-1]), "marks": int(ws[-1]), "page": pno})
    return rows


# ---------------------------------------------------------------- page geometry
def page_geometry(pg, cfg) -> dict:
    vlines = sorted({round(d["rect"].x0, 1) for d in pg.get_drawings() if d["rect"].width < 2 and d["rect"].height > 50})
    hlines = sorted({round(d["rect"].y0, 1) for d in pg.get_drawings() if d["rect"].height < 2 and d["rect"].width > 200})
    numcol = next((x for x in vlines if cfg["numColMin"] <= x <= cfg["numColMax"]), cfg["numColDefault"])
    right = max([x for x in vlines if x > 400], default=cfg["rightDefault"])
    left = min([x for x in vlines if x < numcol], default=cfg["leftDefault"])
    anchors = []
    for b in pg.get_text("blocks"):
        x0, y0, x1, y1, text = b[:5]
        m = ANCHOR.match(text.strip())
        if m and x0 < numcol:
            anchors.append({"qno": int(m.group(1)), "y0": y0})
    return {"vlines": vlines, "hlines": hlines, "numcol": numcol, "left": left, "right": right, "anchors": sorted(anchors, key=lambda a: a["y0"])}


def content_bottom(pg, rect, decor_bboxes, cfg) -> float:
    """Lowest y of real content inside rect (text, figures, drawings), ignoring borders and page decoration."""
    bottom = rect.y0
    for b in pg.get_text("blocks", clip=rect):
        if b[4].strip():
            bottom = max(bottom, b[3])
    for info in pg.get_image_info():
        bb = pymupdf.Rect(info["bbox"])
        if any(abs(bb.x0 - d[0]) < 2 and abs(bb.y0 - d[1]) < 2 for d in decor_bboxes):
            continue
        if bb.intersects(rect):
            bottom = max(bottom, min(bb.y1, rect.y1))
    for d in pg.get_drawings():
        r = d["rect"]
        is_border = (r.width < 2 and r.height > 50) or (r.height < 2 and r.width > 300)
        if not is_border and r.intersects(rect) and r.y0 > rect.y0 + 2:
            bottom = max(bottom, min(r.y1, rect.y1))
    return min(rect.y1, bottom + cfg["padBottom"])


def decoration(doc) -> list[tuple]:
    """Images repeated at the same place on most pages (watermark, header logo)."""
    counts: dict[tuple, int] = {}
    for pg in doc:
        for info in pg.get_image_info():
            key = tuple(round(v) for v in info["bbox"])
            counts[key] = counts.get(key, 0) + 1
    return [k for k, n in counts.items() if n >= max(3, len(doc) // 2)]


def label_bbox(pg, near_y: float, numcol: float) -> pymupdf.Rect | None:
    """Exact box of the paper's own "Q.n" label (characters only), to be masked in the snapshot."""
    for block in pg.get_text("rawdict")["blocks"]:
        for line in block.get("lines", []):
            chars = [c for span in line["spans"] for c in span["chars"]]
            text = "".join(c["c"] for c in chars)
            m = re.match(r"\s*Q\.\s*\d{1,2}", text)
            if not m or abs(line["bbox"][1] - near_y) > 20 or line["bbox"][0] >= numcol:
                continue
            label = chars[: m.end()]
            r = pymupdf.Rect(label[0]["bbox"])
            for c in label[1:]:
                r |= pymupdf.Rect(c["bbox"])
            return r
    return None


def main(year: int) -> None:
    cfg = json.loads((ROOT / "pipeline/config" / f"MN{year}.json").read_text(encoding="utf-8"))
    paper_pdf = ROOT / cfg["paperPdf"]
    key_pdf = ROOT / cfg["keyPdf"]
    survey = json.loads((ROOT / "sources/survey" / f"MN{year}.json").read_text(encoding="utf-8"))
    syllabus = json.loads((ROOT / "data/syllabus/mn-2027.json").read_text(encoding="utf-8"))
    sol_path = ROOT / "data/solutions" / f"MN{year}.json"
    solutions = {s["questionId"]: s for s in json.loads(sol_path.read_text(encoding="utf-8"))["solutions"]} if sol_path.exists() else {}
    out_dir = ROOT / "public/bank" / f"MN{year}"
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf_sha = sha256(paper_pdf)
    problems: list[str] = []

    doc = pymupdf.open(paper_pdf)
    decor = decoration(doc)
    geo = [page_geometry(pg, cfg) for pg in doc]

    # ----- question regions (may continue onto the next page)
    regions: dict[int, list[tuple[int, pymupdf.Rect]]] = {}
    for pno, g in enumerate(geo):
        pg = doc[pno]
        page_bottom = cfg["footerTop"]
        for i, a in enumerate(g["anchors"]):
            top = max([h for h in g["hlines"] if h <= a["y0"] + 1] or [a["y0"] - 4])
            if i + 1 < len(g["anchors"]):
                nxt = g["anchors"][i + 1]["y0"]
                bottom = max([h for h in g["hlines"] if h <= nxt + 1] or [nxt - 4])
            else:
                bottom = page_bottom
            # full row width so the option letters (A)-(D) in the left column are kept
            rect = pymupdf.Rect(g["left"] + 1.5, top + 1, g["right"] - 1.5, bottom - 1)
            rect.y1 = content_bottom(pg, rect, decor, cfg)
            regions.setdefault(a["qno"], []).append((pno, rect, label_bbox(pg, a["y0"], g["numcol"])))
            # continuation: content on the next page above its first anchor
            if i + 1 == len(g["anchors"]) and pno + 1 < len(doc):
                ng = geo[pno + 1]
                npg = doc[pno + 1]
                first = ng["anchors"][0]["y0"] if ng["anchors"] else cfg["footerTop"]
                # the next question's row starts at the rule above its label (the label may sit beside its 2nd line)
                first_top = max([h for h in ng["hlines"] if h <= first + 1] or [first - 2])
                table_top = min(ng["hlines"], default=cfg["contentTop"])
                cont = pymupdf.Rect(ng["left"] + 1.5, table_top, ng["right"] - 1.5, first_top - 1)
                # continuation text must be inside the question table (headings sit above it) and in the question column
                has_text = cont.height > 15 and any(
                    b[4].strip() and b[0] >= ng["numcol"] - 1 and not HEADING.search(b[4])
                    for b in npg.get_text("blocks", clip=cont)
                )
                if has_text:
                    cont.y1 = content_bottom(npg, cont, decor, cfg)
                    regions[a["qno"]].append((pno + 1, cont, None))

    # ----- key
    key_rows = {r["qno"]: r for r in read_key_table(key_pdf)}
    survey_q = {int(q["qno"]): q for q in survey["questions"]}
    area_names = {a["name"]: s["id"] for s in syllabus["sections"] for a in s["areas"]}

    questions = []
    for qno in sorted(survey_q):
        sq = survey_q[qno]
        kr = key_rows.get(qno)
        if not kr:
            problems.append(f"Q{qno}: no key row found")
            continue
        section = kr["section"]
        if kr["type"] != sq["type"] or kr["marks"] != sq["marks"] or section != sq["section"]:
            problems.append(f"Q{qno}: key row {kr['type']}/{kr['marks']}/{section} vs survey {sq['type']}/{sq['marks']}/{sq['section']}")
        key = parse_key_text(kr["key"], kr["type"])
        survey_key = parse_key_text(str(sq["key_answer"]), sq["type"])
        if key != survey_key:
            problems.append(f"Q{qno}: key PDF '{kr['key']}' disagrees with survey image reading '{sq['key_answer']}'")
        qid = f"MN{year}-{section}-Q{qno}"

        # snapshots
        snaps = []
        texts = []
        for k, (pno, rect, label) in enumerate(regions.get(qno, []), 1):
            pix = doc[pno].get_pixmap(dpi=cfg["dpi"], clip=rect, alpha=False)
            img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            masked = []
            if label is not None and label.intersects(rect):
                # white-out only the paper's "Q.n" label; the CBT shows its own question number
                s = cfg["dpi"] / 72
                box = [int((label.x0 - 1 - rect.x0) * s), int((label.y0 - 1 - rect.y0) * s), int((label.x1 + 1 - rect.x0) * s) + 1, int((label.y1 + 1 - rect.y0) * s) + 1]
                ImageDraw.Draw(img).rectangle(box, fill=(255, 255, 255))
                masked.append({"bbox": [round(label.x0, 2), round(label.y0, 2), round(label.x1, 2), round(label.y1, 2)], "reason": "paper question-number label"})
            name = f"{qid}-{k}.webp"
            # lossless WebP: every pixel identical to the PDF render (apart from the masked label), ~40% smaller than PNG
            img.save(out_dir / name, "WEBP", lossless=True, method=6)
            snap = {
                "src": f"/bank/MN{year}/{name}", "sourcePdf": cfg["paperPdf"], "page": pno + 1,
                "bbox": [round(rect.x0, 2), round(rect.y0, 2), round(rect.x1, 2), round(rect.y1, 2)],
                "dpi": cfg["dpi"], "sha256": pdf_sha, "width": pix.width, "height": pix.height,
            }
            if masked:
                snap["masked"] = masked
            elif k == 1:
                problems.append(f"Q{qno}: question-number label not found for masking")
            snaps.append(snap)
            texts.append(doc[pno].get_text("text", clip=rect))
        if not snaps:
            problems.append(f"Q{qno}: no region found")
        crop_text = norm(" ".join(texts))
        if not stem_matches(sq.get("stem_start") or "", crop_text):
            problems.append(f"Q{qno}: crop text does not start with survey stem '{sq.get('stem_start')}' (got '{crop_text[:80]}')")

        # tags
        flags = []
        if section == "GA" or str(sq.get("syllabus_section")) == "GA":
            tag = {"section": "GA", "area": "General Aptitude", "confidence": "high", "status": "auto"}
        else:
            raw_area = str(sq.get("syllabus_area") or "")
            match = next((n for n in sorted(area_names, key=len, reverse=True) if raw_area.lower().startswith(n.lower())), None)
            if not match:
                problems.append(f"Q{qno}: survey area '{raw_area}' not in syllabus")
                match = raw_area
            tag = {"section": area_names.get(match, "OUT"), "area": match, "confidence": sq.get("tag_confidence") or "medium", "status": "auto"}
            sol = solutions.get(qid)
            if sol and sol["syllabus"]["area"] != match:
                flags.append("tag-sources-disagree")
                if tag["confidence"] == "high":
                    tag["confidence"] = "medium"
        if sq.get("has_figure"):
            flags.append("has-figure")
        if key["kind"] == "mta":
            flags.append("official-key-mta")

        questions.append({
            "id": qid, "year": year, "section": section, "paperQno": qno, "type": kr["type"], "marks": kr["marks"],
            "optionsCount": 0 if kr["type"] == "NAT" else int(sq.get("options_count") or 4),
            "group": None, "snapshot": snaps, "figures": [], "text": None, "key": key,
            "keySource": {"file": cfg["keyPdf"], "page": kr["page"], "method": "text-layer", "status": "machine-checked"},
            "tags": [tag], "flags": flags, "stemStart": sq.get("stem_start"),
        })

    if problems:
        print("IMPORT STOPPED — problems found:")
        for p in problems:
            print("  ✗", p)
        sys.exit(1)
    paper = {"year": year, "code": "MN", "ruleSetId": f"MN{year}", "questions": questions}
    out = ROOT / "data/papers" / f"MN{year}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(paper, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(p.stat().st_size for p in out_dir.glob("*.webp"))
    multi = [q["id"] for q in questions if len(q["snapshot"]) > 1]
    print(f"Imported {len(questions)} questions → {out.relative_to(ROOT)}; {sum(len(q['snapshot']) for q in questions)} snapshots, {total // 1024} KB")
    print(f"Questions spanning two pages: {multi or 'none'}")


if __name__ == "__main__":
    main(int(sys.argv[1]))
