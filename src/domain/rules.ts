/**
 * Year-specific exam rules, resolved into the numbers the scoring engine uses.
 * A field the year's source does not state falls back to the GATE 2027 reference rules,
 * and the fallback is recorded so the UI can say "unverified for this year".
 */
import type { Marks, Question, QuestionType, RuleSet, RuleSource } from "./schema";

export function parsePenalty(text: string): number {
  if (text.includes("/")) {
    const [n, d] = text.split("/").map(Number);
    return n / d;
  }
  return Number(text);
}

export type RuleField = "duration" | "mcqNegative" | "msqNegative" | "natNegative" | "markedAnsweredEvaluated" | "submitLocked";

export interface EffectiveRules {
  ruleSetId: string;
  year: number;
  durationMinutes: number;
  mcqNegative: Record<Marks, number>;
  /** Penalty exactly as the source writes it, for display ("1/3", "0.25", "0.33"). */
  mcqNegativeText: Record<Marks, string>;
  msqNegative: number;
  natNegative: number;
  noNegative: ReadonlySet<string>;
  /** Present only when the year's paper states the linked-answer dependency. Maps second → first. */
  linkedDependency: ReadonlyMap<string, string>;
  /** The paper's own sentence stating that dependency, verbatim (for the instructions screen); null if not stated. */
  linkedRuleQuote: string | null;
  markedAnsweredEvaluated: boolean;
  submitLockedUntilEnd: boolean;
  /** Fields that came from the reference fallback rather than the year's own source. */
  fallbackFields: RuleField[];
  sources: Partial<Record<RuleField, RuleSource | null>>;
}

export function resolveRules(year: RuleSet, reference: RuleSet): EffectiveRules {
  const fallback: RuleField[] = [];
  const sources: EffectiveRules["sources"] = {};
  const pick = <T>(field: RuleField, own: T | null | undefined, ownSrc: RuleSource | null, ref: T, refSrc: RuleSource | null): T => {
    if (own !== null && own !== undefined) {
      sources[field] = ownSrc;
      return own;
    }
    fallback.push(field);
    sources[field] = refSrc ? { ...refSrc, kind: "fallback" } : null;
    return ref;
  };

  const refMcq = reference.marking.MCQ.negative!;
  const mcqText = pick("mcqNegative", year.marking.MCQ.negative, year.marking.MCQ.source, refMcq, reference.marking.MCQ.source);
  const msqText = pick("msqNegative", year.marking.MSQ.negative, year.marking.MSQ.source, reference.marking.MSQ.negative ?? "0", reference.marking.MSQ.source);
  const natText = pick("natNegative", year.marking.NAT.negative, year.marking.NAT.source, reference.marking.NAT.negative ?? "0", reference.marking.NAT.source);

  const linked = new Map<string, string>();
  let linkedRuleQuote: string | null = null;
  if (year.linked.secondNotEvaluatedIfFirstWrongOrUnattempted === true) {
    for (const g of year.linked.groups) for (let i = 1; i < g.length; i++) linked.set(g[i], g[0]);
    linkedRuleQuote = year.linked.source?.quote?.match(/If the first question[^.]*\./)?.[0] ?? null;
  }

  return {
    ruleSetId: year.id,
    year: year.year,
    durationMinutes: pick("duration", year.durationMinutes.value, year.durationMinutes.source, reference.durationMinutes.value ?? 180, reference.durationMinutes.source),
    mcqNegative: { 1: parsePenalty(mcqText["1"]), 2: parsePenalty(mcqText["2"]) },
    mcqNegativeText: { 1: mcqText["1"], 2: mcqText["2"] },
    msqNegative: parsePenalty(msqText),
    natNegative: parsePenalty(natText),
    noNegative: new Set(year.marking.noNegative.questions),
    linkedDependency: linked,
    linkedRuleQuote,
    markedAnsweredEvaluated: pick("markedAnsweredEvaluated", year.markedAnsweredEvaluated.value, year.markedAnsweredEvaluated.source, reference.markedAnsweredEvaluated.value ?? true, reference.markedAnsweredEvaluated.source),
    submitLockedUntilEnd: pick("submitLocked", year.submitLockedUntilEnd.value, year.submitLockedUntilEnd.source, reference.submitLockedUntilEnd.value ?? true, reference.submitLockedUntilEnd.source),
    fallbackFields: fallback,
    sources,
  };
}

/** The penalty for a wrong answer to this question under these rules (a positive number of marks). */
export function negativeFor(q: Pick<Question, "id" | "type" | "marks">, rules: EffectiveRules): number {
  if (rules.noNegative.has(q.id)) return 0;
  const byType: Record<QuestionType, number> = {
    MCQ: rules.mcqNegative[q.marks],
    MSQ: rules.msqNegative,
    NAT: rules.natNegative,
  };
  return byType[q.type];
}

/** Text for the question header: "Negative Marks: 2/3" exactly as the source writes it. */
export function negativeLabel(q: Pick<Question, "id" | "type" | "marks">, rules: EffectiveRules): string {
  if (rules.noNegative.has(q.id) || q.type !== "MCQ") return negativeFor(q, rules) === 0 ? "0" : String(negativeFor(q, rules));
  return rules.mcqNegativeText[q.marks];
}
