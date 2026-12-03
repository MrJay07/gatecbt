import { describe, expect, it } from "vitest";
import { type AttemptAction, type AttemptState, attemptReducer, canSubmit, createAttempt, currentQuestionId, scoredResponses, sectionSummaries } from "@/domain/attempt";
import { formatClock, remainingMs, submitLockedTooltip } from "@/domain/timer";

const T0 = 1_000_000;
const MIN = 60_000;

function newAttempt(over: Partial<Parameters<typeof createAttempt>[0]> = {}): AttemptState {
  return createAttempt({
    id: "a1",
    testId: "t1",
    sections: [
      { code: "GA", name: "General Aptitude", questionIds: ["g1", "g2", "g3"] },
      { code: "MN", name: "Mining Engineering", questionIds: ["m1", "m2"] },
    ],
    types: { g1: "MCQ", g2: "MCQ", g3: "MSQ", m1: "NAT", m2: "MCQ" },
    durationMinutes: 180,
    submitLocked: true,
    ...over,
  });
}

const run = (s: AttemptState, actions: AttemptAction[]) => actions.reduce(attemptReducer, s);

describe("question states and navigation (as verified on the reference)", () => {
  it("first visit turns Not Visited into Not Answered", () => {
    const s = run(newAttempt(), [{ type: "start", now: T0 }]);
    expect(s.q.g1.status).toBe("notAnswered");
    expect(s.q.g2.status).toBe("notVisited");
    expect(sectionSummaries(s)[0]).toMatchObject({ notAnswered: 1, notVisited: 2 });
  });

  it("Save & Next saves the selection (green) and moves on", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "selectOption", letter: "B", now: T0 + 1000 },
      { type: "saveAndNext", now: T0 + 2000 },
    ]);
    expect(s.q.g1).toMatchObject({ status: "answered", saved: { kind: "option", value: "B" } });
    expect(currentQuestionId(s)).toBe("g2");
    expect(s.q.g2.status).toBe("notAnswered");
  });

  it("clicking the chosen MCQ option again deselects it", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "selectOption", letter: "B", now: T0 },
      { type: "selectOption", letter: "B", now: T0 },
    ]);
    expect(s.draft).toBeNull();
  });

  it("Mark for Review & Next: purple without an answer, purple+tick with one", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "markAndNext", now: T0 },
      { type: "selectOption", letter: "A", now: T0 },
      { type: "markAndNext", now: T0 },
    ]);
    expect(s.q.g1.status).toBe("marked");
    expect(s.q.g1.saved).toBeNull();
    expect(s.q.g2.status).toBe("answeredMarked");
  });

  it("jumping via the palette does NOT save the current selection", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "selectOption", letter: "C", now: T0 },
      { type: "goto", section: 0, index: 2, now: T0 },
    ]);
    expect(s.q.g1).toMatchObject({ status: "notAnswered", saved: null });
    const back = attemptReducer(s, { type: "goto", section: 0, index: 0, now: T0 });
    expect(back.draft).toBeNull();
  });

  it("revisiting an answered question shows its saved answer as the draft", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "selectOption", letter: "D", now: T0 },
      { type: "saveAndNext", now: T0 },
      { type: "goto", section: 0, index: 0, now: T0 },
    ]);
    expect(s.draft).toEqual({ kind: "option", value: "D" });
  });

  it("Save & Next on the last question of a section goes to the first question of the next section", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "goto", section: 0, index: 2, now: T0 },
      { type: "saveAndNext", now: T0 },
    ]);
    expect(s.cursor).toEqual({ section: 1, index: 0 });
    expect(currentQuestionId(s)).toBe("m1");
  });

  it("section tabs return to the question last viewed in that section", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "goto", section: 0, index: 1, now: T0 },
      { type: "gotoSection", section: 1, now: T0 },
      { type: "gotoSection", section: 0, now: T0 },
    ]);
    expect(currentQuestionId(s)).toBe("g2");
  });

  it("Previous does nothing on the first question of a section (button hidden there)", () => {
    const s = run(newAttempt(), [{ type: "start", now: T0 }, { type: "previous", now: T0 }]);
    expect(currentQuestionId(s)).toBe("g1");
    const t = run(s, [{ type: "goto", section: 0, index: 2, now: T0 }, { type: "previous", now: T0 }]);
    expect(currentQuestionId(t)).toBe("g2");
  });

  it("MSQ toggles options; NAT stores text; Clear Response empties the answer", () => {
    let s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "goto", section: 0, index: 2, now: T0 },
      { type: "selectOption", letter: "C", now: T0 },
      { type: "selectOption", letter: "A", now: T0 },
      { type: "selectOption", letter: "C", now: T0 },
      { type: "selectOption", letter: "D", now: T0 },
    ]);
    expect(s.draft).toEqual({ kind: "options", values: ["A", "D"] });
    s = run(s, [{ type: "saveAndNext", now: T0 }, { type: "setNat", text: "6.60", now: T0 }, { type: "saveAndNext", now: T0 }]);
    expect(s.q.m1.saved).toEqual({ kind: "nat", text: "6.60" });
    s = run(s, [{ type: "goto", section: 1, index: 0, now: T0 }, { type: "clearResponse", now: T0 }]);
    expect(s.draft).toBeNull();
    expect(s.q.m1).toMatchObject({ status: "notAnswered", saved: null }); // default; unverified on the reference
  });

  it("answered-and-marked answers count only when the rules say so", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "selectOption", letter: "A", now: T0 },
      { type: "markAndNext", now: T0 },
    ]);
    expect(scoredResponses(s, () => true).get("g1")).toEqual({ kind: "option", value: "A" });
    expect(scoredResponses(s, () => false).get("g1")).toBeNull();
  });
});

