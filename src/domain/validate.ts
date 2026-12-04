/**
 * Data checks used by `npm run validate`, the build and the test suite.
 * Errors break the build; "incomplete" findings are reported (and shown in the app) but do not.
 */
import { Paper, RuleSet, SolutionFile } from "./schema";

export interface Finding {
  level: "error" | "incomplete";
  where: string;
  message: string;
}

export interface Syllabus {
  sections: { id: string; name: string; areas: { id: string; name: string }[] }[];
  extraBuckets: { id: string; name: string }[];
}

export interface DataSet {
  syllabus: Syllabus;
  rules: Record<string, unknown>; // id → raw JSON
  papers: Record<string, unknown>; // year → raw JSON
  solutions: Record<string, unknown>; // year → raw JSON
  imageExists?: (src: string) => boolean;
}

export interface ValidationReport {
  findings: Finding[];
  years: { year: number; questions: number; expected: number; keysMissing: number; solutions: number; rules: string; status: "complete" | "incomplete" | "not-imported" }[];
}

export function validateAll(d: DataSet): ValidationReport {
  const findings: Finding[] = [];
  const err = (where: string, message: string) => findings.push({ level: "error", where, message });
  const inc = (where: string, message: string) => findings.push({ level: "incomplete", where, message });

  const areaNames = new Set<string>();
  for (const s of d.syllabus.sections) for (const a of s.areas) areaNames.add(a.name);
  const bucketIds = new Set(d.syllabus.extraBuckets.map((b) => b.id));

  const rules = new Map<string, RuleSet>();
  for (const [id, raw] of Object.entries(d.rules)) {
    const r = RuleSet.safeParse(raw);
    if (!r.success) {
      err(`rules/${id}`, r.error.issues.map((i) => `${i.path.join(".")}: ${i.message}`).join("; "));
      continue;
    }
    const rs = r.data;
    rules.set(id, rs);
    const sum = rs.sections.reduce((t, s) => t + s.count, 0);
    if (sum !== rs.totals.questions) err(`rules/${id}`, `section counts add to ${sum}, totals say ${rs.totals.questions}`);
    const ids = [...rs.marking.noNegative.questions, ...rs.linked.groups.flat(), ...rs.commonData.groups.flat()];
    for (const q of ids) if (!q.startsWith(`MN${rs.year}-`)) err(`rules/${id}`, `${q} does not belong to ${rs.year}`);
    if (rs.marking.MCQ.negative && !rs.marking.MCQ.source) err(`rules/${id}`, "MCQ penalty has no source");
    if (rs.durationMinutes.value && !rs.durationMinutes.source) err(`rules/${id}`, "duration has no source");
    if (rs.status === "unstated" || rs.status === "partial") inc(`rules/${id}`, `rules ${rs.status} in the source paper; fallback to the 2027 reference is labelled in the app`);
    if (rs.status === "brochure-confirmed" && !rs.references?.length) err(`rules/${id}`, "brochure-confirmed rules must cite the brochure in references");
    for (const src of [rs.durationMinutes.source, rs.marking.MCQ.source, rs.marking.NAT.source, rs.marking.MSQ.source])
      if (src?.kind === "brochure" && !src.quote) err(`rules/${id}`, "a brochure-sourced rule has no verbatim quote");
  }

  const years: ValidationReport["years"] = [];
  for (const [id, rs] of rules) {
    if (id === "GATE2027-reference") continue;
    const y = rs.year;
    let qCount = 0;
    let keysMissing = 0;
    const rawPaper = d.papers[String(y)];
    if (rawPaper) {
      const p = Paper.safeParse(rawPaper);
      if (!p.success) err(`papers/MN${y}`, p.error.issues.slice(0, 5).map((i) => `${i.path.join(".")}: ${i.message}`).join("; "));
      else {
        const qs = p.data.questions;
        qCount = qs.length;
        const seen = new Set<string>();
        for (const q of qs) {
          if (seen.has(q.id)) err(`papers/MN${y}`, `duplicate question ${q.id}`);
          seen.add(q.id);
          if (q.year !== y) err(q.id, `year field ${q.year} ≠ ${y}`);
          if (q.key.kind === "missing" || q.key.kind === "mismatch") keysMissing++;
          if (q.type === "NAT" && !["range", "mta", "missing"].includes(q.key.kind)) err(q.id, `NAT key must be a numeric range, got ${q.key.kind}`);
          if (q.type === "MCQ" && q.key.kind === "range") err(q.id, "MCQ key cannot be a numeric range");
          if (q.type === "MSQ" && q.key.kind === "range") err(q.id, "MSQ key cannot be a numeric range");
          const tag = q.tags[0];
          if (!areaNames.has(tag.area) && !bucketIds.has(tag.section)) err(q.id, `tag area "${tag.area}" is not in the syllabus`);
          if (tag.confidence !== "high" && tag.status === "auto") inc(q.id, `topic tag "${tag.area}" is ${tag.confidence}-confidence and unreviewed`);
          if (!q.snapshot.length) inc(q.id, "no original snapshot yet");
          for (const img of [...q.snapshot, ...q.figures]) if (d.imageExists && !d.imageExists(img.src)) err(q.id, `image missing: ${img.src}`);
          if (q.key.kind === "missing") inc(q.id, `no official key (${q.key.note})`);
          if (q.key.kind === "mismatch") inc(q.id, `official key "${q.key.raw}" matches no option`);
        }
        if (qCount !== rs.totals.questions) inc(`papers/MN${y}`, `${qCount} of ${rs.totals.questions} questions imported`);
      }
    }

    let solCount = 0;
    const rawSol = d.solutions[String(y)];
    if (rawSol) {
      const s = SolutionFile.safeParse(rawSol);
      if (!s.success) err(`solutions/MN${y}`, s.error.issues.slice(0, 5).map((i) => `${i.path.join(".")}: ${i.message}`).join("; "));
      else {
        solCount = s.data.solutions.length;
        const seen = new Set<string>();
        for (const sol of s.data.solutions) {
          if (seen.has(sol.questionId)) err(sol.questionId, "duplicate solution");
          seen.add(sol.questionId);
          if (!sol.questionId.startsWith(`MN${y}-`)) err(sol.questionId, `solution filed under ${y}`);
          if (sol.keyCheck !== "agrees" && !sol.keyNote) err(sol.questionId, `keyCheck "${sol.keyCheck}" needs a keyNote`);
          if (sol.keyCheck === "disagrees") inc(sol.questionId, "worked solution disagrees with the official key — needs expert review");
          if (sol.type === "NAT" && !["number", "alternatives"].includes(sol.answer.kind)) err(sol.questionId, "NAT solution needs a numeric answer");
          if (sol.section !== "GA" && !areaNames.has(sol.syllabus.area) && !bucketIds.has(sol.syllabus.section))
            err(sol.questionId, `syllabus area "${sol.syllabus.area}" is not in the syllabus`);
          // an escaped \$ is a literal dollar sign, not maths
          if ((sol.steps.replace(/\\\$/g, "").match(/\$/g) ?? []).length % 2 !== 0) err(sol.questionId, "unbalanced $ in steps (LaTeX)");
        }
        if (solCount !== rs.totals.questions) inc(`solutions/MN${y}`, `${solCount} of ${rs.totals.questions} solutions written`);
      }
    } else inc(`solutions/MN${y}`, "no worked solutions yet");

    const rulesKnown = rs.status === "paper-stated" || rs.status === "brochure-confirmed";
    const status = !rawPaper ? "not-imported" : qCount === rs.totals.questions && keysMissing === 0 && rulesKnown ? "complete" : "incomplete";
    years.push({ year: y, questions: qCount, expected: rs.totals.questions, keysMissing, solutions: solCount, rules: rs.status, status });
  }
  years.sort((a, b) => a.year - b.year);
  return { findings, years };
}
