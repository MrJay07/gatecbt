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

  type Snap = { src: string; page: number; bbox: number[]; encoding?: string; masked?: { bbox: number[] }[] };
  type Q = { id: string; section: string; paperQno: number; group: { kind: string; id: string } | null; snapshot: Snap[] };
  const years = Array.from({ length: 20 }, (_, i) => 2007 + i);

  it.each(years)("%i paper: every question imported once, with its snapshots on disk", (y) => {
    const paper = data.papers[String(y)] as { questions: Q[] };
    const totals = (data.rules[`MN${y}`] as { totals: { questions: number } }).totals;
    expect(paper.questions).toHaveLength(totals.questions);
    expect(new Set(paper.questions.map((q) => q.id)).size).toBe(paper.questions.length);
    for (const q of paper.questions) {
      expect(q.snapshot.length).toBeGreaterThan(0);
      for (const s of q.snapshot) expect(data.imageExists!(s.src)).toBe(true);
    }
  });

  it.each(years)("%i paper: the only area painted white is the paper's own question label", (y) => {
    const paper = data.papers[String(y)] as { questions: Q[] };
    // 2015 and 2017 print the label on a header line that is left out of the crop, so nothing is masked there.
    // In 2020 a label stranded at the foot of a page (its question starts on the next page) is in no crop at all.
    const expected = y === 2015 || y === 2017 ? [0] : y === 2020 ? [0, 1] : [1];
    for (const q of paper.questions) expect(expected).toContain(q.snapshot.reduce((n, s) => n + (s.masked?.length ?? 0), 0));
    if (y === 2020) expect(paper.questions.filter((q) => !q.snapshot.some((s) => s.masked?.length)).length).toBe(8);
  });

  it.each(years)("%i paper: no crop runs into another question (label boxes and neighbouring crops)", (y) => {
    const paper = data.papers[String(y)] as { questions: Q[] };
    const labels = paper.questions.flatMap((q) => q.snapshot.flatMap((s) => (s.masked ?? []).map((m) => ({ id: q.id, page: s.page, mid: (m.bbox[1] + m.bbox[3]) / 2 }))));
    const parts = paper.questions.flatMap((q) =>
      q.snapshot.map((s, i) => ({ id: q.id, page: s.page, y0: s.bbox[1], y1: s.bbox[3], shared: q.group && i === 0 && q.snapshot.length > 1 ? q.group.id : null })),
    );
    for (const p of parts) {
      const foreign = labels.filter((l) => l.id !== p.id && l.page === p.page && l.mid > p.y0 && l.mid < p.y1);
      expect(foreign.map((l) => `${p.id} shows the label of ${l.id}`)).toEqual([]);
    }
    const overlaps: string[] = [];
    for (let a = 0; a < parts.length; a++)
      for (let b = a + 1; b < parts.length; b++) {
        const A = parts[a], B = parts[b];
        if (A.id === B.id || A.page !== B.page || (A.shared && A.shared === B.shared)) continue;
        if (Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0) > 6) overlaps.push(`${A.id} / ${B.id}`);
      }
    expect(overlaps).toEqual([]);
  });

  it("scanned and raster papers use lossy WebP; born-digital papers stay lossless", () => {
    const lossy = new Set([2007, 2008, 2009, 2010, 2015, 2017, 2019, 2020, 2021]);
    for (const y of years) {
      const paper = data.papers[String(y)] as { questions: Q[] };
      const enc = new Set(paper.questions.flatMap((q) => q.snapshot.map((s) => s.encoding)));
      expect([...enc]).toEqual([lossy.has(y) ? "webp-q92" : "webp-lossless"]);
    }
  });

  it("linked-answer and common-data groups (2007–2013) share one statement snapshot across their members", () => {
    for (const y of [2007, 2008, 2009, 2010, 2011, 2012, 2013]) {
      const paper = data.papers[String(y)] as { questions: Q[] };
      const groups = new Map<string, Q[]>();
      for (const q of paper.questions) if (q.group) groups.set(q.group.id, [...(groups.get(q.group.id) ?? []), q]);
      expect(groups.size).toBeGreaterThan(0);
      for (const members of groups.values()) {
        expect(members.length).toBeGreaterThanOrEqual(2);
        // Each member carries its own copy of the shared statement: same page, same crop box.
        const first = members.map((m) => JSON.stringify([m.snapshot[0].page, m.snapshot[0].bbox]));
        expect(new Set(first).size).toBe(1);
        for (const m of members) expect(m.snapshot.length).toBeGreaterThanOrEqual(2);
      }
    }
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
