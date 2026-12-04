/** Plain-text formatting shared by the results page and history (keys, answers, marks, times). */
import type { QStatus } from "./attempt";
import type { Key, Question, Solution } from "./schema";
import type { Outcome, Response } from "./scoring";

/** Marks without float noise: 1.6666667 → "1.67", 2 → "2", −0.33 → "−0.33". */
export function formatMarks(v: number): string {
  const r = Math.round(v * 100) / 100;
  const s = String(Math.abs(r));
  return r < 0 ? `−${s}` : s;
}

/** Signed marks for one question: "+2", "−0.67", "0". */
export function formatSignedMarks(v: number): string {
  if (Math.abs(v) < 0.005) return "0";
  return v > 0 ? `+${formatMarks(v)}` : formatMarks(v);
}

export function formatPct(fraction: number | null, digits = 0): string {
  return fraction === null ? "—" : `${(fraction * 100).toFixed(digits)}%`;
}

/** 5025000 ms → "1 h 23 min"; 95000 → "1 min 35 s"; 4000 → "4 s". */
export function formatDuration(ms: number): string {
  const total = Math.round(ms / 1000);
  const h = Math.floor(total / 3600);
  const m = Math.floor((total % 3600) / 60);
  const s = total % 60;
  if (h) return `${h} h ${m} min`;
  if (m) return s ? `${m} min ${s} s` : `${m} min`;
  return `${s} s`;
}

/** Where a question comes from: "GATE 2014 · MN Q.37" (the paper's own section and number). */
export const sourceLabel = (q: Pick<Question, "year" | "section" | "paperQno">) => `GATE ${q.year} · ${q.section} Q.${q.paperQno}`;

const num = (v: number) => String(v);

/** The official key as published: "B", "A, C", "2.5 to 2.7", "4.2 or 8.4", "Marks to all". */
export function formatKey(key: Key): string {
  switch (key.kind) {
    case "option":
      return key.value;
    case "options":
      return key.values.join(", ");
    case "range":
      return key.alternatives.map((r) => (r.lo === r.hi ? num(r.lo) : `${num(r.lo)} to ${num(r.hi)}`)).join(" or ");
    case "mta":
      return "Marks to all";
    case "missing":
      return "No key published";
    case "mismatch":
      return `"${key.raw}" (matches no option)`;
  }
}

export function formatResponse(r: Response | null): string {
  if (!r) return "—";
  if (r.kind === "option") return r.value;
  if (r.kind === "options") return r.values.join(", ");
  return r.text;
}

export const OUTCOME_LABEL: Record<Outcome, string> = {
  correct: "Correct",
  wrong: "Wrong",
  unattempted: "Not attempted",
  mta: "Marks to all",
  "not-evaluated": "Not evaluated",
  "linked-not-evaluated": "Not evaluated (linked)",
};

export const STATUS_TEXT: Record<QStatus, string> = {
  notVisited: "Not visited",
  notAnswered: "Not answered",
  answered: "Answered",
  marked: "Marked for review",
  answeredMarked: "Answered & marked for review",
};

/** A worked solution's answer: "(C)", "(A), (C)", "154.70", or two readings joined by "or". */
export function formatSolutionAnswer(a: Solution["answer"]): string {
  switch (a.kind) {
    case "option":
      return `(${a.value})`;
    case "options":
      return a.values.map((v) => `(${v})`).join(", ");
    case "number":
      return a.display;
    case "alternatives":
      return a.items.map((i) => `${i.kind === "option" ? `(${i.value})` : i.display}${i.reading ? ` (${i.reading})` : ""}`).join(" or ");
  }
}
