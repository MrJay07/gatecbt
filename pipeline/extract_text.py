"""
Adds a searchable text version of each question to data/papers/MN<year>.json, taken from the PDF's own text layer.

Only born-digital papers have a usable text layer, so only questions whose every snapshot is lossless
(encoding "webp-lossless") get text. Scanned and raster papers are left with text = null.

For each snapshot part, the characters inside the recorded crop box are collected, except:
  - characters inside the masked box (the paper's own "Q.n" label), and
  - characters on non-horizontal lines (diagonal watermarks).
Parts are joined in order. The result keeps the line breaks of the paper.

The text is stored with status "unverified" and method "text-layer": it is for search and as a reading aid.
The snapshot stays the authoritative display. Mathematical notation often extracts imperfectly.
A check compares the start of the text with the stem start recorded independently by the survey; questions
whose text does not start that way are reported and get no text.

Usage: python -P pipeline/extract_text.py 2011 2012 ... (default: every year)
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]


def inside(x: float, y: float, box) -> bool:
    return box[0] - 0.5 <= x <= box[2] + 0.5 and box[1] - 0.5 <= y <= box[3] + 0.5


def part_text(page, img: dict) -> str:
    clip = pymupdf.Rect(img["bbox"])
    masks = [m["bbox"] for m in img.get("masked", [])]
    lines_out = []
    for block in page.get_text("rawdict", clip=clip)["blocks"]:
        for line in block.get("lines", []):
            dx, dy = line["dir"]
            if abs(dy) > 0.1:  # diagonal or vertical text: watermark
                continue
            chars = []
            for span in line["spans"]:
                for ch in span["chars"]:
                    x0, y0, x1, y1 = ch["bbox"]
                    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                    if not clip.contains(pymupdf.Point(cx, cy)):
                        continue
                    if any(inside(cx, cy, m) for m in masks):
                        continue
                    chars.append(ch["c"])
            text = re.sub(r"[ \t ]+", " ", "".join(chars)).strip()
            if text:
                lines_out.append((round(line["bbox"][1], 1), line["bbox"][0], text))
    # reading order: top to bottom, then left to right
    lines_out.sort(key=lambda t: (t[0], t[1]))
    merged: list[str] = []
    last_y = None
    for y, _x, t in lines_out:
        if last_y is not None and abs(y - last_y) < 2 and merged:
            merged[-1] += " " + t  # same visual line split into blocks (e.g. option columns)
        else:
            merged.append(t)
        last_y = y
    return "\n".join(merged)


def norm(s: str) -> str:
    """Letters and digits only; NFKC maps mathematical italic letters (𝑥) to plain ones (x)."""
    return re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFKC", s).lower())


def main() -> None:
    years = [int(a) for a in sys.argv[1:]] or list(range(2007, 2027))
    for year in years:
        path = ROOT / "data" / "papers" / f"MN{year}.json"
        paper = json.loads(path.read_text(encoding="utf-8"))
        docs = {}
        added = skipped = mismatched = 0
        for q in paper["questions"]:
            parts = q.get("snapshot") or []
            if not parts or any(p.get("encoding") != "webp-lossless" for p in parts):
                q["text"] = None
                skipped += 1
                continue
            texts = []
            for img in parts:
                src = ROOT / img["sourcePdf"]
                if src not in docs:
                    docs[src] = pymupdf.open(src)
                texts.append(part_text(docs[src][img["page"] - 1], img))
            text = "\n\n".join(t for t in texts if t).strip()
            start = q.get("stemStart") or ""
            # stacked fractions and formulas reorder the extracted text, so only the first 10 letters and digits are compared
            if not text or (start and norm(start)[:10] not in norm(text)[:400]):
                q["text"] = None
                mismatched += 1
                print(f"  {q['id']}: text does not contain the surveyed stem start; left without text")
                continue
            q["text"] = {"stem": text, "options": None, "status": "unverified", "method": "text-layer"}
            added += 1
        path.write_text(json.dumps(paper, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"MN{year}: text for {added} questions; {skipped} scanned or raster (no text layer); {mismatched} not matched")


if __name__ == "__main__":
    main()
