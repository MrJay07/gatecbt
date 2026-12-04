"""
Import one year's question paper into data/papers/MN<year>.json, with an exact snapshot
(lossless WebP crop) of every question taken from the official PDF.

Usage (repo root; needs PyMuPDF, Pillow, numpy — see pipeline/requirements.txt):
    python -P pipeline/import_paper.py 2026 [--sheet]

How questions are located (per-year settings in pipeline/config/MN<year>.json):
  * "text" layout  — the paper's own labels ("Q.17", "Q.No. 17", "Question Number : 17") are read from
    the PDF text layer, in a configured label column. Born-digital papers and image papers with text labels.
  * "image" layout — scanned pages: a label line is found from the page image: ink starting in the label
    column, a short first token, a clear gap, then text in the question column. No OCR is used.
  * "image-table" layout — scanned pages where every question is a bordered table (2021).
Between labels, everything that is not a heading (marks headings, section titles), a stop line (answer
markings printed in some papers) or page furniture (repeated headers/footers/logos) belongs to the question.
Shared statements ("Common Data for Questions…", "Statement for Linked Answer Questions…") are attached to
every question of their group.

Fidelity rules:
  * Snapshots are rendered straight from the PDF. The only edit is painting the paper's own question-number
    label white (the CBT shows its own numbering); every masked box is recorded in the image metadata.
  * Keys come from the independent survey reading of the official key images (sources/survey/), cross-checked
    against the key PDF's text table where one can be read. Any disagreement stops the import.
  * Located questions must match the survey: label numbers in order (text layouts) or per-page counts (image
    layouts). Any mismatch stops the import with a report; fix the config or add a manual box override.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent

LABEL_PATTERNS = {
    "Q.n": r"^\s*Q\s*\.?\s*(\d{1,2})(?!\d)(?!\s*[–\-]|\s*to\b)",
    "Q.No. n": r"^\s*Q\.?\s*No\.?\s*[:.]?\s*(\d{1,2})(?!\d)",
    "Question Number : n": r"^\s*Question\s+Number\s*:\s*(\d{1,2})(?!\d)",
}
HEADING_DEFAULT = [
    r"carry\s+(one|two)\s+marks?",
    r"^\s*Q\.?\s*\d+\s*(–|-|to)\s*Q\.?\s*\d+",
    r"^\s*General Aptitude",
    r"(?-i:^\s*END OF\b)",  # upper case only: a stem line can begin "end of the third year…" (2014 Q43)
    r"^\s*Mining Engineering \(MN\)\s*$",
    r"^\s*Common Data Questions\s*$",
    r"^\s*Linked Answer Questions",
    r"^\s*Section\s*:",
]
STATEMENT_DEFAULT = [r"^\s*Common Data for Q", r"^\s*Statement for Linked Answer", r"^\s*Data for Q"]


# ------------------------------------------------------------------ helpers
def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^0-9A-Za-z]+", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def stem_matches(stem: str, crop_text: str) -> bool:
    words = [w for w in norm(stem).split() if w.isalpha() and len(w) >= 3][:3]
    if not words:
        return True
    window, pos = crop_text[:400], 0
    for w in words:
        i = window.find(w, pos)
        if i < 0:
            return False
        pos = i + len(w)
    return True


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_key_text(raw: str | None, qtype: str) -> dict:
    """Official key text as published → structured key. Never guesses: odd values become 'missing'/'mismatch'."""
    if raw is None or str(raw).strip() in ("", "None", "-", "blank"):
        return {"kind": "missing", "note": "blank in the official key"}
    t = re.sub(r"[‐‑‒–−]", "-", str(raw).strip())  # typographic dashes/minus → "-"
    if re.fullmatch(r"MTA\*?|marks\s*to\s*all", t, re.I):
        return {"kind": "mta", "raw": t}
    if qtype in ("MCQ", "MSQ"):
        letters = [x for x in re.split(r"\s*(?:;|,|\bor\b|&|\band\b)\s*", t, flags=re.I) if x]
        if letters and all(re.fullmatch(r"[A-D]", x) for x in letters):
            if qtype == "MCQ" and len(letters) == 1:
                return {"kind": "option", "value": letters[0]}
            return {"kind": "options", "values": sorted(set(letters))}
        return {"kind": "mismatch", "raw": t, "note": "the official key value is not an option letter"}
    alts = []
    for part in re.split(r"\s+or\s+", t, flags=re.I):
        p = part.strip()
        m = re.fullmatch(r"(-?\d*\.?\d+)\s*(?:to|:|–|-(?=\s))\s*(-?\d*\.?\d+)", p)
        if m:
            lo, hi = float(m.group(1)), float(m.group(2))
            alts.append({"lo": min(lo, hi), "hi": max(lo, hi)})
        elif re.fullmatch(r"-?\d*\.?\d+", p):
            alts.append({"lo": float(p), "hi": float(p)})
        else:
            return {"kind": "mismatch", "raw": t, "note": "the official NAT key could not be read as numbers"}
    uniq = []
    for a in alts:
        if a not in uniq:
            uniq.append(a)
    return {"kind": "range", "alternatives": uniq}


# ------------------------------------------------------------------ page elements
@dataclass
class El:
    page: int
    x0: float
    y0: float
    x1: float
    y1: float
    kind: str  # content | anchor | heading | statement | stop
    text: str = ""
    number: int | None = None
    label_box: tuple | None = None  # PDF-point box of the label characters (to mask)
    sort_y: float | None = None  # reading-order position (an anchor in a table starts at its row rule)


@dataclass
class Segment:
    kind: str  # q | stmt
    number: int | None = None
    parts: list = field(default_factory=list)  # [page, y0, y1]
    masks: list = field(default_factory=list)  # [(page, box)]
    texts: list = field(default_factory=list)
    order: int = 0


def page_furniture(doc, pages: list[int]) -> tuple[set, list]:
    """Text lines and images repeated on most pages (headers, footers, logos, watermarks)."""
    seen: dict[tuple, int] = {}
    img_seen: dict[tuple, int] = {}
    for p in pages:
        pg = doc[p]
        keys = set()
        band = pg.rect.height * 0.12  # headers/footers live in the top and bottom bands only
        for b in pg.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                y0, y1 = ln["bbox"][1], ln["bbox"][3]
                if band < y0 and y1 < pg.rect.height - band:
                    continue
                raw = "".join(s["text"] for s in ln["spans"])
                if any(re.match(pat, raw) for pat in LABEL_PATTERNS.values()):
                    continue  # question labels often sit at the same height on many pages; never furniture
                t = re.sub(r"\d+", "#", raw).strip()
                if t:
                    keys.add((t, round(y0 / 4)))
        for k in keys:
            seen[k] = seen.get(k, 0) + 1
        for info in pg.get_image_info():
            k = tuple(round(v / 3) for v in info["bbox"])
            img_seen[k] = img_seen.get(k, 0) + 1
        # vector watermarks (2024 draws "GATE" as grey glyph outlines) repeat at the same place on every page
        for k in {tuple(round(v / 3) for v in d["rect"]) for d in pg.get_drawings()}:
            img_seen[k] = img_seen.get(k, 0) + 1
    need = max(3, int(len(pages) * 0.5))
    lines = {k for k, n in seen.items() if n >= need}
    imgs = [tuple(v * 3 for v in k) for k, n in img_seen.items() if n >= need]
    return lines, imgs


def tight_line_bbox(ln: dict) -> tuple:
    """A text line's box. Math fonts (Cambria Math) report ascent/descent several times the font size, which
    makes a one-row line look 60 pt tall and overlap the next question's label row (2014). Such lines get a
    box rebuilt from each span's baseline and size instead."""
    x0, y0, x1, y1 = ln["bbox"]
    spans = [s for s in ln["spans"] if "".join(c["c"] for c in s["chars"]).strip()] or ln["spans"]
    size = max((s["size"] for s in spans), default=0)
    if size <= 0 or (y1 - y0) <= 2.0 * size:
        return (x0, y0, x1, y1)
    top = min(s["origin"][1] - 0.95 * s["size"] for s in spans)
    bot = max(s["origin"][1] + 0.3 * s["size"] for s in spans)
    return (x0, max(y0, top), x1, min(y1, bot))


