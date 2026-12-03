/**
 * Builds the tests a learner can take:
 *  - "year":       one official paper, in that year's own structure, order, duration and rules;
 *  - "topic" / "year-topic": filtered practice sets (labelled custom, never official);
 *  - "pattern":    a 65-question practice paper in the GATE 2027 reference pattern (not an official paper).
 */
import type { AttemptSection } from "./attempt";
import { resolveRules } from "./rules";
import { mulberry32, shuffle } from "./rng";
import type { Marks, Paper, Question, RuleSet, SectionCode } from "./schema";

export type TestMode = "year" | "topic" | "year-topic" | "pattern";
export type ScoringBasis = "own-year" | "reference-2027";

export interface TestDefinition {
  id: string;
  mode: TestMode;
  title: string;
  sections: AttemptSection[];
  durationMinutes: number;
  durationBasis: "year-rule" | "reference-fallback" | "pro-rata" | "custom";
  scoring: ScoringBasis;
  submitLocked: boolean;
  /** True only for a year paper whose questions, keys and rules are all present and stated by the source. */
  complete: boolean;
  warnings: string[];
  seed?: number;
}

const SECTION_NAMES: Record<SectionCode, string> = { GA: "General Aptitude", MN: "Mining Engineering" };

const isUnscorable = (q: Question) => q.key.kind === "missing" || q.key.kind === "mismatch";
const primaryArea = (q: Question) => q.tags[0];

export function buildYearTest(paper: Paper, yearRules: RuleSet, reference: RuleSet, opts: { allowEarlySubmit?: boolean } = {}): TestDefinition {
  const eff = resolveRules(yearRules, reference);
  const warnings: string[] = [];
  const sections: AttemptSection[] = yearRules.sections.map((sec) => {
    const qs = paper.questions.filter((q) => q.section === sec.code).sort((a, b) => a.paperQno - b.paperQno);
    if (qs.length !== sec.count) warnings.push(`${sec.name}: ${qs.length} of ${sec.count} questions are available.`);
    return { code: sec.code, name: sec.name, questionIds: qs.map((q) => q.id) };
  });
  const missingKeys = paper.questions.filter((q) => q.key.kind === "missing").length;
  const mismatched = paper.questions.filter((q) => q.key.kind === "mismatch").length;
  if (missingKeys) warnings.push(`${missingKeys} question(s) have no official key and will not be evaluated.`);
  if (mismatched) warnings.push(`${mismatched} question(s) have an official key that matches none of the options and will not be evaluated.`);
  const ruleNames: Record<string, string> = {
    duration: "duration",
    mcqNegative: "MCQ negative marking",
    msqNegative: "MSQ marking",
    natNegative: "NAT marking",
    markedAnsweredEvaluated: "evaluation of answered & marked questions",
    submitLocked: "submit lock",
  };
  const typesPresent = new Set(paper.questions.map((q) => q.type));
  const relevant = (f: string) =>
    f === "duration" || (f === "mcqNegative" && typesPresent.has("MCQ")) || (f === "natNegative" && typesPresent.has("NAT")) || (f === "msqNegative" && typesPresent.has("MSQ"));
  const order = ["duration", "mcqNegative", "natNegative", "msqNegative"];
  const notStated = eff.fallbackFields.filter(relevant).sort((a, b) => order.indexOf(a) - order.indexOf(b));
  if (notStated.length) {
    warnings.push(
      `The ${paper.year} paper does not state: ${notStated.map((f) => ruleNames[f]).join(", ")}. Using the GATE 2027 reference values (unverified for ${paper.year}).`,
    );
  }
  return {
    id: `year-${paper.year}`,
    mode: "year",
    title: `GATE ${paper.year} Mining Engineering (MN)`,
    sections: sections.filter((s) => s.questionIds.length > 0),
    durationMinutes: eff.durationMinutes,
    durationBasis: eff.fallbackFields.includes("duration") ? "reference-fallback" : "year-rule",
    scoring: "own-year",
    submitLocked: eff.submitLockedUntilEnd && !opts.allowEarlySubmit,
    complete: warnings.length === 0,
    warnings,
  };
}

/** Questions that must travel together (linked or common-data groups). */
function toUnits(questions: Question[], all: Question[]): Question[][] {
  const seen = new Set<string>();
  const units: Question[][] = [];
  for (const q of questions) {
    if (seen.has(q.id)) continue;
    if (q.group) {
      const members = all.filter((x) => x.year === q.year && x.group?.id === q.group!.id).sort((a, b) => a.group!.position - b.group!.position);
      members.forEach((m) => seen.add(m.id));
      units.push(members);
    } else {
      seen.add(q.id);
      units.push([q]);
    }
  }
  return units;
}

