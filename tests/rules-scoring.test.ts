import { describe, expect, it } from "vitest";
import { inAnyRange, natKeypad, parseNat } from "@/domain/nat";
import { negativeFor, negativeLabel, parsePenalty, resolveRules } from "@/domain/rules";
import { evaluateQuestion, scoreAttempt, type Response } from "@/domain/scoring";
import { loadRules, makeQ } from "./helpers";

const ref = loadRules("GATE2027-reference");

describe("rule resolution (data-driven, from each paper)", () => {
  it("parses penalties exactly as written", () => {
    expect(parsePenalty("1/3")).toBeCloseTo(1 / 3, 15);
    expect(parsePenalty("0.25")).toBe(0.25);
    expect(parsePenalty("0.33")).toBe(0.33);
    expect(parsePenalty("0")).toBe(0);
  });

  it("2007: 0.25 / 0.5 penalties, no penalty on the second question of each linked pair, no stated linked dependency", () => {
    const r = resolveRules(loadRules("MN2007"), ref);
    expect(r.durationMinutes).toBe(180);
    expect(r.mcqNegative).toEqual({ 1: 0.25, 2: 0.5 });
    expect(negativeFor({ id: "MN2007-MN-Q76", type: "MCQ", marks: 2 }, r)).toBe(0.5);
    expect(negativeFor({ id: "MN2007-MN-Q77", type: "MCQ", marks: 2 }, r)).toBe(0);
    expect(r.linkedDependency.size).toBe(0); // the 2007 paper does not state the dependency
    expect(r.fallbackFields).not.toContain("mcqNegative");
  });

  it("2009: ⅓ / ⅔ and the stated linked dependency (Q58 depends on Q57)", () => {
    const r = resolveRules(loadRules("MN2009"), ref);
    expect(r.mcqNegative[1]).toBeCloseTo(1 / 3, 15);
    expect(r.linkedDependency.get("MN2009-MN-Q58")).toBe("MN2009-MN-Q57");
    expect(negativeFor({ id: "MN2009-MN-Q58", type: "MCQ", marks: 2 }, r)).toBe(0);
  });

  it("keeps the paper's own linked-answer sentence verbatim for the instructions (2008–2013), none for 2007", () => {
    expect(resolveRules(loadRules("MN2007"), ref).linkedRuleQuote).toBeNull();
    expect(resolveRules(loadRules("MN2008"), ref).linkedRuleQuote).toBe(
      "If the first question in the linked pair is wrongly answered or is un-attempted, then the answer to the second question in the pair will not be evaluated.",
    );
    for (const y of [2009, 2010, 2011, 2012, 2013]) expect(resolveRules(loadRules(`MN${y}`), ref).linkedRuleQuote).toMatch(/^If the first question in the linked pair is wrongly answered or is (un-?attempted|not attempted), then .* will not be evaluated\.$/);
    expect(resolveRules(loadRules("MN2026"), ref).linkedRuleQuote).toBeNull();
  });

  it("2017 uses the brochure's ⅓ / ⅔ (owner's decision) and keeps the printed −0.33 / −0.66 as a note", () => {
    const rs = loadRules("MN2017");
    const r = resolveRules(rs, ref);
    expect(r.mcqNegative[1]).toBeCloseTo(1 / 3, 15);
    expect(negativeLabel({ id: "MN2017-MN-Q1", type: "MCQ", marks: 1 }, r)).toBe("1/3");
    expect(r.sources.mcqNegative?.kind).toBe("brochure");
    expect(rs.notes.join(" ")).toMatch(/-0\.33 \/ -0\.66/);
  });

  it("2024: duration and all penalties come from the official brochure, with quotes; no fallback for them", () => {
    const rs = loadRules("MN2024");
    const r = resolveRules(rs, ref);
    expect(rs.status).toBe("brochure-confirmed");
    expect(r.durationMinutes).toBe(180);
    expect(r.fallbackFields).not.toEqual(expect.arrayContaining(["duration"]));
    for (const f of ["duration", "mcqNegative", "natNegative", "msqNegative"] as const) {
      expect(r.sources[f]?.kind).toBe("brochure");
      expect(r.sources[f]?.quote).toBeTruthy();
    }
    expect(rs.marking.MSQ.partialCredit).toBe(false);
    expect(rs.references?.[0].url).toMatch(/gate2024\.iisc\.ac\.in/);
    // not in any brochure → still the labelled reference fallback
    expect(r.fallbackFields).toEqual(expect.arrayContaining(["markedAnsweredEvaluated", "submitLocked"]));
  });

  it("2018 (brochure lost) falls back to the 2027 reference and says so", () => {
    const r = resolveRules(loadRules("MN2018"), ref);
    expect(r.durationMinutes).toBe(180);
    expect(r.fallbackFields).toEqual(expect.arrayContaining(["duration", "mcqNegative", "natNegative", "msqNegative"]));
    expect(r.sources.mcqNegative?.kind).toBe("fallback");
    expect(negativeLabel({ id: "MN2018-MN-Q40", type: "MCQ", marks: 2 }, r)).toBe("2/3");
    expect(negativeLabel({ id: "MN2018-MN-Q50", type: "NAT", marks: 2 }, r)).toBe("0");
  });
});