def text_elements(doc, p: int, cfg: dict, furniture: set, decor_imgs: list) -> list[El]:
    pg = doc[p]
    lab = re.compile(LABEL_PATTERNS[cfg["label"]["pattern"]])
    heads = [re.compile(x, re.I) for x in HEADING_DEFAULT + cfg.get("headingPatterns", [])]
    stmts = [re.compile(x, re.I) for x in STATEMENT_DEFAULT + cfg.get("statementPatterns", [])]
    stops = [re.compile(x, re.I) for x in cfg.get("stopPatterns", [])]
    furn_pats = [re.compile(x) for x in cfg.get("furniturePatterns", [])]
    band = pg.rect.height * 0.12
    xmin, xmax = cfg["label"]["x"]
    top, bottom = cfg.get("contentTop", 0), cfg.get("contentBottom", pg.rect.height)
    out: list[El] = []
    raw_lines = []
    for b in pg.get_text("rawdict")["blocks"]:
        for ln in b.get("lines", []):
            dx, dy = ln["dir"]
            if abs(dx) > 0.1 and abs(dy) > 0.1:
                continue  # diagonal text is a watermark ("MN (GATE 2014)"), never question content
            chars = [c for s in ln["spans"] for c in s["chars"]]
            text = "".join(c["c"] for c in chars)
            if text.strip():
                raw_lines.append((tight_line_bbox(ln), chars, text))
    consumed: set[int] = set()
    for i, (bbox, chars, text) in enumerate(raw_lines):
        if i in consumed:
            continue
        x0, y0, x1, y1 = bbox
        if y1 < top or y0 > bottom:
            continue
        if (re.sub(r"\d+", "#", text).strip(), round(y0 / 4)) in furniture:
            continue
        if (y1 < band or y0 > pg.rect.height - band) and any(fp.search(text) for fp in furn_pats):
            continue  # configured header/footer text (e.g. "Page 7" on the GA pages only)
        if not lab.match(text) and xmin <= x0 <= xmax:
            # a label split into pieces on the same row ("Question Number :" + "5"): join them before matching
            row = sorted((j for j, (bb, _, _) in enumerate(raw_lines) if j != i and abs(bb[1] - y0) < 2 and bb[0] > x0), key=lambda j: raw_lines[j][0][0])
            if row and lab.match(text + "".join(raw_lines[j][2] for j in row)):
                for j in row:
                    consumed.add(j)
                    bb = raw_lines[j][0]
                    x1, y1 = max(x1, bb[2]), max(y1, bb[3])
                    chars = chars + raw_lines[j][1]
                text = text + "".join(raw_lines[j][2] for j in row)
        el = El(p, x0, y0, x1, y1, "content", text)
        m = lab.match(text)
        if m and xmin <= x0 <= xmax:
            el.kind, el.number = "anchor", int(m.group(1))
            label_chars = chars[: m.end()]
            r = pymupdf.Rect(label_chars[0]["bbox"])
            for c in label_chars[1:]:
                r |= pymupdf.Rect(c["bbox"])
            el.label_box = (r.x0, r.y0, r.x1, r.y1)
        elif any(s.search(text) for s in stops):
            el.kind = "stop"
        elif x0 <= xmax + 6 and any(s.search(text) for s in stmts):
            el.kind = "statement"
        elif any(h.search(text) for h in heads):
            el.kind = "heading"
        out.append(el)
    for info in pg.get_image_info():
        bb = info["bbox"]
        if any(abs(bb[0] - d[0]) < 4 and abs(bb[1] - d[1]) < 4 and abs(bb[2] - d[2]) < 4 for d in decor_imgs):
            continue
        if bb[3] < top or bb[1] > bottom or (bb[2] - bb[0]) < 4 or (bb[3] - bb[1]) < 4:
            continue
        out.append(El(p, bb[0], max(bb[1], top), bb[2], min(bb[3], bottom), "content", "<image>"))
    for d in pg.get_drawings():
        r = d["rect"]
        if any(abs(r.x0 - k[0]) < 4 and abs(r.y0 - k[1]) < 4 and abs(r.x1 - k[2]) < 4 for k in decor_imgs):
            continue  # repeated on most pages: a watermark, not a figure
        thin_vertical = r.width < 2 and r.height >= 2
        if thin_vertical and cfg.get("figureVerticals") and r.x0 > xmax + 4 and r.height < pg.rect.height * 0.3:
            pass  # no table layout in this paper: a thin vertical stroke is part of a figure (2018 Q44's centre line)
        elif r.y1 < top or r.y0 > bottom or r.width < 2 or r.width > pg.rect.width * 0.6:
            continue  # vertical rules and full-width table cells are layout, not content
        if r.height < 2 and r.x0 < xmax + 4:
            continue  # the label column's own cell borders (empty answer rows below the options), not content
        # a short horizontal line further right is content: an inner table's bottom border, an answer blank
        out.append(El(p, r.x0, max(r.y0, top), r.x1, min(r.y1, bottom), "content", "<drawing>"))
    return out


