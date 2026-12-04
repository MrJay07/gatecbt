import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { Paper, type Question } from "@/domain/schema";
import { buildCustomTest, buildPatternTest, buildYearTest, customTestPool, formatYearList, hasUsableKey } from "@/domain/testBuilder";
import { loadRules, makeQ } from "./helpers";

const ref = loadRules("GATE2027-reference");

function paperFor(year: number, layout: { section: "GA" | "MN"; from: number; to: number; marksSplit: number }[], keyOverrides: Record<number, Question["key"]> = {}): Paper {
  const questions: Question[] = [];
  for (const part of layout)
    for (let n = part.from; n <= part.to; n++)
      questions.push(makeQ({ year, section: part.section, paperQno: n, marks: n <= part.marksSplit ? 1 : 2, key: keyOverrides[n] ?? { kind: "option", value: "A" } }));
  return { year, code: "MN", ruleSetId: `MN${year}`, questions };
}

describe("year paper", () => {
  it("2010 keeps the paper's own order (MN first, GA last), duration and complete status", () => {
    const paper = paperFor(2010, [
      { section: "MN", from: 1, to: 55, marksSplit: 25 },
      { section: "GA", from: 56, to: 65, marksSplit: 60 },
    ]);
    const t = buildYearTest(paper, loadRules("MN2010"), ref);
    expect(t.sections.map((s) => [s.code, s.questionIds.length])).toEqual([["MN", 55], ["GA", 10]]);
    expect(t.sections[0].questionIds[0]).toBe("MN2010-MN-Q1");
    expect(t.durationMinutes).toBe(180);
    expect(t.durationBasis).toBe("year-rule");
    expect(t.complete).toBe(true);
    expect(t.submitLocked).toBe(true);
  });

  it("flags missing keys, missing questions and unstated rules instead of hiding them (2018: no brochure)", () => {
    const paper = paperFor(
      2018,
      [
        { section: "GA", from: 1, to: 10, marksSplit: 5 },
        { section: "MN", from: 1, to: 54, marksSplit: 25 },
      ],
      { 23: { kind: "mta", raw: "MTA" }, 40: { kind: "missing", note: "blank" } },
    );
    const t = buildYearTest(paper, loadRules("MN2018"), ref, { allowEarlySubmit: true });
    expect(t.complete).toBe(false);
    expect(t.submitLocked).toBe(false);
    expect(t.durationBasis).toBe("reference-fallback");
    expect(t.warnings.join(" ")).toMatch(/54 of 55 questions/);
    expect(t.warnings.join(" ")).toMatch(/question\(s\) have no official key/);
    expect(t.warnings.join(" ")).toMatch(/does not state: duration, MCQ negative marking/);
  });

  it("2024 rules come from the brochure, so a full 2024 paper carries no rule warnings", () => {
    const paper = paperFor(2024, [
      { section: "GA", from: 1, to: 10, marksSplit: 5 },
      { section: "MN", from: 11, to: 65, marksSplit: 35 },
    ]);
    const t = buildYearTest(paper, loadRules("MN2024"), ref);
    expect(t.durationBasis).toBe("year-rule");
    expect(t.warnings).toEqual([]);
    expect(t.complete).toBe(true);
  });
});