describe("timer, time accounting and submission", () => {
  it("formats the clock like the reference", () => {
    expect(formatClock(180 * MIN)).toBe("180:00");
    expect(formatClock(179 * MIN + 42_000)).toBe("179:42");
    expect(formatClock(9 * MIN + 5_000)).toBe("09:05");
    expect(formatClock(500)).toBe("00:01");
    expect(formatClock(0)).toBe("00:00");
    expect(remainingMs(T0 + 1000, T0 + 5000)).toBe(0);
  });

  it("deadline is absolute: a resumed attempt keeps the real remaining time", () => {
    const s = run(newAttempt(), [{ type: "start", now: T0 }]);
    expect(s.deadline).toBe(T0 + 180 * MIN);
    // simulate refresh: state restored from storage 30 minutes later
    const restored: AttemptState = JSON.parse(JSON.stringify(s));
    expect(remainingMs(restored.deadline!, T0 + 30 * MIN)).toBe(150 * MIN);
  });

  it("time spent is added to the question on screen", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "tick", now: T0 + 5000 },
      { type: "saveAndNext", now: T0 + 7000 },
      { type: "tick", now: T0 + 10_000 },
    ]);
    expect(s.q.g1.timeMs).toBe(7000);
    expect(s.q.g2.timeMs).toBe(3000);
  });

  it("Submit is locked until time ends (reference behaviour) and shows the countdown tooltip", () => {
    const s = run(newAttempt(), [{ type: "start", now: T0 }]);
    expect(canSubmit(s, T0 + MIN)).toBe(false);
    expect(attemptReducer(s, { type: "submit", now: T0 + MIN }).phase).toBe("in-progress");
    expect(submitLockedTooltip(s.deadline!, T0 + 3 * MIN + 45_000)).toBe("Submit' button will be enabled after 176:15  (MM:SS)");
  });

  it("early submit works when the lock is off", () => {
    const s = run(newAttempt({ submitLocked: false }), [{ type: "start", now: T0 }, { type: "submit", now: T0 + MIN }]);
    expect(s).toMatchObject({ phase: "submitted", submitReason: "user", submittedAt: T0 + MIN });
  });

  it("auto-submits at the deadline; unsaved selections are not kept by default; later actions are ignored", () => {
    let s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "selectOption", letter: "A", now: T0 + MIN },
      { type: "tick", now: T0 + 181 * MIN },
    ]);
    expect(s).toMatchObject({ phase: "submitted", submitReason: "time-up", submittedAt: T0 + 180 * MIN });
    expect(s.q.g1.saved).toBeNull();
    expect(s.q.g1.timeMs).toBe(180 * MIN); // time is capped at the deadline
    s = attemptReducer(s, { type: "selectOption", letter: "B", now: T0 + 182 * MIN });
    expect(s.draft).toEqual({ kind: "option", value: "A" });
  });

  it("an action arriving after the deadline submits instead of applying", () => {
    const s = run(newAttempt(), [
      { type: "start", now: T0 },
      { type: "selectOption", letter: "A", now: T0 + 1 },
      { type: "saveAndNext", now: T0 + 200 * MIN },
    ]);
    expect(s.phase).toBe("submitted");
    expect(s.q.g1.status).toBe("notAnswered");
  });
});