# ------------------------------------------------------------------ scanned pages
def scan_lines(doc, p: int, cfg: dict):
    """Text-line bands of a scanned page found from the image (no OCR). Returns (bands, scale pt/px, width px)."""
    ic = cfg["image"]
    dpi = ic.get("dpi", 100)
    pix = doc[p].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    ink = a < ic.get("threshold", 140)
    h, w = ink.shape
    bottom = ic.get("pageBottom", {}).get(str(p + 1), ic.get("bottom", 0.96))  # a page whose scan sits lower
    t0, t1 = int(ic.get("top", 0.04) * h), int(bottom * h)
    l0, l1 = int(ic.get("left", 0.03) * w), int(ic.get("right", 0.97) * w)
    ink[:t0], ink[t1:], ink[:, :l0], ink[:, l1:] = False, False, False, False
    rule_rows = np.zeros(h, dtype=bool)
    if ic.get("dropRules", True) and cfg.get("layout") != "image-table":
        # page-wide rules (header/footer lines) would merge with the text next to them; ignore them for line finding
        ink = ink.copy()
        rule_rows = ink.sum(axis=1) > 0.5 * w
        ink[rule_rows] = False
    rows = ink.sum(axis=1) >= ic.get("minRowInk", 2)
    # a scanner streak through a text line (2010 Q.61) is not a rule: with text right above and below it, the
    # removed rows stay part of that line instead of splitting it in two
    y = 0
    while y < h:
        if rule_rows[y]:
            r0 = y
            while y + 1 < h and rule_rows[y + 1]:
                y += 1
            if r0 > 0 and y + 1 < h and rows[r0 - 1] and rows[y + 1]:
                rows[r0:y + 1] = True
        y += 1
    bands, y = [], 0
    while y < h:
        if rows[y]:
            y0 = y
            while y < h and (rows[y] or (y + 1 < h and rows[y + 1])):
                y += 1
            bands.append((y0, y))
        y += 1
    out = []
    gap = int(ic.get("wordGap", 0.012) * w)
    for y0, y1 in bands:
        cols = ink[y0:y1 + 1].any(axis=0)
        xs = np.flatnonzero(cols)
        if xs.size == 0:
            continue
        runs, start, prev = [], xs[0], xs[0]
        for x in xs[1:]:
            if x - prev > gap:
                runs.append((start, prev))
                start = x
            prev = x
        runs.append((start, prev))
        if (y0 <= t0 or y1 >= t1 - 1) and y1 - y0 <= ic.get("sliver", 4):
            continue  # the cut-off edge of a header/footer line straddling the page-area limit, not content
        if y0 > h * (1 - ic.get("footerBand", 0.08)) and any(r[1] < 0.3 * w for r in runs) and any(r[0] > 0.7 * w for r in runs)                 and not any(r[1] >= 0.3 * w and r[0] <= 0.7 * w for r in runs):
            continue  # a footer ("MN" at the left, "8/20" at the right, nothing between), not content
        out.append({"y0": y0, "y1": y1, "runs": runs, "x0": runs[0][0], "x1": runs[-1][1]})
    return out, 72 / dpi, w, h, ink


