"""
Apply the official GATE information-brochure rules (sources/rules-research/rules_2015_2026.json)
to data/rules/MN<year>.json. Approved by the project owner on 2026-12-04 (decision D1).

Policy:
  * A rule the year's own question paper states is kept, with the paper as its source; the brochure is
    noted as agreeing. Exception (owner's decision): 2017 prints -0.33 / -0.66 per question, but its
    brochure states 1/3 and 2/3. The brochure values are used and the printed values are kept in a note.
  * A rule the paper does not state is filled from the brochure, citing the URL, archive copy,
    page and verbatim quote. Quotes were checked by script against the downloaded brochure text,
    so they are marked "machine-checked".
  * Rules no brochure states stay null and fall back to the GATE 2027 reference, labelled in the app:
    "marked for review evaluated" and "submit locked".
  * 2018: brochure not recoverable; nothing changes except an explanatory note.

Usage: python -P pipeline/apply_brochure_rules.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESEARCH = ROOT / "sources/rules-research/rules_2015_2026.json"
APPLIED_ON = "2026-12-04"
PENDING_NOTE_PREFIX = "The supplied paper PDF has no instructions page"


def brochure_source(entry: dict, quote: str | None, location: str | None) -> dict:
    s = entry["sources"][0]
    ref = f"{s['title']} — {s['url']}"
    if s.get("archived_url"):
        ref += f" (archived: {s['archived_url']})"
    if location:
        ref += f"; {location}"
    return {"kind": "brochure", "ref": ref, "quote": quote, "status": "machine-checked"}


def main() -> None:
    research = {e["year"]: e for e in json.loads(RESEARCH.read_text(encoding="utf-8"))}
    for year, e in sorted(research.items()):
        path = ROOT / "data/rules" / f"MN{year}.json"
        rule = json.loads(path.read_text(encoding="utf-8"))
        if rule.get("status") == "brochure-confirmed" or any("brochure could be recovered" in n for n in rule.get("notes", [])):
            print(f"{year}: already applied, skipped")
            continue
        notes = [n for n in rule.get("notes", []) if not n.startswith(PENDING_NOTE_PREFIX) and "stored exactly as printed" not in n]
        changed: list[str] = []

        if e.get("confidence") == "low" or e.get("duration_minutes") is None:
            notes.append(
                f"No official {year} brochure could be recovered (official link dead, no archived copy). "
                "Rules the paper does not state use the GATE 2027 reference values and are labelled unverified for this year."
            )
            rule["notes"] = notes
            path.write_text(json.dumps(rule, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"{year}: unchanged (no official brochure)")
            continue

        nm = e["negative_marking"]
        neg_loc = nm.get("location")

        # duration
        if rule["durationMinutes"]["value"] is None:
            rule["durationMinutes"] = {"value": e["duration_minutes"], "source": brochure_source(e, e.get("duration_quote"), e.get("duration_location"))}
            changed.append("duration")
        elif rule["durationMinutes"]["value"] == e["duration_minutes"]:
            notes.append(f"The {year} brochure confirms the {e['duration_minutes']}-minute duration stated in the paper.")

        # MCQ penalties
        brochure_mcq = {"1": nm["mcq_1mark"], "2": nm["mcq_2mark"]}
        cur = rule["marking"]["MCQ"]["negative"]
        if cur is None:
            rule["marking"]["MCQ"] = {"negative": brochure_mcq, "source": brochure_source(e, nm.get("quote"), neg_loc)}
            changed.append("MCQ penalty")
        elif cur != brochure_mcq:
            notes.append(
                f"The {year} paper prints the MCQ penalties as -{cur['1']} / -{cur['2']} beside each question; "
                f"the official brochure states {brochure_mcq['1']} and {brochure_mcq['2']}. The brochure values are used (owner's decision, {APPLIED_ON})."
            )
            rule["marking"]["MCQ"] = {"negative": brochure_mcq, "source": brochure_source(e, nm.get("quote"), neg_loc)}
            changed.append("MCQ penalty (brochure over printed values)")
        else:
            notes.append(f"The {year} brochure confirms the MCQ penalties stated in the paper.")

        # NAT
        if nm.get("nat") == "none":
            if rule["marking"]["NAT"]["negative"] is None:
                rule["marking"]["NAT"] = {"negative": "0", "source": brochure_source(e, nm.get("quote"), neg_loc)}
                changed.append("NAT marking")

        # MSQ
        pc = e.get("msq_partial_credit") or {}
        if nm.get("msq") == "none":
            if rule["marking"]["MSQ"]["negative"] is None:
                rule["marking"]["MSQ"] = {
                    "negative": "0",
                    "partialCredit": False if pc.get("value", "").startswith("none") else None,
                    "source": brochure_source(e, " ... ".join(q for q in (nm.get("quote"), pc.get("quote")) if q), neg_loc),
                }
                changed.append("MSQ marking")
        elif nm.get("msq_note"):
            notes.append(f"MSQ: {nm['msq_note']} (brochure).")

        notes.append(f"Rules confirmed from the official GATE {year} information brochure ({e['organising_institute']}); applied with the owner's approval on {APPLIED_ON}.")
        rule["notes"] = notes
        rule["references"] = [
            {"title": s["title"], "url": s["url"], "archivedUrl": s.get("archived_url"), "accessed": s.get("accessed", APPLIED_ON)} for s in e["sources"]
        ]
        types = set(e.get("question_types") or [])
        complete = rule["durationMinutes"]["value"] and rule["marking"]["MCQ"]["negative"] and rule["marking"]["NAT"]["negative"] is not None and (
            "MSQ" not in types or rule["marking"]["MSQ"]["negative"] is not None
        )
        if complete and rule["status"] in ("unstated", "partial"):
            rule["status"] = "brochure-confirmed"
        path.write_text(json.dumps(rule, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{year}: {rule['status']}; filled from brochure: {', '.join(changed) or 'nothing (paper already stated all)'}")


if __name__ == "__main__":
    main()