function orderUnits(units: Question[][]): AttemptSection[] {
  const sorted = [...units].sort((a, b) => {
    const [x, y] = [a[0], b[0]];
    const secA = x.section === "GA" ? 0 : 1;
    const secB = y.section === "GA" ? 0 : 1;
    return secA - secB || x.marks - y.marks || x.year - y.year || x.paperQno - y.paperQno;
  });
  const sections: AttemptSection[] = [];
  for (const code of ["GA", "MN"] as SectionCode[]) {
    const ids = sorted.filter((u) => u[0].section === code).flatMap((u) => u.map((q) => q.id));
    if (ids.length) sections.push({ code, name: SECTION_NAMES[code], questionIds: ids });
  }
  return sections;
}

export interface CustomTestOptions {
  mode: "topic" | "year-topic";
  years?: number[];
  /** Syllabus area names (e.g. "Mine Ventilation"), or "GA" / "OUT". Empty = all. */
  areas?: string[];
  count: number;
  seed: number;
  scoring: ScoringBasis;
  durationMinutes?: number;
  includeOutOfSyllabus?: boolean;
}

export function buildCustomTest(bank: Question[], o: CustomTestOptions): TestDefinition {
  const warnings: string[] = [];
  const wantAreas = new Set(o.areas ?? []);
  const matches = bank.filter((q) => {
    if (isUnscorable(q)) return false;
    if (o.years?.length && !o.years.includes(q.year)) return false;
    const tag = primaryArea(q);
    if (!o.includeOutOfSyllabus && tag.section === "OUT") return false;
    if (wantAreas.size && !wantAreas.has(tag.area) && !wantAreas.has(tag.section)) return false;
    return true;
  });
  const units = shuffle(toUnits(matches, bank), mulberry32(o.seed));
  const picked: Question[][] = [];
  let n = 0;
  for (const u of units) {
    if (n >= o.count) break;
    if (n + u.length > o.count) continue;
    picked.push(u);
    n += u.length;
  }
  if (n < o.count) warnings.push(`Only ${n} matching question(s) were available (asked for ${o.count}).`);
  const totalMarks = picked.flat().reduce((t, q) => t + q.marks, 0);
  const durationMinutes = o.durationMinutes ?? Math.max(1, Math.round((180 * totalMarks) / 100));
  return {
    id: `${o.mode}-${o.seed}`,
    mode: o.mode,
    title: o.mode === "topic" ? "Topic practice test (custom)" : "Year + topic practice test (custom)",
    sections: orderUnits(picked),
    durationMinutes,
    durationBasis: o.durationMinutes ? "custom" : "pro-rata",
    scoring: o.scoring,
    submitLocked: false,
    complete: false,
    warnings,
    seed: o.seed,
  };
}

/** 65-question paper in the GATE 2027 reference pattern, sampled from the whole bank. */
export function buildPatternTest(bank: Question[], reference: RuleSet, seed: number, opts: { allowEarlySubmit?: boolean } = {}): TestDefinition {
  const rand = mulberry32(seed);
  const warnings: string[] = [];
  const eligible = bank.filter(
    (q) =>
      q.key.kind !== "mta" &&
      !isUnscorable(q) &&
      primaryArea(q).section !== "OUT" &&
      q.group?.kind !== "linked", // linked pairs depend on their own year's rules; excluded from the 2027 pattern
  );
  const picked: Question[][] = [];
  for (const sec of reference.sections) {
    const pattern = sec.pattern ?? {};
    for (const marksText of Object.keys(pattern)) {
      const marks = Number(marksText) as Marks;
      const need = pattern[marksText];
      const pool = eligible.filter((q) => q.section === sec.code && q.marks === marks);
      const units = shuffle(
        toUnits(pool, bank).filter((u) => u.every((q) => pool.includes(q))),
        rand,
      );
      let n = 0;
      for (const u of units) {
        if (n + u.length > need) continue;
        picked.push(u);
        n += u.length;
        if (n === need) break;
      }
      if (n < need) warnings.push(`${sec.name}: only ${n} of ${need} ${marks}-mark questions available.`);
    }
  }
  return {
    id: `pattern-${seed}`,
    mode: "pattern",
    title: "Pattern-based practice paper — not an official paper",
    sections: orderUnits(picked),
    durationMinutes: reference.durationMinutes.value ?? 180,
    durationBasis: "year-rule",
    scoring: "reference-2027",
    submitLocked: (reference.submitLockedUntilEnd.value ?? true) && !opts.allowEarlySubmit,
    complete: false,
    warnings,
    seed,
  };
}
