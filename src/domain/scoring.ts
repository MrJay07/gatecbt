/**
 * Scoring driven entirely by the official key and the resolved rules for each question's year
 * (or the GATE 2027 reference rules for pattern-based practice papers). Nothing is guessed:
 * a missing or mismatched key is reported as "not evaluated" and excluded from the maximum.
 */
import { inAnyRange, parseNat } from "./nat";
import { type EffectiveRules, negativeFor } from "./rules";
import type { OptionLetter, Question } from "./schema";

export type Response =
  | { kind: "option"; value: OptionLetter }
  | { kind: "options"; values: OptionLetter[] }
  | { kind: "nat"; text: string };

export type Outcome =
  | "correct"
  | "wrong"
  | "unattempted"
  | "mta" // official "marks to all"
  | "not-evaluated" // missing / mismatched key — excluded from score and maximum
  | "linked-not-evaluated"; // second of a linked pair whose first was wrong or unattempted (where the paper states it)

export interface QuestionResult {
  questionId: string;
  outcome: Outcome;
  marks: number; // awarded (negative for a penalty)
  maxMarks: number; // 0 when not evaluated
  penaltyApplied: number;
  reason?: string;
}

export function isAnswered(r: Response | null | undefined): r is Response {
  if (!r) return false;
  if (r.kind === "option") return true;
  if (r.kind === "options") return r.values.length > 0;
  return r.text.trim() !== "";
}

export function evaluateQuestion(
  q: Question,
  response: Response | null,
  rules: EffectiveRules,
  firstOfPairOutcome?: Outcome,
): QuestionResult {
  const base = { questionId: q.id, penaltyApplied: 0 };
  const key = q.key;
  if (key.kind === "missing") return { ...base, outcome: "not-evaluated", marks: 0, maxMarks: 0, reason: `No official key: ${key.note}` };
  if (key.kind === "mismatch") return { ...base, outcome: "not-evaluated", marks: 0, maxMarks: 0, reason: `Official key "${key.raw}" does not match the options: ${key.note}` };
  if (key.kind === "mta") return { ...base, outcome: "mta", marks: q.marks, maxMarks: q.marks, reason: "Marks to all (official key)" };

  if (!isAnswered(response)) return { ...base, outcome: "unattempted", marks: 0, maxMarks: q.marks };

  const firstId = rules.linkedDependency.get(q.id);
  if (firstId && firstOfPairOutcome !== undefined && firstOfPairOutcome !== "correct" && firstOfPairOutcome !== "mta") {
    return { ...base, outcome: "linked-not-evaluated", marks: 0, maxMarks: q.marks, reason: `Not evaluated: the first question of the linked pair (${firstId}) was not answered correctly` };
  }

  let correct: boolean;
  let reason: string | undefined;
  if (q.type === "NAT") {
    if (response.kind !== "nat" || key.kind !== "range") return { ...base, outcome: "not-evaluated", marks: 0, maxMarks: 0, reason: "Response or key type does not match a NAT question" };
    const v = parseNat(response.text);
    correct = v !== null && inAnyRange(v, key.alternatives);
    if (v === null) reason = `"${response.text}" is not a number`;
  } else if (q.type === "MSQ") {
    const chosen = response.kind === "options" ? [...response.values].sort() : response.kind === "option" ? [response.value] : [];
    const expected = key.kind === "options" ? [...key.values].sort() : key.kind === "option" ? [key.value] : null;
    if (!expected) return { ...base, outcome: "not-evaluated", marks: 0, maxMarks: 0, reason: "Key type does not match an MSQ question" };
    correct = chosen.length === expected.length && chosen.every((c, i) => c === expected[i]);
  } else {
    const chosen = response.kind === "option" ? response.value : null;
    if (key.kind === "option") correct = chosen === key.value;
    else if (key.kind === "options") correct = chosen !== null && key.values.includes(chosen); // MCQ with more than one accepted option
    else return { ...base, outcome: "not-evaluated", marks: 0, maxMarks: 0, reason: "Key type does not match an MCQ question" };
  }

  if (correct) return { ...base, outcome: "correct", marks: q.marks, maxMarks: q.marks };
  const penalty = negativeFor(q, rules);
  return { ...base, outcome: "wrong", marks: -penalty, maxMarks: q.marks, penaltyApplied: penalty, reason };
}

export interface AttemptScore {
  results: QuestionResult[];
  total: number;
  maxMarks: number;
  positive: number;
  negative: number;
  counts: Record<Outcome, number>;
  attempted: number;
}

const round = (v: number) => Math.round(v * 1e6) / 1e6;

/**
 * Score an attempt. `responses` holds only SAVED answers; `evaluated` says whether a saved
 * answer counts (e.g. answered-and-marked-for-review counts only if the rules say so).
 */
export function scoreAttempt(
  questions: Question[],
  responses: ReadonlyMap<string, Response | null>,
  rulesFor: (q: Question) => EffectiveRules,
  countsAsAnswer: (q: Question) => boolean = () => true,
): AttemptScore {
  const byId = new Map<string, QuestionResult>();
  const results: QuestionResult[] = [];
  for (const q of questions) {
    const rules = rulesFor(q);
    const resp = countsAsAnswer(q) ? (responses.get(q.id) ?? null) : null;
    const firstId = rules.linkedDependency.get(q.id);
    const firstOutcome = firstId ? byId.get(firstId)?.outcome : undefined;
    const r = evaluateQuestion(q, resp, rules, firstOutcome);
    byId.set(q.id, r);
    results.push(r);
  }
  const counts: Record<Outcome, number> = { correct: 0, wrong: 0, unattempted: 0, mta: 0, "not-evaluated": 0, "linked-not-evaluated": 0 };
  let positive = 0;
  let negative = 0;
  let maxMarks = 0;
  let attempted = 0;
  for (const r of results) {
    counts[r.outcome]++;
    if (r.marks > 0) positive += r.marks;
    else negative += -r.marks;
    maxMarks += r.maxMarks;
    if (r.outcome === "correct" || r.outcome === "wrong" || r.outcome === "linked-not-evaluated") attempted++;
  }
  return { results, total: round(positive - negative), maxMarks, positive: round(positive), negative: round(negative), counts, attempted };
}
