"""
Merge the solver pass (and, when present, the review pass) for a year into data/solutions/MN<year>.json.

1. Reads the solver output  pipeline/.cache/solve/out/MN<year>.part*.json  (written without access to the key).
2. Compares every answer with the official key by script ("agrees" / "disagrees" / ...).
3. Writes the review queue   pipeline/.cache/solve/review/MN<year>.queue.json:
     every disagreement, marks-to-all, missing or mismatched key, key with two readings,
     solver answer with two readings, medium/low-confidence answer, solver note,
     plus a fixed 10% sample of the agreements (seeded by year).
4. Applies review verdicts from  pipeline/.cache/solve/review/MN<year>.review.json  if present.
5. With --write: writes every RESOLVED solution to data/solutions/MN<year>.json.
   Without a verdict only agreements and missing keys (with an automatic note) are resolved.

Usage: python -P pipeline/solve/merge_solutions.py 2025 [--write]
"""
import json
import re
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "pipeline" / ".cache" / "solve"
LABEL = "Worked solution — unofficial (AI-prepared)"
SCHEMA_FIELDS = ["questionId", "year", "paperQno", "section", "type", "marks", "syllabus", "concept", "steps", "optionAnalysis", "answer", "commonMistakes", "concepts"]
VERDICTS = {"confirmed", "corrected", "key-disagreement", "ambiguous", "mta", "key-missing"}
# Questions whose official key the solvers could see in their style reference (docs/solution-samples.md uses
# GATE 2020 MN Q.33 as its worked example of a key disagreement), so they are not "solved without the key".
KEY_SHOWN_IN_STYLE_REFERENCE = {"MN2020-MN-Q33"}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def fmt_num(v: float) -> str:
    return str(int(v)) if float(v).is_integer() else repr(float(v))


def key_text(q: dict, survey: dict) -> str:
    raw = survey.get((q["section"], q["paperQno"]))
    k = q["key"]
    if raw and k["kind"] == "range":
        # use the survey's wording (it keeps the printed decimals) only if it is well-formed and says what the key data says
        m = re.fullmatch(r"\s*(-?[\d.]+) to (-?[\d.]+)((?:\s+(?:OR|or)\s+-?[\d.]+ to -?[\d.]+)*)\s*", str(raw))
        nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", str(raw))]
        want = [v for a in k["alternatives"] for v in (a["lo"], a["hi"])]
        if m and len(nums) == len(want) and all(abs(a - b) < 1e-9 for a, b in zip(nums, want)):
            return str(raw).strip()
        raw = None
    if raw:
        return str(raw)
    if k["kind"] == "option":
        return k["value"]
    if k["kind"] == "options":
        return ";".join(k["values"])
    if k["kind"] == "range":
        return " OR ".join(f"{fmt_num(a['lo'])} to {fmt_num(a['hi'])}" for a in k["alternatives"])
    if k["kind"] == "mta":
        return k["raw"]
    if k["kind"] == "mismatch":
        return k["raw"]
    return "(blank)"


def answer_values(ans: dict) -> list:
    """Every concrete answer the solution gives: ('opt', 'B'), ('opts', ('A','C')) or ('num', value, display)."""
    if ans["kind"] == "option":
        return [("opt", ans["value"])]
    if ans["kind"] == "options":
        return [("opts", tuple(sorted(ans["values"])))]
    if ans["kind"] == "number":
        return [("num", ans["value"], ans.get("display"))]
    out = []
    for it in ans["items"]:
        out += answer_values(it)
    return out


def matches(v: tuple, q: dict) -> bool:
    k = q["key"]
    if k["kind"] == "option":
        return (v[0] == "opt" and v[1] == k["value"]) or (v[0] == "opts" and v[1] == (k["value"],))
    if k["kind"] == "options":
        if q["type"] == "MSQ":
            return v[0] == "opts" and v[1] == tuple(sorted(k["values"]))
        return v[0] == "opt" and v[1] in k["values"]
    if k["kind"] == "range":
        if v[0] != "num":
            return False
        candidates = [v[1]]
        try:
            candidates.append(float(v[2]))
        except (TypeError, ValueError):
            pass
        return any(a["lo"] - 1e-9 <= c <= a["hi"] + 1e-9 for c in candidates for a in k["alternatives"])
    return False


