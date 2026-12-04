import { existsSync, readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { Paper, type Question, type Solution, SolutionFile } from "@/domain/schema";
import { renderMarkdown, renderSolutionFile } from "../scripts/renderSolutions";

const read = (p: string) => JSON.parse(readFileSync(new URL(`../${p}`, import.meta.url), "utf8"));
const years = Array.from({ length: 20 }, (_, i) => 2007 + i).filter((y) => existsSync(new URL(`../data/solutions/MN${y}.json`, import.meta.url)));

/** Does a solution's answer match the official key? (the same rule as pipeline/solve/merge_solutions.py) */
function matchesKey(a: Solution["answer"], q: Question): boolean {
  const k = q.key;
  if (a.kind === "alternatives") return a.items.some((i) => matchesKey(i, q));
  if (k.kind === "option") return a.kind === "option" ? a.value === k.value : a.kind === "options" && a.values.length === 1 && a.values[0] === k.value;
  if (k.kind === "options") {
    if (q.type === "MSQ") return a.kind === "options" && [...a.values].sort().join() === [...k.values].sort().join();
    return a.kind === "option" && k.values.includes(a.value);
  }
  if (k.kind === "range" && a.kind === "number") {
    const vals = [a.value, Number(a.display)].filter((v) => Number.isFinite(v));
    return vals.some((v) => k.alternatives.some((r) => v >= r.lo - 1e-9 && v <= r.hi + 1e-9));
  }
  return false;
}

describe("worked solutions", () => {
  it("there are solution files to check", () => {
    expect(years.length).toBeGreaterThan(0);
  });

  for (const year of years) {
    describe(`MN${year}`, () => {
      const file = SolutionFile.parse(read(`data/solutions/MN${year}.json`));
      const paper = Paper.parse(read(`data/papers/MN${year}.json`));
      const byId = new Map(paper.questions.map((q) => [q.id, q]));

      it("every solution belongs to a question of the paper and copies its type and marks", () => {
        for (const s of file.solutions) {
          const q = byId.get(s.questionId);
          expect(q, s.questionId).toBeDefined();
          expect([s.type, s.marks, s.section, s.paperQno], s.questionId).toEqual([q!.type, q!.marks, q!.section, q!.paperQno]);
        }
      });

      it("the key check is honest: 'agrees' matches the official key and 'disagrees' does not", () => {
        for (const s of file.solutions) {
          const q = byId.get(s.questionId)!;
          if (s.keyCheck === "agrees") expect(matchesKey(s.answer, q), `${s.questionId} says it agrees`).toBe(true);
          if (s.keyCheck === "disagrees") expect(matchesKey(s.answer, q), `${s.questionId} says it disagrees`).toBe(false);
          if (s.keyCheck === "mta") expect(q.key.kind, s.questionId).toBe("mta");
          if (s.keyCheck === "key-missing") expect(["missing", "mismatch"], s.questionId).toContain(q.key.kind);
          if (s.keyCheck !== "agrees") expect(s.keyNote, s.questionId).toBeTruthy();
        }
      });

      it("all maths typesets", () => {
        expect(renderSolutionFile(file).errors).toEqual([]);
      });
    });
  }
});

describe("solution rendering", () => {
  it("drops raw HTML and reports maths that does not typeset", () => {
    const r = renderMarkdown("Text <script>alert(1)</script> and <img src=x onerror=alert(1)> and $x^2$");
    expect(r.html).not.toMatch(/<script|<img|onerror/);
    expect(r.html).toMatch(/class="katex"/);
    expect(r.errors).toEqual([]);
    expect(renderMarkdown("bad $\\frac{1}{$ maths").errors.length).toBeGreaterThan(0);
  });
});