describe("custom tests (topic / year + topic)", () => {
  const bank: Question[] = [
    ...[2010, 2011].flatMap((year) =>
      [1, 2, 3, 4, 5, 6].map((n) =>
        makeQ({ year, paperQno: n, marks: n % 2 ? 1 : 2, tags: [{ section: n <= 3 ? "5" : "2", area: n <= 3 ? "Mine Ventilation" : "Mine Surveying", confidence: "high", status: "auto" }] }),
      ),
    ),
    makeQ({ year: 2011, paperQno: 52, marks: 2, group: { kind: "linked", id: "L1", position: 1 } }),
    makeQ({ year: 2011, paperQno: 53, marks: 2, group: { kind: "linked", id: "L1", position: 2 } }),
    makeQ({ year: 2011, paperQno: 54, marks: 1, key: { kind: "missing", note: "blank" } }),
    makeQ({ year: 2011, section: "GA", paperQno: 56, marks: 1, tags: [{ section: "GA", area: "General Aptitude", confidence: "high", status: "auto" }] }),
    makeQ({ year: 2007, paperQno: 1, tags: [{ section: "OUT", area: "Not in 2027 syllabus", confidence: "medium", status: "auto" }] }),
  ];

  it("filters by topic and year, is reproducible from the seed, and never includes unscorable keys", () => {
    const a = buildCustomTest(bank, { mode: "year-topic", years: [2010], areas: ["Mine Ventilation"], count: 10, seed: 7, scoring: "own-year" });
    const ids = a.sections.flatMap((s) => s.questionIds);
    expect(ids.sort()).toEqual(["MN2010-MN-Q1", "MN2010-MN-Q2", "MN2010-MN-Q3"]);
    expect(a.warnings[0]).toMatch(/Only 3 matching/);
    const b = buildCustomTest(bank, { mode: "topic", count: 5, seed: 42, scoring: "own-year" });
    const c = buildCustomTest(bank, { mode: "topic", count: 5, seed: 42, scoring: "own-year" });
    expect(b.sections).toEqual(c.sections);
    expect(b.sections.flatMap((s) => s.questionIds)).not.toContain("MN2011-MN-Q54");
    expect(b.submitLocked).toBe(false);
  });

  it("orders GA before MN and 1-mark before 2-mark; pro-rata duration; out-of-syllabus excluded by default", () => {
    const t = buildCustomTest(bank, { mode: "topic", count: 30, seed: 1, scoring: "own-year" });
    expect(t.sections[0].code).toBe("GA");
    const all = t.sections.flatMap((s) => s.questionIds);
    expect(all).not.toContain("MN2007-MN-Q1");
    const marks = t.sections[1].questionIds.map((id) => bank.find((q) => q.id === id)!.marks);
    expect(marks).toEqual([...marks].sort());
    const totalMarks = all.reduce((sum, id) => sum + bank.find((q) => q.id === id)!.marks, 0);
    expect(t.durationMinutes).toBe(Math.round((180 * totalMarks) / 100));
  });

  it("linked pairs travel together", () => {
    for (let seed = 1; seed <= 20; seed++) {
      const ids = buildCustomTest(bank, { mode: "topic", count: 4, seed, scoring: "own-year" }).sections.flatMap((s) => s.questionIds);
      expect(ids.includes("MN2011-MN-Q52")).toBe(ids.includes("MN2011-MN-Q53"));
    }
  });
});

describe("pattern-based practice paper (GATE 2027 reference pattern)", () => {
  const bank: Question[] = [];
  for (const year of [2022, 2023]) {
    for (let n = 1; n <= 10; n++) bank.push(makeQ({ year, section: "GA", paperQno: n, marks: n <= 5 ? 1 : 2, tags: [{ section: "GA", area: "General Aptitude", confidence: "high", status: "auto" }] }));
    for (let n = 11; n <= 65; n++) bank.push(makeQ({ year, section: "MN", paperQno: n, marks: n <= 35 ? 1 : 2 }));
  }
  bank.push(makeQ({ year: 2024, paperQno: 23, marks: 1, key: { kind: "mta", raw: "MTA" } }));

  it("has exactly 5+5 GA and 25+30 MN, 1-mark first, 180 minutes, reference scoring", () => {
    const t = buildPatternTest(bank, ref, 99);
    const byId = new Map(bank.map((q) => [q.id, q]));
    const ga = t.sections.find((s) => s.code === "GA")!.questionIds.map((id) => byId.get(id)!);
    const mn = t.sections.find((s) => s.code === "MN")!.questionIds.map((id) => byId.get(id)!);
    expect([ga.filter((q) => q.marks === 1).length, ga.filter((q) => q.marks === 2).length]).toEqual([5, 5]);
    expect([mn.filter((q) => q.marks === 1).length, mn.filter((q) => q.marks === 2).length]).toEqual([25, 30]);
    expect(mn.map((q) => q.marks)).toEqual([...mn.map((q) => q.marks)].sort());
    expect(t.sections.flatMap((s) => s.questionIds)).not.toContain("MN2024-MN-Q23");
    expect(t).toMatchObject({ durationMinutes: 180, scoring: "reference-2027", submitLocked: true, complete: false, warnings: [] });
    expect(t.title).toMatch(/not an official paper/);
  });

  it("reports a shortfall instead of padding", () => {
    const t = buildPatternTest(bank.slice(0, 30), ref, 5);
    expect(t.warnings.some((w) => /only \d+ of 30 2-mark/.test(w))).toBe(true);
  });
});

