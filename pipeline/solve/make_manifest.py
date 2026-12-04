"""
Writes the solver's view of one year's paper: pipeline/.cache/solve/MN<year>.questions.json.

It lists, per question, only what is needed to solve it from the original snapshot:
id, section, the paper's own number, type, marks, option count, Common Data / Linked Answer group,
the snapshot image paths and a topic hint. It deliberately contains NO answer key, so a solver
working from it solves independently of the key (docs/PLAN.md, section 7a).

Usage: python -P pipeline/solve/make_manifest.py 2025 [2024 ...]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "pipeline" / ".cache" / "solve"


def survey_hints(year: int) -> dict:
    """GA sub-area hints from the survey (Verbal / Quantitative / Analytical / Spatial). Key fields are not read."""
    path = ROOT / "sources" / "survey" / f"MN{year}.json"
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return {(q.get("section"), q.get("qno")): q.get("syllabus_area") for q in data.get("questions", [])}


def manifest(year: int) -> dict:
    paper = json.loads((ROOT / "data" / "papers" / f"MN{year}.json").read_text(encoding="utf-8"))
    hints = survey_hints(year)
    groups: dict[str, list[str]] = {}
    for q in paper["questions"]:
        if q.get("group"):
            groups.setdefault(q["group"]["id"], []).append(q["id"])
    questions = []
    for q in paper["questions"]:
        tag = q["tags"][0]
        hint = {"section": tag["section"], "area": tag["area"]}
        if tag["section"] == "GA" and hints.get(("GA", q["paperQno"])):
            hint["gaArea"] = hints[("GA", q["paperQno"])]
        g = q.get("group")
        questions.append(
            {
                "questionId": q["id"],
                "year": q["year"],
                "section": q["section"],
                "paperQno": q["paperQno"],
                "type": q["type"],
                "marks": q["marks"],
                "optionsCount": q.get("optionsCount", 4),
                "group": None
                if not g
                else {"kind": g["kind"], "position": g["position"], "members": sorted(groups[g["id"]], key=lambda i: int(i.split("-Q")[1]))},
                "images": [str(ROOT / "public" / s["src"].lstrip("/")) for s in q["snapshot"]],
                "topicHint": hint,
            }
        )
    return {"year": year, "note": "Solver input. Contains no answer key by design.", "questions": questions}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for arg in sys.argv[1:]:
        year = int(arg)
        m = manifest(year)
        path = OUT / f"MN{year}.questions.json"
        path.write_text(json.dumps(m, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"MN{year}: {len(m['questions'])} questions -> {path}")


if __name__ == "__main__":
    main()
