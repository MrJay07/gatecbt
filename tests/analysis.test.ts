import { describe, expect, it } from "vitest";
import { type AttemptAction, type AttemptState, attemptReducer, createAttempt, scoredResponses } from "@/domain/attempt";
import { accuracy, analyseAttempt, MIN_FOR_STRENGTH, scorePct, topicOf } from "@/domain/analysis";
import { type EffectiveRules, resolveRules } from "@/domain/rules";
import type { Question, Tag } from "@/domain/schema";
import { scoreAttempt } from "@/domain/scoring";
import type { TestDefinition } from "@/domain/testBuilder";
import { loadRules, makeQ } from "./helpers";

const T0 = 5_000_000;
const tag = (section: string, area: string, confidence: Tag["confidence"] = "high"): Tag[] => [{ section, area, confidence, status: "auto" }];

// 2026 rules: 1/3 and 2/3 for a wrong MCQ
const rules2026 = resolveRules(loadRules("MN2026"), loadRules("GATE2027-reference"));

const qs: Question[] = [
  makeQ({ year: 2026, section: "GA", paperQno: 1, marks: 1, tags: tag("GA", "General Aptitude") }),
  makeQ({ year: 2026, section: "GA", paperQno: 2, marks: 2, tags: tag("GA", "General Aptitude") }),
  // Mine Ventilation: 3 questions → rankable
  makeQ({ year: 2026, paperQno: 11, marks: 1, tags: tag("5", "Mine Ventilation") }),
  makeQ({ year: 2026, paperQno: 12, marks: 2, tags: tag("5", "Mine Ventilation") }),
  makeQ({ year: 2026, paperQno: 13, marks: 2, tags: tag("5", "Mine Ventilation") }),
  // Mine Surveying: 3 questions → rankable
  makeQ({ year: 2026, paperQno: 14, marks: 1, tags: tag("2", "Mine Surveying") }),
  makeQ({ year: 2026, paperQno: 15, marks: 1, tags: tag("2", "Mine Surveying") }),
  makeQ({ year: 2026, paperQno: 16, marks: 2, tags: tag("2", "Mine Surveying") }),
  // a low-confidence tag goes to its own row; an out-of-syllabus question too
  makeQ({ year: 2026, paperQno: 17, marks: 1, tags: tag("4", "Mining Methods", "low") }),
  makeQ({ year: 2026, paperQno: 18, marks: 1, tags: tag("OUT", "Not in 2027 syllabus", "medium") }),
  // marks to all, and a missing key
  makeQ({ year: 2026, paperQno: 19, marks: 2, key: { kind: "mta", raw: "MTA" }, tags: tag("5", "Mine Ventilation") }),
  makeQ({ year: 2026, paperQno: 20, marks: 1, key: { kind: "missing", note: "blank cell" }, tags: tag("2", "Mine Surveying") }),
];
const byId = new Map(qs.map((q) => [q.id, q]));
const ga = qs.filter((q) => q.section === "GA").map((q) => q.id);
const mn = qs.filter((q) => q.section === "MN").map((q) => q.id);

const test: TestDefinition = {
  id: "year-2026",
  mode: "year",
  title: "GATE 2026 Mining Engineering (MN)",
  sections: [
    { code: "GA", name: "General Aptitude", questionIds: ga },
    { code: "MN", name: "Mining Engineering", questionIds: mn },
  ],
  durationMinutes: 180,
  durationBasis: "year-rule",
  scoring: "own-year",
  submitLocked: false,
  complete: true,
  warnings: [],
};

/** An action without its timestamp (distributes over the union, so each variant keeps its own fields). */
type Act = AttemptAction extends infer A ? (A extends { now: number } ? Omit<A, "now"> : never) : never;

/** Answer by visiting questions in order: a letter saves it, null skips it, "mark:X" saves it marked for review. */
function play(answers: (string | null)[], rulesOverride?: Partial<EffectiveRules>) {
  let s: AttemptState = createAttempt({
    id: "a1",
    testId: test.id,
    sections: test.sections,
    types: Object.fromEntries(qs.map((q) => [q.id, q.type])),
    durationMinutes: 180,
    submitLocked: false,
  });
  let now = T0;
  const act = (a: Act) => (s = attemptReducer(s, { ...a, now: (now += 10_000) } as AttemptAction));
  act({ type: "start" });
  for (const a of answers) {
    if (a === null) act({ type: "saveAndNext" });
    else if (a.startsWith("mark:")) {
      act({ type: "selectOption", letter: a.slice(5) as "A" });
      act({ type: "markAndNext" });
    } else {
      act({ type: "selectOption", letter: a as "A" });
      act({ type: "saveAndNext" });
    }
  }
  act({ type: "submit" });
  const rules = { ...rules2026, ...rulesOverride };
  const countsAsAnswer = (q: Question) => s.q[q.id].status !== "answeredMarked" || rules.markedAnsweredEvaluated;
  const ordered = [...ga, ...mn].map((id) => byId.get(id)!);
  const score = scoreAttempt(ordered, scoredResponses(s, (id) => countsAsAnswer(byId.get(id)!)), () => rules);
  return { state: s, score, analysis: analyseAttempt({ test, state: s, questions: byId, score, countsAsAnswer, areaOrder: ["Mine Surveying", "Mine Ventilation", "Mining Methods"] }) };
}

