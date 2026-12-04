import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { applyReview, buildReviewFile, REVIEW_FORMAT, ReviewFile } from "@/domain/review";
import { Paper, type Solution, type SolutionFile } from "@/domain/schema";
import { makeQ } from "./helpers";

const topics = {
  areas: new Map([
    ["Mine Ventilation", "5"],
    ["Mine Surveying", "2"],
  ]),
  buckets: new Set(["GA", "OUT"]),
};

const q1 = makeQ({ year: 2014, paperQno: 37 });
const q2 = { ...makeQ({ year: 2014, paperQno: 38 }), text: { stem: "A shaft of 6 m diameter …", options: null, status: "unverified" as const, method: "text-layer" as const } };
const ga = makeQ({ year: 2014, section: "GA", paperQno: 1, tags: [{ section: "GA", area: "General Aptitude", confidence: "high", status: "auto" }] });
const papers: Record<string, Paper> = { "2014": { year: 2014, code: "MN", ruleSetId: "MN2014", questions: [q1, q2, ga] } };
const sol = { questionId: q1.id, status: "draft" } as unknown as Solution;
const solutions: Record<string, SolutionFile> = { "2014": { year: 2014, paper: "MN", label: "x", solutions: [sol] } };
const now = new Date("2026-12-04T10:00:00Z");

function file(decisions: object[]): ReviewFile {
  return ReviewFile.parse({ format: REVIEW_FORMAT, version: 1, exportedAt: now.toISOString(), reviewer: "Dr Expert", decisions });
}

describe("applying an expert's review", () => {
  it("re-tags, marks the solution and text reviewed, and logs every decision without touching the inputs", () => {
    const r = applyReview(
      file([
        { questionId: q1.id, tag: { section: "2", area: "Mine Surveying" }, solution: "expert-reviewed", at: 1 },
        { questionId: q2.id, text: "human-verified", note: "fine", at: 2 },
      ]),
      papers,
      solutions,
      topics,
      now,
    );
    expect(r.errors).toEqual([]);
    expect(r.changed).toEqual({ tags: 1, solutions: 1, texts: 1 });
    const out1 = r.papers["2014"].questions[0];
    expect(out1.tags).toEqual([{ section: "2", area: "Mine Surveying", confidence: "high", status: "reviewed" }]);
    expect(r.solutions["2014"].solutions[0].status).toBe("expert-reviewed");
    expect(r.papers["2014"].questions[1].text?.status).toBe("human-verified");
    expect(r.log[0]).toMatchObject({ questionId: q1.id, reviewer: "Dr Expert", tag: { area: "Mine Surveying", previous: { area: "Mine Ventilation" } } });
    expect(r.log[1]).toMatchObject({ text: "human-verified", note: "fine" });
    // inputs are untouched
    expect(papers["2014"].questions[0].tags[0].area).toBe("Mine Ventilation");
    expect(solutions["2014"].solutions[0].status).toBe("draft");
  });

  it("'needs correction' and notes change no data but are logged", () => {
    const r = applyReview(file([{ questionId: q1.id, solution: "needs-correction", note: "step 3 uses the wrong area", at: 1 }]), papers, solutions, topics, now);
    expect(r.changed).toEqual({ tags: 0, solutions: 0, texts: 0 });
    expect(r.solutions["2014"].solutions[0].status).toBe("draft");
    expect(r.log).toHaveLength(1);
  });

  it("rejects decisions that cannot apply: unknown topic, wrong section, GA re-tag, nothing to verify, unknown question", () => {
    const r = applyReview(
      file([
        { questionId: q1.id, tag: { section: "5", area: "Mine Surveying" }, at: 1 },
        { questionId: q1.id, tag: { section: "9", area: "Rock Music" }, at: 1 },
        { questionId: ga.id, tag: { section: "5", area: "Mine Ventilation" }, at: 1 },
        { questionId: q1.id, text: "human-verified", at: 1 },
        { questionId: q2.id, solution: "expert-reviewed", at: 1 },
        { questionId: "MN2014-MN-Q99", note: "?", at: 1 },
      ]),
      papers,
      solutions,
      topics,
      now,
    );
    expect(r.errors).toHaveLength(6);
    expect(r.log).toEqual([]);
  });

  it("the export file round-trips through the schema; an empty decision is refused", () => {
    const text = buildReviewFile("  ", [{ questionId: q1.id, note: "x", at: 5 }], now);
    expect(ReviewFile.parse(JSON.parse(text))).toMatchObject({ reviewer: "unnamed reviewer", decisions: [{ questionId: q1.id }] });
    expect(() => file([{ questionId: q1.id, at: 1 }])).toThrow();
  });
});

describe("text versions taken from the PDFs", () => {
  for (let year = 2007; year <= 2026; year++) {
    it(`MN${year}: text only on born-digital snapshots, marked unverified, never carrying the masked label`, () => {
      const paper = Paper.parse(JSON.parse(readFileSync(new URL(`../data/papers/MN${year}.json`, import.meta.url), "utf8")));
      for (const q of paper.questions) {
        if (!q.text) continue;
        expect(q.snapshot.every((s) => s.encoding === "webp-lossless"), q.id).toBe(true);
        expect(q.text.method, q.id).toBe("text-layer");
        expect(["unverified", "human-verified"], q.id).toContain(q.text.status);
        expect(q.text.stem.trim().length, q.id).toBeGreaterThan(10);
        // the paper's own label ("Q.37") is masked in the image, so it must not lead the text either
        expect(q.text.stem.startsWith(`Q.${q.paperQno} `), q.id).toBe(false);
      }
    });
  }
});
