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

  it("2026 paper: 65 questions in paper order, every snapshot on disk, keys as published (MTA Q44, OR-key Q50, MSQ Q29)", () => {
    const paper = data.papers["2026"] as { questions: { id: string; paperQno: number; type: string; key: { kind: string }; snapshot: { src: string; masked?: unknown[] }[] }[] };
    expect(paper.questions).toHaveLength(65);
    expect(paper.questions.map((q) => q.paperQno)).toEqual(Array.from({ length: 65 }, (_, i) => i + 1));
    for (const q of paper.questions) {
      expect(q.snapshot.length).toBeGreaterThan(0);
      for (const s of q.snapshot) expect(data.imageExists!(s.src)).toBe(true);
      expect(q.snapshot[0].masked?.length).toBe(1); // only the paper's own "Q.n" label is masked
    }
    const byId = new Map(paper.questions.map((q) => [q.id, q]));
    expect(byId.get("MN2026-MN-Q44")!.key).toEqual({ kind: "mta", raw: "MTA*" });
    expect(byId.get("MN2026-MN-Q50")!.key).toEqual({ kind: "range", alternatives: [{ lo: 3.1, hi: 3.4 }, { lo: 12.6, hi: 12.64 }] });
    expect(byId.get("MN2026-MN-Q29")!.key).toEqual({ kind: "options", values: ["A", "C"] });
    expect(byId.get("MN2026-MN-Q29")!.type).toBe("MSQ");
  });

  it("2026 worked solutions: one per question, each checked against the official key", () => {
    const y = report.years.find((r) => r.year === 2026)!;
    expect(y.solutions).toBe(65);
    const sol = data.solutions["2026"] as { solutions: { keyCheck: string }[] };
    expect(sol.solutions.every((s) => ["agrees", "mta", "ambiguous-key-accepts-both", "disagrees", "key-missing"].includes(s.keyCheck))).toBe(true);
  });
});