def auto_check(sol: dict, q: dict) -> tuple[str, str | None, list[str]]:
    """keyCheck, an automatic keyNote where one can be written without judgement, and review reasons."""
    k = q["key"]
    reasons = []
    if k["kind"] == "mta":
        return "mta", None, ["official key is marks-to-all"]
    if k["kind"] == "missing":
        return "key-missing", f"No official key was published for this question ({k['note']}), so it is not scored. This solution could not be checked against a key.", ["no official key"]
    if k["kind"] == "mismatch":
        return (
            "key-missing",
            f"The official key gives \"{k['raw']}\", which matches none of the printed options ({k['note']}), so the question is not scored. This solution could not be checked against a usable key.",
            ["official key matches no option"],
        )
    vals = answer_values(sol["answer"])
    hits = [v for v in vals if matches(v, q)]
    two_key_readings = (k["kind"] == "range" and len(k["alternatives"]) > 1) or (k["kind"] == "options" and q["type"] == "MCQ")
    if sol["answer"]["kind"] == "alternatives":
        reasons.append("solver gives two readings")
        return ("ambiguous-key-accepts-both" if hits else "disagrees"), None, reasons
    if not hits:
        return "disagrees", None, ["answer differs from the official key"]
    if two_key_readings:
        return "ambiguous-key-accepts-both", None, ["official key accepts two readings"]
    return "agrees", None, reasons