describe("NAT input", () => {
  it("parses numbers and rejects non-numbers", () => {
    expect(parseNat("154.701")).toBe(154.701);
    expect(parseNat("-3")).toBe(-3);
    expect(parseNat(".5")).toBe(0.5);
    expect(parseNat("5.")).toBe(5);
    for (const bad of ["", "-", ".", "1.2.3", "1-2", "abc", "1e3"]) expect(parseNat(bad)).toBeNull();
  });

  it("range check includes both ends and supports OR keys", () => {
    const key = [{ lo: 3.1, hi: 3.4 }, { lo: 12.6, hi: 12.64 }];
    expect(inAnyRange(3.1, key)).toBe(true);
    expect(inAnyRange(3.4, key)).toBe(true);
    expect(inAnyRange(12.62, key)).toBe(true);
    expect(inAnyRange(3.41, key)).toBe(false);
  });

  it("keypad inserts at the caret and supports ← → Backspace Clear All", () => {
    let s = { text: "", caret: 0 };
    for (const k of ["1", ".", "5"] as const) s = natKeypad(s, k);
    expect(s).toEqual({ text: "1.5", caret: 3 });
    s = natKeypad(natKeypad(s, "Left"), "Left");
    s = natKeypad(s, "7");
    expect(s.text).toBe("17.5");
    s = natKeypad(s, "Backspace");
    expect(s.text).toBe("1.5");
    expect(natKeypad(s, "ClearAll")).toEqual({ text: "", caret: 0 });
  });
});

