import { describe, expect, it } from "vitest";
import { loadDataSet } from "../scripts/validate";
import { validateAll } from "@/domain/validate";

describe("committed data files", () => {
  const data = loadDataSet();
  const report = validateAll(data);

  it("have no validation errors", () => {
    expect(report.findings.filter((f) => f.level === "error")).toEqual([]);
  });

  it("include a rule set for every year 2007–2026 plus the 2027 reference", () => {
    const ids = Object.keys(data.rules).sort();
    for (let y = 2007; y <= 2026; y++) expect(ids).toContain(`MN${y}`);
    expect(ids).toContain("GATE2027-reference");
  });

  it("record the paper-stated totals (85/150 in 2007–08, 60/100 in 2009, 65/100 afterwards)", () => {
    const totals = (y: number) => (data.rules[`MN${y}`] as { totals: { questions: number; marks: number } }).totals;
    expect(totals(2007)).toMatchObject({ questions: 85, marks: 150 });
    expect(totals(2009)).toMatchObject({ questions: 60, marks: 100 });
    expect(totals(2026)).toMatchObject({ questions: 65, marks: 100 });
  });

  it("2026 worked solutions: one per question, each checked against the official key", () => {
    const y = report.years.find((r) => r.year === 2026)!;
    expect(y.solutions).toBe(65);
    const sol = data.solutions["2026"] as { solutions: { keyCheck: string }[] };
    expect(sol.solutions.every((s) => ["agrees", "mta", "ambiguous-key-accepts-both", "disagrees", "key-missing"].includes(s.keyCheck))).toBe(true);
  });
});