describe("post-test analysis", () => {
  // keys are all "A": GA1 ✓, GA2 ✗, MV ✓ ✓ ✗, MS ✗ – –, low ✓, OUT –, MTA –, missing –
  const answers = ["A", "B", "A", "A", "C", "B", null, null, "A", null, null, null];
  const { analysis: a, score } = play(answers);

  it("totals agree with the scoring engine and leave unscorable keys out", () => {
    expect(a.overall.marks).toBeCloseTo(score.total, 6);
    expect(a.overall.maxMarks).toBe(score.maxMarks);
    expect(a.overall).toMatchObject({ questions: 12, correct: 4, wrong: 3, unattempted: 3, mta: 1, notEvaluated: 1, attempted: 7, evaluated: 10 });
    // max = everything except the missing key (1 mark): 1+2+1+2+2+1+1+2+1+1+2 = 16
    expect(a.overall.maxMarks).toBe(16);
    expect(accuracy(a.overall)).toBeCloseTo(4 / 7);
  });

  it("splits by section", () => {
    expect(a.bySection.map((s) => [s.code, s.questions, s.correct, s.wrong])).toEqual([
      ["GA", 2, 1, 1],
      ["MN", 10, 3, 2],
    ]);
    // GA: +1, −2/3
    expect(a.bySection[0].marks).toBeCloseTo(1 - 2 / 3, 6);
  });

  it("gives low-confidence and out-of-syllabus questions their own rows, in syllabus order", () => {
    expect(a.byTopic.map((t) => t.label)).toEqual([
      "General Aptitude",
      "Mine Surveying",
      "Mine Ventilation",
      "Topic uncertain (low-confidence tag)",
      "Not in the 2027 syllabus",
    ]);
    expect(topicOf(qs[8]).kind).toBe("low-confidence");
    const mv = a.byTopic.find((t) => t.label === "Mine Ventilation")!;
    // 11 ✓ (1), 12 ✓ (2), 13 ✗ (−2/3), 19 marks to all (2)
    expect(mv).toMatchObject({ questions: 4, evaluated: 3, correct: 2, wrong: 1, mta: 1, maxMarks: 7 });
    expect(mv.marks).toBeCloseTo(1 + 2 - 2 / 3 + 2, 6);
  });

  it("ranks only topics with enough evaluated questions, never the same topic as both strongest and weakest", () => {
    // GA has 2 evaluated questions (too few); Mine Ventilation and Mine Surveying have 3 each
    expect(MIN_FOR_STRENGTH).toBe(3);
    expect(a.byTopic.find((t) => t.kind === "ga")!.rankable).toBe(false);
    expect(a.strongest.map((t) => t.label)).toEqual(["Mine Ventilation"]);
    expect(a.weakest.map((t) => t.label)).toEqual(["Mine Surveying"]);
    expect(scorePct(a.weakest[0])!).toBeLessThan(0);
  });

  it("names no strongest or weakest topic when only one topic qualifies", () => {
    const { analysis } = play(["A", "A", "A", "A", "A", null, null, null, null, null, null, null]);
    // Mine Surveying still has 3 evaluated (all unattempted) → two topics qualify
    expect(analysis.strongest.length).toBe(1);
    const onlyMv = analyseAttempt({
      test: { ...test, sections: [{ code: "MN", name: "Mining Engineering", questionIds: mn.slice(0, 3) }] },
      state: play([]).state,
      questions: byId,
      score: scoreAttempt(mn.slice(0, 3).map((id) => byId.get(id)!), new Map(), () => rules2026),
      countsAsAnswer: () => true,
    });
    expect(onlyMv.strongest).toEqual([]);
    expect(onlyMv.weakest).toEqual([]);
  });

  it("year rows, review items, numbering and time", () => {
    expect(a.byYear.map((y) => y.year)).toEqual([2026]);
    expect(a.items).toHaveLength(12);
    expect(a.items[0].shownNo).toBe("General Aptitude Q.1");
    expect(a.items[2].shownNo).toBe("Mining Engineering Q.1");
    expect(a.items[1]).toMatchObject({ status: "answered", saved: { kind: "option", value: "B" }, counted: true });
    expect(a.items[1].result.outcome).toBe("wrong");
    // 12 questions visited 10 s apart after the start, then submit 10 s later; time is spread over the questions
    expect(a.timeUsedMs).toBeGreaterThan(0);
    expect(a.overall.timeMs).toBe(a.timeUsedMs);
  });

  it("an answered-and-marked question is shown with its answer but not counted where the rules exclude it", () => {
    const { analysis } = play(["mark:A"], { markedAnsweredEvaluated: false });
    expect(analysis.items[0]).toMatchObject({ status: "answeredMarked", counted: false, saved: { kind: "option", value: "A" } });
    expect(analysis.items[0].result.outcome).toBe("unattempted");
    const counted = play(["mark:A"], { markedAnsweredEvaluated: true }).analysis;
    expect(counted.items[0]).toMatchObject({ counted: true });
    expect(counted.items[0].result.outcome).toBe("correct");
  });
});