describe("scoring by the official key", () => {
  const r2026 = resolveRules(loadRules("MN2026"), ref); // falls back to 2027 reference: ⅓ / ⅔, MSQ & NAT 0

  it("MCQ: +marks, −⅔ for a wrong 2-mark answer, 0 when unattempted", () => {
    const q = makeQ({ marks: 2, key: { kind: "option", value: "B" } });
    expect(evaluateQuestion(q, { kind: "option", value: "B" }, r2026).marks).toBe(2);
    const wrong = evaluateQuestion(q, { kind: "option", value: "C" }, r2026);
    expect(wrong.outcome).toBe("wrong");
    expect(wrong.marks).toBeCloseTo(-2 / 3, 12);
    expect(evaluateQuestion(q, null, r2026)).toMatchObject({ outcome: "unattempted", marks: 0, maxMarks: 2 });
  });

  it("MSQ: only the exact set scores; no negative marks", () => {
    const q = makeQ({ type: "MSQ", key: { kind: "options", values: ["A", "C"] } });
    expect(evaluateQuestion(q, { kind: "options", values: ["C", "A"] }, r2026).outcome).toBe("correct");
    expect(evaluateQuestion(q, { kind: "options", values: ["A"] }, r2026)).toMatchObject({ outcome: "wrong", marks: -0 });
    expect(evaluateQuestion(q, { kind: "options", values: ["A", "B", "C"] }, r2026).marks === 0).toBe(true);
  });

  it("NAT: numeric comparison, OR keys, no negative marks, junk input is wrong", () => {
    const q = makeQ({ type: "NAT", marks: 2, key: { kind: "range", alternatives: [{ lo: 3.1, hi: 3.4 }, { lo: 12.6, hi: 12.64 }] } });
    expect(evaluateQuestion(q, { kind: "nat", text: "12.62" }, r2026).outcome).toBe("correct");
    expect(evaluateQuestion(q, { kind: "nat", text: "3.27" }, r2026).outcome).toBe("correct");
    expect(evaluateQuestion(q, { kind: "nat", text: "5" }, r2026).marks === 0).toBe(true);
    expect(evaluateQuestion(q, { kind: "nat", text: "-" }, r2026)).toMatchObject({ outcome: "wrong" });
  });

  it("MTA gives full marks to everyone; missing and mismatched keys are not evaluated", () => {
    const mta = makeQ({ marks: 2, key: { kind: "mta", raw: "MTA*" } });
    expect(evaluateQuestion(mta, null, r2026)).toMatchObject({ outcome: "mta", marks: 2, maxMarks: 2 });
    const missing = makeQ({ key: { kind: "missing", note: "blank in key" } });
    expect(evaluateQuestion(missing, { kind: "option", value: "A" }, r2026)).toMatchObject({ outcome: "not-evaluated", marks: 0, maxMarks: 0 });
    const mismatch = makeQ({ key: { kind: "mismatch", raw: "7.31", note: "not an option" } });
    expect(evaluateQuestion(mismatch, null, r2026).maxMarks).toBe(0);
  });

  it("linked pair (2009): second question is not evaluated when the first is wrong; no penalty on the second", () => {
    const r = resolveRules(loadRules("MN2009"), ref);
    const first = makeQ({ id: "MN2009-MN-Q57", year: 2009, paperQno: 57, marks: 2, key: { kind: "option", value: "A" } });
    const second = makeQ({ id: "MN2009-MN-Q58", year: 2009, paperQno: 58, marks: 2, key: { kind: "option", value: "B" } });
    const resp = (a: string, b: string) =>
      new Map<string, Response>([
        [first.id, { kind: "option", value: a as "A" }],
        [second.id, { kind: "option", value: b as "B" }],
      ]);
    const wrongFirst = scoreAttempt([first, second], resp("C", "B"), () => r);
    expect(wrongFirst.results[1].outcome).toBe("linked-not-evaluated");
    expect(wrongFirst.total).toBeCloseTo(-2 / 3, 6);
    const rightFirst = scoreAttempt([first, second], resp("A", "C"), () => r);
    expect(rightFirst.results[1]).toMatchObject({ outcome: "wrong", marks: -0 });
    expect(rightFirst.total).toBe(2);
  });

  it("2007 linked pair: no dependency applied because the paper does not state it", () => {
    const r = resolveRules(loadRules("MN2007"), ref);
    const first = makeQ({ id: "MN2007-MN-Q76", year: 2007, paperQno: 76, marks: 2, key: { kind: "option", value: "A" } });
    const second = makeQ({ id: "MN2007-MN-Q77", year: 2007, paperQno: 77, marks: 2, key: { kind: "option", value: "B" } });
    const res = scoreAttempt(
      [first, second],
      new Map<string, Response>([
        [first.id, { kind: "option", value: "C" }],
        [second.id, { kind: "option", value: "B" }],
      ]),
      () => r,
    );
    expect(res.results.map((x) => x.outcome)).toEqual(["wrong", "correct"]);
    expect(res.total).toBe(1.5);
  });

  it("totals: maximum excludes unevaluable questions; counts add up", () => {
    const qs = [
      makeQ({ marks: 1, key: { kind: "option", value: "A" } }),
      makeQ({ marks: 2, key: { kind: "option", value: "A" } }),
      makeQ({ marks: 1, key: { kind: "missing", note: "x" } }),
      makeQ({ marks: 2, key: { kind: "mta", raw: "MTA" } }),
    ];
    const res = scoreAttempt(qs, new Map<string, Response>([[qs[0].id, { kind: "option", value: "A" }], [qs[1].id, { kind: "option", value: "D" }]]), () => r2026);
    expect(res.maxMarks).toBe(5);
    expect(res.positive).toBe(3);
    expect(res.negative).toBeCloseTo(2 / 3, 5);
    expect(res.total).toBeCloseTo(3 - 2 / 3, 5);
    expect(res.counts).toMatchObject({ correct: 1, wrong: 1, "not-evaluated": 1, mta: 1 });
    expect(res.attempted).toBe(2);
  });
});