describe("custom tests: what may be drawn", () => {
  const vent = [{ section: "5", area: "Mine Ventilation", confidence: "high" as const, status: "auto" as const }];
  const bank: Question[] = [
    makeQ({ year: 2012, paperQno: 1, tags: vent }),
    makeQ({ year: 2012, paperQno: 2, tags: vent, key: { kind: "mta", raw: "MTA" } }),
    // a common-data set whose second member has no key: the whole set is left out
    makeQ({ year: 2012, paperQno: 50, marks: 2, tags: vent, group: { kind: "common-data", id: "C1", position: 1 } }),
    makeQ({ year: 2012, paperQno: 51, marks: 2, tags: vent, group: { kind: "common-data", id: "C1", position: 2 }, key: { kind: "missing", note: "blank" } }),
    // a linked pair: one member on topic pulls in the whole pair
    makeQ({ year: 2012, paperQno: 52, marks: 2, tags: vent, group: { kind: "linked", id: "L1", position: 1 } }),
    makeQ({ year: 2012, paperQno: 53, marks: 2, tags: vent, group: { kind: "linked", id: "L1", position: 2 } }),
    makeQ({ year: 2018, paperQno: 1, tags: vent }),
    makeQ({ year: 2007, paperQno: 9, tags: [{ section: "OUT", area: "Not in 2027 syllabus", confidence: "medium", status: "auto" }] }),
  ];

  it("leaves out marks-to-all keys and any set with an unusable member", () => {
    const pool = customTestPool(bank, { areas: ["Mine Ventilation"] });
    const ids = pool.flat().map((q) => q.id);
    expect(ids).not.toContain("MN2012-MN-Q2");
    expect(ids).not.toContain("MN2012-MN-Q50");
    expect(ids).not.toContain("MN2012-MN-Q51");
    expect(pool.find((u) => u[0].id === "MN2012-MN-Q52")?.map((q) => q.id)).toEqual(["MN2012-MN-Q52", "MN2012-MN-Q53"]);
    expect(hasUsableKey({ key: { kind: "mta" } } as Question)).toBe(false);
  });

  it("includes out-of-syllabus questions only when chosen", () => {
    expect(customTestPool(bank, {}).flat().map((q) => q.id)).not.toContain("MN2007-MN-Q9");
    expect(customTestPool(bank, { areas: ["OUT"] }).flat().map((q) => q.id)).toEqual(["MN2007-MN-Q9"]);
  });

  it("records its filters, notes unverified rules of a chosen year and the unreviewed tags", () => {
    const t = buildCustomTest(bank, { mode: "topic", areas: ["Mine Ventilation"], count: 10, seed: 3, scoring: "own-year", yearsWithFallbackRules: [2018] });
    expect(t.filters).toEqual({ years: [], areas: ["Mine Ventilation"], includeOutOfSyllabus: false });
    expect(t.warnings.join(" ")).toMatch(/GATE 2018 paper does not state some marking rules/);
    expect(t.warnings.join(" ")).toMatch(/assigned automatically/);
    const ref2027 = buildCustomTest(bank, { mode: "topic", areas: ["Mine Ventilation"], count: 10, seed: 3, scoring: "reference-2027", yearsWithFallbackRules: [2018] });
    expect(ref2027.warnings.join(" ")).not.toMatch(/2018/);
    expect(buildCustomTest(bank, { mode: "topic", count: 5, seed: 1, scoring: "own-year", durationMinutes: 42 })).toMatchObject({ durationMinutes: 42, durationBasis: "custom" });
  });

  it("formats year lists compactly", () => {
    expect(formatYearList([2007, 2008, 2009, 2011, 2013, 2014])).toBe("2007–2009, 2011, 2013, 2014");
    expect(formatYearList([2026])).toBe("2026");
  });
});

describe("custom and pattern tests on the real bank (2007–2026)", () => {
  const bank: Question[] = [];
  for (let y = 2007; y <= 2026; y++) bank.push(...Paper.parse(JSON.parse(readFileSync(new URL(`../data/papers/MN${y}.json`, import.meta.url), "utf8"))).questions);
  const byId = new Map(bank.map((q) => [q.id, q]));

  it("never splits a Common Data or Linked Answer set, in any topic", () => {
    const areas = [...new Set(bank.map((q) => q.tags[0].area))];
    for (const area of areas) {
      for (const unit of customTestPool(bank, { areas: [area], includeOutOfSyllabus: true })) {
        const g = unit[0].group;
        if (!g) expect(unit).toHaveLength(1);
        else {
          const all = bank.filter((q) => q.year === unit[0].year && q.group?.id === g.id);
          expect(unit.map((q) => q.id)).toEqual(all.sort((a, b) => a.group!.position - b.group!.position).map((q) => q.id));
        }
        for (const q of unit) expect(hasUsableKey(q)).toBe(true);
      }
    }
  });

  it("a full-bank topic test can draw every question with a usable key except the excluded sets", () => {
    const usable = bank.filter((q) => hasUsableKey(q) && q.tags[0].section !== "OUT");
    const pool = customTestPool(bank, {}).flat();
    // only whole sets with an unusable member are lost (the two 2012 linked pairs are marks to all, so already unusable)
    expect(pool.length).toBe(usable.length);
  });

  it("fills the GATE 2027 pattern exactly from the real bank, with no linked pairs and no unusable keys", () => {
    for (const seed of [1, 2, 3]) {
      const t = buildPatternTest(bank, ref, seed);
      expect(t.warnings).toEqual([]);
      const ids = t.sections.flatMap((s) => s.questionIds);
      expect(ids).toHaveLength(65);
      expect(new Set(ids).size).toBe(65);
      const qs = ids.map((id) => byId.get(id)!);
      expect(qs.reduce((n, q) => n + q.marks, 0)).toBe(100);
      expect(qs.every((q) => hasUsableKey(q) && q.group?.kind !== "linked" && q.tags[0].section !== "OUT")).toBe(true);
    }
  });
});