def main() -> None:
    year = int(sys.argv[1])
    write = "--write" in sys.argv
    paper = load(ROOT / "data" / "papers" / f"MN{year}.json")
    questions = {q["id"]: q for q in paper["questions"]}
    survey_path = ROOT / "sources" / "survey" / f"MN{year}.json"
    survey = {}
    if survey_path.exists():
        survey = {(q.get("section"), q.get("qno")): q.get("key_answer") for q in load(survey_path).get("questions", [])}

    solved: dict[str, dict] = {}
    problems: list[str] = []
    for part in sorted((CACHE / "out").glob(f"MN{year}.part*.json")):
        for s in load(part):
            qid = s.get("questionId")
            if qid not in questions:
                problems.append(f"{part.name}: unknown question {qid}")
                continue
            if qid in solved:
                problems.append(f"{part.name}: duplicate {qid}")
            missing = [f for f in SCHEMA_FIELDS if f not in s]
            if missing:
                problems.append(f"{qid}: missing fields {missing}")
                continue
            q = questions[qid]
            for f in ("section", "paperQno", "type", "marks", "year"):
                if s[f] != (q[f] if f != "year" else year):
                    problems.append(f"{qid}: {f} is {s[f]!r}, paper says {q[f] if f != 'year' else year!r}")
            solved[qid] = s
    unsolved = [qid for qid in questions if qid not in solved]

    review_path = CACHE / "review" / f"MN{year}.review.json"
    verdicts = {r["questionId"]: r for r in load(review_path)} if review_path.exists() else {}
    for qid, r in verdicts.items():
        if r.get("verdict") not in VERDICTS:
            problems.append(f"review {qid}: unknown verdict {r.get('verdict')!r}")

    rng = random.Random(year)
    queue, out, unresolved, counts = [], [], [], {}
    for qid, q in questions.items():
        if qid not in solved:
            continue
        s = solved[qid]
        check, note, reasons = auto_check(s, q)
        if s.get("confidence") in ("medium", "low"):
            reasons.append(f"solver confidence {s['confidence']}")
        if s.get("solverNote"):
            reasons.append("solver note")
        sampled = not reasons and check == "agrees" and rng.random() < 0.10
        if reasons or sampled:
            queue.append(
                {
                    "questionId": qid,
                    "reasons": reasons or ["random 10% sample of agreements"],
                    "autoKeyCheck": check,
                    "officialKey": key_text(q, survey),
                    "solverAnswer": s["answer"],
                    "solverConfidence": s.get("confidence"),
                    "solverNote": s.get("solverNote"),
                }
            )
        sol = {f: s[f] for f in SCHEMA_FIELDS}
        verification = {
            "numericScript": bool(s.get("verification", {}).get("numericScript")),
            "script": s.get("verification", {}).get("script"),
            "secondPass": None,
            "keySeenBeforeSolving": qid in KEY_SHOWN_IN_STYLE_REFERENCE,
        }
        r = verdicts.get(qid)
        if r:
            v = r["verdict"]
            fixed = r.get("solution")
            if fixed:
                # the reviewer (who has seen the key) replaced the solution, in whole or in part
                for f in SCHEMA_FIELDS:
                    if f in fixed:
                        sol[f] = fixed[f]
                if "verification" in fixed:
                    verification["numericScript"] = bool(fixed["verification"].get("numericScript"))
                    verification["script"] = fixed["verification"].get("script")
                verification["keySeenBeforeSolving"] = True
                verification["secondPass"] = "differs"
            else:
                verification["secondPass"] = "agrees"
            if v == "corrected" and not fixed:
                problems.append(f"{qid}: verdict corrected without a replacement solution")
            auto, auto_note, _ = auto_check(sol, q)
            check = {"confirmed": auto, "corrected": auto, "key-disagreement": "disagrees", "ambiguous": "ambiguous-key-accepts-both", "mta": "mta", "key-missing": "key-missing"}[v]
            note = r.get("keyNote") or auto_note
            if v in ("confirmed", "corrected") and auto == "disagrees":
                problems.append(f"{qid}: verdict {v} but the answer still differs from the key; use key-disagreement with a note")
            if v == "key-disagreement" and auto == "agrees":
                problems.append(f"{qid}: verdict key-disagreement but the answer matches the key")
            if v in ("confirmed", "corrected") and auto in ("mta", "ambiguous-key-accepts-both") and not r.get("keyNote"):
                problems.append(f"{qid}: {auto} needs a keyNote from the reviewer")
        elif check not in ("agrees", "key-missing"):
            # disagreements, two readings and marks-to-all need a reviewer's verdict and note before publishing
            unresolved.append(qid)
            continue
        if check != "agrees" and not note:
            problems.append(f"{qid}: keyCheck {check} without a keyNote")
            unresolved.append(qid)
            continue
        counts[check] = counts.get(check, 0) + 1
        out.append({**sol, "officialKey": key_text(q, survey), "keyCheck": check, "keyNote": note if check != "agrees" else None, "verification": verification, "author": "AI-prepared", "status": "draft"})

    (CACHE / "review").mkdir(parents=True, exist_ok=True)
    (CACHE / "review" / f"MN{year}.queue.json").write_text(json.dumps(queue, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"MN{year}: {len(solved)}/{len(questions)} solved; {len(queue)} queued for review; {len(verdicts)} verdicts; {len(out)} resolved; {len(unresolved)} unresolved")
    print(f"  key checks of resolved: {counts}")
    if unsolved:
        print(f"  not solved yet: {', '.join(unsolved)}")
    if unresolved:
        print(f"  unresolved (need a review verdict): {', '.join(unresolved)}")
    for p in problems:
        print(f"  PROBLEM: {p}")
    if write:
        if problems:
            sys.exit("not written: fix the problems above first")
        order = {qid: i for i, qid in enumerate(questions)}
        out.sort(key=lambda s: order[s["questionId"]])
        dest = ROOT / "data" / "solutions" / f"MN{year}.json"
        dest.write_text(json.dumps({"year": year, "paper": "MN", "label": LABEL, "solutions": out}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  wrote {len(out)} solutions -> {dest}")


if __name__ == "__main__":
    main()
