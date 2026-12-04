import { describe, expect, it } from "vitest";
import { attemptReducer, createAttempt } from "@/domain/attempt";
import { formatDuration, formatKey, formatMarks, formatPct, formatResponse, formatSignedMarks, sourceLabel } from "@/domain/display";
import type { TestDefinition } from "@/domain/testBuilder";
import { buildExport, EXPORT_FORMAT, parseImport } from "@/lib/attemptExport";
import type { AttemptRecord } from "@/lib/attemptStore";

const test: TestDefinition = {
  id: "topic-7",
  mode: "topic",
  title: "Topic practice test (custom)",
  sections: [{ code: "MN", name: "Mining Engineering", questionIds: ["MN2014-MN-Q37", "MN2015-MN-Q12"] }],
  durationMinutes: 5,
  durationBasis: "pro-rata",
  scoring: "own-year",
  submitLocked: false,
  complete: false,
  warnings: [],
  seed: 7,
  filters: { years: [], areas: ["Mine Ventilation"], includeOutOfSyllabus: false },
};

function record(id: string, submitted: boolean): AttemptRecord {
  let state = createAttempt({ id, testId: test.id, sections: test.sections, types: { "MN2014-MN-Q37": "MCQ", "MN2015-MN-Q12": "NAT" }, durationMinutes: 5, submitLocked: false });
  state = attemptReducer(state, { type: "start", now: 1000 });
  state = attemptReducer(state, { type: "selectOption", letter: "C", now: 2000 });
  state = attemptReducer(state, { type: "saveAndNext", now: 3000 });
  if (submitted) state = attemptReducer(state, { type: "submit", now: 4000 });
  return { version: 1, id, createdAt: 500, candidateName: "Candidate", years: [2014, 2015], test, uiPhase: submitted ? "completed" : "exam", state };
}

describe("results export and import", () => {
  it("exports finished attempts only, and they import back unchanged", () => {
    const text = buildExport([record("done-1", true), record("open-1", false)], new Date("2026-12-04T00:00:00Z"));
    const file = JSON.parse(text);
    expect(file).toMatchObject({ format: EXPORT_FORMAT, version: 1, exportedAt: "2026-12-04T00:00:00.000Z" });
    expect(file.attempts.map((a: AttemptRecord) => a.id)).toEqual(["done-1"]);
    const res = parseImport(text, new Set());
    expect(res.added).toEqual([record("done-1", true)]);
    expect(res).toMatchObject({ alreadyPresent: 0, rejected: [] });
  });

  it("skips attempts already on this device and duplicates within the file", () => {
    const text = JSON.stringify({ format: EXPORT_FORMAT, version: 1, exportedAt: "", attempts: [record("a-1", true), record("a-1", true), record("b-2", true)] });
    const res = parseImport(text, new Set(["b-2"]));
    expect(res.added.map((r) => r.id)).toEqual(["a-1"]);
    expect(res.alreadyPresent).toBe(2);
  });

  it("rejects bad attempts one by one, and refuses files that are not an export", () => {
    const bad = { ...record("x-1", true), id: "../evil" };
    const unfinished = record("y-1", false);
    const missingState = { ...record("z-1", true), state: { ...record("z-1", true).state, q: {} } };
    const res = parseImport(JSON.stringify({ format: EXPORT_FORMAT, version: 1, attempts: [bad, unfinished, missingState, record("ok-1", true)] }), new Set());
    expect(res.added.map((r) => r.id)).toEqual(["ok-1"]);
    expect(res.rejected).toHaveLength(3);
    expect(res.rejected[1]).toMatch(/not finished/);
    expect(() => parseImport("not json", new Set())).toThrow(/not valid JSON/);
    expect(() => parseImport(JSON.stringify({ attempts: [] }), new Set())).toThrow(/not a results export/);
  });
});

describe("display formatting", () => {
  it("keys as published", () => {
    expect(formatKey({ kind: "option", value: "B" })).toBe("B");
    expect(formatKey({ kind: "options", values: ["A", "C"] })).toBe("A, C");
    expect(formatKey({ kind: "range", alternatives: [{ lo: 2.5, hi: 2.7 }] })).toBe("2.5 to 2.7");
    expect(formatKey({ kind: "range", alternatives: [{ lo: 4.2, hi: 4.2 }, { lo: 8.4, hi: 8.4 }] })).toBe("4.2 or 8.4");
    expect(formatKey({ kind: "mta", raw: "MTA" })).toBe("Marks to all");
    expect(formatKey({ kind: "missing", note: "blank" })).toBe("No key published");
    expect(formatKey({ kind: "mismatch", raw: "E", note: "" })).toBe('"E" (matches no option)');
  });

  it("answers, marks, percentages, durations and sources", () => {
    expect(formatResponse(null)).toBe("—");
    expect(formatResponse({ kind: "options", values: ["B", "D"] })).toBe("B, D");
    expect(formatResponse({ kind: "nat", text: "-1.25" })).toBe("-1.25");
    expect(formatMarks(1 - 2 / 3)).toBe("0.33");
    expect(formatMarks(-2 / 3)).toBe("−0.67");
    expect(formatSignedMarks(2)).toBe("+2");
    expect(formatSignedMarks(-1 / 3)).toBe("−0.33");
    expect(formatSignedMarks(0)).toBe("0");
    expect(formatPct(0.5833)).toBe("58%");
    expect(formatPct(null)).toBe("—");
    expect(formatDuration(5_025_000)).toBe("1 h 23 min");
    expect(formatDuration(95_000)).toBe("1 min 35 s");
    expect(formatDuration(4_000)).toBe("4 s");
    expect(sourceLabel({ year: 2014, section: "MN", paperQno: 37 })).toBe("GATE 2014 · MN Q.37");
  });
});