def image_elements(doc, p: int, cfg: dict) -> list[El]:
    ic = cfg["image"]
    bands, s, w, h, ink = scan_lines(doc, p, cfg)
    heights = sorted(b["y1"] - b["y0"] for b in bands if b["y1"] - b["y0"] > 3) or [10]
    med = heights[len(heights) // 2]
    # scans are shifted and slightly skewed: fit the page's left text margin as a line x = a*y + b
    ref = ic["marginX"] * w
    cand = [((b["y0"] + b["y1"]) / 2, b["x0"]) for b in bands if b["x0"] < 0.3 * w and b["y1"] - b["y0"] >= 0.6 * med]
    if len(cand) >= 3:
        xs = np.array([c[1] for c in cand], dtype=float)
        keep = xs <= np.percentile(xs, 10) + 0.012 * w  # the leftmost lines (labels, statements), not the indented options
        ys, xk = np.array([c[0] for c in cand])[keep], xs[keep]
        a, b0 = np.polyfit(ys, xk, 1) if len(xk) >= 3 and np.ptp(ys) > 0.2 * h else (0.0, float(np.median(xk)))
    else:
        a, b0 = 0.0, ref
    # the question-text column: where stem continuation lines and options start (relative to the margin)
    rel = [b["x0"] - (a * (b["y0"] + b["y1"]) / 2 + b0) for b in bands]
    body_rel = [r for r in rel if 0.04 * w <= r <= 0.16 * w]
    if body_rel:
        hist, edges = np.histogram(body_rel, bins=np.arange(0.04 * w, 0.16 * w + 2, 0.006 * w))
        body_col = edges[int(np.argmax(hist))] + 0.003 * w
    else:
        body_col = ic.get("bodyRel", 0.07) * w
    out: list[El] = []
    for i, b in enumerate(bands):
        x0, x1 = b["x0"], b["x1"]
        el = El(p, x0 * s, b["y0"] * s, (x1 + 1) * s, (b["y1"] + 1) * s, "content", "<scan>")
        margin = a * (b["y0"] + b["y1"]) / 2 + b0
        at_margin = abs(x0 - margin) <= ic.get("marginTol", 0.02) * w
        cols = ink[b["y0"]:b["y1"] + 1].any(axis=0)
        # first gap wider than an ordinary word gap, measured from the line start
        min_gap, max_label = int(ic.get("minGap", 0.014) * w), ic.get("maxLabelW", 0.06) * w
        label_end, gap_found = None, False
        x, run = int(x0), 0
        limit = int(min(w - 1, x0 + max_label + ic.get("maxGap", 0.12) * w))
        while x <= limit:
            if cols[x]:
                if run >= min_gap:
                    gap_found = True
                    break
                run, label_end = 0, x
            else:
                run += 1
            x += 1
        prev_band = bands[i - 1] if i > 0 else None
        new_paragraph = prev_band is None or (b["y0"] - prev_band["y1"]) >= ic.get("paraGap", 1.3) * med
        if at_margin:
            # label-likeness score; the importer keeps, per page, as many top-scoring lines as the survey has questions
            score = 0.0
            token_ok = gap_found and label_end is not None and (label_end - x0) <= max_label
            if token_ok:
                score += 3
                dev = abs((x - margin) - body_col)
                score += 2 if dev <= ic.get("bodyTol", 0.015) * w else (1 if dev <= 2.5 * ic.get("bodyTol", 0.015) * w else 0)
            gap_above = (b["y0"] - prev_band["y1"]) if prev_band is not None else 999
            score += (1 if gap_above >= 0.5 * med else 0) + (1 if gap_above >= 1.0 * med else 0)
            score += 1 if 0.6 * med <= (b["y1"] - b["y0"]) <= ic.get("maxBand", 6) * med else 0
            el.kind = "margin"
            el.number = None
            el.text = f"<scan score={score}>"
            if token_ok:
                el.label_box = ((x0 - 2) * s, (b["y0"] - 2) * s, (label_end + 3) * s, (b["y1"] + 2) * s)
        else:
            centre = (x0 + x1) / 2
            narrow = (x1 - x0) < 0.7 * w and x0 > 0.22 * w and abs(centre - w / 2) < 0.07 * w
            nxt = bands[i + 1] if i + 1 < len(bands) else None
            prv = bands[i - 1] if i > 0 else None
            isolated = (b["y1"] - b["y0"]) <= 1.6 * med and (not prv or b["y0"] - prv["y1"] > 0.8 * med) and (not nxt or nxt["y0"] - b["y1"] > 0.8 * med)
            runs = b["runs"]
            widest_gap = max((runs[j + 1][0] - runs[j][1] for j in range(len(runs) - 1)), default=0)
            continuous = widest_gap < ic.get("headingMaxGap", 0.03) * w  # option rows "(A) 1100  (B) 1300 …" have wide gaps
            wide_enough = (x1 - x0) >= ic.get("headingMinW", 0.12) * w  # not a lone figure label such as "A"
            if narrow and isolated and continuous and wide_enough and nxt is not None and nxt["x0"] <= margin + ic.get("marginTol", 0.02) * w:
                el.kind = "heading"  # centred line right before a label/statement line
        out.append(el)
    return out


def scan_score(e: El) -> float:
    m = re.search(r"score=([\d.]+)", e.text or "")
    return float(m.group(1)) if m else 0.0


def select_scan_anchors(els: list[El], k: int, min_score: float) -> tuple[list[El], list[str]]:
    """Keep the k most label-like margin lines of a page as question starts (k = questions the survey places
    on this page); the other margin lines become shared statements (first after other content) or text."""
    issues = []
    margins = [e for e in els if e.kind == "margin"]
    ranked = sorted(margins, key=lambda e: (-scan_score(e), e.y0))
    chosen = ranked[:k]
    if len(chosen) < k:
        issues.append(f"only {len(chosen)} candidate label lines for {k} questions")
    weak = [round(scan_score(e), 1) for e in chosen if scan_score(e) < min_score]
    if weak:
        issues.append(f"weak label candidates chosen (scores {weak})")
    for e in chosen:
        e.kind = "anchor"
    in_statement = False  # inside a shared paragraph: its later margin lines continue it, they do not restart it
    for i, e in enumerate(els):
        if e.kind == "anchor":
            in_statement = False
        elif e.kind == "margin":
            e.label_box = None
            prev = next((x for x in reversed(els[:i]) if x.kind != "heading"), None)
            starts = not in_statement and (prev is None or prev.kind not in ("margin", "statement"))
            e.kind = "statement" if starts else "content"
            in_statement = in_statement or starts
    return els, issues


def table_elements(doc, p: int, cfg: dict) -> list[El]:
    """Scanned pages where each question is its own bordered table (2021): every unbroken stretch of the
    table's left border is one table. Its first cell (the label column) holds the "Q.n" label, which is masked."""
    ic = cfg["image"]
    _, s, w, h, ink = scan_lines(doc, p, cfg)
    lo, hi = int(ic.get("borderSearch", [0.05, 0.3])[0] * w), int(ic.get("borderSearch", [0.05, 0.3])[1] * w)
    col_counts = ink[:, lo:hi].sum(axis=0)
    xb = lo + int(np.argmax(col_counts))  # the main table's left border column (label masking reference)
    # any long vertical rule in the left part of the page marks table rows; tables differ slightly in width
    # (GA tables are wider than MN ones), so every column is considered, not just one border position
    max_break = ic.get("borderBreak", 3)
    min_len = ic.get("minTable", 0.025) * h
    border = np.zeros(h, dtype=bool)
    for c in range(lo, hi):
        colv = ink[:, c]
        y = 0
        while y < h:
            if colv[y]:
                y0, last = y, y
                while y < h and (colv[y] or y - last <= max_break):
                    if colv[y]:
                        last = y
                    y += 1
                if last - y0 >= min_len:
                    border[y0:last + 1] = True
            y += 1
    tables, y = [], 0
    while y < h:
        if border[y]:
            y0, last = y, y
            while y < h and (border[y] or y - last <= max_break):
                if border[y]:
                    last = y
                y += 1
            if last - y0 >= ic.get("minTable", 0.025) * h:
                tables.append((y0, last))
        y += 1
    # the label column: from each table's own left border to its first internal vertical line. Both are
    # found per table, as the leftmost and second near-full-height columns: on some pages the separator
    # carries more ink than the border, so "the strongest column" is not the border (2021 pages 5, 8, 14…)
    out: list[El] = []
    for t0, t1 in tables:
        counts = ink[t0:t1 + 1, lo:hi].sum(axis=0)
        full = np.flatnonzero(counts >= 0.7 * (t1 - t0 + 1))
        tb = lo + int(full[0]) if full.size else xb
        later = full[lo + full > tb + int(0.02 * w)] if full.size else full
        later = later[lo + later <= tb + int(ic.get("labelColMax", 0.12) * w)]
        if later.size:
            sep = lo + int(later[0])
        else:
            region = ink[t0:t1 + 1, tb + int(0.02 * w):tb + int(ic.get("labelColMax", 0.12) * w)]
            sep = tb + int(0.02 * w) + int(np.argmax(region.sum(axis=0))) if region.size else tb + int(0.06 * w)
        xb = tb
        rows = np.flatnonzero(ink[t0 + 3:t1 - 2, xb + 3:sep - 2].any(axis=1))
        lb = None
        if rows.size:
            r0 = t0 + 3 + rows[0]
            r1 = r0
            for r in rows[1:]:
                if t0 + 3 + r - r1 > 3:
                    break
                r1 = t0 + 3 + r
            lb = ((xb + 3) * s, (r0 - 2) * s, (sep - 2) * s, (r1 + 2) * s)
        el = El(p, xb * s, t0 * s, w * s, (t0 + 1) * s, "anchor", "<table>")
        el.label_box = lb
        out.append(el)
        out.append(El(p, xb * s, t0 * s, w * s, (t1 + 1) * s, "content", "<table-body>"))
    return out


# ------------------------------------------------------------------ segmentation
def build_segments(elements: list[El], cfg: dict, hrules: dict[int, list[float]]) -> list[Segment]:
    segs: list[Segment] = []
    cur: Segment | None = None

    filled: set[int] = set()  # parts holding something besides their question label

    def add(seg: Segment, e: El):
        if seg.parts and seg.parts[-1][0] == e.page:
            seg.parts[-1][1] = min(seg.parts[-1][1], e.y0)
            seg.parts[-1][2] = max(seg.parts[-1][2], e.y1)
        else:
            seg.parts.append([e.page, e.y0, e.y1])
        filled.add(id(seg.parts[-1]))
        if e.text and not e.text.startswith("<"):
            seg.texts.append(e.text)

    pending: list[El] = []
    for e in elements:
        if e.kind == "anchor":
            seg = Segment("q", e.number, order=len(segs))
            top = e.y0 - 2
            rules = [r for r in hrules.get(e.page, []) if r <= e.y0 + 1]
            if rules:
                top = max(rules) + 0.5
            seg.parts.append([e.page, top, e.y1])
            if e.label_box:
                seg.masks.append((e.page, e.label_box))
            if cur:
                segs.append(cur)
            cur, pending = seg, []
            if e.text and not e.text.startswith("<"):
                seg.texts.append(e.text)
        elif e.kind == "statement":
            if cur:
                segs.append(cur)
            cur, pending = Segment("stmt", order=len(segs)), []
            add(cur, e)
        elif e.kind in ("heading", "stop"):
            if cur:
                segs.append(cur)
            cur, pending = None, []
        elif cur is not None:
            add(cur, e)
            pending.append(e)
    if cur:
        segs.append(cur)
    if cfg.get("layout") == "text":
        # a label stranded at the foot of a page whose question starts on the next page (2020) is not a part
        for seg in segs:
            if seg.kind == "q" and len(seg.parts) > 1:
                seg.parts = [pt for pt in seg.parts if id(pt) in filled] or seg.parts
    # a crop never runs into the next question: clip each part at the top of the next segment on that page
    # (a figure's white margin, or a table row reaching below the next label, would otherwise pull it in)
    for i, seg in enumerate(segs):
        for part in seg.parts:
            later = [q[1] for s2 in segs[i + 1:] for q in s2.parts if q[0] == part[0] and q[1] > part[1]]
            if later and part[2] > min(later) - 0.5:
                part[2] = min(later) - 0.5
    return segs


# ------------------------------------------------------------------ main
def main(year: int, sheet: bool) -> None:
    cfg = json.loads((ROOT / "pipeline/config" / f"MN{year}.json").read_text(encoding="utf-8"))
    paper_pdf = ROOT / cfg["paperPdf"]
    survey = json.loads((ROOT / "sources/survey" / f"MN{year}.json").read_text(encoding="utf-8"))
    syllabus = json.loads((ROOT / "data/syllabus/mn-2027.json").read_text(encoding="utf-8"))
    rules = json.loads((ROOT / "data/rules" / f"MN{year}.json").read_text(encoding="utf-8"))
    sol_path = ROOT / "data/solutions" / f"MN{year}.json"
    solutions = {s["questionId"]: s for s in json.loads(sol_path.read_text(encoding="utf-8"))["solutions"]} if sol_path.exists() else {}
    out_dir = ROOT / "public/bank" / f"MN{year}"
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.webp"):
        old.unlink()
    pdf_sha = sha256(paper_pdf)
    problems: list[str] = []
    doc = pymupdf.open(paper_pdf)
    first, last = cfg.get("pages", [1, doc.page_count])
    pages = list(range(first - 1, last))
    layout = cfg["layout"]

    # ----- elements in reading order
    furniture, decor = page_furniture(doc, pages)
    elements: list[El] = []
    hrules: dict[int, list[float]] = {}
    for p in pages:
        if layout == "text":
            els = text_elements(doc, p, cfg, furniture, decor)
            if cfg.get("rowRules"):
                hrules[p] = sorted({d["rect"].y0 for d in doc[p].get_drawings() if d["rect"].height < 2 and d["rect"].width > 200})
                for e in els:
                    if e.kind == "anchor":
                        above = [r for r in hrules[p] if r <= e.y0 + 1]
                        if above:
                            e.sort_y = max(above)
            if cfg["label"].get("excludeLine"):
                # papers whose label is a header line of its own ("Question Number : 13  Question Type : NAT"):
                # the crop starts below it, so nothing needs masking
                # The anchor sorts by the header's top (2015 stem images begin 1 pt inside the header row), and the
                # crop starts 0.5 pt below the header text once build_segments (-2) and the crop padding are applied.
                crop_top_offset = 0.5 + 2 + cfg.get("pad", 4)
                for a in [x for x in els if x.kind == "anchor"]:
                    head_top, head_bottom = a.y0, a.y1
                    a.sort_y, a.y0, a.label_box = head_top, head_bottom + crop_top_offset, None
                    for e in els:
                        if e is not a and e.kind == "content" and head_top - 1 <= e.y0 < a.y0:
                            e.y0 = min(a.y0, e.y1)  # content touching the header row starts below the header
            # a label printed beside the stem's SECOND line: the first line overlaps the label's line → same question.
            # An image or drawing joins the label only when it starts at the label's own row (2020 stem images
            # begin 1 pt above "Q.No."); a tall figure reaching down past a label belongs to the question above.
            anchors_here = sorted((x for x in els if x.kind == "anchor"), key=lambda x: x.y0)
            for a in anchors_here:
                # nothing else above the page's first label: an object reaching across that label's row is its figure
                first_on_page = a is anchors_here[0] and not any(
                    x.kind != "anchor" and not x.text.startswith("<") and x.y1 <= a.y0 for x in els
                )
                for ln in els:
                    if ln.kind == "content" and ln.x0 > cfg["label"]["x"][1] and ln.y0 < a.y0 and ln.y1 > a.y0 - 1 and (
                        not ln.text.startswith("<") or ln.y0 >= a.y0 - 3 or first_on_page
                    ):
                        ln.sort_y = (a.sort_y if a.sort_y is not None else a.y0) + 0.01
        elif layout == "image":
            els = sorted(image_elements(doc, p, cfg), key=lambda e: e.y0)
            k = sum(1 for q in survey["questions"] if int(q["page"]) == p + 1)
            els, issues = select_scan_anchors(els, k, cfg["image"].get("minScore", 5))
            problems.extend(f"page {p + 1}: {x}" for x in issues)
        else:
            els = table_elements(doc, p, cfg)
            k = sum(1 for q in survey["questions"] if int(q["page"]) == p + 1)
            anchors = [e for e in els if e.kind == "anchor"]
            # more tables than questions starting here: the top one continues the previous page's question
            for extra in anchors[: max(0, len(anchors) - k)]:
                extra.kind = "content"
                extra.label_box = None
            if len(anchors) < k:
                problems.append(f"page {p + 1}: found {len(anchors)} question tables, survey has {k}")
        elements.extend(sorted(els, key=lambda e: (e.sort_y if e.sort_y is not None else e.y0, 0 if e.kind == "anchor" else 1, e.x0)))
    for p, boxes in cfg.get("dropBoxes", {}).items():  # manual: ignore an area (e.g. a stray mark)
        elements = [e for e in elements if not (e.page == int(p) - 1 and any(b[1] <= e.y0 <= b[3] for b in boxes))]
    segs = build_segments(elements, cfg, hrules)

    # ----- match located questions to the survey (paper order)
    sq = survey["questions"]
    expected = [(q["section"], int(q["qno"]), q) for q in sq]
    qsegs = [s for s in segs if s.kind == "q"]
    if len(qsegs) != len(expected):
        problems.append(f"located {len(qsegs)} questions, survey has {len(expected)}")
    if layout == "text":
        for i, (seg, (sec, qno, _)) in enumerate(zip(qsegs, expected)):
            if seg.number != qno:
                problems.append(f"question #{i + 1}: label says Q.{seg.number}, expected {sec} Q.{qno} (page {seg.parts[0][0] + 1})")
                break
    else:
        from collections import Counter
        got = Counter(s.parts[0][0] + 1 for s in qsegs)
        want = Counter(int(q["page"]) for q in sq)
        for pnum in sorted(set(got) | set(want)):
            if got[pnum] != want[pnum]:
                problems.append(f"page {pnum}: located {got[pnum]} question starts, survey has {want[pnum]}")

    # statements → groups (survey linked_group, e.g. "Q71-73"); a statement precedes its group's first question
    groups: dict[str, list[tuple]] = {}
    for sec, qno, q in expected:
        g = q.get("linked_group")
        if g:
            groups.setdefault(g, []).append((sec, qno, q))
    seg_for: dict[tuple, Segment] = {}
    for seg, (sec, qno, _) in zip(qsegs, expected):
        seg_for[(sec, qno)] = seg
    stmt_before: dict[int, Segment] = {}
    for i, s in enumerate(segs):
        if s.kind == "stmt" and i + 1 < len(segs) and segs[i + 1].kind == "q":
            stmt_before[id(segs[i + 1])] = s

    # ----- keys (survey image reading) + optional cross-check against the key PDF table
    key_rows = read_key_rows(ROOT / cfg["keyPdf"], cfg) if cfg.get("keyPdf") and cfg.get("keyTable") else {}
    area_names = {a["name"]: s["id"] for s in syllabus["sections"] for a in s["areas"]}
    area_alias = cfg.get("areaAliases", {})
    renders: dict[int, tuple] = {}

    def render_part(p: int, y0: float, y1: float, masks: list) -> tuple[Image.Image, pymupdf.Rect, list]:
        x0, x1 = cfg["cropX"]
        rect = pymupdf.Rect(x0, max(0, y0), x1, min(doc[p].rect.height, y1))
        pix = doc[p].get_pixmap(dpi=cfg["dpi"], clip=rect, alpha=False)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        sc = cfg["dpi"] / 72
        done = []
        for mp, box in masks:
            if mp != p:
                continue
            bx = pymupdf.Rect(box)
            if not bx.intersects(rect):
                continue
            d = [int((bx.x0 - 1 - rect.x0) * sc), int((bx.y0 - 1 - rect.y0) * sc), int((bx.x1 + 1 - rect.x0) * sc) + 1, int((bx.y1 + 1 - rect.y0) * sc) + 1]
            ImageDraw.Draw(img).rectangle(d, fill=(255, 255, 255))
            done.append({"bbox": [round(bx.x0, 2), round(bx.y0, 2), round(bx.x1, 2), round(bx.y1, 2)], "reason": "paper question-number label"})
        return img, rect, done

    questions = []
    pad = cfg.get("pad", 4)
    # padding never reaches into a neighbouring segment: each part's crop stops at the next segment's top and
    # starts below the previous segment's bottom on the same page
    owner = {id(pt): id(sg) for sg in segs for pt in sg.parts}
    all_parts = [(id(sg), pt) for sg in segs for pt in sg.parts]

    def pad_bounds(pt) -> tuple[float, float]:
        sid = owner.get(id(pt))
        if sid is None:
            return -1e9, 1e9
        tops = [q[1] for s2, q in all_parts if s2 != sid and q[0] == pt[0] and q[1] >= pt[2]]
        bots = [q[2] for s2, q in all_parts if s2 != sid and q[0] == pt[0] and q[2] <= pt[1]]
        return (max(bots) + 0.5 if bots else -1e9), (min(tops) - 0.5 if tops else 1e9)
    for idx, (sec, qno, q) in enumerate(expected):
        seg = qsegs[idx] if idx < len(qsegs) else None
        qid = f"MN{year}-{sec}-Q{qno}"
        qtype = {"MCQ-linked": "MCQ", "MCQ-common-data": "MCQ"}.get(q["type"], q["type"])
        parts: list = []
        if seg is not None:
            g = q.get("linked_group")
            if g:
                first_seg = seg_for.get((groups[g][0][0], groups[g][0][1]))
                stmt = stmt_before.get(id(first_seg)) if first_seg else None
                if stmt:
                    parts += [("stmt", pt, []) for pt in stmt.parts]
                elif qno == groups[g][0][1] and q["type"] != "MCQ-linked":
                    problems.append(f"{qid}: shared statement for group {g} not found")
            parts += [("own", pt, seg.masks) for pt in seg.parts]
        override = cfg.get("overrides", {}).get(f"{sec}-{qno}")
        if override:
            parts = [("own", [o["page"] - 1, o["y0"], o["y1"]], []) for o in override]
        snaps, texts = [], []
        c_top, c_bot = cfg.get("contentTop", 0), cfg.get("contentBottom", 10_000)
        parts = [(kind, pt, masks) for kind, pt, masks in parts if min(pt[2] + pad, c_bot) - max(pt[1] - pad, c_top) > pad * 2]
        # reviewed manual corrections for skewed scans, by part number: {"bottom": pt} / {"top": pt} sets that crop
        # edge, {"drop": true} removes a junk part, {"mask": [x0, y0, x1, y1]} replaces the label box. Masks are kept.
        adjust = cfg.get("adjust", {}).get(f"{sec}-{qno}", {})
        parts = [pp for k, pp in enumerate(parts, 1) if not adjust.get(str(k), {}).get("drop")]
        for k, (kind, pt, masks) in enumerate(parts, 1):
            p, y0, y1 = pt
            floor, ceil = pad_bounds(pt)
            lo, hi = c_top, c_bot
            if layout != "text":  # scanned pages: the padding stays inside the page area used for line finding
                ph, ic_ = doc[p].rect.height, cfg["image"]
                lo = max(lo, min(y0, ic_.get("top", 0.04) * ph))
                hi = min(hi, max(y1, ic_.get("pageBottom", {}).get(str(p + 1), ic_.get("bottom", 0.96)) * ph))
            top_, bottom_ = max(y0 - pad, lo, min(floor, y0)), min(y1 + pad, hi, max(ceil, y1))
            adj = adjust.get(str(k), {})
            top_, bottom_ = adj.get("top", top_), adj.get("bottom", bottom_)
            if "mask" in adj:
                masks = [(p, tuple(adj["mask"]))]
            img, rect, done = render_part(p, top_, bottom_, masks)
            name = f"{qid}-{k}.webp"
            quality = cfg.get("webpQuality")
            if quality:  # raster/scanned sources: their pixels are already JPEG-compressed, so high-quality lossy is used
                img.save(out_dir / name, "WEBP", quality=quality, method=6)
            else:  # born-digital pages: lossless, every pixel as rendered from the PDF
                img.save(out_dir / name, "WEBP", lossless=True, method=6)
            snap = {
                "src": f"/bank/MN{year}/{name}", "sourcePdf": cfg["paperPdf"], "page": p + 1,
                "bbox": [round(rect.x0, 2), round(rect.y0, 2), round(rect.x1, 2), round(rect.y1, 2)],
                "dpi": cfg["dpi"], "sha256": pdf_sha, "width": img.width, "height": img.height,
                "encoding": f"webp-q{quality}" if quality else "webp-lossless",
            }
            if done:
                snap["masked"] = done
            snaps.append(snap)
            if kind == "own" and layout == "text":
                texts.append(doc[p].get_text("text", clip=rect))
        if not snaps:
            problems.append(f"{qid}: no snapshot")
        if layout == "text" and texts and not cfg.get("skipStemCheck") and not stem_matches(q.get("stem_start") or "", norm(" ".join(texts))):
            if f"{sec}-{qno}" not in cfg.get("stemCheckExceptions", []):
                problems.append(f"{qid}: crop text does not start with the survey stem {q.get('stem_start')!r}")

        key = parse_key_text(q.get("key_answer"), qtype)
        method = "in-paper-marking" if cfg.get("keyInPaper") else "image-read"
        status = "agent-extracted"
        kr = key_rows.get((sec, qno))
        if kr is not None:
            k2 = parse_key_text(kr, qtype)
            if k2 != key:
                problems.append(f"{qid}: key PDF text {kr!r} disagrees with the survey image reading {q.get('key_answer')!r}")
            else:
                status = "machine-checked"
        if key["kind"] == "mismatch" and qtype == "MCQ" and key.get("raw"):
            key["note"] = (q.get("key_note") or key["note"])[:300]
        if key["kind"] == "missing":
            key["note"] = (q.get("key_note") or key["note"])[:300]

        flags = []
        raw_area = str(q.get("syllabus_area") or "")
        sec_tag = str(q.get("syllabus_section"))
        if sec == "GA" or sec_tag == "GA":
            tag = {"section": "GA", "area": "General Aptitude", "confidence": "high", "status": "auto"}
        elif sec_tag in ("None", "", "OUT") or area_alias.get(raw_area) == "OUT":
            tag = {"section": "OUT", "area": "Not in 2027 syllabus", "confidence": q.get("tag_confidence") or "medium", "status": "auto"}
        else:
            name = area_alias.get(raw_area) or next((n for n in sorted(area_names, key=len, reverse=True) if raw_area.lower().startswith(n.lower())), None)
            if not name:
                problems.append(f"{qid}: survey area {raw_area!r} is not a syllabus area (add an areaAliases entry)")
                name = raw_area
            tag = {"section": area_names.get(name, "OUT"), "area": name, "confidence": q.get("tag_confidence") or "medium", "status": "auto"}
            sol = solutions.get(qid)
            if sol and sol["syllabus"]["area"] != name:
                flags.append("tag-sources-disagree")
                if tag["confidence"] == "high":
                    tag["confidence"] = "medium"
        if q.get("has_figure"):
            flags.append("has-figure")
        if key["kind"] == "mta":
            flags.append("official-key-mta")
        if q.get("key_note") and re.search(r"malformed|mismatch|error|check|review|questionable", str(q.get("key_note")), re.I):
            flags.append("key-needs-review")
        for f in cfg.get("flags", {}).get(f"{sec}-{qno}", []):
            flags.append(f)
        grp = None
        g = q.get("linked_group")
        if g:
            members = [m[1] for m in groups[g]]
            grp = {"kind": "linked" if q["type"] == "MCQ-linked" else "common-data", "id": g, "position": members.index(qno) + 1}
        questions.append({
            "id": qid, "year": year, "section": sec, "paperQno": qno, "type": qtype, "marks": int(q["marks"]),
            "optionsCount": 0 if qtype == "NAT" else int(q.get("options_count") or 4),
            "group": grp, "snapshot": snaps, "figures": [], "text": None, "key": key,
            "keySource": {"file": cfg.get("keyPdf") or cfg["paperPdf"], "page": None, "method": method, "status": status},
            "tags": [tag], "flags": flags, "stemStart": q.get("stem_start"),
        })

    if problems:
        print(f"IMPORT STOPPED for {year} — {len(problems)} problem(s):")
        for pr in problems[:40]:
            print("  ✗", pr)
        if sheet:
            contact_sheet(year, questions, out_dir)
        sys.exit(1)
    paper = {"year": year, "code": "MN", "ruleSetId": rules["id"], "questions": questions}
    out = ROOT / "data/papers" / f"MN{year}.json"
    out.write_text(json.dumps(paper, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(p.stat().st_size for p in out_dir.glob("*.webp"))
    multi = sum(1 for q in questions if len(q["snapshot"]) > 1)
    print(f"{year}: {len(questions)} questions, {sum(len(q['snapshot']) for q in questions)} snapshots ({multi} multi-part), {total // 1024} KB")
    if sheet:
        contact_sheet(year, questions, out_dir)


def read_key_rows(key_pdf: Path, cfg: dict) -> dict:
    """Rows of a tabular key PDF read by word position: {(section, qno): key text}."""
    kt = cfg["keyTable"]
    rows = {}
    doc = pymupdf.open(key_pdf)
    for pg in doc:
        lines: dict[int, list] = {}
        for w in pg.get_text("words"):
            lines.setdefault(round(w[1] / 3), []).append(w)
        for k in sorted(lines):
            ws = [w[4] for w in sorted(lines[k], key=lambda w: w[0])]
            if len(ws) >= kt.get("minWords", 5) and ws[0].isdigit() and ws[kt["typeCol"]] in ("MCQ", "MSQ", "NAT") and ws[kt["sectionCol"]] in ("GA", "MN"):
                rows[(ws[kt["sectionCol"]], int(ws[0]))] = " ".join(ws[kt["keyCol"]:kt.get("keyEnd", -1)])
    return rows


def contact_sheet(year: int, questions: list, out_dir: Path) -> None:
    """Pages of thumbnails (each crop labelled with its id) for visual verification."""
    sheet_dir = ROOT / "pipeline/.cache/sheets"
    sheet_dir.mkdir(parents=True, exist_ok=True)
    for old in sheet_dir.glob(f"MN{year}-*.png"):
        old.unlink()
    W, maxh, items, n = 900, 2400, [], 0
    font = ImageFont.load_default()
    for q in questions:
        for i, s in enumerate(q["snapshot"]):
            im = Image.open(ROOT / "public" / s["src"].lstrip("/")).convert("RGB")
            scale = min(1.0, (W - 20) / im.width)
            im = im.resize((int(im.width * scale), int(im.height * scale)))
            items.append((f"{q['id']} part {i + 1}/{len(q['snapshot'])}  key={json.dumps(q['key'])[:60]}", im))
    page, y = Image.new("RGB", (W, maxh), "white"), 0
    for label, im in items:
        need = im.height + 22
        if y + need > maxh and y > 0:
            page.crop((0, 0, W, y)).save(sheet_dir / f"MN{year}-{n:02d}.png")
            n += 1
            page, y = Image.new("RGB", (W, maxh), "white"), 0
        d = ImageDraw.Draw(page)
        d.rectangle([0, y, W, y + 16], fill=(255, 230, 150))
        d.text((4, y + 2), label, fill=(0, 0, 0), font=font)
        page.paste(im, (10, y + 18))
        d.rectangle([9, y + 17, 10 + im.width, y + 18 + im.height], outline=(200, 0, 0))
        y += need + 6
    if y:
        page.crop((0, 0, W, y)).save(sheet_dir / f"MN{year}-{n:02d}.png")
    print(f"contact sheets: pipeline/.cache/sheets/MN{year}-*.png ({n + 1})")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for y in args:
        main(int(y), "--sheet" in sys.argv)
